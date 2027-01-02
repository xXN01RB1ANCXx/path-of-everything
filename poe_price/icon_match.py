"""จำไอเทมจาก "รูปไอคอน" ในตาราง (Ritual, กระเป๋า, stash) — Python ล้วน ไม่แตะจอ/เน็ต.

ใช้กับหน้าต่างที่ไม่มีชื่อให้ OCR อ่าน. ทำงานบนภาพที่ย่อให้ 1 ช่อง = CELL พิกเซลแล้ว:
  1. find_grids   หาตารางช่อง จากเส้นคั่นที่ห่างเท่ากันทุก CELL พิกเซล
  2. match_grid   ช่องที่มีของ (พื้นหลังสี) -> เทียบกับรูปทุกตัวที่ขนาดช่องเท่ากัน

การเทียบทำสองชั้นให้เร็วพอโดยไม่ต้องพึ่ง numpy: ชั้นหยาบ 8x8 ต่อช่องคัดเหลือไม่กี่ตัว
แล้วชั้นละเอียด 16x16 ตัดสิน. คะแนน = normalized correlation รวมทุกช่องสี (1.0 = เหมือนเป๊ะ)
จึงทนความสว่างต่างกัน แต่ยังแยก omen ที่รูปทรงเดียวกันคนละสีได้.

งานหนักทั้งหมดใช้เลขจำนวนเต็มยาวของ Python แทน SIMD: หนึ่งเลขแบ่งเป็นช่องละ 16/32/64 บิต
ช่องละหนึ่งค่า การบวก/คูณครั้งเดียวจึงทำทุกช่องพร้อมกันใน C. ขนาดช่องเผื่อผลรวมสูงสุดไว้แล้วเสมอ
"""

from __future__ import annotations

from array import array
from dataclasses import dataclass
from itertools import product, repeat
from math import sqrt, sumprod
from operator import itemgetter
from struct import unpack

CELL = 32               # พิกเซลต่อช่อง หลังย่อภาพแล้ว
COARSE = 8              # พิกเซลต่อช่อง ของชั้นหยาบ (คัดตัวเลือก)
FINE = 16               # พิกเซลต่อช่อง ของชั้นละเอียด (ตัดสิน) — ละเอียดกว่านี้กลับแย่ลง เพราะ
                        # ตำแหน่งที่เหลื่อมกันแค่เศษพิกเซลก็ทำให้ลายเล็ก ๆ ไม่ตรงกันแล้ว

# ขนาดช่องต่อความสูงหน้าต่างเกม (1080p = 52.67px) — UI ของ PoE ยืดตามความสูงจออย่างเดียว
CELL_PER_HEIGHT = 52.67 / 1080
# โหมดจอย (controller UI) วาดกระเป๋าใหญ่กว่าตาราง Ritual ที่เปิดคู่กันเล็กน้อย -> ต้องลองทั้งสองขนาด
CELL_SCALES = (1.0, 54.0 / 52.67)

# แท็บ stash เฉพาะทางไม่ใช่ตาราง 12x12: ช่องมีกรอบลาย เว้นระยะไม่เท่ากัน จึงหาช่องจาก "พื้นหลังน้ำเงิน
# ของช่องที่มีของ" แทน (match_slots). รูปวาดสองขนาด: เศษเสี้ยว/เดลิเรียมเท่ากระเป๋า แก่นสารเล็กกว่า 8%
SMALL_CELL = 48.45 / 52.67
SLOT_SCALES = (1.0, SMALL_CELL)
_SLOT_MIN_AREA = 60     # พื้นหลังก้อนเล็กกว่านี้ (พิกเซลหลังย่อ) = ลายไอเทม ไม่ใช่ช่อง
_SLOT_MAX = CELL + 8    # ก้อนใหญ่กว่านี้ = ฉากหลัง ไม่ใช่ช่องเดียว
_SLOT_TRIES = 16    # ตำแหน่งที่ลองต่อก้อน (ตำแหน่งที่น่าใช่ที่สุดมาก่อน) กันฉากหลังสีน้ำเงินกินเวลา
_SLOT_ENOUGH = 0.95     # เหมือนขนาดนี้แล้ว ไม่ต้องลองตำแหน่งอื่นของช่องเดียวกัน
# แท็บขวดยา: ช่องเล็กแบบเดียวกัน กว้าง 12 ช่อง แต่แบ่งเป็นหมวด ๆ มีแถบหัวข้อ "Level xx-yy" คั่น
# แต่ละหมวดจึงเริ่มคนละแนว (find_sections). หน่วย = พิกเซลหลังย่อ
_GHOST = 190         # ช่องว่าง: จุดสว่างสุดมืดกว่านี้
_SECTION_X = 17.5       # ขอบซ้ายของช่องแรก นับจากขอบซ้ายของหน้าต่างเกม
_HEADER = range(13, 17) # ความสูงของแถบหัวข้อ
_HEADER_GAP = 4         # ช่องแถวสุดท้ายของหมวดห่างจากแถบหัวข้อถัดไป

MIN_SCORE = 0.84        # ภาพจริง: ของที่ถูกได้ 0.89-0.99, ของที่ไม่มีในฐานราคาได้ไม่เกิน 0.80
CLEAR_SCORE = 0.80      # ต่ำกว่า MIN_SCORE ได้ถึงเท่านี้ ถ้าทิ้งห่างตัวรองชัดเจน (CLEAR_GAP)
CLEAR_GAP = 0.10
WIDE_SURE = 0.90        # รอบค้นกว้างลองหลายตำแหน่งกว่า จึงบังเอิญคล้ายง่ายกว่า (ของจริงที่เคยทายผิดได้ถึง 0.865):
                        # ต่ำกว่านี้ต้องทิ้งห่างตัวรอง CLEAR_GAP ด้วย
TIE_MARGIN = 0.04       # ตัวรองห่างไม่ถึงเท่านี้ = แยกไม่ออก
# ชิ้นที่เริ่มจากช่องที่ดูว่างต้องมั่นใจกว่าปกติ: ในจอสังเคราะห์ ส่วนหนึ่งของของชิ้นใหญ่ที่ไม่รู้จัก
# หลุดมาเป็นของชิ้นเล็กได้คะแนนถึง 0.91 (ของจริงบนภาพจริงได้ 0.89-0.99)
HIDDEN_MIN_SCORE = 0.93
_TOP = 16               # จำนวนตัวที่ผ่านจากชั้นหยาบไปชั้นละเอียด (8 เคยตัด omen ตัวที่ถูกทิ้ง แล้วตอบตัวที่คล้ายแทน)
_COARSE_START = 0.45    # ชั้นหยาบก่อนเลื่อน: ต่ำกว่านี้ไม่มีทางใช่
_COARSE_MIN = 0.6       # ชั้นหยาบหลังเลื่อน: ต่ำกว่านี้ไม่ส่งไปชั้นละเอียด
_ALPHA_MIN = 76         # พิกเซลไอคอนที่ใสกว่านี้ไม่เอามาเทียบ
_NAVY = (50, 5, 5)      # พื้นหลังช่องที่มีของ (B, G, R) — ใช้ในชั้นหยาบ
_FADED = (60, 40, 40)   # พื้นหลังของชิ้นที่ถูกดูดสี เทียบกับรูปแล้วเหมือนถูกยกให้สว่างขึ้นแบบนี้

_LINE_CONTRAST = 20     # เส้นตารางต้องสว่างกว่าพิกเซลข้าง ๆ เท่านี้ (รวมสองข้าง)
_MAX_COLS = 12          # ตารางของใน PoE (กระเป๋า / Ritual / stash) กว้าง 12 ช่องเสมอ
_MIN_GRID_CELLS = 12    # เล็กกว่านี้ถือว่าเป็นลายพื้นหลัง ไม่ใช่ตารางจริง


@dataclass(frozen=True, slots=True)
class Grid:
    """ตารางที่เจอ: มุมซ้ายบน (พิกเซลของภาพที่ย่อแล้ว) + จำนวนช่อง + ระยะห่างช่องที่วัดได้จริง
    (ใกล้ CELL แต่ไม่เป๊ะ — ถ้าไม่วัด ความคลาดเคลื่อนจะสะสมจนช่องท้าย ๆ เหลื่อมไปหลายพิกเซล)."""

    x: float
    y: float
    cols: int
    rows: int
    pitch_x: float = CELL
    pitch_y: float = CELL
    clear: int = 0  # ช่องว่างที่เห็นเส้นครบสี่ด้าน — ตารางจริงมีเยอะ ตารางหลอกมีไม่กี่ช่อง

    def cell(self, i: int, j: int) -> tuple[int, int]:
        """มุมซ้ายบนของช่อง (คอลัมน์ i, แถว j)."""
        return round(self.x + i * self.pitch_x), round(self.y + j * self.pitch_y)


@dataclass(frozen=True, slots=True)
class IconHit:
    """ของหนึ่งชิ้นที่จำได้. x,y,w,h เป็นพิกเซลของภาพที่ย่อแล้ว.
    icons = ไอคอนที่คะแนนใกล้กันจนแยกไม่ออก (ตัวแรก = คะแนนสูงสุด)."""

    x: int
    y: int
    w: int
    h: int
    icons: tuple[str, ...]
    score: float
    grey: bool = False      # ภาพถูกเกมดูดสีออก (ชิ้นที่จองไว้แล้วในชุดปัจจุบัน) — แยกตัวที่ต่างกันแค่สีไม่ได้
    framed: bool = False    # มีกรอบล้อม (ชิ้นที่จองไว้จากรอบก่อน)


# ---- ไอคอนต้นแบบ -----------------------------------------------------------


class IconTemplate:
    """ไอคอนหนึ่งรูป: BGRA premultiplied ขนาด (w*CELL) x (h*CELL)."""

    __slots__ = ("key", "w", "h", "pixels", "coarse", "_fine", "_grey")

    def __init__(self, key: str, w: int, h: int, pixels: bytes, coarse: bytes | None = None) -> None:
        if len(pixels) != w * h * CELL * CELL * 4:
            raise ValueError(f"ขนาดไอคอนไม่ตรง: {key}")
        self.key, self.w, self.h, self.pixels = key, w, h, pixels
        self.coarse = coarse if coarse is not None else shrink(pixels, w * CELL, h * CELL, CELL // COARSE)
        self._fine: dict[tuple[int, bool], _Art] = {}
        self._grey: IconTemplate | None = None

    def fine(self, digits: int, framed: bool = False) -> _Art:
        """รูปของชั้นละเอียด โดยเว้นที่ให้เลขจำนวนกว้าง digits และกรอบ (สร้างครั้งแรกที่ใช้)."""
        art = self._fine.get((digits, framed))
        if art is None:
            small = shrink(self.pixels, self.w * CELL, self.h * CELL, CELL // FINE)
            art = self._fine[digits, framed] = _Art(small, self.w, self.h, FINE, digits, framed)
        return art

    def grey(self) -> IconTemplate:
        """รูปเดียวกันแบบไม่มีสี — เกมวาดชิ้นที่กดจองแล้วเป็นแบบนี้ (พื้นหลังช่องยังเป็นสีเดิม)."""
        if self._grey is None:
            self._grey = IconTemplate(self.key, self.w, self.h, _desaturate(self.pixels), _desaturate(self.coarse))
        return self._grey


def _desaturate(pixels: bytes) -> bytes:
    """BGRA -> ความสว่างอย่างเดียว (alpha คงเดิม)."""
    luma = bytes((29 * b + 150 * g + 77 * r) >> 8 for b, g, r in zip(pixels[::4], pixels[1::4], pixels[2::4]))
    out = bytearray(pixels)
    out[::4] = out[1::4] = out[2::4] = luma
    return bytes(out)


class IconLibrary:
    """ไอคอนทั้งหมด จัดกลุ่มตามขนาดช่อง. รูปที่พิกเซลเหมือนกันเป๊ะเทียบครั้งเดียว
    ไม่งั้นรูปฝาแฝดจะแย่งที่กันใน _TOP แล้วตัวที่ราคาถูกสุดอาจหลุดไป."""

    def __init__(self, icons=()) -> None:
        self.by_shape: dict[tuple[int, int], list[IconTemplate]] = {}
        self.same: dict[str, list[str]] = {}  # key ของตัวแทน -> ทุก key ที่ใช้รูปเดียวกัน
        groups: dict[tuple[int, int, bytes], list[str]] = {}
        self.pictures: dict[str, IconTemplate] = {}  # key -> รูป (ไว้วาดในตารางอันดับ)
        for icon in icons:
            self.pictures[icon.key] = icon
            picture = icon.w, icon.h, icon.pixels
            keys = groups.get(picture)
            if keys is None:
                keys = groups[picture] = self.same[icon.key] = []
                self.by_shape.setdefault((icon.w, icon.h), []).append(icon)
            keys.append(icon.key)
        self._sheets: dict[tuple[tuple[int, int], bool], _Sheet] = {}

    def sheet(self, shape: tuple[int, int], grey: bool = False) -> _Sheet:
        sheet = self._sheets.get((shape, grey))
        if sheet is None:
            icons = self.by_shape[shape]
            sheet = self._sheets[shape, grey] = _Sheet([i.grey() for i in icons] if grey else icons)
        return sheet

    def __len__(self) -> int:
        return sum(map(len, self.same.values()))


def shrink(pixels: bytes, w: int, h: int, step: int) -> bytes:
    """ย่อภาพ 4 channel ลง step เท่า (เฉลี่ยทั้งบล็อก ปัดลง). step = 2 หรือ 4; w, h หาร step ลงตัว."""
    # หนึ่งช่องสี = 16 บิต (พอสำหรับ 16 x 255) แล้วเลื่อนบิตแทนการหาร
    px = memoryview(pixels).cast("I")  # 1 ตัว = 1 พิกเซล
    size = w * h * 4 // (step * step)
    wide = bytearray(size * 2)
    total = 0
    for dy in range(step):
        for dx in range(step):
            wide[::2] = b"".join([px[y * w + dx:(y + 1) * w:step].tobytes() for y in range(dy, h, step)])
            total += int.from_bytes(wide, "little")
    return (total >> (step * step).bit_length() - 1).to_bytes(size * 2, "little")[::2]


# ภาพที่เอามาเทียบเรียงแบบแยกสี: B ทุกพิกเซล, G ทุกพิกเซล, R ทุกพิกเซล.
# "ตำแหน่ง" ในส่วนนี้ = ลำดับในการเรียงแบบนั้น


class _Art:
    """รูปไอคอนย่อแล้ว เก็บเฉพาะพิกเซลที่ใช้เทียบ (ทึบพอ และไม่ถูกเลขจำนวน/ตราบัง).
    digits = ความกว้างที่เว้นให้เลขจำนวน (/32 ช่อง). usable = เหลือพิกเซลพอจะเทียบไหม."""

    __slots__ = ("where", "usable", "pick", "pick_pixels", "_colours", "_clear")

    def __init__(self, small: bytes, w: int, h: int, cell: int, digits: int = 9,
                 framed: bool = False) -> None:
        width, count = w * cell, w * h * cell * cell
        # ของที่ซ้อนได้ (ช่องเดียว) มีเลขจำนวนทับมุมซ้ายบน หรือขวาล่าง -> ไม่เอามาเทียบ
        stackable = w == h == 1
        tl_w, tl_h = cell * digits // 32, cell * 11 // 32
        # ขวาล่าง: เลข level / ตรา "จองไว้" ของ Ritual
        br_x, br_y = cell - cell * 17 // 32, cell - cell * 14 // 32
        # กรอบของชิ้นที่จองไว้หนา ~2 พิกเซลชิดขอบ -> ตัดขอบออกทุกด้าน
        edge = max(1, cell * 3 // 32) if framed else 0
        alpha = small[3::4]

        def shown(badge: bool) -> list[int]:
            pixels = []
            for p, a in enumerate(alpha):
                if a > _ALPHA_MIN:
                    y, x = divmod(p, width)
                    if edge and (min(x, y) < edge or x >= width - edge or y >= h * cell - edge):
                        continue
                    if not (stackable and ((x < tl_w and y < tl_h) or (badge and x >= br_x and y >= br_y))):
                        pixels.append(p)
            return pixels

        pixels = shown(True)
        if stackable and digits > 9 and not framed and len(pixels) < cell * cell * 0.08:
            # รูปเรียวที่เลขหลายหลักบังไปเกือบครึ่ง (Breach Splinter 594 ชิ้น): เหลือให้เทียบน้อยเกิน
            # จึงใช้มุมขวาล่างด้วย — ของแบบนี้ไม่มีตราตรงมุมนั้น
            pixels = shown(False)
        self.where = tuple(p + c * count for c in range(3) for p in pixels)
        self.usable = len(pixels) >= max(2, cell * cell * 0.08)
        if self.usable:
            self.pick, self.pick_pixels = itemgetter(*self.where), itemgetter(*pixels)
            self._colours = [[small[p * 4 + c] * 255 for p in pixels] for c in range(3)]
            self._clear = [255 - alpha[p] for p in pixels]

    def on(self, bg) -> _Template | None:
        """แม่แบบของรูปนี้เมื่อวางบนพื้นหลังสี bg. None = รูปใส/เรียบเกินจะเทียบ."""
        if not self.usable:
            return None
        values = [v + b * k for colour, b in zip(self._colours, bg) for v, k in zip(colour, self._clear)]
        template = _Template(self, values)
        return template if template.var > 0.5 else None


class _Template:
    """สีของรูปบนพื้นหลังหนึ่งสี (x255 จึงเป็นจำนวนเต็มเป๊ะ) + ค่าสถิติที่ใช้คิดคะแนน."""

    __slots__ = ("art", "values", "total", "var")

    def __init__(self, art: _Art, values: list[int]) -> None:
        self.art, self.values, self.total = art, values, sum(values)
        self.var = sumprod(values, values) - self.total * self.total / len(values)


class _Sheet:
    """ไอคอนชั้นหยาบทุกตัวของขนาดหนึ่ง มัดรวมกันเพื่อเทียบกับภาพเดียวพร้อมกันหมด:
    เลขตัวที่ k = ค่าที่ตำแหน่ง k ของทุกไอคอน ไอคอนละ 32 บิต. สีปัดเหลือ 8 บิตให้พอช่อง
    (ใช้คัดตัวเลือกเท่านั้น คะแนนจริงคิดใหม่จาก _Strip)."""

    def __init__(self, icons: list[IconTemplate]) -> None:
        self.icons: list[IconTemplate] = []
        self.templates: list[_Template] = []
        self._stats: list[tuple[int, float, float]] = []  # (จำนวนค่า, ค่าเฉลี่ย, var) ของแม่แบบ
        colours, masks = [], []
        for icon in icons:
            template = _Art(icon.coarse, icon.w, icon.h, COARSE).on(_NAVY)
            if template is None:
                continue
            count = icon.w * icon.h * COARSE * COARSE
            row, mask = [0] * (count * 3), bytearray(count)
            rounded = _Template(template.art, [(v + 127) // 255 for v in template.values])
            for p, v in zip(template.art.where, rounded.values):
                row[p] = v
                mask[p % count] = 1
            self.icons.append(icon)
            self.templates.append(template)
            n = len(rounded.values)
            self._stats.append((n, rounded.total / n, rounded.var))
            colours.append(row)
            masks.append(mask)
        self._colours = [int.from_bytes(array("I", column).tobytes(), "little") for column in zip(*colours)]
        self._masks = [int.from_bytes(array("I", column).tobytes(), "little") for column in zip(*masks)]

    def scores(self, patch: bytes) -> list[float]:
        """คะแนนของภาพนี้กับไอคอนทุกตัว (ลำดับเดียวกับ self.icons)."""
        if not self.icons:
            return []
        third = len(patch) // 3
        bgr = list(zip(patch[:third], patch[third:2 * third], patch[2 * third:]))
        lanes = f"<{len(self.icons)}I"
        size = len(self.icons) * 4
        dots, totals, squares = (
            unpack(lanes, sumprod(columns, factors).to_bytes(size, "little"))
            for columns, factors in (
                (self._colours, patch),
                (self._masks, [b + g + r for b, g, r in bgr]),
                (self._masks, [b * b + g * g + r * r for b, g, r in bgr])))
        return [(d - t * mean) / sqrt(v * var) if (v := q - t * t / n) > 1.0 else 0.0
                for d, t, q, (n, mean, var) in zip(dots, totals, squares, self._stats)]


_SQUARE_LOW = bytes(v * v & 255 for v in range(256))
_SQUARE_HIGH = bytes(v * v >> 8 for v in range(256))


class _Strip:
    """ภาพจุดเดียวกันที่เลื่อนไปหลายระยะ มัดรวมกันเพื่อเทียบกับแม่แบบเดียวพร้อมกันหมด:
    เลขตัวที่ k = ค่าที่ตำแหน่ง k ของทุกระยะ ระยะละ 64 บิต."""

    def __init__(self, patches: list[bytes]) -> None:
        self._count = len(patches)
        stride = 8 * self._count
        size = len(patches[0]) * stride
        wide = bytearray(size)
        both = bytearray(size)  # 32 บิตล่าง = ค่า, 32 บิตบน = ค่ายกกำลังสอง
        for k, patch in enumerate(patches):
            wide[k * 8::stride] = patch
            both[k * 8::stride] = patch
            both[k * 8 + 4::stride] = patch.translate(_SQUARE_LOW)
            both[k * 8 + 5::stride] = patch.translate(_SQUARE_HIGH)
        third = size // 3
        summed = sum(int.from_bytes(both[i:i + third], "little") for i in range(0, size, third))
        little = repeat("little")
        self._colours = list(map(int.from_bytes, unpack(f"{stride}s" * (size // stride), wide), little))
        self._pixels = list(map(int.from_bytes, unpack(f"{stride}s" * (third // stride),
                                                       summed.to_bytes(third, "little")), little))

    def scores(self, template: _Template) -> list[float]:
        """คะแนนของแม่แบบนี้ที่แต่ละระยะ (ลำดับเดียวกับ patches)."""
        art, k = template.art, self._count
        dots = unpack(f"<{k}Q", sumprod(art.pick(self._colours), template.values).to_bytes(8 * k, "little"))
        sums = unpack(f"<{2 * k}I", sum(art.pick_pixels(self._pixels)).to_bytes(8 * k, "little"))
        n, var = len(template.values), template.var
        mean = template.total / n
        return [(d - t * mean) / sqrt(v * var) if (v := q - t * t / n) > 1.0 else 0.0
                for d, t, q in zip(dots, sums[::2], sums[1::2])]


class _View:
    """ภาพหน้าจอแถว top..bottom ที่ย่อไว้ทุกจุดเริ่มแล้ว — หยิบภาพย่อที่ตำแหน่งไหนก็ได้โดยไม่ต้องคำนวณซ้ำ."""

    def __init__(self, pixels: bytes, width: int, top: int, bottom: int) -> None:
        self._width, self._top, self._bottom = width, top, bottom
        area = pixels[top * width * 4:bottom * width * 4]
        count = width * (bottom - top)
        low = int.from_bytes(b"\xff\0" * count, "little")
        self._planes: dict[int, list[bytes]] = {2: [], 4: []}
        for c in range(3):
            wide = bytearray(count * 2)
            wide[::2] = area[c::4]
            v = int.from_bytes(wide, "little")
            for step in (2, 4):  # ผลรวม 2x2 ต่อกันสี่บล็อก = ผลรวม 4x4
                v += v >> 8 * step
                v += v >> 8 * step * width
                self._planes[step].append(((v >> step) & low).to_bytes(count * 2, "little")[::2])

    def patch(self, step: int, x: int, y: int, w: int, h: int) -> bytes | None:
        """พื้นที่ (x, y, w, h) ย่อลง step เท่า เรียงแบบแยกสี. None = เลยขอบภาพ."""
        if x < 0 or y < self._top or x + w > self._width or y + h > self._bottom:
            return None
        first = (y - self._top) * self._width + x
        starts = range(first, first + h * self._width, step * self._width)
        return b"".join([plane[s:s + w:step] for plane in self._planes[step] for s in starts])


# ---- หาตาราง ---------------------------------------------------------------


def _line_bits(rows: list[bytes], length: int) -> list[int]:
    """rows = แถวพิกเซลที่สุ่มมา. คืน bits[x] = จำนวนเต็มที่ byte ที่ i เป็น 1 ถ้าแถว i
    มีเส้นสว่างบาง ๆ ที่ตำแหน่ง x (±1 พิกเซล)."""
    # ช่องละ 16 บิต: บิตบนสุดติดเมื่อ 2a - b - c > _LINE_CONTRAST (a = พิกเซลกลาง ห่าง b, c ข้างละ 2)
    count = length * len(rows)
    wide = bytearray(count * 2)
    wide[::2] = b"".join(rows)
    v = int.from_bytes(wide, "little")
    bias = int.from_bytes((0x7FFF - _LINE_CONTRAST).to_bytes(2, "little") * count, "little")
    ones = int.from_bytes(b"\1\0" * count, "little")
    over = (((v >> 32 << 1) + bias - v - (v >> 64)) >> 15) & ones
    flags = b"\0\0" + over.to_bytes(count * 2, "little")[::2]
    # สองพิกเซลริมแต่ละข้างไม่มีเพื่อนบ้านครบ -> ไม่นับเป็นเส้น
    raw = [int.from_bytes(flags[x:count:length], "little") if 2 <= x < length - 2 else 0
           for x in range(length)]
    return [(raw[x - 1] if x else 0) | raw[x] | (raw[x + 1] if x + 1 < length else 0)
            for x in range(length)]


_SAMPLE = 2             # สุ่มทุกกี่แถว ตอนหาเส้น
_SEG = CELL // _SAMPLE  # จำนวนแถวที่สุ่มต่อหนึ่งช่อง
_SEG_MASK = (1 << (8 * _SEG)) - 1


def _phases(bits: list[int], limit: int = 6) -> list[int]:
    """ตำแหน่งเริ่ม (mod CELL) ที่มีเส้นห่างกัน CELL พอดีมากที่สุด."""
    votes = [0] * CELL
    for x in range(len(bits) - CELL):
        votes[x % CELL] += (bits[x] & bits[x + CELL]).bit_count()
    out: list[int] = []
    for p in sorted(range(CELL), key=votes.__getitem__, reverse=True):
        if all(min(abs(p - q), CELL - abs(p - q)) > 2 for q in out):
            out.append(p)
        if len(out) == limit:
            break
    return out


def _trim(part: set[tuple[int, int]], px: int, py: int) -> Grid | None:
    """กลุ่มช่อง -> ตารางสี่เหลี่ยม: ตัดแถว/คอลัมน์ริมที่เต็มไม่ถึงครึ่งทิ้ง (ฉากหลังที่บังเอิญ
    มีเส้นต่อออกไปจากตารางจริง). คืน None ถ้าเหลือเล็กเกินจะเป็นตาราง."""
    i0, i1 = min(i for i, _ in part), max(i for i, _ in part)
    j0, j1 = min(j for _, j in part), max(j for _, j in part)
    while i0 <= i1 and j0 <= j1:
        cols, rows = i1 - i0 + 1, j1 - j0 + 1
        if sum((i0, j) in part for j in range(j0, j1 + 1)) * 2 < rows:
            i0 += 1
        elif sum((i1, j) in part for j in range(j0, j1 + 1)) * 2 < rows:
            i1 -= 1
        elif sum((i, j0) in part for i in range(i0, i1 + 1)) * 2 < cols:
            j0 += 1
        elif sum((i, j1) in part for i in range(i0, i1 + 1)) * 2 < cols:
            j1 -= 1
        elif cols * rows < _MIN_GRID_CELLS or min(cols, rows) < 2:
            return None
        else:
            return Grid(px + i0 * CELL, py + j0 * CELL, cols, rows, clear=len(part))
    return None


def _take_connected(cells: set[tuple[int, int]]) -> set[tuple[int, int]]:
    """ดึงกลุ่มช่องที่ติดกันออกมาหนึ่งกลุ่ม (ลบออกจาก cells)."""
    stack = [cells.pop()]
    part = set(stack)
    while stack:
        i, j = stack.pop()
        for nb in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if nb in cells:
                cells.remove(nb)
                part.add(nb)
                stack.append(nb)
    return part


def _grow(grid: Grid, pixels: bytes, width: int, height: int, edges) -> Grid:
    """ขยายตารางให้ครบ. แกนที่หาได้ตอนแรกมาจาก "ช่องว่าง" ที่เห็นเส้นชัด — ช่องที่มีของ
    เส้นจะจางจนหลุดไป จึงต่อออกไปทีละแถว/คอลัมน์ ตราบที่ครึ่งหนึ่งยังดูเป็นช่อง."""

    def looks_like_cells(cells) -> float:
        cells = list(cells)
        if any(x < 0 or y < 0 or x + CELL >= width or y + CELL >= height for x, y in cells):
            return 0.0
        return sum(edges(x, y) >= 2 or _background(pixels, width, x, y) is not None
                   for x, y in cells) / len(cells)

    x0, y0, cols, rows = grid.x, grid.y, grid.cols, grid.rows
    while True:
        ys = [y0 + j * CELL for j in range(rows)]
        xs = [x0 + i * CELL for i in range(cols)]
        sides = [
            (looks_like_cells((x, y0 - CELL) for x in xs), "up"),
            (looks_like_cells((x, y0 + rows * CELL) for x in xs), "down"),
        ]
        if cols < _MAX_COLS:
            sides += [
                (looks_like_cells((x0 - CELL, y) for y in ys), "left"),
                (looks_like_cells((x0 + cols * CELL, y) for y in ys), "right"),
            ]
        best, side = max(sides)
        if best < 0.5 or rows > _MAX_COLS * 2:
            return Grid(x0, y0, cols, rows, clear=grid.clear)
        if side == "up":
            y0, rows = y0 - CELL, rows + 1
        elif side == "down":
            rows += 1
        elif side == "left":
            x0, cols = x0 - CELL, cols + 1
        else:
            cols += 1


def find_grids(pixels: bytes, width: int, height: int) -> list[Grid]:
    """หาตารางช่องของทั้งหมดในภาพ (ใหญ่สุดก่อน, ไม่ทับกัน)."""
    green = pixels[1::4]
    vert = _line_bits([green[y * width:(y + 1) * width] for y in range(0, height, _SAMPLE)], width)
    horz = _line_bits([green[x::width] for x in range(0, width, _SAMPLE)], height)
    need = _SEG * 0.6

    def edge(bits: int, start: int) -> bool:
        return ((bits >> (8 * (start // _SAMPLE))) & _SEG_MASK).bit_count() >= need

    def edges(x: int, y: int) -> int:
        """จำนวนด้านของช่องที่เห็นเส้นตาราง (0-4)."""
        return (edge(vert[x], y) + edge(vert[x + CELL], y)
                + edge(horz[y], x) + edge(horz[y + CELL], x))

    found: list[tuple[int, Grid]] = []
    for px in _phases(vert):
        for py in _phases(horz):
            cells = {(i, j)
                     for i, x in enumerate(range(px, width - CELL, CELL))
                     for j, y in enumerate(range(py, height - CELL, CELL))
                     # ต้องเห็นเส้นครบสี่ด้าน และกลางช่องต้องไม่มีเส้น — ไม่งั้นคือลายรก ๆ
                     # ที่มีเส้นเต็มไปหมด ไม่ใช่ตาราง
                     if edge(vert[x], y) and edge(horz[y], x)
                     and edge(vert[x + CELL], y) and edge(horz[y + CELL], x)
                     and not edge(vert[x + CELL // 2], y) and not edge(horz[y + CELL // 2], x)}
            while cells:
                part = _take_connected(cells)
                grid = _trim(part, px, py)
                if grid is not None:
                    found.append((len(part), _grow(grid, pixels, width, height, edges)))

    found.sort(key=lambda f: f[0], reverse=True)
    grids: list[Grid] = []
    for _, g in found:
        if not any(g.x < o.x + o.cols * CELL and o.x < g.x + g.cols * CELL
                   and g.y < o.y + o.rows * CELL and o.y < g.y + g.rows * CELL for o in grids):
            grids.append(g)
    return [_refine(g, green, width, height) for g in grids]


def _refine(grid: Grid, green: bytes, width: int, height: int) -> Grid:
    """วัดตำแหน่งเส้นแต่ละเส้นละเอียดระดับเศษพิกเซล แล้วลากเส้นตรงผ่าน -> จุดเริ่ม + ระยะช่องจริง.
    การเทียบรูปไวต่อการเหลื่อม 2-3 พิกเซลมาก ขั้นตอนนี้จึงสำคัญต่อจำนวนของที่จำได้."""

    def fit(start: float, count: int, length: int, sample) -> tuple[float, float]:
        lines = []  # (ลำดับเส้น, ความแรงของเส้นที่แต่ละตำแหน่งรอบ ๆ จุดที่คาด)
        for k in range(count + 1):
            at = round(start) + k * CELL
            if at - 6 < 0 or at + 6 >= length:
                continue
            lanes = [sample(at + d) for d in range(-6, 7)]
            lines.append((k, [sum(max(0, min(40, a + a - b - c))
                                  for b, a, c in zip(lanes[d - 2], lanes[d], lanes[d + 2]))
                              for d in range(2, 11)]))
        if len(lines) < 3:
            return start, CELL
        # ทุกเส้นต้องเหลื่อมไปทางเดียวกัน -> หาระยะเหลื่อมร่วมก่อน กันไปจับกรอบหน้าต่างแทนเส้นตาราง
        shared = [sum(p[d] for _, p in lines) for d in range(9)]
        common = max(range(9), key=shared.__getitem__)
        points = []
        for k, power in lines:
            span = range(max(0, common - 2), min(9, common + 3))
            peak = max(span, key=power.__getitem__)
            near = range(max(0, peak - 1), min(9, peak + 2))
            total = sum(power[d] for d in near)
            if total:
                points.append((k, round(start) + k * CELL - 4 + sum(d * power[d] for d in near) / total, total))
        weight = sum(w for *_, w in points)
        if len(points) < 3:
            return start, CELL
        mk = sum(k * w for k, _, w in points) / weight
        mp = sum(p * w for _, p, w in points) / weight
        var = sum(w * (k - mk) ** 2 for k, _, w in points)
        pitch = sum(w * (k - mk) * (p - mp) for k, p, w in points) / var
        if abs(pitch - CELL) > 0.7:
            return start, CELL  # เส้นที่จับได้ไม่น่าเชื่อ
        return mp - mk * pitch, pitch

    top, bottom = int(grid.y), min(height, int(grid.y) + grid.rows * CELL)
    left, right = int(grid.x), min(width, int(grid.x) + grid.cols * CELL)
    x, px = fit(grid.x, grid.cols, width, lambda at: green[top * width + at:bottom * width:width * _SAMPLE])
    y, py = fit(grid.y, grid.rows, height, lambda at: green[at * width + left:at * width + right:_SAMPLE])
    return Grid(x, y, grid.cols, grid.rows, px, py, grid.clear)


# ---- เทียบรูป --------------------------------------------------------------


def _background(pixels: bytes, width: int, x: int, y: int) -> tuple[int, int, int] | None:
    """สีพื้นหลังของช่อง ถ้าช่องนั้นมีของ (พื้นน้ำเงิน/เขียว/แดง); None = ช่องว่าง.
    วัดจากขอบในของช่อง ซึ่งไอคอนมักไม่บัง. สีพื้นหลังจริงมีช่องสีเด่นช่องเดียว —
    กรอบทองของชิ้นที่จองไว้ใน Ritual (แดง+เขียว) จึงไม่ถูกนับเป็นพื้นหลัง."""
    ring = []
    for inset in (3, 5):
        for k in range(inset, CELL - 2, 3):
            for px, py in ((k, inset), (k, CELL - 1 - inset), (inset, k), (CELL - 1 - inset, k)):
                i = ((y + py) * width + x + px) * 4
                ring.append((pixels[i], pixels[i + 1], pixels[i + 2]))

    def is_tint(c) -> bool:
        low, mid, top = sorted(c)
        return top - mid >= 14 and mid - low <= 12 and top < 110

    tinted = [c for c in ring if is_tint(c)]
    if len(tinted) < len(ring) * 0.15:  # ไอคอนใหญ่บังพื้นหลังได้เกือบหมด
        return None
    mid = len(tinted) // 2
    return tuple(sorted(c[k] for c in tinted)[mid] for k in range(3))  # type: ignore[return-value]


def _dark_back(pixels: bytes, width: int, x: int, y: int) -> tuple[int, int, int]:
    """สีพื้นหลังในกรอบของชิ้นที่จองไว้ (เกมวาดเข้มกว่าปกติ): ค่ากลางของพิกเซลมืดในช่อง."""
    dark = []
    for py in range(4, CELL - 4, 3):
        for px in range(4, CELL - 4, 3):
            i = ((y + py) * width + x + px) * 4
            c = pixels[i], pixels[i + 1], pixels[i + 2]
            if max(c) < 70 and c[0] >= c[1]:
                dark.append(c)
    if len(dark) < 3:
        return _NAVY
    return tuple(sorted(c[k] for c in dark)[len(dark) // 2] for k in range(3))  # type: ignore[return-value]


def _is_grey(pixels: bytes, width: int, x: int, y: int) -> bool:
    """ของในช่องนี้ถูกดูดสีออกหมดไหม. ดูเฉพาะพิกเซลที่สว่างกว่าพื้นหลัง และข้ามมุมซ้ายบน (เลขจำนวน)."""
    spread = []
    for py in range(4, CELL - 3, 2):
        for px in range(4, CELL - 3, 2):
            if py < 12 and px < 12:
                continue
            i = ((y + py) * width + x + px) * 4
            c = pixels[i], pixels[i + 1], pixels[i + 2]
            if c[1] >= 45:  # พื้นน้ำเงินมีเขียวน้อยมาก
                spread.append(max(c[1], c[2]) - min(c[1], c[2]) + max(0, abs(c[0] - c[1]) - 14))
    # ของสีเงินจริงอาจหลุดเข้ามาได้ ไม่เป็นไร: แม่แบบขาวดำของมันก็หน้าตาเหมือนเดิม
    return len(spread) >= 8 and sorted(spread)[len(spread) * 4 // 5] <= 12


def _has_frame(pixels: bytes, width: int, height: int, x: int, y: int, w: int, h: int) -> bool:
    """มีเส้นกรอบสว่างต่อเนื่องชิดขอบครบทั้งสี่ด้านไหม (กรอบของชิ้นที่จองไว้ใน Ritual).
    ขอบช่องหลังย่อภาพเหลื่อมได้ 1-2 พิกเซล เส้นจึงอยู่ลึก 0-4 จากขอบ. รูปที่สว่างชิดกรอบ (Exalted Orb)
    กลืนกับเส้นจากด้านใน จึงยอมให้เทียบกับร่องมืดด้านนอกแทนได้ แต่ไม่เกินสองด้าน.
    กรอบเป็นสีทอง เส้นที่ออกน้ำเงินเกือบทั้งวงจึงไม่ใช่ (ขอบรูปของสีฟ้าเคยถูกมองเป็นกรอบ)."""
    if x < 2 or y < 2 or x + w + 2 > width or y + h + 2 > height:
        return False

    warm: list[bool] = []

    def side(at_depth, stop: int) -> int:
        """2 = เส้นชัดเมื่อเทียบด้านใน, 1 = ชัดเมื่อนับด้านนอกด้วย, 0 = ไม่ใช่เส้นกรอบ."""
        inner = either = total = 0
        for k in range(6, stop, 2):
            total += 1
            spots = [at_depth(k, d) for d in range(-2, 7)]  # ลึก d อยู่ที่ d + 2
            green = [pixels[i + 1] for i in spots]
            at = max(range(2, 7), key=green.__getitem__)
            line = green[at]
            warm.append(pixels[spots[at] + 2] + 12 >= pixels[spots[at]])  # เผื่อกรอบที่ถูกดูดสี
            if line >= 50:
                inside = line - min(green[at + 1:at + 3]) >= 25
                inner += inside
                either += inside or line - min(green[at - 2:at]) >= 25
        return 2 if inner >= total * 0.7 else int(either >= total * 0.7)

    def index(px: int, py: int) -> int:
        return ((y + py) * width + x + px) * 4

    # ตราเหรียญมุมขวาล่างบังกรอบ -> ด้านขวากับด้านล่างดูแค่ก่อนถึงตรา
    found = 0
    for at_depth, stop in ((lambda k, d: index(d, k), h - 6), (lambda k, d: index(k, d), w - 6),
                           (lambda k, d: index(w - 1 - d, k), h - 14), (lambda k, d: index(k, h - 1 - d), w - 14)):
        strength = side(at_depth, stop)
        if not strength:
            return False
        found += strength
    return found >= 6 and sum(warm) >= len(warm) * 0.7


def _closer(patch: bytes, a: _Template, b: _Template) -> bool:
    """ภาพเหมือนแม่แบบ a มากกว่า b "ชัดเจน" ไหม — ดูเฉพาะจุดที่สองรูปนี้ต่างกัน.
    rune/essence หลายตัวต่างกันแค่ลายเล็ก ๆ ตรงกลาง คะแนนรวมทั้งรูปจึงแทบเท่ากัน."""
    ua, ub = ({p: v / sqrt(t.var) for p, v in zip(t.art.where, t.values)} for t in (a, b))
    both = [i for i in ua if i in ub]
    if len(both) < 60:
        return False
    x = [patch[i] for i in both]
    n = len(both)

    def residual(unit):
        # ปรับความสว่าง/contrast ของแม่แบบให้เข้ากับภาพก่อน แล้วดูส่วนที่เหลือ
        t = [unit[i] for i in both]
        mt, mx = sum(t) / n, sum(x) / n
        var = sumprod(t, t) - n * mt * mt
        gain = (sumprod(t, x) - n * mt * mx) / var if var > 1e-9 else 0.0
        return [(v - mx - gain * (u - mt)) ** 2 for u, v in zip(t, x)]

    shift = (a.total / len(a.values)) / sqrt(a.var) - (b.total / len(b.values)) / sqrt(b.var)
    diff = [abs(ua[i] - ub[i] - shift) for i in both]
    cut = sorted(diff)[-max(30, n // 12)]
    ra, rb = residual(ua), residual(ub)
    pick = [k for k, d in enumerate(diff) if d >= cut]
    return sum(ra[k] for k in pick) < 0.6 * sum(rb[k] for k in pick)


def _match_at(view: _View, x: int, y: int, shape, sheet: _Sheet, backs,
              framed: bool = False, wide: bool = False) -> tuple[float, tuple[str, ...], tuple[int, int]] | None:
    """(คะแนน, ไอคอนที่น่าจะใช่, ระยะเลื่อนที่เข้ากันที่สุด) ในตำแหน่งนี้; ได้หลายตัว = แยกไม่ออก. None = ไม่มีตัวไหนใช่.
    ลองเลื่อน ±2 พิกเซล เพราะขอบตารางหลังย่อภาพไม่ลงพิกเซลพอดี. backs = สีพื้นหลังที่เป็นไปได้.
    wide = ค้นทั่วกว่า (ช้ากว่า): คัดตัวเลือกจากทุกระยะเลื่อนรวมแนวเฉียง และชั้นละเอียดตามต่อได้
    เมื่อจุดที่ดีที่สุดอยู่ขอบระยะค้น — รูปที่เหลื่อมเฉียง 2 พิกเซลหลุดจากการค้นแบบปกติ."""
    w, h = shape[0] * CELL, shape[1] * CELL

    def patches(step: int, offsets) -> dict[tuple[int, int], bytes]:
        """{ระยะเลื่อน: ภาพย่อ} เฉพาะระยะที่ไม่เลยขอบภาพ."""
        return {(dx, dy): patch for dx, dy in offsets
                if (patch := view.patch(step, x + dx, y + dy, w, h)) is not None}

    # ชั้นหยาบ: ลองตรงกลางก่อนทั้งชุด แล้วเลื่อนเฉพาะตัวที่พอมีแวว
    near = patches(CELL // COARSE, ((0, 0), (-2, 0), (2, 0), (0, -2), (0, 2))
                   + (((-2, -2), (2, -2), (-2, 2), (2, 2)) if wide else ()))
    if not near:
        return None
    tried_at = list(near.values()) if wide else [next(iter(near.values()))]
    rough = [max(s) for s in zip(*map(sheet.scores, tried_at))]
    pool = sorted((i for i, s in enumerate(rough) if s >= _COARSE_START),
                  key=rough.__getitem__, reverse=True)[:_TOP * 3]
    if not pool:
        return None
    strip, offsets = _Strip(list(near.values())), list(near)
    best = []  # (คะแนน, ระยะเลื่อน, ไอคอน)
    for i in pool:
        scores = strip.scores(sheet.templates[i])
        s = max(scores)
        best.append((s, offsets[scores.index(s)], sheet.icons[i]))
    best.sort(key=lambda b: b[0], reverse=True)

    strips: dict[tuple[int, int], tuple[_Strip, list[tuple[int, int]]]] = {}

    def fine_best(template: _Template, cx: int, cy: int) -> tuple[float, tuple[int, int]]:
        """(คะแนนชั้นละเอียดที่ดีที่สุด, ระยะเลื่อน) ในรัศมี 1 พิกเซลรอบ (cx, cy)."""
        if (cx, cy) not in strips:
            around = patches(CELL // FINE, [(cx + a, cy + b) for a in (-1, 0, 1) for b in (-1, 0, 1)])
            strips[cx, cy] = _Strip(list(around.values())), list(around)
        strip, offsets = strips[cx, cy]
        scores = strip.scores(template)
        s = max(scores)
        return s, offsets[scores.index(s)]

    out = []  # (คะแนน, key, แม่แบบ, ตำแหน่งที่เข้ากันที่สุด)
    for s, (cx, cy), icon in best[:_TOP]:
        if s < _COARSE_MIN:
            break
        top, at, template = 0.0, (cx, cy), None
        # ของช่องเดียวลองสองแบบ: เลขจำนวนหลักเดียว / สองสามหลัก (เช่น 460) ซึ่งบังรูปกว้างกว่า
        for digits, bg in product((9, 18) if shape == (1, 1) else (9,), backs):
            tried = icon.fine(digits, framed).on(bg)
            if tried is None:
                continue
            s, spot = fine_best(tried, cx, cy)
            if wide and spot != (cx, cy):
                s, spot = max((s, spot), fine_best(tried, *spot))
            if s > top:
                top, at, template = s, spot, tried
        if template is not None:
            out.append((top, icon.key, template, at))
    out.sort(key=lambda o: o[0], reverse=True)
    if not out:
        return None
    second = out[1][0] if len(out) > 1 else 0.0
    # รอบกว้างเข้มกว่าหนึ่งขั้น: ไม่รู้จัก (?) ดีกว่าใส่ราคาผิด
    sure, possible = (WIDE_SURE, MIN_SCORE) if wide else (MIN_SCORE, CLEAR_SCORE)
    if out[0][0] < sure and (out[0][0] < possible or out[0][0] - second < CLEAR_GAP):
        return None
    top, key, template, at = out[0]
    rivals = [o for o in out[1:] if o[0] >= top - TIE_MARGIN]
    if not rivals:
        return top, (key,), at
    patch = patches(CELL // FINE, [at])[at]
    return top, (key, *(o[1] for o in rivals if not _closer(patch, template, o[2]))), at


def match_grid(pixels: bytes, width: int, height: int, grid: Grid, library: IconLibrary,
               missed: list[tuple[int, int]] | None = None) -> list[IconHit]:
    """จำของทุกชิ้นในตาราง. ช่องที่ไม่มั่นใจจะไม่อยู่ในผล (ไม่เดา) แต่ใส่ (คอลัมน์, แถว) ไว้ใน missed."""
    todo: dict[tuple[int, int], tuple[int, int, int]] = {}
    for j in range(grid.rows):
        for i in range(grid.cols):
            x, y = grid.cell(i, j)
            if x < 0 or y < 0 or x + CELL > width or y + CELL > height:
                continue
            bg = _background(pixels, width, x, y)
            if bg is not None:
                todo[i, j] = bg

    # ชิ้นที่จองไว้มีกรอบ และพื้นหลังในกรอบเกือบดำ -> ช่องแบบนี้ดูเหมือนว่าง ต้องหาจากกรอบแทน
    frames: set[tuple[int, int, int, int]] = set()
    for w, h in library.by_shape:
        for j in range(grid.rows - h + 1):
            for i in range(grid.cols - w + 1):
                x, y = grid.cell(i, j)
                if _has_frame(pixels, width, height, x, y, w * CELL, h * CELL):
                    frames.add((i, j, w, h))
                    for c in ((i + a, j + b) for a in range(w) for b in range(h)):
                        todo[c] = _dark_back(pixels, width, *grid.cell(*c))
    if not todo:
        return []
    grey = {c for c in todo if _is_grey(pixels, width, *grid.cell(*c))}

    # เผื่อขอบบนล่าง: ชั้นละเอียดเลื่อนได้ 3 พิกเซล + ระยะช่องที่วัดได้ไม่เป๊ะ CELL
    margin = 8
    bottom = round(grid.y + grid.rows * grid.pitch_y)
    view = _View(pixels, width, max(0, round(grid.y) - margin), min(height, bottom + margin))
    hits: list[IconHit] = []
    taken: set[tuple[int, int]] = set()

    def best_at(i: int, j: int, wide: bool = False) -> tuple[float, tuple[int, int], tuple[str, ...], bool] | None:
        """(คะแนน, ขนาดช่อง, keys, ถูกดูดสี) ของชิ้นที่เข้ากันที่สุด โดยมีช่อง (i, j) เป็นมุมซ้ายบน."""
        x, y = grid.cell(i, j)
        best = None
        for shape in library.by_shape:
            if i + shape[0] > grid.cols or j + shape[1] > grid.rows:
                continue
            covered = [(i + a, j + b) for a in range(shape[0]) for b in range(shape[1])]
            # ของชิ้นใหญ่อาจบังพื้นหลังจนบางช่องดูว่าง — ขอแค่ครึ่งหนึ่งที่เห็นพื้นหลัง
            tinted = [todo[c] for c in covered if c in todo]
            if len(tinted) * 2 < len(covered) or any(c in taken for c in covered):
                continue
            faded = sum(c in grey for c in covered) * 2 > len(covered)
            # ของสีเงินแท้ก็ดูเหมือนถูกดูดสี -> ลองทั้งสองแบบ แล้วเอาแบบที่เหมือนกว่า
            for grey_art in ((False, True) if faded else (False,)):
                match = _match_at(view, x, y, shape, library.sheet(shape, grey_art),
                                  (tinted[0], _FADED) if grey_art else (tinted[0],),
                                  (i, j, *shape) in frames, wide)
                if match is not None and (best is None or match[0] > best[0]):
                    best = (match[0], shape, match[1], grey_art)
        return best

    def take(i: int, j: int, found) -> None:
        score, (sw, sh), keys, faded = found
        for a in range(sw):
            for b in range(sh):
                todo.pop((i + a, j + b), None)
                taken.add((i + a, j + b))
        keys = tuple(k for key in keys for k in library.same[key])
        hits.append(IconHit(*grid.cell(i, j), sw * CELL, sh * CELL, keys, score, faded, (i, j, sw, sh) in frames))

    for i, j in list(todo):
        if (i, j) in todo and (found := best_at(i, j)) is not None:  # ไม่อยู่ = ชิ้นก่อนครอบไปแล้ว
            take(i, j, found)

    # ช่องที่ยังจำไม่ได้ ค้นให้ทั่วขึ้นอีกรอบ: ตารางที่วัดเหลื่อมไปนิดเดียวทำให้ของบางชิ้นหลุดรอบแรก
    for i, j in list(todo):
        if (i, j) in todo and (found := best_at(i, j, wide=True)) is not None:
            take(i, j, found)

    # ของชิ้นใหญ่ที่รูปบังพื้นหลังช่องซ้ายบนมิด: ช่องนั้นดูว่าง จึงยังไม่เคยเป็นจุดเริ่ม.
    # ทำหลังรอบแรก จะได้ไม่แย่งช่องจากของที่จำได้แล้ว
    if todo:
        hidden = [(found, i, j) for j in range(grid.rows) for i in range(grid.cols)
                  if (i, j) not in todo and (i, j) not in taken
                  and (found := best_at(i, j)) is not None and found[0] >= HIDDEN_MIN_SCORE]
        for found, i, j in sorted(hidden, key=lambda h: h[0][0], reverse=True):
            sw, sh = found[1]
            if not any((i + a, j + b) in taken for a in range(sw) for b in range(sh)):
                take(i, j, found)
    if missed is not None:
        missed += todo
    return hits


# ---- แท็บ stash เฉพาะทาง ------------------------------------------------------


def find_sections(pixels: bytes, width: int, height: int) -> list[Grid]:
    """ตารางของแต่ละหมวดในแท็บขวดยา (บนลงล่าง). [] = ไม่ใช่แท็บขวดยา.
    จับจากแถบหัวข้อ: เส้นยาวเต็มความกว้างสองเส้นห่างกันเท่าความสูงแถบ — ตารางปกติไม่มีเส้นใกล้กันขนาดนี้."""
    x0 = round(_SECTION_X)
    span = 12 * CELL
    if x0 + span > width:
        return []
    green = pixels[1::4]

    def line(y: int) -> tuple[int, int]:
        """(จำนวนช่องที่เห็นเส้นนอนตรงแถว y, ความชัดรวม)."""
        rows = [green[at * width + x0:at * width + x0 + span] for at in (y, y - 2, y + 2)]
        power = [2 * a - b - c for a, b, c in zip(*rows)]
        return (sum(sum(v > 6 for v in power[i:i + CELL]) >= CELL * 0.6 for i in range(0, span, CELL)),
                sum(min(40, v) for v in power if v > 0))

    seen = [line(y) if 2 <= y < height - 2 else (0, 0) for y in range(height)]
    power = [p if cells >= 10 else 0 for cells, p in seen]
    lines = [y for y, v in enumerate(power) if v and v == max(power[max(0, y - 2):y + 3])]
    headers: list[tuple[int, int]] = []
    for top in lines:
        bottom = next((y for y in lines if y - top in _HEADER), None)
        if bottom is not None and (not headers or top > headers[-1][1]):
            headers.append((top, bottom))

    def ruled(y: int) -> bool:
        """มีเส้นคั่นแถวช่องแถวนี้ไหม (แถวที่ของเต็มเห็นเส้นแค่บางช่อง)."""
        return max((cells for cells, _ in seen[max(0, y - 2):y + 3]), default=0) >= 3

    grids = []

    def add(y: int, rows: int) -> None:
        if rows > 0 and sum(ruled(y + j * CELL) for j in range(1, rows + 1)) >= rows * 0.6:
            grids.append(Grid(_SECTION_X, y, 12, rows, clear=rows * 12))

    if headers:
        # หมวดบนสุดที่เลื่อนจนแถบหัวข้อหลุดขอบไปแล้ว: นับแถวขึ้นไปจากแถบหัวข้อแรก เท่าที่ยังเห็นเส้น
        end, above = headers[0][0] - _HEADER_GAP, 0
        while end - (above + 1) * CELL >= 2 and ruled(end - above * CELL) and ruled(end - (above + 1) * CELL):
            above += 1
        add(end - above * CELL, above)
    for k, (_, bottom) in enumerate(headers):
        y = bottom + 1
        if k + 1 < len(headers):
            room = headers[k + 1][0] - y
            if not 2 <= room % CELL <= 8:  # แถวช่องต้องลงตัวพอดีก่อนถึงแถบหัวข้อถัดไป
                continue
        else:
            room = max([at for at in lines if at > y], default=y) - y + 3
        add(y, room // CELL)
    return grids


def _slot_boxes(pixels: bytes, width: int, height: int) -> list[tuple[int, int, int, int]]:
    """ก้อนพิกเซลสีพื้นช่อง (น้ำเงินคล้ำ) ที่ติดกันและขนาดพอจะเป็นหนึ่งช่อง -> (x, y, กว้าง, สูง)."""
    left = bytearray(
        22 <= b <= 100 and b - (g if g > r else r) >= 8  # ประกายฟ้าสว่างของรูปไอเทมไม่ใช่พื้นช่อง
        for b, g, r in zip(pixels[::4], pixels[1::4], pixels[2::4]))
    boxes = []
    at = left.find(1)
    while at >= 0:
        left[at] = 0
        stack, blob = [at], []
        while stack:
            p = stack.pop()
            blob.append(p)
            x = p % width
            for q, inside in ((p + 1, x + 1 < width), (p - 1, x > 0),
                              (p + width, p + width < len(left)), (p - width, p >= width)):
                if inside and left[q]:
                    left[q] = 0
                    stack.append(q)
        if len(blob) >= _SLOT_MIN_AREA:
            columns = [p % width for p in blob]
            x, y = min(columns), min(blob) // width
            w, h = max(columns) - x + 1, max(blob) // width - y + 1
            if w <= _SLOT_MAX and h <= _SLOT_MAX:
                boxes.append((x, y, w, h))
        at = left.find(1, at)
    return boxes


def slot_size(pixels: bytes, width: int, height: int) -> int:
    """ขนาดช่องที่เห็นเต็ม ๆ ในภาพนี้ (ค่ากลาง). 0 = ไม่เห็นเลย. ใช้เลือกอัตราย่อก่อนค้น จะได้ไม่ต้องค้นทุกขนาด."""
    full = sorted(max(w, h) for _, _, w, h in _slot_boxes(pixels, width, height)
                  if min(w, h) >= CELL - 6 and abs(w - h) <= 3)
    return full[len(full) // 2] if full else 0


def _is_ghost(pixels: bytes, width: int, x: int, y: int) -> bool:
    """ช่องว่างของแท็บเฉพาะทางมีเงาจาง ๆ ของสิ่งที่ใส่ได้ ของจริงสว่างกว่ามาก (เลขจำนวนเกือบขาว)."""
    return max(max(pixels[(at * width + x) * 4 + 1:(at * width + x + CELL) * 4:4])
               for at in range(y, y + CELL)) < _GHOST


def match_slots(pixels: bytes, width: int, height: int, library: IconLibrary) -> list[IconHit]:
    """จำของช่องเดียวในช่องที่ไม่เรียงเป็นตาราง. ตำแหน่งไม่ได้มาจากเส้นตาราง จึงค้นกว้างแต่เข้มงวด
    (WIDE_SURE) และคืนตำแหน่งหลังเลื่อนให้ตรงรูปแล้ว — เลขจำนวนอ่านจากตำแหน่งนี้ต่อ."""
    if not library.by_shape.get((1, 1)):
        return []
    sheet = library.sheet((1, 1))
    view = _View(pixels, width, 0, height)
    hits: list[IconHit] = []

    def starts(first: int, size: int) -> list[int]:
        """จุดเริ่มที่เป็นไปได้ในแกนหนึ่ง กลางก้อนก่อน: รูปบังพื้นหลังไปบางส่วน ก้อนที่เห็นจึงชิดขอบไหนก็ได้."""
        low, high = sorted((first, first + size - CELL))
        middle = (low + high) // 2
        return sorted(range(low - 3, high + 4), key=lambda at: (abs(at - middle), at))

    # ก้อนใหญ่ก่อน: ช่องที่โดนบังมักอยู่แถวหรือคอลัมน์เดียวกับช่องที่เจอแล้ว จึงลองตำแหน่งนั้นก่อน
    for bx, by, bw, bh in sorted(_slot_boxes(pixels, width, height), key=lambda b: min(b[2], b[3]), reverse=True):
        whole = min(bw, bh) >= CELL - 4

        def order(at: tuple[int, int]) -> tuple[float, float]:
            away = max(abs(at[0] - bx - (bw - CELL) / 2), abs(at[1] - by - (bh - CELL) / 2))
            if whole or not hits:
                return 0.0, away
            return max(min(abs(at[0] - h.x) for h in hits), min(abs(at[1] - h.y) for h in hits)), away

        best = None
        tried: list[tuple[int, int]] = []
        for ax, ay in sorted(product(starts(bx, bw), starts(by, bh)), key=order):
            # _match_at เลื่อนเองได้ 2-3 พิกเซล จุดที่ใกล้จุดที่ลองแล้วจึงข้ามได้
            if (ax < 0 or ay < 0 or ax + CELL > width or ay + CELL > height
                    or any(abs(ax - tx) < 3 and abs(ay - ty) < 3 for tx, ty in tried)):
                continue
            # ต้องเห็นพื้นหลังสีจริง ๆ: ช่องว่างมีเงารูปของจาง ๆ ที่เคยจำเป็นของจริงได้คะแนนถึง 0.97
            bg = _background(pixels, width, ax, ay)
            if bg is None or _is_ghost(pixels, width, ax, ay):
                continue
            if len(tried) >= _SLOT_TRIES:
                break
            tried.append((ax, ay))
            found = _match_at(view, ax, ay, (1, 1), sheet, (bg,), wide=True)
            if found is not None and (best is None or found[0] > best.score):
                score, keys, (dx, dy) = found
                best = IconHit(ax + dx, ay + dy, CELL, CELL,
                               tuple(k for key in keys for k in library.same[key]), score)
                # ก้อนเต็มช่องหรือตรงแนวช่องอื่น = รู้ตำแหน่งเกือบแน่ เจอแล้วพอ; นอกนั้นลองต่อเผื่อเหมือนกว่า
                if score >= _SLOT_ENOUGH or whole or (hits and order((ax, ay))[0] <= 1):
                    break
        if best is not None:
            hits.append(best)
    return hits
