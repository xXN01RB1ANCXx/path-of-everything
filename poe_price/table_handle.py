"""ที่จับของตารางอันดับบนเกม: ลากตาราง = ย้าย, ลากมุมขวาล่าง = ย่อ-ขยาย.

overlay ทั้งจอยังคลิกทะลุเหมือนเดิม. ที่จับเป็นหน้าต่างแยกที่แทบมองไม่เห็น ใหญ่เท่าตัวตารางพอดี มีเฉพาะตอนที่ตาราง
โชว์อยู่ จึงรับเมาส์เฉพาะตรงนั้น. ไม่แย่งโฟกัสจากเกม (WS_EX_NOACTIVATE + _keep_game_focus) และไม่ส่งอะไรเข้าเกม.
"""

from __future__ import annotations

import ctypes
import tkinter as tk
from ctypes import wintypes

from . import art, rank_table

MARGIN = 5        # พิกเซลจริง: เผื่อรอบตาราง ให้จับผลึกที่มุมได้
_THRESHOLD = 4    # เมาส์ขยับน้อยกว่านี้ = แค่คลิก ไม่ได้ลาก
_ALPHA = 1 / 255  # มองไม่เห็น แต่ยังรับเมาส์ (0 = Windows ปล่อยเมาส์ผ่าน)

_GWL_EXSTYLE = -20
_WS_EX_TOOLWINDOW = 0x00000080
_WS_EX_NOACTIVATE = 0x08000000
_SW_HIDE = 0
_SWP_NOZORDER = 0x0004    # ไม่ขึ้นมาทับหน้าต่างอื่นของโปรแกรม
_SWP_NOACTIVATE = 0x0010
_SWP_SHOWWINDOW = 0x0040
_GWLP_WNDPROC = -4
_WM_MOUSEACTIVATE = 0x0021
_MA_NOACTIVATE = 3        # รับคลิก แต่ไม่เอาโฟกัส

_user32 = ctypes.WinDLL("user32")  # ชุดของไฟล์นี้เอง ไม่ไปเปลี่ยน argtypes ของไฟล์อื่น
_user32.GetParent.restype = wintypes.HWND
_user32.GetParent.argtypes = [wintypes.HWND]
_user32.GetWindowLongW.restype = wintypes.LONG
_user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
_user32.SetWindowLongW.restype = wintypes.LONG
_user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
_user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
_user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                 wintypes.UINT]
_MESSAGE = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
_WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, *_MESSAGE)
_user32.GetWindowLongPtrW.restype = ctypes.c_void_p
_user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
_user32.SetWindowLongPtrW.restype = ctypes.c_void_p
_user32.SetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, _WNDPROC]
_user32.CallWindowProcW.restype = ctypes.c_ssize_t
_user32.CallWindowProcW.argtypes = [ctypes.c_void_p, *_MESSAGE]

_procs: list = []  # Windows เรียกฟังก์ชันพวกนี้จนหน้าต่างถูกทำลาย จึงห้ามให้ Python เก็บทิ้งก่อน


def _keep_game_focus(hwnd: int) -> None:
    """คลิกหน้าต่างนี้แล้วโฟกัสอยู่ที่เกมเหมือนเดิม.

    WS_EX_NOACTIVATE อย่างเดียวไม่พอ: Tk ตอบ WM_MOUSEACTIVATE เองแล้วสั่งดึงโฟกัสมา จึงต้องตอบแทนก่อนถึง Tk.
    """
    def proc(window, message, wparam, lparam):
        if message == _WM_MOUSEACTIVATE:
            return _MA_NOACTIVATE
        return _user32.CallWindowProcW(tk_proc, window, message, wparam, lparam)

    callback = _WNDPROC(proc)
    _procs.append(callback)
    tk_proc = _user32.GetWindowLongPtrW(hwnd, _GWLP_WNDPROC)  # ต้องรู้ก่อนเปลี่ยน: ข้อความเข้ามาได้ทันที
    _user32.SetWindowLongPtrW(hwnd, _GWLP_WNDPROC, callback)


def covers(box: tuple[int, int, int, int], x: float, y: float) -> bool:
    """จุดนี้อยู่บนที่จับของตาราง box (x, y, กว้าง, สูง) ไหม."""
    return (box[0] - MARGIN <= x < box[0] + box[2] + MARGIN
            and box[1] - MARGIN <= y < box[1] + box[3] + MARGIN)


def on_corner(box: tuple[int, int, int, int], x: float, y: float) -> bool:
    """จุดนี้อยู่ที่มุมขวาล่าง (ย่อ-ขยาย) ไหม."""
    return x >= box[0] + box[2] - rank_table.GRIP and y >= box[1] + box[3] - rank_table.GRIP


class TableHandle:
    def __init__(self, overlay) -> None:
        """สร้างครั้งเดียวตอนเปิดโปรแกรม แล้วซ่อน/โชว์เอา: หน้าต่างที่เพิ่งสร้างกลางเกมอาจแย่งโฟกัส."""
        self._overlay = overlay
        self._box: tuple[int, int, int, int] | None = None  # ตารางที่ที่จับคลุมอยู่ (พิกัดบน overlay), None = ซ่อนอยู่
        self._grab: tuple | None = None  # (ย่อ-ขยายไหม, x เมาส์, y เมาส์, ตารางตอนเริ่ม, ขนาด % ตอนเริ่ม)
        self._moved = False
        win = self.win = tk.Toplevel(overlay.root, bg=art.VEIL)  # ห้าม transient กับ overlay (จะหายตามมัน)
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        win.attributes("-alpha", _ALPHA)
        win.geometry(f"1x1+{overlay.monitor.left}+{overlay.monitor.top}")
        win.bind("<Motion>", self._hover)
        win.bind("<ButtonPress-1>", self._press)
        win.bind("<B1-Motion>", self._drag)
        win.bind("<ButtonRelease-1>", lambda _e: self.drop())
        win.update_idletasks()
        self.hwnd = _user32.GetParent(win.winfo_id()) or win.winfo_id()
        style = _user32.GetWindowLongW(self.hwnd, _GWL_EXSTYLE)
        _user32.SetWindowLongW(self.hwnd, _GWL_EXSTYLE, style | _WS_EX_TOOLWINDOW | _WS_EX_NOACTIVATE)
        _keep_game_focus(self.hwnd)
        _user32.ShowWindow(self.hwnd, _SW_HIDE)

    @property
    def dragging(self) -> bool:
        return self._grab is not None

    def show(self, box: tuple[int, int, int, int]) -> None:
        """วางที่จับทับตาราง box."""
        if box == self._box:
            return
        self._box = box
        m = self._overlay.monitor
        _user32.SetWindowPos(self.hwnd, None, m.left + box[0] - MARGIN, m.top + box[1] - MARGIN,
                             box[2] + 2 * MARGIN, box[3] + 2 * MARGIN, _SWP_NOZORDER | _SWP_NOACTIVATE | _SWP_SHOWWINDOW)

    def hide(self) -> None:
        if self._box is not None:
            self._box = None
            _user32.ShowWindow(self.hwnd, _SW_HIDE)

    def drop(self) -> None:
        """ปล่อยตาราง: ที่วางอยู่ตอนนี้คือที่ใหม่. เรียกซ้ำได้."""
        if self._grab is None:
            return
        self._grab = None
        self._overlay.table_dropped(self._moved)

    def _hover(self, event) -> None:
        if self._box is not None and self._grab is None:
            corner = on_corner(self._box, *self._overlay.local(event.x_root, event.y_root))
            self.win.configure(cursor="size_nw_se" if corner else "fleur")

    def _press(self, event) -> None:
        if self._box is None:
            return
        x, y = self._overlay.local(event.x_root, event.y_root)
        self._grab = on_corner(self._box, x, y), x, y, self._box, self._overlay.table_scale
        self._moved = False
        self._overlay.table_grabbed()

    def _drag(self, event) -> None:
        if self._grab is None:
            return
        corner, from_x, from_y, box, scale = self._grab
        x, y = self._overlay.local(event.x_root, event.y_root)
        dx, dy = x - from_x, y - from_y
        if not self._moved and max(abs(dx), abs(dy)) < _THRESHOLD:
            return
        self._moved = True
        if corner:
            self._overlay.scale_table(rank_table.dragged_scale(scale, box[2], dx), box)
        else:
            self._overlay.place_table(box[0] + dx, box[1] + dy)
