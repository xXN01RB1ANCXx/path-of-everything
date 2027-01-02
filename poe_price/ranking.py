"""จัดอันดับของในตาราง (Ritual) จากราคารวมทั้งกอง — ฟังก์ชันบริสุทธิ์ ไม่แตะจอ/เน็ต."""

from __future__ import annotations

import re
from dataclasses import dataclass

from .clip_price import fmt_price
from .icon_scan import IconRow, fmt_compact
from .lang import tr

_WORTH = ("divine", "exalted", "chaos")  # หน่วยทั้งหมดที่ poe.ninja ให้มา
_TOO_SMALL = 0.01                        # ต่ำกว่านี้ป้ายเล็กเขียนได้แค่ "<.01" เทียบกันไม่ได้
_READABLE = 0.1
_LOWER = {"of", "the", "to", "and", "in", "a", "from", "for"}


@dataclass(frozen=True, slots=True)
class Ranked:
    """หนึ่งแถวในตารางอันดับ. place ซ้ำกันได้ถ้าราคาที่โชว์เท่ากัน; None = ไม่มีราคา จึงไม่ได้อันดับ."""

    place: int | None
    row: IconRow
    price: str
    unit: str | None


def show_price(row: IconRow, unit: str) -> tuple[str, str] | None:
    """(ราคารวมทั้งกอง, หน่วยที่ใช้จริง). ถูกจนหน่วยที่เลือกหยาบไป -> ใช้หน่วยเล็กกว่าให้อ่านและเทียบได้.
    ลงท้าย + = ราคาอย่างน้อยเท่านี้. None = ไม่มีราคา."""
    total = row.total(unit)
    if total is None:
        return None
    if total[0] < _TOO_SMALL:
        values = {u: row.total(u)[0] for u in _WORTH}
        enough = {u: v for u, v in values.items() if v >= _READABLE}
        # หน่วยใหญ่สุดที่ยังอ่านรู้เรื่อง; ถูกมากทุกหน่วย = หน่วยที่ให้เลขมากสุด
        unit = min(enough, key=enough.get) if enough else max(values, key=values.get)
    return fmt_compact(row.total(unit)[0]) + ("" if total[1] else "+"), unit


def total_price(ranked: list[Ranked], unit: str) -> tuple[str, str] | None:
    """(ผลรวมของทุกแถวที่มีราคา ไม่ใช่แค่แถวที่โชว์, หน่วย). รวมจากค่าเต็ม ไม่ใช่เลขที่ปัดแล้ว.
    มีแถวไหนลงท้าย + ผลรวมก็ลงท้าย +. มีราคาไม่ถึง 2 แถว -> None (ซ้ำกับแถวเดียวที่โชว์อยู่)."""
    priced = [r for r in ranked if r.place is not None]
    if len(priced) < 2:
        return None
    if sum(r.row.total(unit)[0] for r in priced) < _READABLE:
        unit = priced[0].unit  # ของถูกทั้งตาราง: ใช้หน่วยเดียวกับแถวบนสุด ไม่ใช่ 0.01418 divine
    totals = [r.row.total(unit) for r in priced]
    return fmt_price(sum(t[0] for t in totals)) + ("" if all(t[1] for t in totals) else "+"), unit


def main_rows(rows: list[IconRow]) -> list[IconRow]:
    """ของในตารางใหญ่สุดเท่านั้น (Ritual 12x10 / stash 12x12) — ไม่เอาของในกระเป๋า (12x5) มาปน."""
    areas = {r.area for r in rows if r.area is not None and r.area[3] > r.area[2] * 0.55}
    if not areas:
        return []
    biggest = max(areas, key=lambda a: a[2] * a[3])
    return [r for r in rows if r.area == biggest]


def _spot(row: IconRow) -> tuple[int, float]:
    """บนลงล่าง ซ้ายไปขวา."""
    return round(row.y / 10), row.x


def rank_rows(rows: list[IconRow], unit: str) -> list[Ranked]:
    """แพงสุดก่อน. ราคาที่โชว์เท่ากัน = อันดับเดียวกัน เรียงตามตำแหน่งในตาราง. ของไม่มีราคาอยู่ท้าย."""
    priced, unpriced = [], []
    for row in rows:
        shown = show_price(row, unit)
        if shown is None:
            unpriced.append(Ranked(None, row, "?", None))
        else:
            priced.append((row.total(shown[1])[0], shown, row))
    # poe.ninja ให้อัตราแลกของแต่ละหมวดต่างกันเล็กน้อย จึงเทียบเลขในหน่วยเดียวกับที่โชว์เท่านั้น
    # ไม่งั้นตารางดูเรียงผิด. ของที่ต้องใช้หน่วยเล็กกว่า ถูกกว่าของที่ใช้หน่วยใหญ่เสมอ
    worth = {}
    for _, (_, shown_unit), row in priced:
        worth[shown_unit] = max(worth.get(shown_unit, 0), row.total("divine")[0])
    priced.sort(key=lambda p: (p[1][1] != unit, -worth[p[1][1]], -p[0], _spot(p[2])))
    groups: list[list] = []  # ราคาที่โชว์เท่ากัน อยู่ติดกันเสมอเพราะเรียงตามมูลค่าแล้ว
    for value, shown, row in priced:
        key = shown[0].rstrip("+"), shown[1]
        if groups and groups[-1][0] == key:
            groups[-1][1].append((shown, row))
        else:
            groups.append([key, [(shown, row)]])
    out: list[Ranked] = []
    for _, members in groups:
        place = len(out) + 1
        members.sort(key=lambda m: _spot(m[1]))
        out += [Ranked(place, row, *shown) for shown, row in members]
    return out + sorted(unpriced, key=lambda r: _spot(r.row))


def display_name(names: tuple[str, ...]) -> str:
    """ชื่อที่คนอ่าน จาก key ที่ถอดเครื่องหมายแล้ว ("kitoko s current|jewelled gloves" -> "Kitoko's Current")."""
    if not names:
        return tr("จำไม่ได้", "not recognised")
    options = [n.split("|", 1)[0].split() for n in names]
    words = min(options, key=len)
    same = 0
    while same < len(words) and all(o[same] == words[same] for o in options):
        same += 1
    if same >= 2:  # "uncut skill gem level 12 / 14 / ..." -> ส่วนที่แน่ใจ
        words = words[:same]
    text = " ".join(w if i and w in _LOWER else w[:1].upper() + w[1:] for i, w in enumerate(words))
    return re.sub(r" S\b", "'s", text)


def details(ranked: Ranked) -> str:
    """บรรทัดเล็กใต้ชื่อ: จำนวน ราคาต่อชิ้น และจองไว้แล้วหรือยัง."""
    row, parts = ranked.row, []
    if row.quantity is None:
        parts.append(tr("อ่านจำนวนไม่ออก", "stack size unreadable"))
    elif row.quantity > 1:
        parts.append(f"×{row.quantity}")
        if ranked.unit is not None:
            each = fmt_compact(row.price(ranked.unit)[0])
            parts.append(tr(f"ชิ้นละ {each}", f"{each} each"))
    if row.reserved:
        parts.append(tr("จองแล้ว", "deferred"))
    return " · ".join(parts)


def thumbnail(pixels: bytes, width: int, height: int, size: int, back: tuple[int, int, int]) -> bytes:
    """รูปไอเทม (BGRA premultiplied) ย่อให้พอดีสี่เหลี่ยม size บนพื้นสี back -> ไฟล์ PPM ที่ Tk เปิดได้."""
    scale = max(width, height) / size
    w, h = max(1, round(width / scale)), max(1, round(height / scale))
    out = bytearray()
    for j in range(h):
        ys = range(int(j * height / h), max(int(j * height / h) + 1, int((j + 1) * height / h)))
        for i in range(w):
            xs = range(int(i * width / w), max(int(i * width / w) + 1, int((i + 1) * width / w)))
            at = [(y * width + x) * 4 for y in ys for x in xs]
            clear = 255 - sum(pixels[p + 3] for p in at) / len(at)
            for c in (2, 1, 0):
                out.append(min(255, round(sum(pixels[p + c] for p in at) / len(at) + back[2 - c] * clear / 255)))
    return b"P6 %d %d 255\n" % (w, h) + bytes(out)
