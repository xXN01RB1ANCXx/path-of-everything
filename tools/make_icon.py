"""วาดไอคอนโปรแกรม (ดาวทองในวงเวทบนพื้นม่วงเข้ม — ลายอยู่ที่ poe_price/art.py) ลง img/app.ico — stdlib ล้วน.

รูปวาดเองทั้งหมด ไม่ได้มาจากเกมหรือโปรแกรมอื่น. รันใหม่เฉพาะตอนอยากเปลี่ยนหน้าตา:
    py tools/make_icon.py
"""

from __future__ import annotations

import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from poe_price.art import draw, emblem, png

SIZES = (16, 20, 24, 32, 40, 48, 64, 256)


def bmp(size: int, rows: list[bytes]) -> bytes:
    """รูปแบบใน .ico ที่ทุกที่อ่านได้ (รวม Tk): BGRA ล่างขึ้นบน + mask 1 บิต."""
    header = struct.pack("<IiiHHIIiiII", 40, size, size * 2, 1, 32, 0, 0, 0, 0, 0, 0)
    pixels = b"".join(bytes(v for i in range(0, len(r), 4) for v in (r[i + 2], r[i + 1], r[i], r[i + 3]))
                      for r in reversed(rows))
    return header + pixels + bytes((size + 31) // 32 * 4 * size)


def ico() -> bytes:
    images = []
    for size in SIZES:
        rows = draw(size, emblem(size), samples=6)
        images.append(png(size, rows) if size >= 256 else bmp(size, rows))
    offset = 6 + 16 * len(SIZES)
    entries = b""
    for size, data in zip(SIZES, images):
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    return struct.pack("<HHH", 0, 1, len(SIZES)) + entries + b"".join(images)


if __name__ == "__main__":
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "img", "app.ico")
    with open(path, "wb") as f:
        f.write(ico())
    print("wrote", path)
