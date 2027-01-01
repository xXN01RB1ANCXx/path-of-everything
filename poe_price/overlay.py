"""Overlay โปร่งใส คลิกทะลุ วางทับเกม — tkinter (มากับ Python) + win32 ผ่าน ctypes.

วาดราคาแบบ: [ไอคอน currency] [ตัวเลข] บนแถบพื้นหลังทึบบาง ๆ (อ่านง่ายบนพื้นเกม).
ไอคอนโหลดจากโฟลเดอร์ img/ (divine.png / exalt.png / chaos.png).

ความปลอดภัย: overlay นี้ "วาดทับ" หน้าจอเฉย ๆ ไม่ได้ยุ่งกับหน้าต่างเกมหรือ
หน่วยความจำเกมเลย. ตั้ง WS_EX_TRANSPARENT ให้คลิกทะลุทุกจุด และ WS_EX_NOACTIVATE
ให้ไม่แย่งโฟกัสจากเกม.
"""

from __future__ import annotations

import ctypes
import os
import sys
import tkinter as tk
from ctypes import wintypes
from dataclasses import dataclass
from tkinter import font as tkfont

from . import art
from .capture import Monitor
from .lang import tr

_GWL_EXSTYLE = -20
_WS_EX_LAYERED = 0x00080000
_WS_EX_TRANSPARENT = 0x00000020  # คลิกทะลุ (เมาส์ทุกอย่างผ่านไปหาเกม)
_WS_EX_TOOLWINDOW = 0x00000080  # ไม่โผล่ใน Alt-Tab / taskbar
_WS_EX_NOACTIVATE = 0x08000000  # ไม่แย่งโฟกัส

_TRANSPARENT_KEY = "#010101"     # สีคีย์ที่จะถูกทำให้โปร่งใส (พื้นที่ว่าง = คลิกทะลุ)
_TRANSPARENT_KEY_REF = 0x010101  # COLORREF ของสีคีย์ (0x00BBGGRR)

# ความโปร่งแสงของ"ทุกอย่างที่วาด" (พื้นหลัง+ไอคอน+ตัวเลข) 0-255; 255=ทึบสุด.
# ใช้ per-window alpha จริงของ Windows (SetLayeredWindowAttributes แบบ COLORKEY+ALPHA)
# จึงโปร่งแสงเนียน เห็นเกมทะลุได้จริง ไม่ใช่ลายจุดแบบ stipple. ปรับได้ที่นี่.
_WINDOW_ALPHA = 190

# แถบพื้นหลังราคา — สีทึบเรียบ (ความโปร่งแสงมาจาก _WINDOW_ALPHA ของทั้งหน้าต่าง)
_BG_FILL = art.VEIL
_BG_PAD_X = 5
_BG_PAD_Y = 2

# ขนาดทุกอย่างข้างล่างเป็นพิกเซลบนจอสูง 1080 ที่ scale 100% — ตอนวาดคูณด้วย Overlay.px()
# (จอละเอียดกว่า/DPI สูงกว่า/ผู้ใช้เลือกตัวใหญ่ = ใหญ่ตาม)
# Leelawadee UI มีตัวไทยในตัว — ถ้าใช้ Segoe UI ตัวไทยจะถูกแทนด้วยฟอนต์อื่นที่บี้จนอ่านไม่ออก
_FAMILY = "Leelawadee UI"
_TEXT = 16
_ICON = 22  # ความสูงไอคอน (รูปต้นฉบับ 64px)
_STATUS_TEXT = 13
_COMPACT_FAMILY = "Segoe UI"
_COMPACT_TEXT = 12
_COMPACT_ICON = 13

# ---- panel ข่าวลือ Expedition (ตาราง Rumour | Map | Mods | Rating) ----
_PANEL_TEXT = 15
_PANEL_HEAD_TEXT = 13
_PANEL_ROW_H = 22
_PANEL_PAD = 10
# ตำแหน่ง x ของแต่ละคอลัมน์ (อิงมุมซ้ายบนของ panel) + ความกว้างรวม
_PANEL_COLS = ((0, "Rumour"), (175, "Map"), (330, "Mods"), (510, "Rating"))
_PANEL_W = 576
# ---- ตารางอันดับราคา (Ritual) + กรอบทอง ----
_RANK_W = 286
_RANK_ROW_H = 31
_RANK_HEAD_H = 24
_RANK_PICTURE = 25
_RANK_TEXT = 13
_RANK_SMALL_TEXT = 11
_RANK_MAX = 12          # เกินนี้บอกแค่จำนวนที่เหลือ
_RANK_GAP = 36          # เว้นขอบหน้าต่าง Ritual ในเกม
# กล่องข้อมูลไอเทมของเกมบนจอสูง 1080 (วัดจากคลิปจริง): ปกติอยู่กลางเหนือชิ้นของ กว้างข้างละไม่เกิน 350,
# ของสูงตั้งแต่ 3 ช่องเปิดออกด้านข้างแทน ไกลได้ถึง 700
_TIP_HALF = 350
_TIP_SIDE = 700
_GOLD = "#ffd24a"          # กรอบชิ้นแพงสุด: ต้องเด่นกว่าทองของเกม
_EDGE = art.mix(art.GOLD_DIM, art.GOLD, .3)  # เส้นกรอบบางของป้าย/ตาราง

# สีตามเทียร์ — ยิ่งดียิ่งสว่าง/เขียว, แย่ -> ส้ม/แดง, ไม่รู้จัก -> เทา
_RATING_COLORS = {
    "S+": "#ffd24a", "S": "#ffd24a",
    "A+": "#7BE06B", "A": "#7BE06B",
    "B+": "#5aa9ff", "B": "#5aa9ff",
    "C": "#e6c84a", "D": "#e69a4a", "F": "#e0564a",
}


def _rating_color(rating: str) -> str:
    return _RATING_COLORS.get(rating.strip(), art.UNKNOWN)

_LWA_COLORKEY = 0x1
_LWA_ALPHA = 0x2

# ชื่อไอคอน -> ไฟล์ใน img/. divine/exalted/chaos = หน่วยเงินปกติ,
# mageblood/mirror = ของพิเศษ (ดู specials.py). เพิ่มไอคอนใหม่เติมที่นี่.
_ICON_FILES = {
    "divine": "divine.png",
    "exalted": "exalt.png",
    "chaos": "chaos.png",
    "mageblood": "Mageblood.png",
    "mirror": "Mirror.png",
}

_SW_HIDE = 0
_SW_SHOWNOACTIVATE = 4  # โชว์โดยไม่แย่งโฟกัสจากเกม

_user32 = ctypes.windll.user32
_user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
_user32.GetWindowLongW.restype = wintypes.LONG
_user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
_user32.SetWindowLongW.restype = wintypes.LONG
_user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
_user32.GetParent.restype = wintypes.HWND
_user32.GetParent.argtypes = [wintypes.HWND]
_user32.SetLayeredWindowAttributes.argtypes = [
    wintypes.HWND, wintypes.COLORREF, ctypes.c_ubyte, wintypes.DWORD
]


def _img_dir() -> str:
    """โฟลเดอร์รูป — รองรับทั้งรันจากซอร์สและ freeze เป็น .exe (PyInstaller)."""
    if getattr(sys, "frozen", False):
        base = sys._MEIPASS  # type: ignore[attr-defined]
    else:
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # project root
    return os.path.join(base, "img")


def app_icon_file() -> str:
    """ไอคอนของโปรแกรม (.ico) — ใช้กับหน้าต่างและไอคอนข้างนาฬิกา."""
    return os.path.join(_img_dir(), "app.ico")


@dataclass(frozen=True, slots=True)
class OverlayItem:
    """ป้ายราคาหนึ่งอัน. text = ตัวเลข (เช่น "25.3" หรือ "2x 2.8" หรือ "?").
    unit = หน่วยเงิน (divine/exalted/chaos) ไว้เลือกไอคอน; None = ไม่มีไอคอน."""

    x: float
    y: float
    text: str
    unit: str | None = None
    color: str = art.PRICE
    label: str | None = None  # ข้อความนำหน้าไอคอน (ป้ายโหมด Ctrl+C เช่น "Mageblood")
    slot: float | None = None  # ความกว้างช่องในตาราง (โหมดจำรูป): ตัวเล็ก ไม่ล้นช่อง, y = ขอบล่างของช่อง
    keep_icon: bool = False    # หน่วยไม่ตรงกับที่บอกไว้เหนือตาราง -> ห้ามตัดไอคอนหน่วยทิ้ง


class Overlay:
    def __init__(self, monitor: Monitor, alpha: int = _WINDOW_ALPHA, text_scale: int = 100) -> None:
        self._alpha = max(20, min(255, int(alpha)))
        self.monitor = monitor
        self._text_scale = text_scale / 100
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-transparentcolor", _TRANSPARENT_KEY)
        self.root.configure(bg=_TRANSPARENT_KEY)
        try:
            self.root.iconbitmap(default=app_icon_file())  # default = หน้าตั้งค่า/ค้นตลาดใช้ตามด้วย
        except tk.TclError as exc:
            print(f"[overlay] app icon: {exc!r}")

        self._place()

        self.canvas = tk.Canvas(
            self.root, width=monitor.width, height=monitor.height, bg=_TRANSPARENT_KEY,
            highlightthickness=0, bd=0,
        )
        self.canvas.pack(fill="both", expand=True)
        self.root.update_idletasks()
        self._apply_click_through()
        self._visible = True
        self._images = self._load_images()
        self._icons: dict[tuple[str, int], tk.PhotoImage] = {}  # (หน่วย, ความสูง) -> รูปที่ย่อแล้ว
        self._measures: dict[int, tkfont.Font] = {}             # ฟอนต์ป้ายเล็ก ไว้วัดความกว้าง
        self._pictures: list[tk.PhotoImage] = []                # รูปในตารางอันดับ (Tk ไม่ถือ reference ให้)
        self._rank_span: tuple[int, int] | None = None          # ขอบซ้าย/ขวาของตารางอันดับที่วาดอยู่

    # ---- จอ + ขนาด ----------------------------------------------------------

    def _place(self) -> None:
        m = self.monitor
        self.root.geometry(f"{m.width}x{m.height}+{m.left}+{m.top}")  # ติดลบได้: "+-1920+0"

    def move_to(self, monitor: Monitor) -> None:
        """ย้ายไปคลุมจอที่เกมอยู่. ป้ายที่ค้างเป็นพิกัดของจอเดิม จึงล้างทิ้ง."""
        if monitor == self.monitor:
            return
        self.clear()
        self.monitor = monitor
        self._place()
        self.root.update_idletasks()

    def local(self, x: float, y: float) -> tuple[float, float]:
        """พิกัดเดสก์ท็อป (เมาส์/หน้าต่าง) -> พิกัดบน overlay. ทุกอย่างที่วาดนับจากมุมจอที่ overlay อยู่."""
        return x - self.monitor.left, y - self.monitor.top

    def _base_scale(self) -> float:
        """จอละเอียดสูง เกมวาด UI ใหญ่ตามความสูงจอ ตัวหนังสือเราจึงต้องโตตาม (หรือตาม DPI ถ้ามากกว่า)."""
        return max(1.0, self.monitor.dpi / 96, self.monitor.height / 1080)

    def px(self, n: float) -> int:
        """ขนาดบนจอ 1080p -> พิกเซลจริงบนจอนี้ ตามขนาดตัวหนังสือที่ผู้ใช้เลือก."""
        return round(n * self._base_scale() * self._text_scale)

    def set_text_scale(self, percent: int) -> None:
        self._text_scale = percent / 100
        self._icons.clear()
        self._measures.clear()

    def _load_images(self) -> dict[str, tk.PhotoImage]:
        """โหลดไอคอน currency ขนาดเต็ม. หาไฟล์ไม่เจอก็ข้าม
        (render จะ fallback ไปโชว์ชื่อหน่วยเป็นตัวอักษรแทน)."""
        images: dict[str, tk.PhotoImage] = {}
        for unit, filename in _ICON_FILES.items():
            path = os.path.join(_img_dir(), filename)
            if not os.path.exists(path):
                continue
            try:
                images[unit] = tk.PhotoImage(file=path, master=self.root)
            except tk.TclError as exc:
                print(f"[overlay] โหลดไอคอน {filename} ไม่ได้: {exc}")
        return images

    def _icon(self, unit: str | None, target: int) -> tk.PhotoImage | None:
        """ไอคอนสูง ~target พิกเซล. Tk ย่อ/ขยายได้แค่จำนวนเต็ม จึงเลือกคู่ ขยาย/ย่อ ที่ใกล้สุด."""
        image = self._images.get(unit) if unit else None
        if image is None:
            return None
        if (unit, target) not in self._icons:
            h = image.height()
            up, down = min(((u, max(1, round(h * u / target))) for u in (1, 2, 3)),
                           key=lambda f: abs(h * f[0] / f[1] - target))
            self._icons[unit, target] = image.zoom(up).subsample(down)
        return self._icons[unit, target]

    def _hwnd(self) -> int:
        wid = self.root.winfo_id()
        parent = _user32.GetParent(wid)
        return parent or wid

    def _apply_click_through(self) -> None:
        hwnd = self._hwnd()
        style = _user32.GetWindowLongW(hwnd, _GWL_EXSTYLE)
        style |= _WS_EX_LAYERED | _WS_EX_TRANSPARENT | _WS_EX_TOOLWINDOW | _WS_EX_NOACTIVATE
        _user32.SetWindowLongW(hwnd, _GWL_EXSTYLE, style)
        # COLORKEY = พื้นที่ว่างโปร่งใส 100% (คลิกทะลุ), ALPHA = ของที่วาดโปร่งแสงเนียน
        _user32.SetLayeredWindowAttributes(
            hwnd, _TRANSPARENT_KEY_REF, self._alpha, _LWA_COLORKEY | _LWA_ALPHA
        )

    def set_alpha(self, alpha: int) -> None:
        """ปรับความโปร่งแสงของ overlay ตอนรันไทม์ (0-255)."""
        self._alpha = max(20, min(255, int(alpha)))
        _user32.SetLayeredWindowAttributes(
            self._hwnd(), _TRANSPARENT_KEY_REF, self._alpha, _LWA_COLORKEY | _LWA_ALPHA
        )

    def _set_visible(self, visible: bool) -> None:
        """ไม่มีอะไรให้ดู = ซ่อนหน้าต่างจริง ๆ. หน้าต่างโปร่งใสเต็มจอที่ทับเกมอยู่ ถึงว่างเปล่า
        Windows ก็ต้องเอามาผสมภาพกับเกมทุกเฟรม (กิน GPU)."""
        if visible == self._visible:
            return
        self._visible = visible
        if not visible:
            self.root.update_idletasks()  # วาดจอว่างให้เสร็จก่อน กันภาพเก่าแวบตอนเปิดใหม่
        _user32.ShowWindow(self._hwnd(), _SW_SHOWNOACTIVATE if visible else _SW_HIDE)

    def show_status(self, text: str) -> None:
        """ข้อความสถานะบรรทัดเดียว มุมซ้ายบน."""
        self.canvas.delete("status")
        pad, gem = self.px(10), self.px(4)
        x = 10 + pad + 2 * gem + self.px(8)
        words = self.canvas.create_text(x, 10 + self.px(6), text=text, anchor="nw", fill=art.PRICE, tags="status",
                                        font=(_FAMILY, -self.px(_STATUS_TEXT), "bold"),
                                        width=self.monitor.width - x - 24)  # ยาวเกินจอ = ขึ้นบรรทัดใหม่
        _, _, right, bottom = self.canvas.bbox(words)
        plate = self.canvas.create_rectangle(10, 10, right + pad, bottom + self.px(6), fill=art.VEIL,
                                             outline=_EDGE, tags="status")
        self.canvas.tag_lower(plate, words)
        self._gem(10 + pad + gem, (10 + bottom + self.px(6)) / 2, gem, "status")
        self._set_visible(True)

    def clear_status(self) -> None:
        self.canvas.delete("status")
        self._set_visible(bool(self.canvas.find_all()))

    def render(self, items: list[OverlayItem]) -> None:
        """ลบของเก่าแล้ววาดใหม่ทั้งหมด. เรียกจาก Tk thread เท่านั้น."""
        self._pictures.clear()
        self._rank_span = None
        self.canvas.delete("all")
        for i, it in enumerate(items):
            self._draw_item(i, it)
        if items:
            self._set_visible(True)

    def _draw_item(self, index: int, it: OverlayItem) -> None:
        tag = f"it{index}"
        x, y, label = it.x, it.y, it.text
        if it.slot is not None:
            size, icon, line = self._fit_slot(it)
            font, gap, pad_x, pad_y = (_COMPACT_FAMILY, -size, "bold"), 1, 2, 0
            y -= line / 2 + 2
        else:
            icon = self._icon(it.unit, self.px(_ICON))
            font, gap, pad_x, pad_y = (_FAMILY, -self.px(_TEXT), "bold"), self.px(5), _BG_PAD_X, _BG_PAD_Y
            if it.unit and icon is None:
                label = f"{label} {it.unit}"  # หาไฟล์ไอคอนไม่เจอ -> เติมชื่อหน่วยเป็นตัวอักษร
        if it.label:
            self.canvas.create_text(x + 1, y + 1, text=it.label, anchor="w",
                                    fill="#000000", font=font, tags=tag)
            label_id = self.canvas.create_text(x, y, text=it.label, anchor="w",
                                               fill=art.PARCHMENT, font=font, tags=tag)
            x = self.canvas.bbox(label_id)[2] + self.px(8)
        text_x = x
        if icon is not None:
            self.canvas.create_image(x, y, image=icon, anchor="w", tags=tag)
            text_x = x + icon.width() + gap

        # เงาดำให้ตัวเลขอ่านชัด + ตัวเลขจริง
        self.canvas.create_text(text_x + 1, y + 1, text=label, anchor="w",
                                fill="#000000", font=font, tags=tag)
        self.canvas.create_text(text_x, y, text=label, anchor="w",
                                fill=it.color, font=font, tags=tag)

        self.canvas.addtag_withtag("label", tag)
        # แถบพื้นหลังบาง ๆ ครอบไอคอน+ตัวเลข แล้วดันไปอยู่ข้างหลัง
        bbox = self.canvas.bbox(tag)
        if bbox:
            # ล้นขอบจอ -> ดันกลับเข้ามาให้เห็นทั้งป้าย
            dx = min(0, self.monitor.width - pad_x - bbox[2])
            dy = min(0, self.monitor.height - pad_y - bbox[3])
            dx, dy = max(dx, pad_x - bbox[0]), max(dy, pad_y - bbox[1])
            self.canvas.move(tag, dx, dy)
            x0, y0, x1, y1 = bbox[0] + dx, bbox[1] + dy, bbox[2] + dx, bbox[3] + dy
            bg = self.canvas.create_rectangle(
                x0 - pad_x, y0 - pad_y, x1 + pad_x, y1 + pad_y,
                fill=_BG_FILL, outline="" if it.slot is not None else _EDGE,  # ในช่องเล็ก กรอบจะรก
                tags=(f"{tag}bg", "label"),
            )
            self.canvas.tag_lower(bg, tag)

    def _fit_slot(self, it: OverlayItem) -> tuple[int, tk.PhotoImage | None, int]:
        """(ขนาดตัวหนังสือ, ไอคอน, ความสูงบรรทัด) ใหญ่สุดที่ไม่ล้นช่อง. ผู้ใช้เลือกตัวใหญ่แล้วไม่พอ
        -> ตัดไอคอนก่อน (หน่วยเงินบอกไว้เหนือตารางแล้ว) ค่อยลดขนาด. เล็กสุด = ขนาดปกติ."""
        limit = it.slot - 6  # ขอบซ้าย/ขวาของแถบพื้นหลัง
        size = self.px(_COMPACT_TEXT)
        while True:
            font = self._measures.get(size)
            if font is None:
                font = self._measures[size] = tkfont.Font(
                    root=self.root, family=_COMPACT_FAMILY, size=-size, weight="bold")
            text = font.measure(it.text)
            icon = self._icon(it.unit, round(size * _COMPACT_ICON / _COMPACT_TEXT))
            smallest = size <= _COMPACT_TEXT
            if icon is None or smallest or icon.width() + 1 + text <= limit:
                return size, icon, font.metrics("linespace")
            if self._text_scale > 1 and text <= limit and not it.keep_icon:
                return size, None, font.metrics("linespace")
            size -= 1

    def _gem(self, x: float, y: float, r: float, tag: str, color: str = art.GOLD) -> None:
        """ผลึกข้าวหลามตัดเล็ก ๆ — ลายประจำโปรแกรม."""
        self.canvas.create_polygon(x - r, y, x, y - r, x + r, y, x, y + r, fill=color, outline=art.VEIL, tags=tag)

    def _panel(self, x: float, y: float, w: float, h: float, head: float, tag: str) -> None:
        """พื้นตาราง: กรอบทองบาง เส้นใต้หัวตาราง ผลึกที่มุมทั้งสี่."""
        c = self.canvas
        c.create_rectangle(x, y, x + w, y + h, fill=art.VEIL, outline=_EDGE, tags=tag)
        c.create_line(x + self.px(8), y + head, x + w - self.px(8), y + head, fill=_EDGE, tags=tag)
        for cx in (x, x + w):
            for cy in (y, y + h):
                self._gem(cx, cy, self.px(4), tag)

    def draw_rumour_panel(self, rumours: list, x: float, y: float) -> None:
        """วาดตารางข่าวลือ Expedition (Rumour | Map | Mods | Rating) ที่พิกัด (x,y).
        rumours = list ของ Rumour (มี .name/.map/.mods/.rating). วาดทับของเดิม
        (ไม่ล้าง canvas) — เรียกหลัง render() แล้ว. ดันให้อยู่ในจอถ้าล้นขวา/ล่าง."""
        if not rumours:
            return
        c = self.canvas
        row_h, panel_w, pad = self.px(_PANEL_ROW_H), self.px(_PANEL_W), self.px(_PANEL_PAD)
        height = pad * 2 + row_h * (len(rumours) + 1)
        # กันล้นจอ
        x = max(8, min(int(x), self.monitor.width - panel_w - 8))
        y = max(8, min(int(y), self.monitor.height - height - 8))
        font = (_FAMILY, -self.px(_PANEL_TEXT))
        head_font = (_FAMILY, -self.px(_PANEL_HEAD_TEXT), "bold")

        self._panel(x, y, panel_w, height, pad + row_h - self.px(3), "rumour")
        cx = x + pad
        cy = y + pad
        # หัวตาราง
        for col_x, title in _PANEL_COLS:
            c.create_text(cx + self.px(col_x), cy, text=title, anchor="nw",
                          fill=art.GOLD, font=head_font, tags="rumour")
        cy += row_h
        # แถวข้อมูล
        for r in rumours:
            cells = (r.name, r.map, r.mods)
            for (col_x, _), value in zip(_PANEL_COLS, cells):
                c.create_text(cx + self.px(col_x), cy, text=value, anchor="nw",
                              fill=art.PARCHMENT, font=font, tags="rumour")
            c.create_text(cx + self.px(_PANEL_COLS[3][0]), cy, text=r.rating, anchor="nw",
                          fill=_rating_color(r.rating), font=(_FAMILY, -self.px(_TEXT), "bold"), tags="rumour")
            cy += row_h
        self._set_visible(True)

    def draw_gold_frame(self, x: float, y: float, w: float, h: float) -> None:
        """กรอบทองรอบของที่แพงสุด + ป้าย "1" มุมขวาบน. เกมมีกรอบทองบางของตัวเอง (ชิ้นที่จอง)
        ของเราจึงหนากว่า มีขอบดำ และมีเลขกำกับ."""
        c, thick = self.canvas, max(3, self.px(3))
        for width, color in ((thick + 2, "#000000"), (thick, _GOLD)):
            c.create_rectangle(x + 1, y + 1, x + w - 1, y + h - 1, outline=color, width=width, tags="gold")
        size = self.px(15)
        c.create_rectangle(x + w - size, y, x + w, y + size, fill=_GOLD, outline="#000000", tags="gold")
        c.create_text(x + w - size / 2, y + size / 2, text="1", fill="#000000", tags="gold",
                      font=(_COMPACT_FAMILY, -self.px(12), "bold"))
        self._set_visible(True)

    def _shorten(self, text: str, font: tkfont.Font, limit: float) -> str:
        if font.measure(text) <= limit:
            return text
        while text and font.measure(text + "…") > limit:
            text = text[:-1]
        return text.rstrip() + "…"

    def rank_place(self, width: int, height: int, areas) -> tuple[int, int]:
        """มุมซ้ายบนของตารางอันดับ: ข้างตารางของในเกม ไม่ทับช่องของตารางไหนเลย. areas[0] = ตารางหลัก."""
        ax, ay, aw, ah = areas[0]
        gap, edge = self.px(_RANK_GAP), 8
        y = max(edge, min(round(ay), self.monitor.height - height - edge))
        right, left = round(ax + aw + gap), round(ax - gap - width)
        for x in (right, left):
            if x >= edge and x + width <= self.monitor.width - edge and not any(
                    x < a[0] + a[2] and a[0] < x + width and y < a[1] + a[3] and a[1] < y + height for a in areas):
                return x, y
        # ไม่มีที่ว่างพอ: ข้างที่กว้างกว่า (อาจทับกระเป๋า แต่ไม่ทับของที่กำลังเลือก)
        x = right if self.monitor.width - (ax + aw) >= ax else left
        return max(edge, min(x, self.monitor.width - width - edge)), y

    def tooltip_meets_ranking(self, x: float, w: float, tall: bool) -> bool:
        """กล่องข้อมูลที่เกมเปิดให้ของชิ้นนี้ (x, กว้าง w) น่าจะทับตารางอันดับไหม."""
        if self._rank_span is None:
            return False
        scale = self.monitor.height / 1080  # เกมวาดตามความสูงจอ ไม่เกี่ยวกับขนาดตัวหนังสือของเรา
        if tall:
            left, right = x - _TIP_SIDE * scale, x + w + _TIP_SIDE * scale
        else:
            left, right = x + w / 2 - _TIP_HALF * scale, x + w / 2 + _TIP_HALF * scale
        return left < self._rank_span[1] and self._rank_span[0] < right

    def make_way(self, labels: bool, ranking: bool) -> None:
        """ซ่อนชั่วคราว (True) / โชว์คืน (False): ป้ายราคากับกรอบทอง, ตารางอันดับ. ไม่ได้ลบทิ้ง."""
        for tag, hidden in (("label", labels), ("gold", labels), ("rank", ranking)):
            self.canvas.itemconfigure(tag, state="hidden" if hidden else "normal")

    def draw_ranking(self, ranked: list, areas, title: str) -> None:
        """ตารางแพงสุดก่อน (อันดับ | รูป | ชื่อ | ราคารวม) ข้างตารางของ. เรียกหลัง render()."""
        from .ranking import details, display_name, thumbnail

        priced = [r for r in ranked if r.place is not None]
        if not priced:
            return
        shown, unknown = priced[:_RANK_MAX], len(ranked) - len(priced)
        rest = len(priced) - len(shown)
        notes = [tr(f"อีก {rest} ชิ้นที่ถูกกว่า", f"{rest} more, cheaper")] if rest else []
        if unknown:
            notes.append(tr(f"? ไม่รู้ราคา {unknown} จุด", f"? {unknown} without a price"))
        c, tags = self.canvas, "rank"
        row_h, head_h, pad = self.px(_RANK_ROW_H), self.px(_RANK_HEAD_H), self.px(7)
        width = self.px(_RANK_W)
        height = head_h + row_h * len(shown) + (self.px(20) if notes else 0) + pad
        x, y = self.rank_place(width, height, areas)
        self._rank_span = (x, x + width)

        def font(size: int, weight: str = "normal") -> tkfont.Font:
            return tkfont.Font(root=self.root, family=_FAMILY, size=-self.px(size), weight=weight)

        name_fonts = [font(_RANK_TEXT - n) for n in range(3)]  # ชื่อยาว = ตัวเล็กลงก่อนค่อยตัด
        small, bold = font(_RANK_SMALL_TEXT), font(_RANK_TEXT, "bold")
        self._panel(x, y, width, height, head_h, tags)
        c.create_text(x + pad, y + head_h / 2, text=self._shorten(title, small, width - 2 * pad), anchor="w",
                      fill=art.GOLD, font=small, tags=tags)
        size = self.px(_RANK_PICTURE)
        name_x = x + pad + self.px(20) + size + self.px(7)
        for k, r in enumerate(shown):
            top = y + head_h + k * row_h
            mid = top + row_h / 2
            best = r.place == 1
            if best:
                c.create_rectangle(x + 1, top + 1, x + width, top + row_h, fill=art.VEIL_BEST, outline="", tags=tags)
            c.create_text(x + pad + self.px(8), mid, text=str(r.place), fill=_GOLD if best else art.UNKNOWN,
                          font=bold, tags=tags)
            pixels = r.row.picture
            if pixels is not None:
                cell = round((len(pixels.pixels) / (4 * pixels.w * pixels.h)) ** 0.5)
                data = thumbnail(pixels.pixels, pixels.w * cell, pixels.h * cell, size,
                                 art.rgb(art.VEIL_BEST if best else art.VEIL))
                picture = tk.PhotoImage(data=data, format="PPM", master=self.root)
                self._pictures.append(picture)
                c.create_image(x + pad + self.px(20) + size / 2, mid, image=picture, tags=tags)
            # ราคาชิดขวา ไอคอนหน่วยนำหน้าเสมอ (แต่ละแถวอาจใช้คนละหน่วย)
            sure = not r.price.endswith("+")
            price = c.create_text(x + width - pad, mid, text=r.price, anchor="e", font=bold,
                                  fill=art.PRICE if sure else art.PRICE_UNSURE, tags=tags)
            left = c.bbox(price)[0] - self.px(3)
            icon = self._icon(r.unit, self.px(16))
            if icon is not None:
                c.create_image(left, mid, image=icon, anchor="e", tags=tags)
                left -= icon.width()
            room = left - self.px(6) - name_x
            more = details(r)
            shift = self.px(7) if more else 0
            name = display_name(r.row.names)
            fitting = next((f for f in name_fonts if f.measure(name) <= room), name_fonts[-1])
            c.create_text(name_x, mid - shift, text=self._shorten(name, fitting, room),
                          anchor="w", fill="#ffffff" if best else art.PARCHMENT, font=fitting, tags=tags)
            if more:
                c.create_text(name_x, mid + shift, text=self._shorten(more, small, room), anchor="w",
                              fill=art.UNKNOWN, font=small, tags=tags)
        if notes:
            c.create_text(x + pad, y + height - pad, text=" · ".join(notes), anchor="sw",
                          fill=art.UNKNOWN, font=small, tags=tags)
        self._set_visible(True)

    def clear(self) -> None:
        self._pictures.clear()
        self.canvas.delete("all")
        self._set_visible(False)

    def destroy(self) -> None:
        try:
            self.root.destroy()
        except tk.TclError:
            pass
