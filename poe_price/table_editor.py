"""หน้าจัดตารางอันดับ/ผลรวม: ลากย้าย ย่อ-ขยาย เพิ่ม-ลดแถว บนจอเกมจริง.

ตารางตัวจริงลากบนเกมได้เลย (table_handle.py) หน้านี้ไว้จัดโดยไม่ต้องกด F7 และปรับสิ่งที่ลากไม่ได้ เช่นจำนวนแถว.
เป็นหน้าต่างแยก วาดตารางตัวอย่างด้วยโค้ดชุดเดียวกัน (rank_table.draw) บนพื้นใส. เปิดจากหน้าตั้งค่าเท่านั้น.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

from . import art, rank_table, theme
from .config import DEFAULT_ROWS, MAX_ROWS, MAX_SCALE, MIN_SCALE, TableLayout
from .icon_scan import IconRow
from .lang import tr
from .models import PriceEntry
from .overlay import _TRANSPARENT_KEY, Overlay
from .ranking import rank_rows, total_price

_SCALE_STEP = 10
_BAR_GAP = 10
# ของสมมติให้เห็นหน้าตาตาราง: ชื่อ, ราคาต่อชิ้น (divine), จำนวน — มากกว่า MAX_ROWS เพื่อให้เห็นบรรทัด "อีก N ชิ้น"
_SAMPLE = (("hinekora s lock", 41, 1), ("fracturing orb", 2.1, 9), ("perfect exalted orb", 1.3, 7), ("divine orb", 1, 6),
           ("orb of annulment", .21, 23), ("perfect chaos orb", .9, 4), ("omen of light", 3, 1), ("omen of whittling", 2.2, 1),
           ("greater exalted orb", .07, 21), ("perfect jeweller s orb", .2, 5), ("chaos orb", .04, 20),
           ("orb of chance", .03, 22), ("vaal orb", .02, 24), ("greater regal orb", .05, 8), ("gemcutter s prism", .03, 11),
           ("glassblower s bauble", .02, 15), ("greater jeweller s orb", .03, 9), ("lesser jeweller s orb", .02, 12),
           ("exalted orb", .01, 19), ("orb of alchemy", .01, 17), ("artificer s orb", .01, 15), ("regal orb", .01, 14),
           ("arcanist s etcher", .01, 13), ("orb of transmutation", .01, 12))


def sample_rows() -> list[IconRow]:
    area = (0.0, 0.0, 632.0, 527.0)
    return [IconRow(n % 12 * 52, n // 12 * 52, 52, 52, (name,), (PriceEntry(each, each * 360, each * 24),), 1.0, count,
                    False, area) for n, (name, each, count) in enumerate(_SAMPLE)]


def bar_place(table: tuple, bar: tuple[int, int], screen: tuple[int, int]) -> tuple[int, int]:
    """มุมซ้ายบนของแถบปุ่ม: ใต้ตาราง, เหนือตาราง, ขวา, ซ้าย — ที่แรกที่ไม่ทับตารางและไม่ตกจอ."""
    x, y, w, h = table
    bw, bh = bar
    across = max(0, min(x + (w - bw) // 2, screen[0] - bw))
    along = max(0, min(y, screen[1] - bh))
    for bx, by in ((across, y + h + _BAR_GAP), (across, y - _BAR_GAP - bh),
                   (x + w + _BAR_GAP, along), (x - _BAR_GAP - bw, along)):
        if 0 <= bx <= screen[0] - bw and 0 <= by <= screen[1] - bh:
            return bx, by
    return across, screen[1] - bh


class TableEditor(tk.Toplevel):
    def __init__(self, overlay: Overlay, layout: TableLayout, on_done) -> None:
        super().__init__(overlay.root)
        self._overlay, self._on_done = overlay, on_done
        self._rows, self._scale, self._pos = layout.rows, layout.scale, layout.pos
        self._open_rows = layout.rows or DEFAULT_ROWS  # กลับไปเท่านี้เมื่อกางตารางออก
        monitor = overlay.monitor
        self._screen = monitor.width, monitor.height
        self._ranked = rank_rows(sample_rows(), "divine")
        self._total = total_price(self._ranked, "divine")
        self._pictures: list = []
        self._grab: tuple | None = None  # (ชนิด, x เมาส์, y เมาส์, ค่าตอนเริ่มลาก)

        style = theme.dress(self)
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.attributes("-transparentcolor", _TRANSPARENT_KEY)  # ที่ว่าง = เห็นเกม
        self.geometry(f"{monitor.width}x{monitor.height}+{monitor.left}+{monitor.top}")
        self._canvas = tk.Canvas(self, bg=_TRANSPARENT_KEY, highlightthickness=0, bd=0)
        self._canvas.pack(fill="both", expand=True)
        self._bar = self._canvas.create_window(0, 0, anchor="nw", window=self._make_bar(style))
        self._canvas.tag_bind("rank", "<Enter>", lambda _e: self._canvas.configure(cursor="fleur"))
        self._canvas.tag_bind("grip", "<Enter>", lambda _e: self._canvas.configure(cursor="size_nw_se"))
        for tag in ("rank", "grip"):
            self._canvas.tag_bind(tag, "<Leave>", lambda _e: self._canvas.configure(cursor=""))
            self._canvas.tag_bind(tag, "<ButtonPress-1>", lambda e, tag=tag: self._press(tag, e))
        self._canvas.bind("<B1-Motion>", self._drag)
        self._canvas.bind("<ButtonRelease-1>", lambda _e: setattr(self, "_grab", None))
        self.bind("<Escape>", lambda _e: self.cancel())
        self.bind("<Return>", lambda _e: self._finish())
        self.update_idletasks()
        self._redraw()
        self.grab_set()
        self.focus_force()
        self.update_idletasks()
        theme.reveal(self)

    # ---- แถบปุ่ม ------------------------------------------------------------

    def _make_bar(self, style: ttk.Style) -> tk.Frame:
        base, bold = (tkfont.Font(root=self, family=theme.FONT, size=11, weight=w) for w in ("normal", "bold"))
        small = tkfont.Font(root=self, family=theme.FONT, size=10)
        self._fonts = base, bold, small  # Tk ไม่ถือ reference ให้
        style.configure("Table.TLabel", font=base)
        style.configure("Table.Dim.TLabel", font=small)
        style.configure("Table.Step.TButton", font=bold, padding=(4, 1), width=3)
        style.configure("Table.TButton", font=base, padding=(12, 4))
        style.configure("Table.Primary.TButton", font=bold, padding=(22, 4))
        edge = tk.Frame(self._canvas, bg=art.GOLD_DIM)
        bar = ttk.Frame(edge, padding=(14, 10))
        bar.pack(padx=1, pady=1)
        ttk.Label(bar, style="Table.Dim.TLabel", justify="center",
                  text=tr("ลากตาราง = ย้าย  ·  ลากมุมขวาล่าง = ย่อ-ขยาย", "Drag the table to move it · drag its corner to resize")
                  ).grid(row=0, column=0, columnspan=2, pady=(0, 6))
        self._values, self._steps = {}, {}
        for column, (name, text, change) in enumerate((("rows", tr("แถว", "Rows"), self._step_rows),
                                                       ("scale", tr("ขนาด", "Size"), self._step_scale))):
            cell = ttk.Frame(bar)
            cell.grid(row=1, column=column, padx=8, pady=2)
            ttk.Label(cell, text=text, style="Table.TLabel").grid(row=0, column=0, padx=(0, 8))
            value = self._values[name] = ttk.Label(cell, style="Table.TLabel", anchor="center", width=6)
            value.grid(row=0, column=2)
            self._steps[name] = [ttk.Button(cell, text=sign, style="Table.Step.TButton",
                                            command=lambda by=by, change=change: change(by))
                                 for sign, by in (("−", -1), ("+", 1))]
            for at, button in zip((1, 3), self._steps[name]):
                button.grid(row=0, column=at)
        self._fold = ttk.Button(bar, style="Table.TButton", command=self._toggle_fold, width=18)
        self._fold.grid(row=2, column=0, sticky="ew", padx=4, pady=(8, 4))
        ttk.Button(bar, text=tr("คืนค่าเดิม", "Reset"), style="Table.TButton", command=self._reset).grid(
            row=2, column=1, sticky="ew", padx=4, pady=(8, 4))
        self._auto = ttk.Button(bar, text=tr("วางตำแหน่งอัตโนมัติ", "Automatic position"), style="Table.TButton",
                                command=self._automatic)
        self._auto.grid(row=3, column=0, columnspan=2, sticky="ew", padx=4, pady=(0, 8))
        ttk.Button(bar, text=tr("บันทึก", "Save"), style="Table.Primary.TButton", command=self._finish).grid(
            row=4, column=0, sticky="ew", padx=4)
        ttk.Button(bar, text=tr("ยกเลิก", "Cancel"), style="Table.TButton", command=self.cancel).grid(
            row=4, column=1, sticky="ew", padx=4)
        return edge

    def _step_rows(self, by: int) -> None:
        self._rows = max(0, min(MAX_ROWS, self._rows + by))
        self._open_rows = self._rows or self._open_rows
        self._redraw()

    def _step_scale(self, by: int) -> None:
        # ขนาดจากการลากเป็นเลขใดก็ได้ ปุ่มพาไปขั้นถัดไปที่ลงตัว
        step = _SCALE_STEP
        scale = (self._scale // step + 1) * step if by > 0 else -(-self._scale // step) * step - step
        self._scale = max(MIN_SCALE, min(MAX_SCALE, scale))
        self._redraw()

    def _toggle_fold(self) -> None:
        self._rows = 0 if self._rows else self._open_rows
        self._redraw()

    def _automatic(self) -> None:
        self._pos = None
        self._redraw()

    def _reset(self) -> None:
        start = TableLayout()
        self._rows = self._open_rows = start.rows
        self._scale, self._pos = start.scale, start.pos
        self._redraw()

    # ---- ตาราง --------------------------------------------------------------

    def _place(self, width: int, height: int) -> tuple[int, int]:
        # ยังไม่ได้วางเอง = ที่ที่โปรแกรมจะเลือกให้ตอนเปิดหน้าต่าง Ritual (วัดจากจอ 1080p)
        k = self._screen[1] / 1080
        return self._overlay.rank_place(width, height, [(307 * k, 267 * k, 632 * k, 527 * k)], self._pos)

    def _redraw(self) -> None:
        c = self._canvas
        c.delete("rank", "grip")
        self._pictures.clear()
        title = tr("แพงสุดก่อน (ตัวอย่าง)", "Most valuable first (example)")
        self._table = x, y, w, h = rank_table.draw(
            c, self._overlay.table_px(self._scale), self._overlay._icon, self._place, self._screen[1],
            self._ranked, title, self._total, self._rows, self._pictures)
        rank_table.grip(c, self._table, not self._rows, "grip")
        # พื้นจับใสไม่ได้ (สีใสคลิกทะลุ) จึงใช้สีพื้นตารางเป็นสามเหลี่ยมใต้เส้น
        c.tag_lower(c.create_polygon(x + w - rank_table.GRIP, y + h - 1, x + w - 1, y + h - 1, x + w - 1, y + h - rank_table.GRIP,
                                     fill=art.VEIL, outline="", tags="grip"), c.find_withtag("grip")[0])
        self._values["rows"].configure(text=str(self._rows) if self._rows else tr("ผลรวม", "Total"))
        self._values["scale"].configure(text=f"{self._scale}%")
        for name, value, low, high in (("rows", self._rows, 0, MAX_ROWS), ("scale", self._scale, MIN_SCALE, MAX_SCALE)):
            for button, end in zip(self._steps[name], (low, high)):
                button.state(["disabled" if value == end else "!disabled"])
        self._fold.configure(text=tr("หดเหลือแค่ผลรวม", "Total only") if self._rows else tr("กางตารางออก", "Show the rows"))
        self._auto.state(["disabled" if self._pos is None else "!disabled"])
        self._put_bar()

    def _put_bar(self) -> None:
        bar = self._canvas.nametowidget(self._canvas.itemcget(self._bar, "window"))
        bar.update_idletasks()
        self._canvas.coords(self._bar, *bar_place(self._table, (bar.winfo_reqwidth(), bar.winfo_reqheight()), self._screen))

    def _press(self, tag: str, event) -> None:
        self._grab = tag, event.x, event.y, self._table, self._scale

    def _drag(self, event) -> None:
        if self._grab is None:
            return
        tag, from_x, from_y, (x, y, w, h), scale = self._grab
        if tag == "grip":
            new = rank_table.dragged_scale(scale, w, event.x - from_x)
            if new != self._scale:
                self._pos = x / self._screen[0], y / self._screen[1]  # มุมซ้ายบนอยู่กับที่ระหว่างย่อ-ขยาย
                self._scale = new
                self._redraw()
            return
        new_x, new_y = rank_table.inside(x + event.x - from_x, y + event.y - from_y, w, h, self._screen)
        self._canvas.move("rank", new_x - self._table[0], new_y - self._table[1])
        self._canvas.move("grip", new_x - self._table[0], new_y - self._table[1])
        self._table = new_x, new_y, w, h
        self._pos = new_x / self._screen[0], new_y / self._screen[1]
        self._auto.state(["!disabled"])
        self._put_bar()

    # ---- จบ -----------------------------------------------------------------

    def _finish(self) -> None:
        self._close(TableLayout(self._rows, self._scale, self._pos))

    def cancel(self) -> None:
        self._close(None)

    def _close(self, layout: TableLayout | None) -> None:
        self.destroy()
        self._on_done(layout)


def open_table_editor(overlay: Overlay, layout: TableLayout, on_done) -> TableEditor:
    """on_done(ที่จัดใหม่) เมื่อบันทึก, on_done(None) เมื่อยกเลิก — หลังหน้าต่างปิดแล้ว."""
    return TableEditor(overlay, layout, on_done)
