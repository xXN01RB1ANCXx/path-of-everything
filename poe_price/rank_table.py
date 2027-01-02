"""ตารางอันดับราคา + แถวผลรวม: ขนาด ตำแหน่ง และการวาดลง canvas.

ใช้ร่วมกันสองที่ — overlay บนเกม (ลากผ่านที่จับใน table_handle.py) กับหน้าจัดตาราง table_editor.py
จึงหน้าตาตรงกันเสมอ. ตัวเลขทุกตัวเป็นพิกเซลบนจอสูง 1080 ที่ 100% ผู้เรียกส่งฟังก์ชัน px มาแปลง.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont

from . import art
from .config import MAX_SCALE, MIN_SCALE
from .lang import tr
from .ranking import Ranked, details, display_name, thumbnail

# มีตัวไทยในตัว — ถ้าใช้ Segoe UI ตัวไทยจะถูกแทนด้วยฟอนต์อื่นที่บี้จนอ่านไม่ออก
FAMILY = "Leelawadee UI"
GOLD = "#ffd24a"          # กรอบชิ้นแพงสุด: ต้องเด่นกว่าทองของเกม
LINE = art.mix(art.GOLD_DIM, art.GOLD, .3)  # เส้นกรอบบางของป้าย/ตาราง

WIDTH = 286
_ROW_H = 31
_HEAD_H = 24
_TOTAL_H = 26
_NOTE_H = 20
_PAD = 7
_PICTURE = 25
_TEXT = 13
_SMALL_TEXT = 11
EDGE = 8  # พิกเซลจริง: ห่างขอบจออย่างน้อยเท่านี้
GRIP = 18  # พิกเซลจริง: มุมขวาล่างที่จับย่อ-ขยายได้


def inside(x: float, y: float, width: int, height: int, screen: tuple[int, int]) -> tuple[int, int]:
    """ดันให้ทั้งตารางอยู่ในจอ."""
    return (max(EDGE, min(round(x), screen[0] - width - EDGE)),
            max(EDGE, min(round(y), screen[1] - height - EDGE)))


def dragged_scale(start: int, width: float, moved: float) -> int:
    """ขนาด % ใหม่เมื่อลากมุมขวาล่างไปทางขวา moved พิกเซล จากตารางกว้าง width ที่ขนาด start."""
    return max(MIN_SCALE, min(MAX_SCALE, round(start * (width + moved) / width)))


def grip(c: tk.Canvas, box: tuple[int, int, int, int], folded: bool, tags: str) -> None:
    """ลายขีดที่มุมขวาล่าง บอกว่าจับย่อ-ขยายได้ (แถวเดียว = เล็กลง ไม่ทับตัวเลข)."""
    right, bottom = box[0] + box[2], box[1] + box[3]
    for n in (1, 2) if folded else (1, 2, 3):
        c.create_line(right - 5 * n, bottom - 2, right - 2, bottom - 5 * n, fill=art.GOLD_BRIGHT, width=2, tags=tags)


def row_count(wanted: int, priced: int, has_total: bool, room: float) -> int:
    """จำนวนแถวที่โชว์จริง. room = จำนวนแถวที่จอรับไหว. ไม่มีแถวผลรวม (ของมีราคาชิ้นเดียว)
    ต้องเหลืออย่างน้อยหนึ่งแถว ไม่งั้นโหมดผลรวมอย่างเดียวจะไม่โชว์อะไรเลย."""
    return min(max(wanted, 0 if has_total else 1), priced, max(1, int(room)))


def gem(c: tk.Canvas, x: float, y: float, r: float, tag: str, color: str = art.GOLD) -> None:
    """ผลึกข้าวหลามตัดเล็ก ๆ — ลายประจำโปรแกรม."""
    c.create_polygon(x - r, y, x, y - r, x + r, y, x, y + r, fill=color, outline=art.VEIL, tags=tag)


def panel(c: tk.Canvas, px, x: float, y: float, w: float, h: float, head: float, tag: str) -> None:
    """พื้นตาราง: กรอบทองบาง เส้นใต้หัวตาราง (head 0 = ไม่มีหัว) ผลึกที่มุมทั้งสี่."""
    c.create_rectangle(x, y, x + w, y + h, fill=art.VEIL, outline=LINE, tags=tag)
    if head:
        c.create_line(x + px(8), y + head, x + w - px(8), y + head, fill=LINE, tags=tag)
    for cx in (x, x + w):
        for cy in (y, y + h):
            gem(c, cx, cy, px(4), tag)


def _shorten(text: str, font: tkfont.Font, limit: float) -> str:
    if font.measure(text) <= limit:
        return text
    while text and font.measure(text + "…") > limit:
        text = text[:-1]
    return text.rstrip() + "…"


def draw(c: tk.Canvas, px, icon, place, screen_height: int, ranked: list[Ranked], title: str,
         total: tuple[str, str] | None, rows: int, pictures: list, tags: str = "rank") -> tuple[int, int, int, int] | None:
    """วาดตารางแพงสุดก่อน (อันดับ | รูป | ชื่อ | ราคารวม) + แถวผลรวมของทุกช่องที่มีราคา รวมแถวที่ไม่ได้โชว์.
    px(n) = ขนาดจริง, icon(หน่วย, สูง) = รูปหน่วยเงิน, place(กว้าง, สูง) = มุมซ้ายบน,
    pictures = ที่เก็บ reference ของรูป (Tk ไม่ถือให้). คืน (x, y, กว้าง, สูง) หรือ None = ไม่มีอะไรให้วาด."""
    priced = [r for r in ranked if r.place is not None]
    if not priced:
        return None
    row_h, pad, width = px(_ROW_H), px(_PAD), px(WIDTH)
    total_h = px(_TOTAL_H) if total else 0
    room = (screen_height - 2 * EDGE - px(_HEAD_H) - total_h - px(_NOTE_H) - pad) / row_h
    shown, unknown = priced[:row_count(rows, len(priced), total is not None, room)], len(ranked) - len(priced)
    rest = len(priced) - len(shown)
    head_h = px(_HEAD_H) if shown else 0  # ผลรวมอย่างเดียว = แถวเดียว ไม่มีหัว
    notes = [tr(f"อีก {rest} ชิ้นที่ถูกกว่า", f"{rest} more, cheaper")] if rest and shown else []
    if unknown:
        notes.append(tr(f"? ไม่รู้ราคา {unknown} จุด", f"? {unknown} without a price"))
    bottom = (px(_NOTE_H) if notes else 0) + (pad if shown or notes else px(2))
    height = head_h + row_h * len(shown) + total_h + bottom
    x, y = place(width, height)

    def font(size: int, weight: str = "normal") -> tkfont.Font:
        return tkfont.Font(root=c, family=FAMILY, size=-px(size), weight=weight)

    def put_price(mid: float, text: str, unit: str | None) -> float:
        """ราคาชิดขวา มีไอคอนหน่วยนำหน้าเสมอ (แต่ละแถวอาจใช้คนละหน่วย). คืนขอบซ้ายของที่วาดไป."""
        color = art.PRICE_UNSURE if text.endswith("+") else art.PRICE
        item = c.create_text(x + width - pad, mid, text=text, anchor="e", font=bold, fill=color, tags=tags)
        left = c.bbox(item)[0] - px(3)
        image = icon(unit, px(16))
        if image is not None:
            c.create_image(left, mid, image=image, anchor="e", tags=tags)
            left -= image.width()
        return left

    name_fonts = [font(_TEXT - n) for n in range(3)]  # ชื่อยาว = ตัวเล็กลงก่อนค่อยตัด
    small, bold = font(_SMALL_TEXT), font(_TEXT, "bold")
    panel(c, px, x, y, width, height, head_h, tags)
    if shown:
        c.create_text(x + pad, y + head_h / 2, text=_shorten(title, small, width - 2 * pad), anchor="w",
                      fill=art.GOLD, font=small, tags=tags)
    size = px(_PICTURE)
    name_x = x + pad + px(20) + size + px(7)
    for k, r in enumerate(shown):
        top = y + head_h + k * row_h
        mid = top + row_h / 2
        best = r.place == 1
        if best:
            c.create_rectangle(x + 1, top + 1, x + width, top + row_h, fill=art.VEIL_BEST, outline="", tags=tags)
        c.create_text(x + pad + px(8), mid, text=str(r.place), fill=GOLD if best else art.UNKNOWN, font=bold, tags=tags)
        pixels = r.row.picture
        if pixels is not None:
            cell = round((len(pixels.pixels) / (4 * pixels.w * pixels.h)) ** 0.5)
            data = thumbnail(pixels.pixels, pixels.w * cell, pixels.h * cell, size,
                             art.rgb(art.VEIL_BEST if best else art.VEIL))
            picture = tk.PhotoImage(data=data, format="PPM", master=c)
            pictures.append(picture)
            c.create_image(x + pad + px(20) + size / 2, mid, image=picture, tags=tags)
        else:
            gem(c, x + pad + px(20) + size / 2, mid, px(7), tags, art.GOLD_DIM)
        room = put_price(mid, r.price, r.unit) - px(6) - name_x
        more = details(r)
        shift = px(7) if more else 0
        name = display_name(r.row.names)
        fitting = next((f for f in name_fonts if f.measure(name) <= room), name_fonts[-1])
        c.create_text(name_x, mid - shift, text=_shorten(name, fitting, room),
                      anchor="w", fill="#ffffff" if best else art.PARCHMENT, font=fitting, tags=tags)
        if more:
            c.create_text(name_x, mid + shift, text=_shorten(more, small, room), anchor="w",
                          fill=art.UNKNOWN, font=small, tags=tags)
    if total:
        top = y + head_h + row_h * len(shown)
        mid = top + total_h / 2 + 1
        if shown:
            c.create_line(x + pad, top + 1, x + width - pad, top + 1, fill=art.GOLD, tags=tags)
        left = put_price(mid, *total)
        text = tr(f"ผลรวมทั้งหมด ({len(priced)} ช่อง)", f"Total ({len(priced)} slots)")
        c.create_text(x + pad, mid, text=_shorten(text, bold, left - px(6) - x - pad), anchor="w",
                      fill=art.GOLD, font=bold, tags=tags)
    if notes:
        c.create_text(x + pad, y + height - pad, text=" · ".join(notes), anchor="sw",
                      fill=art.UNKNOWN, font=small, tags=tags)
    return x, y, width, height
