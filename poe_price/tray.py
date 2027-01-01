"""ไอคอนข้างนาฬิกา (system tray) — เห็นไอคอน = โปรแกรมเปิดอยู่.

overlay ซ่อนตัวเองเมื่อไม่มีอะไรจะวาด ผู้ใช้จึงไม่มีทางรู้ว่าโปรแกรมยังทำงานอยู่ไหม.
ใช้ Shell_NotifyIconW ของ Windows ตามปกติ (ctypes ล้วน) มีหน้าต่างซ่อนของตัวเองไว้รับคลิก
"ที่ไอคอนนี้" เท่านั้น ไม่ได้ดักเมาส์ที่อื่น.

callback ถูกเรียกบน thread นี้ — ผู้ใช้ต้องส่งต่อไป Tk thread เอง (ผ่าน queue) เหมือน HotkeyListener.
"""

from __future__ import annotations

import ctypes
import threading
from ctypes import wintypes

_WM_QUIT = 0x0012
_WM_TIMER = 0x0113
_WM_LBUTTONUP = 0x0202
_WM_RBUTTONUP = 0x0205
_WM_TRAY = 0x8001  # WM_APP + 1: Windows ส่งมาเมื่อมีอะไรเกิดกับไอคอน

_NIM_ADD, _NIM_MODIFY, _NIM_DELETE = 0, 1, 2
_NIF_MESSAGE, _NIF_ICON, _NIF_TIP = 1, 2, 4
_RETRY_MS = 3000  # ใส่ไอคอนไม่ได้ (taskbar ยังไม่พร้อม เช่นเพิ่งเปิดเครื่อง) -> ลองใหม่ทุกเท่านี้
_TIP_MAX = 127    # ช่องข้อความของ Windows ยาวได้เท่านี้

_LRESULT = ctypes.c_ssize_t
_WNDPROC = ctypes.WINFUNCTYPE(_LRESULT, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)


class _WNDCLASS(ctypes.Structure):
    _fields_ = [
        ("style", wintypes.UINT), ("lpfnWndProc", _WNDPROC), ("cbClsExtra", ctypes.c_int),
        ("cbWndExtra", ctypes.c_int), ("hInstance", wintypes.HINSTANCE), ("hIcon", wintypes.HANDLE),
        ("hCursor", wintypes.HANDLE), ("hbrBackground", wintypes.HANDLE),
        ("lpszMenuName", wintypes.LPCWSTR), ("lpszClassName", wintypes.LPCWSTR),
    ]


class _NOTIFYICONDATA(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD), ("hWnd", wintypes.HWND), ("uID", wintypes.UINT), ("uFlags", wintypes.UINT),
        ("uCallbackMessage", wintypes.UINT), ("hIcon", wintypes.HANDLE), ("szTip", wintypes.WCHAR * 128),
        ("dwState", wintypes.DWORD), ("dwStateMask", wintypes.DWORD), ("szInfo", wintypes.WCHAR * 256),
        ("uVersion", wintypes.UINT), ("szInfoTitle", wintypes.WCHAR * 64), ("dwInfoFlags", wintypes.DWORD),
        ("guidItem", ctypes.c_byte * 16), ("hBalloonIcon", wintypes.HANDLE),
    ]


# WinDLL ของเราเอง (ไม่ใช่ ctypes.windll ที่ทุกโมดูลใช้ร่วมกัน) ไม่งั้น argtypes ไปทับของโมดูลอื่น
_user32 = ctypes.WinDLL("user32", use_last_error=True)
_shell32 = ctypes.WinDLL("shell32", use_last_error=True)
_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)


def _declare(dll, name: str, restype, *argtypes) -> None:
    fn = getattr(dll, name)
    fn.restype, fn.argtypes = restype, argtypes


_declare(_kernel32, "GetModuleHandleW", wintypes.HMODULE, wintypes.LPCWSTR)
_declare(_kernel32, "GetCurrentThreadId", wintypes.DWORD)
_declare(_shell32, "Shell_NotifyIconW", wintypes.BOOL, wintypes.DWORD, ctypes.POINTER(_NOTIFYICONDATA))
_declare(_user32, "RegisterClassW", wintypes.ATOM, ctypes.POINTER(_WNDCLASS))
_declare(_user32, "UnregisterClassW", wintypes.BOOL, wintypes.LPCWSTR, wintypes.HINSTANCE)
_declare(_user32, "CreateWindowExW", wintypes.HWND, wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR,
         wintypes.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.HWND,
         wintypes.HMENU, wintypes.HINSTANCE, wintypes.LPVOID)
_declare(_user32, "DestroyWindow", wintypes.BOOL, wintypes.HWND)
_declare(_user32, "DefWindowProcW", _LRESULT, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
_declare(_user32, "RegisterWindowMessageW", wintypes.UINT, wintypes.LPCWSTR)
_declare(_user32, "LoadImageW", wintypes.HANDLE, wintypes.HINSTANCE, wintypes.LPCWSTR, wintypes.UINT,
         ctypes.c_int, ctypes.c_int, wintypes.UINT)
_declare(_user32, "DestroyIcon", wintypes.BOOL, wintypes.HANDLE)
_declare(_user32, "GetSystemMetrics", ctypes.c_int, ctypes.c_int)
_declare(_user32, "SetTimer", ctypes.c_size_t, wintypes.HWND, ctypes.c_size_t, wintypes.UINT, wintypes.LPVOID)
_declare(_user32, "KillTimer", wintypes.BOOL, wintypes.HWND, ctypes.c_size_t)
_declare(_user32, "GetMessageW", ctypes.c_int, ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT)
_declare(_user32, "DispatchMessageW", _LRESULT, ctypes.POINTER(wintypes.MSG))
_declare(_user32, "PostThreadMessageW", wintypes.BOOL, wintypes.DWORD, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
_declare(_user32, "PostMessageW", wintypes.BOOL, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
_declare(_user32, "CreatePopupMenu", wintypes.HMENU)
_declare(_user32, "AppendMenuW", wintypes.BOOL, wintypes.HMENU, wintypes.UINT, ctypes.c_size_t, wintypes.LPCWSTR)
_declare(_user32, "SetMenuDefaultItem", wintypes.BOOL, wintypes.HMENU, wintypes.UINT, wintypes.UINT)
_declare(_user32, "TrackPopupMenu", ctypes.c_int, wintypes.HMENU, wintypes.UINT, ctypes.c_int, ctypes.c_int,
         ctypes.c_int, wintypes.HWND, wintypes.LPVOID)
_declare(_user32, "DestroyMenu", wintypes.BOOL, wintypes.HMENU)
_declare(_user32, "GetCursorPos", wintypes.BOOL, ctypes.POINTER(wintypes.POINT))
_declare(_user32, "SetForegroundWindow", wintypes.BOOL, wintypes.HWND)


class TrayIcon(threading.Thread):
    """ไอคอนข้างนาฬิกา. คลิกซ้าย = เมนูรายการแรก, คลิกขวา = เมนู.
    ใส่ไอคอนไม่ได้ = โปรแกรมใช้ต่อได้ปกติ แค่ไม่มีไอคอน."""

    def __init__(self, icon_file: str, tip: str, menu: list[tuple[str, callable]]) -> None:
        super().__init__(daemon=True)
        self._icon_file = icon_file
        self._tip = tip[:_TIP_MAX]
        self._menu = menu
        self._thread_id = 0
        self._ready = threading.Event()
        self._hwnd = None
        self._data: _NOTIFYICONDATA | None = None
        self._taskbar_created = 0
        self.shown = False

    def wait_ready(self, timeout: float = 2.0) -> bool:
        return self._ready.wait(timeout)

    def run(self) -> None:
        self._thread_id = _kernel32.GetCurrentThreadId()
        try:
            self._loop()
        except Exception as exc:
            print(f"[tray] {exc!r}")
        finally:
            self._ready.set()

    def _loop(self) -> None:
        instance = _kernel32.GetModuleHandleW(None)
        proc = _WNDPROC(self._on_message)  # ต้องถือไว้ตลอดอายุหน้าต่าง
        name = f"RitualPriceOverlay_Tray_{id(self)}"
        window_class = _WNDCLASS(lpfnWndProc=proc, hInstance=instance, lpszClassName=name)
        if not _user32.RegisterClassW(ctypes.byref(window_class)):
            raise ctypes.WinError(ctypes.get_last_error())
        # Explorer ค้าง/เปิดใหม่ = ไอคอนทุกโปรแกรมหาย แล้ว Windows ประกาศข้อความนี้ให้ใส่ใหม่.
        # ประกาศถึงเฉพาะหน้าต่างปกติ จึงใช้ message-only window ไม่ได้
        self._taskbar_created = _user32.RegisterWindowMessageW("TaskbarCreated")
        self._hwnd = _user32.CreateWindowExW(0, name, None, 0, 0, 0, 0, 0, None, None, instance, None)
        if not self._hwnd:
            raise ctypes.WinError(ctypes.get_last_error())
        icon = _user32.LoadImageW(None, self._icon_file, 1, _user32.GetSystemMetrics(49),
                                  _user32.GetSystemMetrics(50), 0x10)  # ไฟล์ .ico ขนาดไอคอนเล็กของจอนี้
        try:
            if not icon:
                raise ctypes.WinError(ctypes.get_last_error())
            self._data = _NOTIFYICONDATA(
                cbSize=ctypes.sizeof(_NOTIFYICONDATA), hWnd=self._hwnd, uID=1,
                uFlags=_NIF_MESSAGE | _NIF_ICON | _NIF_TIP, uCallbackMessage=_WM_TRAY, hIcon=icon, szTip=self._tip)
            self._show()
            self._ready.set()
            msg = wintypes.MSG()
            while _user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                _user32.DispatchMessageW(ctypes.byref(msg))
        finally:
            if self._data is not None:
                _shell32.Shell_NotifyIconW(_NIM_DELETE, ctypes.byref(self._data))
                self.shown = False
            _user32.DestroyWindow(self._hwnd)
            _user32.UnregisterClassW(name, instance)
            if icon:
                _user32.DestroyIcon(icon)

    def relabel(self, tip: str, menu: list[tuple[str, callable]]) -> None:
        """เปลี่ยนข้อความ/เมนู (สลับภาษา). เรียกจาก Tk thread ได้."""
        self._tip, self._menu = tip[:_TIP_MAX], menu
        if self._data is not None:
            self._data.szTip = self._tip
            _shell32.Shell_NotifyIconW(_NIM_MODIFY, ctypes.byref(self._data))

    def _show(self) -> None:
        self.shown = bool(_shell32.Shell_NotifyIconW(_NIM_ADD, ctypes.byref(self._data)))
        if self.shown:
            _user32.KillTimer(self._hwnd, 1)
        else:
            _user32.SetTimer(self._hwnd, 1, _RETRY_MS, None)

    def _on_message(self, hwnd, message, wparam, lparam):
        try:
            if message == _WM_TRAY:
                if lparam == _WM_LBUTTONUP:
                    self._menu[0][1]()
                elif lparam == _WM_RBUTTONUP:
                    self._open_menu()
                return 0
            if self._data is not None and (message == self._taskbar_created or message == _WM_TIMER):
                self._show()
                return 0
        except Exception as exc:
            print(f"[tray] {exc!r}")
        return _user32.DefWindowProcW(hwnd, message, wparam, lparam)

    def _open_menu(self) -> None:
        menu, items = _user32.CreatePopupMenu(), self._menu
        try:
            for i, (label, _) in enumerate(items, start=1):
                _user32.AppendMenuW(menu, 0, i, label)
            _user32.SetMenuDefaultItem(menu, 1, 0)  # ตัวหนา = สิ่งที่คลิกซ้ายทำ
            pos = wintypes.POINT()
            _user32.GetCursorPos(ctypes.byref(pos))
            _user32.SetForegroundWindow(self._hwnd)  # ไม่งั้นคลิกที่อื่นแล้วเมนูไม่ปิด
            chosen = _user32.TrackPopupMenu(menu, 0x0100 | 0x0002, pos.x, pos.y, 0, self._hwnd, None)
            _user32.PostMessageW(self._hwnd, 0, 0, 0)
        finally:
            _user32.DestroyMenu(menu)
        if chosen:
            items[chosen - 1][1]()

    def stop(self) -> None:
        """เอาไอคอนออก แล้วจบ thread (เรียกซ้ำได้). ไม่เอาออกเอง ไอคอนจะค้างหลอกว่ายังเปิดอยู่."""
        if not self.is_alive():
            return
        self._ready.wait(timeout=2.0)
        _user32.PostThreadMessageW(self._thread_id, _WM_QUIT, 0, 0)
        self.join(timeout=1.5)
