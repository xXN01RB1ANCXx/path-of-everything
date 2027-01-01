"""ธีมดาร์คแฟนตาซีของทุกหน้าต่าง (ตั้งค่า / วิธีใช้งาน / ค้นตลาด): ม่วงดำ ทองเก่า ลายเส้นบาง.

เรียก dress(win) ก่อนใส่ของลงหน้าต่าง แล้ว darken_title(win) กับ reveal(win) หลังจัดวางเสร็จ —
dress ซ่อนหน้าต่างไว้ ลืม reveal = หน้าต่างมองไม่เห็นตลอด. ไม่เกี่ยวกับการทำงาน
ของปุ่มหรือค่าใด ๆ — ธีมใช้ไม่ได้บางส่วน (Windows รุ่นเก่า) โปรแกรมต้องใช้ต่อได้ปกติ.
"""

from __future__ import annotations

import ctypes
import tkinter as tk
from ctypes import wintypes
from tkinter import font as tkfont
from tkinter import ttk

from . import art
from .config import DISPLAY_NAME, TAGLINE

FONT = "Leelawadee UI"           # มีตัวไทยในตัว ถ้าใช้ฟอนต์อื่นตัวไทยจะบี้จนอ่านไม่ออก
TITLE_FONT = "Palatino Linotype"  # ตัวหรู มีใน Windows ทุกเครื่อง — ใช้กับข้อความอังกฤษเท่านั้น

SHOW_MS = 60  # เวลาให้หน้าต่างวาดตัวเองเสร็จก่อนโชว์

_THEME = "gildveil"
_dwmapi = ctypes.WinDLL("dwmapi")
_dwmapi.DwmSetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD]
_user32 = ctypes.WinDLL("user32")
_user32.GetParent.restype, _user32.GetParent.argtypes = wintypes.HWND, [wintypes.HWND]


def scale(win: tk.Misc) -> float:
    return win.winfo_fpixels("1i") / 96


def dress(win: tk.Toplevel) -> ttk.Style:
    """ใส่ธีมให้หน้าต่าง และซ่อนไว้จนกว่าจะ reveal. ตัวธีมสร้างครั้งแรกครั้งเดียว (ใช้เวลาวาดลาย ~0.1 วินาที)."""
    win.attributes("-alpha", 0.0)  # ไม่ใช้ withdraw: ต้องวาดจริงระหว่างที่ยังมองไม่เห็น
    win.configure(bg=art.NIGHT)
    style = ttk.Style(win)
    if _THEME not in style.theme_names():
        _create(win, style)
    if style.theme_use() != _THEME:
        style.theme_use(_THEME)
    # รายการที่เด้งลงมาจากช่องเลือกเป็น Listbox ธรรมดา ttk style ไปไม่ถึง
    for option, value in (("background", art.FIELD), ("foreground", art.PARCHMENT), ("selectBackground", art.GOLD),
                          ("selectForeground", art.NIGHT), ("borderWidth", 0), ("highlightThickness", 0)):
        win.option_add(f"*TCombobox*Listbox.{option}", value)
    return style


def _create(win: tk.Misc, style: ttk.Style) -> None:
    root = win._root()
    root._gildveil_images = images = {}  # Tk ไม่ถือ reference ของรูปให้

    def image(name: str, size: float, color) -> tk.PhotoImage:
        pixels = round(size * scale(win))
        images[name] = tk.PhotoImage(master=root, data=art.png(pixels, art.draw(pixels, color)), format="png")
        return images[name]

    style.theme_create(_THEME, parent="clam")
    current = style.theme_use()
    style.theme_use(_THEME)  # element_create ใส่ลงธีมที่ใช้อยู่
    try:
        for name, paint in (("check", art.checkbox), ("gem", art.gem)):
            dim = art.mix(art.GOLD_DIM, art.GOLD, .25)
            style.element_create(
                f"Gild.{name}", "image", image(f"{name}-off", 18, paint(False, dim)),
                ("disabled", "selected", image(f"{name}-on-disabled", 18, paint(True, art.GOLD_DIM))),
                ("disabled", image(f"{name}-disabled", 18, paint(False, art.RAISED, art.NIGHT))),
                ("active", "selected", image(f"{name}-on-hover", 18, paint(True, art.GOLD_BRIGHT))),
                ("selected", image(f"{name}-on", 18, paint(True, art.GOLD))),
                ("active", image(f"{name}-hover", 18, paint(False, art.GOLD, art.RAISED))),
            )
        style.element_create("Gild.slider", "image", image("slider", 20, art.slider("#a87a38", art.GOLD_BRIGHT)),
                             ("active", image("slider-hover", 20, art.slider(art.GOLD, "#fff0c4"))))
        track = images["track"] = tk.PhotoImage(master=root, width=8, height=max(2, round(2 * scale(win))))
        track.put(art.mix(art.GOLD_DIM, art.GOLD, .3), to=(0, 0, track.width(), track.height()))
        style.element_create("Gild.track", "image", track, border=(2, 0), sticky="ew")
        _configure(style, scale(win))
    finally:
        style.theme_use(current)


def _configure(style: ttk.Style, s: float) -> None:
    line = dict(bordercolor=art.GOLD_DIM, lightcolor=art.FIELD, darkcolor=art.FIELD)
    style.configure(".", background=art.NIGHT, foreground=art.PARCHMENT, troughcolor=art.FIELD,
                    focuscolor=art.GOLD_DIM, selectbackground=art.GOLD, selectforeground=art.NIGHT,
                    insertcolor=art.GOLD_BRIGHT, font=(FONT, 11), **line)
    style.map(".", foreground=[("disabled", art.mix(art.MIST, art.NIGHT, .5))])
    style.configure("Dim.TLabel", foreground=art.MIST)
    style.configure("Gold.TLabel", foreground=art.GOLD)

    # ปุ่มสามแบบ: ธรรมดา / ปุ่มหลัก (ทองทึบ) / ปุ่มเงียบ (ไม่มีกรอบ)
    style.configure("TButton", background=art.FIELD, foreground=art.PARCHMENT, anchor="center",
                    relief="raised", borderwidth=1, **line)
    style.map("TButton",
              background=[("disabled", art.NIGHT), ("pressed", art.NIGHT), ("active", art.RAISED)],
              lightcolor=[("pressed", art.NIGHT), ("active", art.RAISED)],
              darkcolor=[("pressed", art.NIGHT), ("active", art.RAISED)],
              bordercolor=[("disabled", art.FIELD), ("active", art.GOLD), ("focus", art.GOLD)],
              foreground=[("disabled", art.mix(art.MIST, art.NIGHT, .5)), ("active", art.GOLD_BRIGHT)])
    gold = dict(background=art.GOLD, lightcolor=art.GOLD, darkcolor=art.GOLD)
    style.configure("Primary.TButton", foreground=art.NIGHT, bordercolor=art.GOLD_BRIGHT, focuscolor="#8a6a30", **gold)
    style.map("Primary.TButton", foreground=[("active", art.NIGHT)], bordercolor=[("active", "#fff0c4")],
              **{k: [("pressed", "#b8934a"), ("active", art.GOLD_BRIGHT)] for k in gold})
    style.configure("Quiet.TButton", background=art.NIGHT, foreground=art.MIST, bordercolor=art.NIGHT,
                    lightcolor=art.NIGHT, darkcolor=art.NIGHT)

    field = dict(fieldbackground=art.FIELD, foreground=art.PARCHMENT, **line)
    edge = [("focus", art.GOLD), ("active", art.mix(art.GOLD_DIM, art.GOLD, .5))]
    style.configure("TEntry", padding=(5, 2), **field)
    style.map("TEntry", bordercolor=edge, lightcolor=[("focus", art.FIELD)])
    style.configure("TCombobox", padding=(8, 3), background=art.FIELD, arrowcolor=art.GOLD,
                    arrowsize=round(13 * s), **field)
    style.map("TCombobox", bordercolor=edge, lightcolor=[("focus", art.FIELD)], darkcolor=[("focus", art.FIELD)],
              background=[("active", art.RAISED)], arrowcolor=[("active", art.GOLD_BRIGHT)],
              fieldbackground=[("readonly", "active", art.RAISED), ("readonly", art.FIELD)],
              foreground=[("readonly", art.PARCHMENT)],
              selectbackground=[("readonly", "active", art.RAISED), ("readonly", art.FIELD)],
              selectforeground=[("readonly", art.PARCHMENT)])

    for kind, mark in (("Checkbutton", "check"), ("Radiobutton", "gem")):
        style.layout(f"T{kind}", [(f"{kind}.padding", {"sticky": "nswe", "children": [
            (f"Gild.{mark}", {"side": "left", "sticky": ""}),
            (f"{kind}.focus", {"side": "left", "sticky": "", "children": [(f"{kind}.label", {"sticky": "nswe"})]}),
        ]})])
        style.configure(f"T{kind}", padding=2, focuscolor=art.NIGHT)
        style.map(f"T{kind}", background=[], foreground=[("active", art.GOLD_BRIGHT)],
                  focuscolor=[("focus", art.GOLD_DIM)])

    style.layout("Horizontal.TScale", [("Scale.focus", {"expand": "1", "sticky": "nswe", "children": [
        ("Gild.track", {"sticky": "we"}), ("Gild.slider", {"side": "left", "sticky": ""})]})])
    style.configure("Horizontal.TScale", focuscolor=art.NIGHT)

    style.layout("Vertical.TScrollbar", [("Vertical.Scrollbar.trough", {"sticky": "ns", "children": [
        ("Vertical.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})]})])
    bar = dict(background=art.GOLD_DIM, lightcolor=art.GOLD_DIM, darkcolor=art.GOLD_DIM, bordercolor=art.NIGHT)
    style.configure("Vertical.TScrollbar", gripcount=0, arrowsize=round(10 * s), troughcolor=art.NIGHT, **bar)
    style.map("Vertical.TScrollbar", **{k: [("disabled", art.NIGHT), ("active", art.GOLD)]
                                        for k in ("background", "lightcolor", "darkcolor")})


def darken_title(win: tk.Toplevel) -> None:
    """แถบชื่อหน้าต่างสีเดียวกับธีม. Windows 10 ได้แค่สีดำ, รุ่นเก่ากว่านั้นไม่เปลี่ยน (ไม่ error)."""
    win.update_idletasks()
    hwnd = _user32.GetParent(win.winfo_id())
    colors = [int.from_bytes(bytes(art.rgb(c)), "little") for c in (art.GOLD_DIM, art.NIGHT, art.GOLD)]
    for attribute, value in ((20, 1), (34, colors[0]), (35, colors[1]), (36, colors[2])):
        _dwmapi.DwmSetWindowAttribute(hwnd, attribute, ctypes.byref(ctypes.c_int(value)), 4)


def shrink_to_fit(win: tk.Toplevel, fonts, width: float, height: float, smallest: int = 7) -> None:
    """ลดตัวหนังสือ (fonts ตัวแรก = ตัวหลัก) ทีละขั้นจนหน้าต่างไม่เกิน width x height พิกเซล."""
    win.update_idletasks()
    sizes = [font.cget("size") for font in fonts]
    while (win.winfo_reqheight() > height or win.winfo_reqwidth() > width) and sizes[0] > smallest:
        sizes = [max(smallest, size - 1) for size in sizes]
        for font, size in zip(fonts, sizes):
            font.configure(size=size)
        win.update_idletasks()
    refit_fields(win)


def refit_fields(widget: tk.Misc) -> None:
    """ช่องกรอก/ช่องเลือกของ ttk จำความสูงตัวหนังสือเดิมไว้หลังฟอนต์เปลี่ยนขนาด ข้อความเลยโดนตัดครึ่ง — ใส่ฟอนต์ซ้ำให้คิดใหม่."""
    for child in widget.winfo_children():
        if isinstance(child, ttk.Entry):  # Combobox เป็นลูกของ Entry
            child.configure(font=child.cget("font"))
        refit_fields(child)


def reveal(win: tk.Toplevel) -> None:
    """โชว์หน้าต่างที่ dress ซ่อนไว้ หลังวาดเสร็จ — ไม่งั้นเห็นกล่องขาวเปล่าวูบหนึ่งทุกครั้งที่เปิด."""
    def show() -> None:
        if win.winfo_exists():
            win.update_idletasks()
            win.attributes("-alpha", 1.0)

    win._root().after(SHOW_MS, show)  # ตั้งที่ root: หน้าต่างถูกปิดก่อนถึงเวลาได้โดยไม่ error


class Banner(tk.Canvas):
    """แถบหัว: ชื่อโปรแกรมตัวทองหน้าวงเวทจาง ๆ กับชื่อหน้า. ยืดตามความกว้างหน้าต่าง."""

    def __init__(self, parent: tk.Misc, subtitle: str) -> None:
        self._s = scale(parent)
        super().__init__(parent, height=round(104 * self._s), width=1, bg=art.NIGHT, highlightthickness=0, bd=0)
        self._title = tkfont.Font(self, family=TITLE_FONT, size=-round(34 * self._s))
        self._small = tkfont.Font(self, family=FONT, size=-round(15 * self._s))
        self._subtitle = f"{TAGLINE}  ·  {subtitle}"
        self._corner: tk.Misc | None = None
        self.bind("<Configure>", lambda e: self._paint(e.width, e.height))

    def put_right(self, widget: tk.Misc) -> None:
        """วาง widget ชิดขวาบนบรรทัดชื่อหน้า (ใต้ชื่อโปรแกรม จึงไม่ทับกันแม้หน้าต่างแคบ)."""
        self._corner = widget
        widget.place(relx=1, rely=.76, x=-round(12 * self._s), anchor="e")

    def _paint(self, width: int, height: int) -> None:
        if width < 50:
            return
        self.delete("all")
        self._image = tk.PhotoImage(master=self, data=art.backdrop(width, height), format="ppm")
        self.create_image(0, 0, image=self._image, anchor="nw")
        name = DISPLAY_NAME.upper()
        for size in range(34, 13, -1):  # หน้าต่างแคบ: ย่อชื่อจนพอดี ไม่ให้ตกขอบ
            self._title.configure(size=-round(size * self._s))
            gap = size * .26 * self._s
            length = sum(self._title.measure(c) for c in name) + gap * (len(name) - 1)
            if length <= width - 48 * self._s:
                break
        x = (width - length) / 2
        for letter in name:
            for dx, color in ((1, art.NIGHT), (0, art.GOLD_BRIGHT)):
                self.create_text(x + dx, height * .4 + dx, text=letter, anchor="w", font=self._title, fill=color)
            x += self._title.measure(letter) + gap
        y = round(height * .76)
        self.create_text(width / 2, y, text=self._subtitle, font=self._small, fill=art.PARCHMENT)
        half = self._small.measure(self._subtitle) / 2 + 14 * self._s
        corner = self._corner.winfo_reqwidth() + 12 * self._s if self._corner else 0
        tail = max(0, min(110 * self._s, width / 2 - half - corner - 12 * self._s))
        for side in (-1, 1):
            ornament(self, width / 2 + side * half, width / 2 + side * (half + tail), y, self._s)


def ornament(canvas: tk.Canvas, start: float, end: float, y: int, s: float, under: str = art.NIGHT) -> None:
    """เส้นทองบางจากผลึกเล็กที่ start จางหายไปที่ end."""
    d, steps = round(3 * s), 16
    for i in range(steps):
        a, b = (start + (end - start) * k / steps for k in (i, i + 1))
        canvas.create_line(a, y, b, y, fill=art.mix(art.mix(art.GOLD_DIM, art.GOLD, .6), under, i / steps))
    canvas.create_polygon(start - d, y, start, y - d, start + d, y, start, y + d, fill=art.GOLD, outline="")


class Divider(tk.Canvas):
    """เส้นคั่น: ผลึกทองตรงกลาง เส้นจางออกสองข้าง."""

    def __init__(self, parent: tk.Misc) -> None:
        self._s = scale(parent)
        super().__init__(parent, height=round(9 * self._s), width=1, bg=art.NIGHT, highlightthickness=0, bd=0)
        self.bind("<Configure>", self._paint)

    def _paint(self, event) -> None:
        self.delete("all")
        middle, y = event.width / 2, event.height // 2
        ornament(self, middle, event.width, y, self._s)
        ornament(self, middle, 0, y, self._s)
