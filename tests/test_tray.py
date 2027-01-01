"""เทสต์ไอคอนข้างนาฬิกา — ใช้หน้าต่างซ่อนจริง แต่แทนคำสั่งใส่ไอคอนด้วยของปลอม (ไม่มีไอคอนโผล่ตอนเทสต์)."""

import struct
import unittest
from unittest import mock

from poe_price import __version__, app, tray
from poe_price.overlay import app_icon_file


class TrayTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.add_works = [True]
        patch = mock.patch.object(tray, "_shell32", mock.Mock(Shell_NotifyIconW=self.notify))
        patch.start()
        self.addCleanup(patch.stop)
        self.clicked = []

    def notify(self, message, _data):
        self.calls.append(message)
        return self.add_works.pop(0) if message == tray._NIM_ADD and len(self.add_works) > 1 else self.add_works[0]

    def start(self, icon_file=None):
        icon = tray.TrayIcon(icon_file or app_icon_file(), "tip", [
            ("settings", lambda: self.clicked.append("settings")), ("quit", lambda: self.clicked.append("quit"))])
        icon.start()
        self.addCleanup(icon.stop)
        self.assertTrue(icon.wait_ready())
        return icon

    def send(self, icon, message, lparam=0):
        """ส่งข้อความเข้าหน้าต่างซ่อน แล้วรอจนถูกจัดการเสร็จ."""
        import ctypes
        from ctypes import wintypes

        send = ctypes.WinDLL("user32").SendMessageW
        send.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
        send(icon._hwnd, message, 1, lparam)

    def test_icon_is_removed_on_stop(self):
        icon = self.start()
        self.assertTrue(icon.shown)
        icon.stop()
        icon.stop()  # เรียกซ้ำได้
        self.assertFalse(icon.is_alive())
        self.assertEqual(self.calls, [tray._NIM_ADD, tray._NIM_DELETE])

    def test_left_click_runs_first_item_right_click_opens_menu(self):
        icon = self.start()
        self.send(icon, tray._WM_TRAY, tray._WM_LBUTTONUP)
        self.assertEqual(self.clicked, ["settings"])
        with mock.patch.object(icon, "_open_menu") as menu:
            self.send(icon, tray._WM_TRAY, tray._WM_RBUTTONUP)
            self.send(icon, tray._WM_TRAY, 0x0200)  # แค่เลื่อนเมาส์ผ่าน
        menu.assert_called_once()
        self.assertEqual(self.clicked, ["settings"])

    def test_icon_comes_back_after_explorer_restarts(self):
        icon = self.start()
        self.send(icon, icon._taskbar_created)
        self.assertEqual(self.calls, [tray._NIM_ADD, tray._NIM_ADD])

    def test_retries_when_taskbar_is_not_ready(self):
        self.add_works = [False, True]
        icon = self.start()
        self.assertFalse(icon.shown)
        self.send(icon, tray._WM_TIMER)
        self.assertTrue(icon.shown)

    def test_missing_icon_file_does_not_hang_or_crash(self):
        icon = self.start("no-such-file.ico")
        icon.join(timeout=2)
        self.assertFalse(icon.is_alive())
        self.assertFalse(icon.shown)
        icon.stop()


class AppTrayTests(unittest.TestCase):
    def make_app(self):
        a = app.App.__new__(app.App)
        a.queue = mock.Mock()
        return a

    def test_menu_goes_through_the_queue(self):
        a = self.make_app()
        icon = a._make_tray()
        for _, action in icon._menu:
            action()
        self.assertEqual([c.args[0][0] for c in a.queue.put.call_args_list], ["settings", "language", "quit"])
        self.assertEqual(icon._tip, f"Path Of Everything v{__version__}")

    def test_icon_is_removed_even_if_the_app_crashes(self):
        a = self.make_app()
        icon = mock.Mock()
        with mock.patch.object(a, "_make_tray", return_value=icon), \
                mock.patch.object(a, "_run", side_effect=RuntimeError), self.assertRaises(RuntimeError):
            a.run()
        icon.stop.assert_called_once()


class IconFileTests(unittest.TestCase):
    def test_has_the_sizes_windows_asks_for(self):
        with open(app_icon_file(), "rb") as f:
            data = f.read()
        _, kind, count = struct.unpack_from("<HHH", data)
        sizes = {data[6 + 16 * i] or 256 for i in range(count)}
        self.assertEqual(kind, 1)
        self.assertLessEqual({16, 20, 24, 32, 48, 256}, sizes)


if __name__ == "__main__":
    unittest.main()
