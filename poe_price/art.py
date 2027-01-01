"""สีและลวดลายของโปรแกรม — คำนวณเองล้วน ไม่ใช้รูปจากเกมหรือโปรแกรมอื่น ไม่แตะ Tk.

ทุกหน้าจอหยิบสีจากที่นี่ที่เดียว (theme.py = หน้าต่าง, overlay.py = ของที่วาดบนเกม).
"""

from __future__ import annotations

import math
import struct
import zlib
from functools import lru_cache

# ---- สี ----
NIGHT = "#120e1a"        # พื้นหน้าต่าง: ดำอมม่วง
FIELD = "#1c1528"        # ช่องกรอก / ปุ่ม
RAISED = "#2c2040"       # เมาส์ชี้ / รายการที่เลือก
GOLD = "#d9b566"         # ทองเก่า: หัวข้อ เส้นเน้น
GOLD_BRIGHT = "#f4d88f"
GOLD_DIM = "#5c4a2a"     # เส้นกรอบบาง
PARCHMENT = "#e8dfcd"    # ตัวหนังสือหลัก
MIST = "#a096ae"         # ตัวหนังสือรอง
AMETHYST = "#b59be6"
PREFIX = "#86b6ff"        # ฟ้า / ส้ม: แยกออกแม้ตาบอดสี
SUFFIX = "#f2a36b"
RED = "#ec8272"
GREEN = "#93d08c"

# ของที่วาดทับเกม: สว่างกว่าหน้าต่าง เพราะโปร่งแสงและต้องอ่านทันบนพื้นเกม
VEIL = "#0d0a14"         # พื้นป้าย
VEIL_BEST = "#2a1d3e"    # แถวแพงสุด
PRICE = "#ffd977"
PRICE_UNSURE = "#ffb074"
UNKNOWN = "#aaa2b6"

RARITY = {"Unique": "#e0935a", "Rare": "#f0dc82", "Magic": "#93a8ff"}


def rgb(color: str) -> tuple[int, int, int]:
    return int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)


def mix(a: str, b: str, t: float) -> str:
    """สีระหว่าง a (t=0) กับ b (t=1)."""
    return "#%02x%02x%02x" % tuple(round(p + (q - p) * t) for p, q in zip(rgb(a), rgb(b)))


# ---- วาดทีละจุด ----

def draw(size: int, color, samples: int = 4) -> list[bytes]:
    """แถวพิกเซล RGBA บนลงล่าง. color(x, y) รับพิกัด 0-1 คืน (r, g, b) หรือ None = โปร่งใส."""
    rows = []
    steps = [(i + .5) / samples for i in range(samples)]
    for py in range(size):
        row = bytearray()
        for px in range(size):
            hits = [c for j in steps for i in steps if (c := color((px + i) / size, (py + j) / size))]
            n = len(hits)
            row += bytes(round(sum(c[k] for c in hits) / n) for k in range(3)) if n else b"\0\0\0"
            row.append(255 * n // samples ** 2)
        rows.append(bytes(row))
    return rows


def png(size: int, rows: list[bytes]) -> bytes:
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(b"\0" + r for r in rows), 9)) + chunk(b"IEND", b""))


def _star(u: float, v: float, power: float) -> tuple[int, int, int] | None:
    """ดาวสี่แฉกเจียระไน: แต่ละแฉกแบ่งครึ่งสว่าง/เข้ม."""
    if abs(u) ** power + abs(v) ** power > 1:
        return None
    dark = (abs(u) > abs(v)) ^ (u > 0) ^ (v > 0)
    return (184, 134, 62) if dark else (252, 226, 156)


def emblem(size: int):
    """ตราโปรแกรม: ดาวทองในวงเวท บนพื้นม่วงเข้ม. ขนาดเล็กตัดวงออกให้ดาวใหญ่ เห็นชัดข้างนาฬิกา."""
    small = size <= 24
    reach, power, corner = (.46, .66, .2) if small else (.37, .56, .22)

    def color(x: float, y: float):
        dx, dy = max(corner - x, x - 1 + corner, 0), max(corner - y, y - 1 + corner, 0)
        if dx * dx + dy * dy > corner * corner:
            return None
        u, v = x - .5, y - .5
        star = _star(u / reach, v / reach, power)
        if star:
            return star
        r = math.hypot(u, v)
        if not small:
            if abs(r - .405) < .011 or abs(r - .345) < .005:
                return 201, 160, 82
            for a in (-.265, .265):
                for b in (-.265, .265):
                    if abs(u - a) + abs(v - b) < .038:
                        return 252, 226, 156
        glow = max(0., 1 - r / .62)
        return round(26 + 74 * glow), round(16 + 34 * glow), round(40 + 100 * glow)

    return color


def checkbox(on: bool, edge: str, face: str = FIELD, mark: str = NIGHT):
    """ช่องติ๊กมุมมน. on = ทองทึบมีเครื่องหมายถูก."""
    line, inside, tick = rgb(edge), rgb(edge if on else face), rgb(mark)
    path = ((.26, .52), (.43, .69), (.75, .33))

    def near(x, y, a, b):
        t = ((x - a[0]) * (b[0] - a[0]) + (y - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)
        t = min(1, max(0, t))
        return math.hypot(x - a[0] - t * (b[0] - a[0]), y - a[1] - t * (b[1] - a[1]))

    def color(x, y):
        d = math.hypot(max(abs(x - .5) - .3, 0), max(abs(y - .5) - .3, 0))
        if d > .18:
            return None
        if on and min(near(x, y, path[0], path[1]), near(x, y, path[1], path[2])) < .07:
            return tick
        return line if d > .11 or max(abs(x - .5), abs(y - .5)) > .41 else inside

    return color


def gem(on: bool, edge: str, face: str = FIELD):
    """ปุ่มเลือกแบบวงกลมเดิม แต่เป็นผลึกข้าวหลามตัด."""
    line, inside = rgb(edge), rgb(face)

    def color(x, y):
        d = abs(x - .5) + abs(y - .5)
        if d > .48:
            return None
        if d > .385:
            return line
        return line if on and d < .245 else inside

    return color


def slider(edge: str, glow: str):
    """หัวเลื่อน: ผลึกทองเจียระไน."""
    a, b, rim = rgb(glow), rgb(edge), rgb(NIGHT)

    def color(x, y):
        d = abs(x - .5) + abs(y - .5)
        if d > .5:
            return None
        if d > .43:
            return rim
        return a if (x < .5) ^ (y > .5) else b

    return color


@lru_cache(maxsize=6)
def backdrop(width: int, height: int) -> bytes:
    """พื้นแถบหัวหน้าต่าง (PPM): แสงม่วงเรืองกลางความมืด กับวงเวทจาง ๆ. ซ้ายขวาบนล่างสมมาตร
    จึงคำนวณหนึ่งในสี่แล้วสะท้อน."""
    half_w, half_h = (width + 1) // 2, (height + 1) // 2
    base, violet, gold = rgb(NIGHT), (72, 40, 118), rgb(GOLD)
    radius = height * .88
    across = [math.exp(-(((i + .5) / (width * .3)) ** 2)) for i in range(half_w)]
    rows = []
    for j in range(half_h):  # j = ห่างจากกึ่งกลางลงล่าง
        y = j + .5
        down = math.exp(-((y / (height * .62)) ** 2))
        right = bytearray()
        for i in range(half_w):
            x = i + .5
            glow = across[i] * down
            line = 0.
            if x < radius + 2:
                r = math.hypot(x, y)
                line = max(0, 1 - abs(r - radius)) * .5 + max(0, 1 - abs(r - radius * .9)) * .3
                if r < radius * .9:  # ดาวแปดแฉก = สี่เหลี่ยมสองอันซ้อนกัน
                    side = radius * .636
                    line += .22 * max(max(0, 1 - abs(max(x, y) - side)), max(0, 1 - abs((x + y) * .7071 - side)))
            line = min(1., line) * .55
            for k in range(3):
                c = base[k] + violet[k] * glow * .8
                right.append(min(255, round(c + (gold[k] - c) * line)))
        left = bytearray()
        for i in range(half_w - 1, width % 2 - 1, -1):  # กว้างเป็นเลขคี่ = เส้นกลางมีเส้นเดียว
            left += right[3 * i:3 * i + 3]
        rows.append(bytes(left) + bytes(right))
    return b"P6 %d %d 255 " % (width, height) + b"".join(reversed(rows[height % 2:])) + b"".join(rows)
