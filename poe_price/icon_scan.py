"""จำรูปทั้งหน้าจอ: ภาพ -> ย่อ -> หาตาราง -> จำไอคอน -> ราคา. ใช้กับหน้าต่างที่ไม่มีชื่อ (Ritual ฯลฯ).

แยกจาก scan.py (OCR) โดยสิ้นเชิง — คนละปุ่ม คนละเส้นทาง ไม่กระทบผลของ F9.
"""

from __future__ import annotations

from dataclasses import dataclass

from .capture import Capture
from .clip_price import entry_value
from .icon_match import CELL, CELL_PER_HEIGHT, CELL_SCALES, MIN_SCORE, IconLibrary, IconTemplate, find_grids, match_grid
from .icon_text import read_count, read_tier
from .models import PriceEntry, PriceSnapshot

SAME_PRICE = 1.3  # ราคาต่างกันไม่เกินเท่านี้ ถือว่าโชว์ตัวเดียวแทนกันได้


@dataclass(frozen=True, slots=True)
class IconRow:
    """ของหนึ่งชิ้นที่จำได้ (พิกัดจอจริง). names มีหลายชื่อได้ ถ้ารูปเหมือนกัน/แยกไม่ออก."""

    x: float
    y: float
    w: float
    h: float
    names: tuple[str, ...]
    entries: tuple[PriceEntry, ...]
    score: float
    quantity: int | None = 1    # จำนวนในกอง; None = เป็นของที่ซ้อนได้ แต่อ่านเลขไม่ออก
    reserved: bool = False      # ชิ้นที่กดจองไว้แล้วใน Ritual (มีกรอบ หรือถูกดูดสี)
    area: tuple[float, float, float, float] | None = None  # ตารางที่ของอยู่ (x, y, w, h บนจอ)
    picture: IconTemplate | None = None
    spots: tuple[tuple[float, float], ...] = ()  # มุมของทุกช่องในกลุ่มที่จำไม่ได้ (กลุ่มเดียวมี ? ตัวเดียว)

    def under(self, x: float, y: float) -> bool:
        """จุดนี้อยู่บนของชิ้นนี้ไหม."""
        return any(left <= x < left + self.w and top <= y < top + self.h
                   for left, top in self.spots or ((self.x, self.y),))

    def price(self, unit: str) -> tuple[float, bool] | None:
        """(ราคาต่ำสุดที่เป็นไปได้, แน่ใจไหม). None = ไม่มีข้อมูลซื้อขาย.
        ไม่แน่ใจ = รูปนี้เป็นได้หลายอย่างที่ราคาต่างกัน -> โชว์เป็น "อย่างน้อยเท่านี้"."""
        values = [entry_value(e, unit) for e in self.entries if e.has_market_data]
        if not values:
            return None
        low, high = min(values), max(values)
        divine = [e.divine_value for e in self.entries if e.has_market_data]
        same = max(divine) <= min(divine) * SAME_PRICE or low == high
        return low, same and len(values) == len(self.entries)

    def total(self, unit: str) -> tuple[float, bool] | None:
        """ราคาทั้งกอง (ความหมายเดียวกับ price). อ่านจำนวนไม่ออก = นับเป็นหนึ่งชิ้นและไม่แน่ใจ."""
        price = self.price(unit)
        if price is None:
            return None
        return price[0] * (self.quantity or 1), price[1] and self.quantity is not None


def icon_index(snapshot: PriceSnapshot) -> dict[str, dict[str, PriceEntry]]:
    """ลิงก์รูป -> {ชื่อ: ราคา} ของทุกอย่างที่ใช้รูปนั้น (ยูนีคนับแยกตามฐาน)."""
    index: dict[str, dict[str, PriceEntry]] = {}
    with_bases = {key.split("|", 1)[0] for key in snapshot.variants}
    for key, entry in (*snapshot.variants.items(), *snapshot.prices.items()):
        if entry.icon and not (key in with_bases and entry.icon in index):
            index.setdefault(entry.icon, {})[key] = entry
    return index


def fmt_compact(value: float) -> str:
    """ราคาแบบสั้น ให้พอดีช่องเดียวในตาราง (ที่แคบ — ดูเลขละเอียดกว่านี้ด้วย Ctrl+C)."""
    if value >= 10_000:
        return f"{value / 1000:.0f}k"
    if value >= 100:
        return f"{value:.0f}"
    if value >= 0.01:
        return f"{value:.3g}" if value >= 1 else f"{value:.2g}"
    return "<.01"


def fix_tier(prices: dict[str, PriceEntry], tier: int | None) -> dict[str, PriceEntry]:
    """X / Greater X / Perfect X ใช้รูปเดียวกัน ต่างแค่ตัวโรมันที่มุมช่อง -> เก็บเฉพาะระดับที่เห็น.
    ชื่ออื่นที่ไม่ใช่ชุดเดียวกัน หรืออ่านระดับไม่ได้ = คืนทั้งหมดเหมือนเดิม."""
    base = min(prices, key=len)
    family = {base: 1, f"greater {base}": 2, f"perfect {base}": 3}
    if tier is None or len(prices) < 2 or not all(name in family for name in prices):
        return prices
    return {name: entry for name, entry in prices.items() if family[name] == tier} or prices


def doubtful(score: float, quantity: int | None, reserved: bool) -> bool:
    """รูปคล้ายแบบก้ำกึ่ง แถมไม่เห็นเลขจำนวนที่ของซ้อนได้ต้องมี = ไม่เชื่อ. ในคลิปจริงครึ่งหนึ่งของหมวก/รองเท้า
    ขึ้นราคา Breach Splinter (0.80) แบบนี้. ของที่จองไว้มีกรอบทับเลข จึงไม่นับ."""
    return score < MIN_SCORE and quantity is None and not reserved


def _groups(cells: list[tuple[int, int]]) -> list[list[tuple[int, int]]]:
    """ช่องที่ติดกันนับเป็นกลุ่มเดียว. ตัวแรกของกลุ่ม = ช่องบนสุด ซ้ายสุด (ที่วาง ?)."""
    left, out = set(cells), []
    while left:
        stack = [min(left, key=lambda c: (c[1], c[0]))]
        out.append([])
        while stack:
            i, j = stack.pop()
            if (i, j) in left:
                left.remove((i, j))
                out[-1].append((i, j))
                stack += (i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)
    return out


def crop(cap: Capture, left: int, top: int, width: int, height: int) -> Capture:
    stride = cap.width * 4
    return Capture(
        b"".join(cap.pixels[(top + j) * stride + left * 4:(top + j) * stride + (left + width) * 4]
                 for j in range(height)),
        width, height)


def pick_grids(found):
    """ตารางเดียวกันอาจเจอทั้งสองขนาดช่อง -> เก็บอันที่ระยะช่องวัดได้พอดีกว่า (ใกล้ CELL)."""

    def misfit(item) -> float:
        grid = item[0]
        return abs(grid.pitch_x - CELL) + abs(grid.pitch_y - CELL)

    def box(item):
        g, _, scale = item
        return (g.x / scale, g.y / scale, (g.x + g.cols * g.pitch_x) / scale, (g.y + g.rows * g.pitch_y) / scale)

    def overlaps(a, b) -> bool:
        (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = box(a), box(b)
        return ax0 < bx1 and bx0 < ax1 and ay0 < by1 and by0 < ay1

    # ลายฉากหลังบังเอิญต่อกันเป็นตารางได้ แถมระยะช่องอาจพอดีกว่าของจริง แต่ช่องว่างที่เห็นเส้นครบมีน้อยกว่ามาก
    # (คลิปจริง: ตารางจริง 46-93 ช่อง, ตารางหลอก 12-17) -> ทับกันและต่างกันเกินเท่าตัว ตัดอันน้อยทิ้งก่อน
    found = [f for f in found if not any(g[0].clear > 2 * f[0].clear and overlaps(f, g) for g in found)]
    # ความกว้างครบ 12 ช่องก่อน (อันที่ขนาดผิดมักจับได้แค่บางส่วน) แล้วค่อยดูความพอดี
    out = []
    for item in sorted(found, key=lambda f: (-f[0].cols, misfit(f))):
        if not any(overlaps(item, kept) for kept in out):
            out.append(item)
    return out


def scan_icons(cap: Capture, library: IconLibrary, index: dict[str, dict[str, PriceEntry]],
               window: tuple[int, int, int, int] | None = None) -> tuple[int, list[IconRow]]:
    """คืน (จำนวนตารางที่เจอ, ของที่จำได้). window = พื้นที่หน้าต่างเกม (left, top, w, h) —
    ขนาดช่องขึ้นกับความสูงหน้าต่าง จึงต้องรู้ถ้าเกมไม่ได้เต็มจอ. หาไม่เจอจะลองทั้งจอ."""
    from .icons import resize_capture

    full = (0, 0, cap.width, cap.height)
    areas = [full]
    if window is not None:
        left, top = max(0, window[0]), max(0, window[1])
        right = min(cap.width, window[0] + window[2])
        bottom = min(cap.height, window[1] + window[3])
        # หน้าต่างล้นออกนอกจอ: ความสูงจริงยังต้องใช้ window[3] คำนวณขนาดช่อง
        if right - left >= 400 and bottom - top >= 300:
            areas.insert(0, (left, top, right - left, bottom - top))
    for area in dict.fromkeys(areas):
        left, top, width, height = area
        game_height = window[3] if window is not None and area != full else height
        source = cap if area == full else crop(cap, *area)
        found = []  # (ตาราง, ภาพที่ย่อแล้ว, อัตราย่อ)
        for factor in CELL_SCALES:
            scale = CELL / (CELL_PER_HEIGHT * game_height * factor)
            small = resize_capture(source, scale)
            found += [(g, small, scale) for g in find_grids(small.pixels, small.width, small.height)]
        if not found:
            continue
        rows = []
        grids = pick_grids(found)
        for grid, small, scale in grids:
            missed: list[tuple[int, int]] = []
            cell = CELL / scale
            box = (left + grid.x / scale, top + grid.y / scale,
                   grid.cols * grid.pitch_x / scale, grid.rows * grid.pitch_y / scale)
            for hit in match_grid(small.pixels, small.width, small.height, grid, library, missed):
                prices = {name: entry for key in hit.icons for name, entry in index.get(key, {}).items()}
                if not prices:
                    continue
                x, y, reserved = hit.x / scale, hit.y / scale, hit.grey or hit.framed
                quantity: int | None = 1
                if hit.w == hit.h == CELL and any(e.stackable for e in prices.values()):
                    quantity = read_count(source, x, y, cell)
                    if doubtful(hit.score, quantity, reserved):
                        missed.append((round((hit.x - grid.x) / grid.pitch_x), round((hit.y - grid.y) / grid.pitch_y)))
                        continue
                    if not reserved:  # ตราของชิ้นที่จองบังตัวโรมัน
                        prices = fix_tier(prices, read_tier(source, x, y, cell))
                rows.append(IconRow(left + x, top + y, hit.w / scale, hit.h / scale,
                                    tuple(prices), tuple(prices.values()), hit.score,
                                    quantity, reserved, box, library.pictures.get(hit.icons[0])))
            # ของที่จำไม่ได้: บอกไว้เฉพาะตารางหลัก (ในกระเป๋าเต็มไปด้วยของแรร์ที่ไม่มีราคาอยู่แล้ว)
            # และใน stash ด้วยเหตุผลเดียวกัน -> เหลือเฉพาะตารางสูงแบบ Ritual (10 แถว; กระเป๋า 5, stash 12)
            if 7 <= grid.rows < 12:
                for group in _groups(missed):
                    spots = tuple((left + x / scale, top + y / scale) for x, y in (grid.cell(*c) for c in group))
                    rows.append(IconRow(*spots[0], cell, cell, (), (), 0.0, area=box, spots=spots))
        return len(grids), rows
    return 0, []
