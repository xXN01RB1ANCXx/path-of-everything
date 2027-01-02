"""อ่าน "เลขจำนวน" มุมซ้ายบนของช่อง (กองละกี่ชิ้น) — Python ล้วน ไม่แตะจอ/เน็ต.

เลขสูงแค่ ~11 พิกเซลบนจอ 1080p และวางทับรูปไอเทม OCR ของ Windows จึงอ่านไม่ออก.
ที่นี่เทียบกับแม่แบบตัวเลข 0-9 ตรง ๆ ด้วย normalized correlation (1.0 = เหมือนเป๊ะ)
จึงอ่านได้ทั้งเลขขาวปกติ และเลขหม่นของชิ้นที่ถูกดูดสี. ไม่มั่นใจ = คืน None ไม่เดา.
"""

from __future__ import annotations

from functools import lru_cache
from math import sqrt, sumprod

from .capture import Capture

_CELL = 52.67           # ขนาดช่องที่แม่แบบตัวเลขวาดไว้ (จอ 1080p)
_WIDTH, _HEIGHT = 46, 22  # พื้นที่มุมซ้ายบนของช่องที่เลขอยู่ได้ (หลังย่อเป็น _CELL)
_MIN_SCORE = 0.80
_CLEAR = 0.92           # ชัดขนาดนี้แล้ว ไม่ต้องลองเลื่อนตำแหน่งต่อ
_FAINT = (0.70, 0.25)   # เลขทับรูปสว่าง (แก่นสาร Perfect) จางลง: ยอมคะแนนเท่านี้ ถ้าทิ้งห่างตัวรองเท่านี้
_UNSURE = 0.68          # ข้างเลขที่อ่านได้มีอะไรคล้ายตัวเลขขนาดนี้ = อาจขาดไปหลักหนึ่ง (อ่านครบแล้ววัดได้ไม่เกิน 0.62)
_OUTLINE = (0.80, 0.15)  # คะแนนที่ดูเฉพาะตัวเลขกับขอบดำ: หลักจริงวัดได้ 0.81-0.99 ห่างตัวรอง 0.20 ขึ้นไป
_OUTLINE_UNSURE = 0.68   # หลักที่ไม่มีอยู่จริงวัดได้ไม่เกิน 0.58
_BLURRED = (0.63, 0.20)  # หลักจริงที่เหลื่อมครึ่งพิกเซล: คะแนนต่ำแต่ห่างตัวรองชัด (887 เคยอ่านเป็น 87)
_SLOT_GROW = 54 / _CELL
_MIN_GAP = 0.04         # ตัวเลขอื่นที่จุดเดียวกันใกล้กว่านี้ = อ่านไม่ออก
_MAX_DIGITS = 4

# ความสว่างของแต่ละพิกเซล (เลขฐานสิบหก 0-f) รวมขอบดำรอบตัวเลข คั่นแถวด้วยช่องว่าง.
# วัดจากภาพหน้าจอเกมจริงที่ช่องละ 52.67 พิกเซล
DIGITS = {
    "0": "00000000000 00005b80000 000cfbff700 00ae006fd00 00ea020bf50 06f80008f80 09e90000f80 07fa0007f70 00fc020af00 00cf700e900 010dfddb020 00106700000 00000000000",
    "1": "000000 000770 08efe0 087ee0 000ee0 000ee0 000ee0 000ee0 000ee0 000ee0 000de0 000000",
    "2": "00000000 09ddc700 0f90de00 0000cf00 0000ce00 0000f900 000cc000 00ae0000 07c00000 0fffff90 00000000",
    "3": "000000000 009ddd700 00fa0ee00 00000be00 00000e900 0000fe700 00000df00 000009f80 00000af70 00000ed00 06bceb000 008700000 000000000",
    "4": "000000000 00000da00 0000dfb00 0008cfb00 000e0fc00 00cb0fb00 00e00fb00 0bebbfec0 0abbbfe90 00000fa00 00000fb00 000009600 000000000",
    "5": "00000000 09eeed00 0bcbb800 0b800000 0cdb6000 068df900 0000df00 0000cf80 0000cf00 0000fc00 0acfb000 08900000 00000000",
    "6": "000000000 0009eee70 007fa0070 00cd00000 00fa08000 08fccef70 08f900fd0 08f800de0 06fa00dc0 00de00f80 008edeb00 000080000 000000000",
    "7": "00000000 0ffffee0 03775ca0 00003e40 00009c00 0002e500 0007d100 000c8000 005e2000 00ba0000 05f30000 06500000 00000000",
    "8": "00000000 05853880 0bc007e0 0bf70ab0 05ffcc00 008ffd00 06e6dfe0 0ca00df0 0d8000f0 0db00af0 06eede90 00077000 00000000",
    "9": "000000000 0126c8300 02ed8ef40 0ad106fc0 0fa011bf0 0fb010af0 0fe3009f0 0bfd55df0 01acd8cf0 010000bf0 000006f70 09646dd10 07edf9210 000000000",
}


def _by_columns(values: list[float], width: int) -> list[float]:
    """เรียงใหม่จากทีละแถวเป็นทีละคอลัมน์ ให้ตรงกับ _Corner.strip."""
    return [v for x in range(width) for v in values[x::width]]


@lru_cache(maxsize=None)
def _glyphs() -> tuple[tuple[int, int, tuple[tuple[str, list[float]], ...]], ...]:
    """(กว้าง, สูง, ((ตัวเลข, แม่แบบที่ปรับให้ค่าเฉลี่ย 0 ขนาด 1), ...)). ตัวเลขที่กรอบเท่ากันอยู่กลุ่มเดียวกัน
    จะได้ตัดภาพครั้งเดียวใช้ทั้งกลุ่ม."""
    groups: dict[tuple[int, int], list] = {}
    for digit, art in DIGITS.items():
        rows = art.split()
        values = [int(c, 16) for row in rows for c in row]
        mean = sum(values) / len(values)
        size = sqrt(sum((v - mean) ** 2 for v in values))
        glyph = _by_columns([(v - mean) / size for v in values], len(rows[0]))
        groups.setdefault((len(rows[0]), len(rows)), []).append((digit, glyph))
    return tuple((w, h, tuple(glyphs)) for (w, h), glyphs in groups.items())


@lru_cache(maxsize=None)
def _outlines() -> tuple[tuple[str, int, int, list[float], list[float], float], ...]:
    """(ตัวเลข, กว้าง, สูง, แม่แบบ, หน้ากาก 0/1, จำนวนจุดในหน้ากาก). หน้ากาก = ตัวเลขกับขอบดำ 1 พิกเซลรอบมัน:
    เลขที่ทับส่วนขาวของรูป (Orb of Annulment) ยังมีขอบดำครบ ต่างกันแค่ข้างนอกขอบ ซึ่งไม่ต้องดู."""
    out = []
    for digit, art in DIGITS.items():
        rows = [[int(c, 16) for c in row] for row in art.split()]
        h, w = len(rows), len(rows[0])
        mask = [float(any(v >= 5 for row in rows[max(0, j - 1):j + 2] for v in row[max(0, i - 1):i + 2]))
                for j in range(h) for i in range(w)]
        count = sum(mask)
        values = [v for row in rows for v in row]
        mean = sumprod(values, mask) / count
        flat = [(v - mean) * m for v, m in zip(values, mask)]
        size = sqrt(sumprod(flat, flat))
        out.append((digit, w, h, _by_columns([v / size for v in flat], w), _by_columns(mask, w), count))
    return tuple(out)


def _corner(cap: Capture, x: float, y: float, cell: float) -> list[list[float]] | None:
    """ภาพ _WIDTH x _HEIGHT จากจุด (x, y) ย่อ/ขยายให้ 1 ช่อง = _CELL. ค่า = ช่องสีที่มืดสุด (เลขเป็นสีขาว
    ส่วนรูปไอเทมมักมีสี จึงมืดลงไปเอง). None = เลยขอบภาพ."""
    step = cell / _CELL
    if x < 0 or y < 0 or x + _WIDTH * step + 2 > cap.width or y + _HEIGHT * step + 2 > cap.height:
        return None
    px, stride = cap.pixels, cap.width * 4

    def axis(start: float, count: int):
        """(พิกเซล, พิกเซลถัดไป, สัดส่วน) — ภาพใหญ่กว่าแม่แบบ เฉลี่ยสองจุดต่อพิกเซลกันลายหาย."""
        points = []
        for k in range(count):
            for part in (0.25, 0.75):
                at = max(0.0, start + (k + part) * step - 0.5)
                points.append((int(at), at - int(at)))
        return points

    xs = axis(x, _WIDTH)
    rows: dict[int, list[float]] = {}

    def line(row: int) -> list[float]:
        """ค่าของแถวหนึ่งของจอ ที่จุดสุ่มแนวนอนทุกจุด."""
        if row not in rows:
            base = row * stride
            first = xs[0][0]
            dark = [min(px[i:i + 3]) for i in range(base + first * 4, base + (xs[-1][0] + 2) * 4, 4)]
            fine = [dark[a - first] * (1 - f) + dark[a - first + 1] * f for a, f in xs]
            rows[row] = [(a + b) / 2 for a, b in zip(fine[::2], fine[1::2])]
        return rows[row]

    fine = [[a * (1 - f) + b * f for a, b in zip(line(at), line(at + 1))] for at, f in axis(y, _HEIGHT)]
    return [[(a + b) / 2 for a, b in zip(top, low)] for top, low in zip(fine[::2], fine[1::2])]


class _Corner:
    """ภาพจาก _corner เก็บทีละคอลัมน์: กรอบกว้างเท่าไหร่ที่ x ใด ๆ ของแถว y ถึง y+h เป็นท่อนเดียวติดกันใน strip
    จึงตัดได้ในครั้งเดียว (F7 ในแท็บ Currency ต้องเทียบราวสามแสนครั้ง)."""

    def __init__(self, rows: list[list[float]]) -> None:
        self._columns = list(zip(*rows))
        self._strips: dict[tuple[int, int], tuple[list[float], list[float]]] = {}

    def strip(self, y: int, h: int) -> tuple[list[float], list[float]]:
        """(ค่า, ค่ายกกำลังสอง) ของแถว y ถึง y+h ทุกคอลัมน์ต่อกัน."""
        if (y, h) not in self._strips:
            values = [v for column in self._columns for v in column[y:y + h]]
            self._strips[y, h] = values, [v * v for v in values]
        return self._strips[y, h]

    def erase(self, count: int) -> None:
        """ทาดำ count คอลัมน์ซ้ายสุด."""
        self._columns[:count] = [(0.0,) * _HEIGHT] * count
        self._strips.clear()


def _spots(xs, ys, w: int, h: int) -> tuple[list[int], list[int]]:
    """ตำแหน่งที่กรอบ w x h ไม่เลยขอบภาพ."""
    return [x for x in xs if 0 <= x <= _WIDTH - w], [y for y in ys if 0 <= y <= _HEIGHT - h]


def _digit(corner: _Corner, xs, ys) -> tuple[float, float, str, int, int, int]:
    """(คะแนน, คะแนนตัวรอง, ตัวเลข, x, แถวบนสุด, กว้าง) ที่เหมือนสุดในช่วงที่ให้."""
    best = []
    for w, h, glyphs in _glyphs():
        tops = [(0.0, digit, xs[-1], ys[-1], w) for digit, _ in glyphs]  # เลยขอบภาพ/ภาพเรียบ = 0
        size = w * h
        across, down = _spots(xs, ys, w, h)
        for y in down:
            values, squares = corner.strip(y, h)
            for x in across:
                at = x * h
                patch = values[at:at + size]
                var = sum(squares[at:at + size]) - sum(patch) ** 2 / size
                if var <= 1.0:
                    continue
                scale = sqrt(var)
                for n, (digit, glyph) in enumerate(glyphs):
                    score = sumprod(patch, glyph) / scale
                    if score >= tops[n][0]:
                        tops[n] = max(tops[n], (score, digit, x, y, w))
        best += tops
    best.sort(reverse=True)
    top = best[0]
    return top[0], best[1][0], top[1], top[2], top[3], top[4]


def _outlined(corner: _Corner, xs, ys) -> tuple[float, float, str, int, int, int]:
    """เหมือน _digit แต่ดูเฉพาะตัวเลขกับขอบดำ ไม่สนสิ่งที่อยู่นอกขอบ."""
    best = []
    for digit, w, h, glyph, mask, count in _outlines():
        top = (0.0, digit, 0, 0, w)
        size = w * h
        across, down = _spots(xs, ys, w, h)
        for y in down:
            values, squares = corner.strip(y, h)
            for x in across:
                at = x * h
                patch = values[at:at + size]
                var = sumprod(squares[at:at + size], mask) - sumprod(patch, mask) ** 2 / count
                if var > 50 * count:  # เรียบเกินไป = ไม่มีเส้นเลข
                    # แม่แบบเป็น 0 นอกหน้ากากอยู่แล้ว จึงคูณกับภาพเต็มได้เลย
                    top = max(top, (sumprod(patch, glyph) / sqrt(var), digit, x, y, w))
        best.append(top)
    best.sort(reverse=True)
    return best[0][0], best[1][0], *best[0][1:]


def read_digits(cap: Capture, x: float, y: float, cell: float, faint: bool = False) -> list[tuple]:
    """ตัวเลขทุกหลักที่อ่านได้จากช่องที่มุมซ้ายบนอยู่ (x, y) กว้าง cell พิกเซล พร้อมคะแนน.
    เส้นเลขบางแค่ 1-2 พิกเซล เหลื่อมครึ่งพิกเซลก็จางจนอ่านไม่ออก จึงลองเลื่อนทีละครึ่ง แล้วเอาอันที่ชัดสุด."""
    best: list[tuple] = []
    clear = 0.0
    for dx, dy in ((0.0, 0.0), (0.5, 0.5), (0.5, 0.0), (0.0, 0.5)):
        digits = _digits_at(cap, x + dx * cell / _CELL, y + dy * cell / _CELL, cell, faint)
        # หลักเยอะกว่ามาก่อน: เหลื่อมแล้วหลักท้ายหาย ต้องไม่ชนะ "10" ด้วย "1" ที่ชัดกว่า
        score = _quality(digits) if faint else len(digits) + min((d[0] for d in digits), default=0.0)
        if score > clear:
            best, clear = digits, score
        if digits and min(d[0] for d in digits) >= _CLEAR:
            break
    return best


def _quality(digits: list[tuple]) -> float:
    """การอ่านครั้งไหนดีสุด: หลักเยอะกว่ามาก่อน เท่ากันเอาอันที่ทุกหลักแยกออก แล้วค่อยดูคะแนน
    (เหลื่อมครึ่งพิกเซลแล้วหลักหนึ่งก้ำกึ่ง ต้องไม่ชนะตำแหน่งที่อ่านออกครบ)."""
    unsure = any(top - second < _MIN_GAP for top, second, *_ in digits)
    return len(digits) + min((d[0] for d in digits), default=0.0) - 0.5 * unsure


def _digits_at(cap: Capture, x: float, y: float, cell: float, faint: bool = False) -> list[tuple]:
    rows = _corner(cap, x, y, cell)
    if rows is None:
        return []
    corner = _Corner(rows)

    def sure(digit: tuple) -> bool:
        return digit[0] >= _MIN_SCORE or (faint and digit[0] >= _FAINT[0] and digit[0] - digit[1] >= _FAINT[1])

    def there(digit: tuple, beside: tuple | None = None) -> bool:
        """มีหลักอยู่ตรงนี้ไหม (อ่านออกหรือไม่ออกก็ตาม). beside = หลักข้าง ๆ: หลักจาง ๆ ต้องอยู่แถวเดียวกัน
        ไม่งั้นเป็นลายของรูป (ผลึกข้างเลข 11)."""
        return digit[0] >= _UNSURE or (faint and digit[0] >= _BLURRED[0] and digit[0] - digit[1] >= _BLURRED[1]
                                       and (beside is None or abs(digit[4] - beside[4]) <= 1))

    def settle(digit: tuple, xs, ys) -> tuple:
        """แบบปกติไม่เห็นเลขชัด ๆ: ลองดูเฉพาะตัวเลขกับขอบ. ก้ำกึ่ง = คืนแบบแยกไม่ออก (ทั้งจำนวนอ่านไม่ออก)."""
        if not faint or sure(digit):
            return digit
        seen = _outlined(corner, xs, ys)
        if seen[0] >= _OUTLINE[0] and seen[0] - seen[1] >= _OUTLINE[1]:
            return seen
        return (seen[0], seen[0], *seen[2:]) if seen[0] >= _OUTLINE_UNSURE > digit[0] else digit

    found = settle(_digit(corner, range(2, 9), range(1, 9)), range(2, 9), range(1, 9))
    if (there(found) if faint else sure(found)) and found[3] > 5:
        # หลักที่ชัดสุดอาจไม่ใช่หลักแรก (15 เคยอ่านเป็น 5): ดูว่ามีหลักที่อยู่ชิดซ้ายของมันไหม
        spots = range(2, found[3] - 3), range(max(0, found[4] - 4), found[4] + 4)
        left = settle(_digit(corner, *spots), *spots)
        if there(left, found) and abs(left[3] + left[5] - 2 - found[3]) <= 2:
            found = left
    if found[0] >= _UNSURE and found[0] - found[1] < _MIN_GAP:
        # ตัวรองอาจเป็นหลักถัดไป (9 ของ 19) ไม่ใช่คู่แข่งของหลักนี้: เทียบใหม่เฉพาะจุดเดียวกัน
        found = _digit(corner, range(max(2, found[3] - 1), found[3] + 2), range(1, 9))
    out: list[tuple] = []
    while len(out) < _MAX_DIGITS and there(found, out[-1] if out else None):
        if not sure(found):
            # ก้ำกึ่ง: ใส่ไว้แบบ "แยกไม่ออก" ให้ทั้งจำนวนกลายเป็นอ่านไม่ออก ดีกว่าโชว์เลขที่ขาดหลัก
            return [*out, (found[0], found[0], *found[2:])]
        out.append(found)
        after = found[3] + found[5] - 2  # ขอบดำของแม่แบบซ้อนกับหลักถัดไปได้
        # ลบหลักที่อ่านแล้ว: เลข 1 แคบ หางของมันเข้าไปอยู่ในกรอบของหลักถัดไปจนอ่าน 14 เป็น 1
        corner.erase(after + 1)
        spots = range(after - 1, after + 3), range(max(0, found[4] - 3), found[4] + 5)
        found = settle(_digit(corner, *spots), *spots)
    return out


def read_slot_count(cap: Capture, x: float, y: float, cell: float) -> int | None:
    """จำนวนในกองของแท็บ stash เฉพาะทาง. cell = ขนาดช่องกระเป๋าปกติ: ช่องของบางแท็บเล็กกว่า
    แต่ตัวเลขใหญ่เท่าเดิม และวาดใหญ่กว่าแม่แบบเล็กน้อย จึงลองสองขนาด."""
    return _number(max((read_digits(cap, x, y, cell * grow, faint=True) for grow in (_SLOT_GROW, 1.0)), key=_quality))


def read_count(cap: Capture, x: float, y: float, cell: float) -> int | None:
    """จำนวนในกอง. None = ไม่มีเลข / อ่านไม่มั่นใจ."""
    return _number(read_digits(cap, x, y, cell))


def _number(digits: list[tuple]) -> int | None:
    if not digits or any(top - second < _MIN_GAP for top, second, *_ in digits):
        return None
    number = int("".join(d[2] for d in digits))
    return number if number > 0 and digits[0][2] != "0" else None


def read_tier(cap: Capture, x: float, y: float, cell: float) -> int | None:
    """ระดับของออร์บจากตัวโรมันมุมขวาล่าง: 1 = ไม่มีเครื่องหมาย (ปกติ), 2 = II (Greater),
    3 = III (Perfect). None = เลยขอบภาพ / อ่านแล้วกำกวม. ตราของชิ้นที่จองไว้บังมุมนี้ ผู้เรียกต้องกันเอง."""
    step = cell / _CELL
    corner = _corner(cap, x + 24 * step, y + 30 * step, cell)
    if corner is None:
        return None

    def stroke(at: int) -> bool:
        """มีขีดตั้งสีขาวยาว ~10 พิกเซล ขอบมืดทั้งสองข้าง แถวคอลัมน์ at ไหม."""
        for c in (at - 1, at, at + 1):
            for top in (4, 5, 6):
                rows = corner[top:top + 9]
                line = min(r[c] for r in rows)
                sides = sum(r[c - 3] + r[c + 3] for r in rows) / (2 * len(rows))
                if line >= 150 and sides <= line * 0.45:
                    return True
        return False

    marks = [stroke(at) for at in (20, 15, 10)]  # ชิดขวา ห่างกันขีดละ 5 พิกเซล
    if marks == [False, False, False]:
        return 1
    return {(True, True, False): 2, (True, True, True): 3}.get(tuple(marks))
