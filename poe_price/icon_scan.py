"""จำรูปทั้งหน้าจอ: ภาพ -> ย่อ -> หาตาราง -> จำไอคอน -> ราคา. ใช้กับหน้าต่างที่ไม่มีชื่อ (Ritual ฯลฯ).

แยกจาก scan.py (OCR) โดยสิ้นเชิง — คนละปุ่ม คนละเส้นทาง ไม่กระทบผลของ F9.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from .capture import Capture
from .clip_price import entry_value
from .icon_match import (CELL, CELL_PER_HEIGHT, CELL_SCALES, MIN_SCORE, SLOT_SCALES, SMALL_CELL, IconHit,
                         IconLibrary, IconTemplate, find_grids, find_sections, match_grid, match_slots, slot_size)
from .icon_text import read_count, read_slot_count, read_tier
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
    special: bool = False       # อยู่ในแท็บ stash เฉพาะทาง (คลิกในแผงอาจสลับหมวด ของเปลี่ยนทั้งหน้า)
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


def drop_taken(rows: list[IconRow], library: IconLibrary) -> list[IconRow]:
    """แท็บที่มีช่องประจำของแต่ละชนิด ของหนึ่งชนิดอยู่ได้ช่องเดียว: รูปที่แยกไม่ออกว่า A หรือ B
    แต่ A อยู่ช่องอื่นแน่แล้ว = B. เหลือศูนย์ตัวเลือก = มีอะไรอ่านผิด คงไว้ตามเดิม."""
    while True:
        known = {row.names[0] for row in rows if len(row.names) == 1}
        out = []
        for row in rows:
            left = [(n, e) for n, e in zip(row.names, row.entries) if n not in known]
            if len(row.names) > 1 and 0 < len(left) < len(row.names):
                row = replace(row, names=tuple(n for n, _ in left), entries=tuple(e for _, e in left),
                              picture=library.pictures.get(left[0][1].icon, row.picture))
            out.append(row)
        if out == rows:
            return rows
        rows = out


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

    def row(source: Capture, hit: IconHit, left: float, top: float, scale: float, area,
            full_cell: float = 0.0) -> IconRow | None:
        """IconHit -> แถวผลพร้อมราคาและจำนวน. None = ไม่น่าเชื่อ (doubtful).
        full_cell = อ่านเลขแบบแท็บเฉพาะทาง (ขนาดช่องกระเป๋าปกติ)."""
        prices = {name: entry for key in hit.icons for name, entry in index.get(key, {}).items()}
        x, y, cell, reserved = hit.x / scale, hit.y / scale, CELL / scale, hit.grey or hit.framed
        quantity: int | None = 1
        if hit.w == hit.h == CELL and any(e.stackable for e in prices.values()):
            quantity = read_slot_count(source, x, y, full_cell) if full_cell else read_count(source, x, y, cell)
            # แท็บเฉพาะทางเขียนเลขทุกช่องแม้มีชิ้นเดียว ไม่เห็นเลข = ลายอื่นที่บังเอิญคล้าย
            if doubtful(hit.score, quantity, reserved) or (full_cell and quantity is None):
                return None
            if not reserved:  # ตราของชิ้นที่จองบังตัวโรมัน
                prices = fix_tier(prices, read_tier(source, x, y, cell))
        return IconRow(left + x, top + y, hit.w / scale, hit.h / scale, tuple(prices), tuple(prices.values()),
                       hit.score, quantity, reserved, area, library.pictures.get(hit.icons[0]), full_cell > 0)

    for area in dict.fromkeys(areas):
        left, top, width, height = area
        game_height = window[3] if window is not None and area != full else height
        source = cap if area == full else crop(cap, *area)
        found = []  # (ตาราง, ภาพที่ย่อแล้ว, อัตราย่อ)
        for factor in CELL_SCALES:
            scale = CELL / (CELL_PER_HEIGHT * game_height * factor)
            small = resize_capture(source, scale)
            found += [(g, small, scale) for g in find_grids(small.pixels, small.width, small.height)]
        rows: list[IconRow] = []
        grids = pick_grids(found)
        special = _special_tab(source, game_height, library, grids)
        if special is not None:
            panel, hits, grids, fixed = special
            box = (left + panel[0], top + panel[1], panel[2], panel[3])
            rows += [r for hit, part, x, y, scale in hits if any(index.get(key) for key in hit.icons)
                     and (r := row(part, hit, left + x, top + y, scale, box, CELL_PER_HEIGHT * game_height))]
            if fixed:
                rows = drop_taken(rows, library)
        elif not grids:
            continue
        for grid, small, scale in grids:
            missed: list[tuple[int, int]] = []
            cell = CELL / scale
            box = (left + grid.x / scale, top + grid.y / scale,
                   grid.cols * grid.pitch_x / scale, grid.rows * grid.pitch_y / scale)
            for hit in match_grid(small.pixels, small.width, small.height, grid, library, missed):
                if not any(index.get(key) for key in hit.icons):
                    continue
                item = row(source, hit, left, top, scale, box)
                if item is None:
                    missed.append((round((hit.x - grid.x) / grid.pitch_x), round((hit.y - grid.y) / grid.pitch_y)))
                else:
                    rows.append(item)
            # ของที่จำไม่ได้: บอกไว้เฉพาะตารางหลัก (ในกระเป๋าเต็มไปด้วยของแรร์ที่ไม่มีราคาอยู่แล้ว)
            # และใน stash ด้วยเหตุผลเดียวกัน -> เหลือเฉพาะตารางสูงแบบ Ritual (10 แถว; กระเป๋า 5, stash 12)
            if 7 <= grid.rows < 12:
                for group in _groups(missed):
                    spots = tuple((left + x / scale, top + y / scale) for x, y in (grid.cell(*c) for c in group))
                    rows.append(IconRow(*spots[0], cell, cell, (), (), 0.0, area=box, spots=spots))
        return len(grids) + (special is not None), rows
    return 0, []


# แผงคลังที่ชิดซ้ายของหน้าต่างเกม ต่อความสูงหน้าต่าง: (x, y, กว้าง, สูง)
_STASH = (17 / 1080, 127 / 1080, 12 * CELL_PER_HEIGHT, 12 * CELL_PER_HEIGHT)  # ตำแหน่งตาราง 12x12 ของแท็บปกติ
_STASH_VIEW = (0.0, 0.10, 0.61, 0.62)                                        # ส่วนที่ต้องมองหาช่อง


def _special_tab(source: Capture, game_height: int, library: IconLibrary, grids):
    """แท็บ stash ที่ไม่ใช่ตารางปกติ (ขวดยา แก่นสาร เศษเสี้ยว แผ่นจารึก เดลิเรียม).
    คืน (พื้นที่แผงคลัง, [(ของ, ภาพ, ซ้าย, บน, อัตราย่อ)], ตารางที่เหลือให้หาแบบปกติ, แต่ละชนิดมีช่องประจำไหม)
    หรือ None ถ้าไม่ใช่.
    ตารางปกติที่เจอในแผงนี้อยู่แล้วชนะเสมอ เว้นแต่เห็นแถบหัวข้อของแท็บขวดยา."""
    from .icons import resize_capture

    x, y, w, h = (round(v * game_height) for v in _STASH_VIEW)
    w, h = min(w, source.width - x), min(h, source.height - y)
    if w < 200 or h < 200:
        return None
    view = crop(source, x, y, w, h)
    images = []
    for factor in SLOT_SCALES:
        scale = CELL / (CELL_PER_HEIGHT * game_height * factor)
        images.append((resize_capture(view, scale), scale, factor))

    def inside(item) -> bool:
        grid, _, scale = item
        mid_x = (grid.x + grid.cols * grid.pitch_x / 2) / scale
        mid_y = (grid.y + grid.rows * grid.pitch_y / 2) / scale
        return x <= mid_x < x + w and y <= mid_y < y + h

    others = [item for item in grids if not inside(item)]
    panel = tuple(v * game_height for v in _STASH)
    for small, scale, factor in images:
        if factor == SMALL_CELL:
            hits = [(hit, view, x, y, scale)
                    for grid in find_sections(small.pixels, small.width, small.height)
                    for hit in match_grid(small.pixels, small.width, small.height, grid, library)]
            if hits:
                return panel, hits, others, False
    if len(others) < len(grids):
        return None
    # หมวด Tablet: ตาราง 12 ช่องแบบปกติแต่ช่องเล็กกว่า ของที่ชิดกันพื้นหลังต่อเป็นก้อนเดียวจนหาทีละช่องไม่เจอ
    squares = [(hit, view, x, y, scale) for small, scale, factor in images if factor == SMALL_CELL
               for grid in find_grids(small.pixels, small.width, small.height)
               for hit in match_grid(small.pixels, small.width, small.height, grid, library)]
    # แต่ละแท็บวาดช่องขนาดเดียว -> ค้นอัตราย่อที่ช่องพอดี CELL ก่อน เจอแล้วไม่ต้องค้นอีกขนาด
    hits = []
    sizes = [(slot_size(small.pixels, small.width, small.height), small, scale) for small, scale, _ in images]
    # ไม่เห็นช่องเต็มช่องเลย = ไม่ใช่แท็บเฉพาะทาง (ฉากเกมก็มีก้อนสีน้ำเงินเล็ก ๆ)
    for _, small, scale in sorted((s for s in sizes if s[0]), key=lambda s: abs(s[0] - CELL)):
        hits = [(hit, view, x, y, scale) for hit in match_slots(small.pixels, small.width, small.height, library)]
        if hits:
            break
    best: list[tuple[IconHit, Capture, int, int, float]] = []
    for item in sorted(squares + hits, key=lambda i: i[0].score, reverse=True):
        # ช่องเดียวที่แตกเป็นสองก้อนเจอได้สองครั้ง -> เก็บอันที่เหมือนกว่า
        if all(max(abs(item[0].x / item[4] - b[0].x / b[4]), abs(item[0].y / item[4] - b[0].y / b[4]))
               > CELL / item[4] / 2 for b in best):
            best.append(item)
    return (panel, best, others, not squares) if best else None
