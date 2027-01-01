"""สถานะ clipboard + ตำแหน่งเมาส์ (Windows, ctypes) — อ่านอย่างเดียว.

โหมด Ctrl+C: ผู้เล่นกด Ctrl+C บนไอเทมในเกมเอง แล้วโปรแกรมเห็นว่า clipboard เปลี่ยน
จึงอ่านข้อความมาตีราคา. โปรแกรม **ไม่ส่งปุ่ม / ไม่จำลอง Ctrl+C / ไม่เขียนอะไรลง clipboard**.

- clipboard_sequence(): เลขที่ Windows เพิ่มทุกครั้งที่ clipboard เปลี่ยน — ไม่ต้องเปิด clipboard
  จึงเช็คบ่อย ๆ ได้โดยไม่กวนโปรแกรมอื่น. ตัวข้อความอ่านด้วย Tk (root.clipboard_get) บน Tk thread
- cursor_pos(): ตำแหน่งเมาส์ ไว้วางป้ายราคาข้างไอเทม
- pressed(vk): ปุ่มนี้เพิ่งถูกกดไหม — ใช้เฉพาะคลิกซ้ายกับ Esc ตอนมีป้ายราคาอยู่บนจอ เพื่อเก็บป้ายเก่า
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes

_user32 = ctypes.windll.user32
_user32.GetClipboardSequenceNumber.restype = wintypes.DWORD
_user32.GetClipboardSequenceNumber.argtypes = []


class _POINT(ctypes.Structure):
    _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]


_user32.GetCursorPos.argtypes = [ctypes.POINTER(_POINT)]
_user32.GetCursorPos.restype = wintypes.BOOL


def clipboard_sequence() -> int:
    return int(_user32.GetClipboardSequenceNumber())


def cursor_pos() -> tuple[int, int]:
    pt = _POINT()
    if not _user32.GetCursorPos(ctypes.byref(pt)):
        return (0, 0)
    return (pt.x, pt.y)


VK_LBUTTON = 0x01
VK_ESCAPE = 0x1B

_user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
_user32.GetAsyncKeyState.restype = ctypes.c_short


def pressed(vk: int) -> bool:
    """กดอยู่ หรือถูกกดไปแล้วตั้งแต่ถามครั้งก่อน. แค่ถามสถานะ ไม่ใช่ hook และไม่ส่งปุ่ม."""
    return bool(_user32.GetAsyncKeyState(vk) & 0x8001)
