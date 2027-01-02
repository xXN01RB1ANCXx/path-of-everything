"""ทดสอบการลากตารางอันดับบนเกม: ย้าย ย่อ-ขยาย บันทึก และคลิกที่ไม่ได้ลาก (offline ไม่แตะเมาส์จริง)."""

import ctypes
import tkinter as tk
import unittest
from ctypes import wintypes
from types import SimpleNamespace
from unittest import mock

from poe_price import rank_table, table_handle
from poe_price.app import App
from poe_price.capture import Monitor
from poe_price.config import MAX_SCALE, AppConfig, TableLayout
from poe_price.overlay import Overlay
from poe_price.ranking import rank_rows, total_price
from poe_price.table_editor import sample_rows
from poe_price.table_handle import MARGIN, TableHandle

SCREEN = (1920, 1080)
STASH = (16.0, 126.0, 632.0, 632.0)


class HandleCase(unittest.TestCase):
    monitor = Monitor(0, 0, *SCREEN)

    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        self.root.withdraw()
        self.addCleanup(self.root.destroy)
        o = self.overlay = Overlay.__new__(Overlay)  # ข้าม __init__ (เปิดหน้าต่างเต็มจอ)
        o.monitor, o._text_scale, o._icon = self.monitor, 1.0, lambda unit, height: None
        o.root, o._pictures, o.canvas, o._set_visible = self.root, [], tk.Canvas(self.root), mock.Mock()
        self.handle = o._handle = TableHandle(o)  # 1x1 พิกเซล แล้วซ่อนทันที
        # ทดสอบบนเครื่องที่อาจกำลังเล่นเกมอยู่: หน้าต่างจริงแต่ไม่โชว์ จึงไม่รับเมาส์ของใคร
        for name in ("SetWindowPos", "ShowWindow"):
            patcher = mock.patch.object(table_handle._user32, name)
            setattr(self, name, patcher.start())
            self.addCleanup(patcher.stop)
        self.grabs, self.drops = [], []
        o.on_table_grab, o.on_table_drop = lambda: self.grabs.append(1), self.drops.append

    def draw(self, layout=TableLayout()):
        ranked = rank_rows(sample_rows(), "divine")
        self.overlay.set_table(layout)
        self.overlay.draw_ranking(ranked, [STASH], "title", total_price(ranked, "divine"))
        return self.overlay._rank_box

    def mouse(self, x, y):
        return SimpleNamespace(x_root=x + self.monitor.left, y_root=y + self.monitor.top)

    def drag(self, x, y, *moves, release=True):
        self.handle._press(self.mouse(x, y))
        for dx, dy in moves:
            self.handle._drag(self.mouse(x + dx, y + dy))
        if release:
            self.handle.drop()

    def drawn_at(self):
        """มุมซ้ายบนของพื้นตารางที่อยู่บน canvas จริง."""
        c = self.overlay.canvas
        plate = next(i for i in c.find_withtag("rank") if c.type(i) == "rectangle")
        return tuple(round(v) for v in c.coords(plate)[:2])


class DragTests(HandleCase):
    def test_handle_covers_only_the_table(self):
        x, y, w, h = self.draw()
        self.assertEqual(self.SetWindowPos.call_args.args[2:6], (x - MARGIN, y - MARGIN, w + 2 * MARGIN, h + 2 * MARGIN))
        self.assertTrue(self.overlay.on_table(x, y))
        self.assertTrue(self.overlay.on_table(x + w + 3, y + h + 3))  # ผลึกที่มุม
        self.assertFalse(self.overlay.on_table(x - 20, y))

    def test_window_never_takes_focus_but_takes_the_mouse(self):
        style = table_handle._user32.GetWindowLongW(self.handle.hwnd, -20)
        self.assertTrue(style & 0x08000000)   # WS_EX_NOACTIVATE
        self.assertFalse(style & 0x00000020)  # WS_EX_TRANSPARENT
        alpha = ctypes.c_ubyte()
        get = ctypes.WinDLL("user32").GetLayeredWindowAttributes
        get.argtypes = [wintypes.HWND, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
        self.assertTrue(get(self.handle.hwnd, None, ctypes.byref(alpha), None))
        self.assertEqual(alpha.value, 1)      # 0 = เมาส์ทะลุ

    def test_click_leaves_the_focus_where_it_was(self):
        send = ctypes.WinDLL("user32").SendMessageW
        send.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
        down = 1 | 0x0201 << 16  # HTCLIENT, WM_LBUTTONDOWN
        for window in (self.handle.hwnd, self.handle.win.winfo_id()):  # Windows ถามหน้าต่างลูกก่อน
            self.assertEqual(send(window, 0x0021, self.handle.hwnd, down), 3)  # WM_MOUSEACTIVATE -> MA_NOACTIVATE

    def test_moving(self):
        x, y, w, h = self.draw()
        self.drag(x + 100, y + 50, (100, 20), (300, 40))
        self.assertEqual(self.overlay._rank_box, (x + 300, y + 40, w, h))
        self.assertEqual(self.drawn_at(), (x + 300, y + 40))
        self.assertEqual(self.overlay._rank_span, (x + 300, x + 300 + w))
        self.assertEqual(self.drops, [TableLayout(12, 100, ((x + 300) / 1920, (y + 40) / 1080))])
        self.assertEqual(self.draw(self.drops[0]), (x + 300, y + 40, w, h))  # F7 ครั้งหน้าอยู่ที่เดิม

    def test_moving_never_leaves_the_screen(self):
        x, y, w, h = self.draw()
        self.drag(x + 100, y + 50, (5000, 5000))
        self.assertEqual(self.overlay._rank_box[:2], (1920 - w - rank_table.EDGE, 1080 - h - rank_table.EDGE))

    def test_resizing_keeps_the_top_left_corner(self):
        x, y, w, h = self.draw(TableLayout(5))
        self.drag(x + w - 4, y + h - 4, (30, 0), (143, 0))
        nx, ny, nw, _ = self.overlay._rank_box
        self.assertEqual((nx, ny, nw), (x, y, w * 1.5))
        self.assertEqual(self.drops, [TableLayout(5, 150, (x / 1920, y / 1080))])
        self.drag(x + nw - 4, ny + self.overlay._rank_box[3] - 4, (5000, 0))
        self.assertEqual(self.drops[-1].scale, MAX_SCALE)

    def test_total_only_table_can_be_moved_and_resized(self):
        x, y, w, h = self.draw(TableLayout(0))
        self.drag(x + 20, y + 10, (40, 200))
        x, y, w, h = self.overlay._rank_box
        self.drag(x + w - 4, y + h - 4, (143, 0))
        self.assertEqual((self.drops[-1].rows, self.drops[-1].scale), (0, 150))

    def test_click_without_moving_changes_nothing(self):
        x, y, w, h = self.draw()
        self.drag(x + 100, y + 50, (2, 1))
        self.assertEqual((self.overlay._rank_box, self.grabs, self.drops), ((x, y, w, h), [1], [None]))

    def test_table_removed_while_dragging_stays_where_it_was(self):
        x, y, *_ = self.draw()
        self.drag(x + 100, y + 50, (60, 0), release=False)
        self.assertTrue(self.overlay.on_table(0, 0))  # ระหว่างลาก เมาส์อยู่นอกตารางได้
        self.overlay.clear()
        self.assertEqual(self.drops, [TableLayout(12, 100, ((x + 60) / 1920, y / 1080))])
        self.handle._drag(self.mouse(500, 500))  # ยังกดเมาส์ค้างอยู่
        self.handle.drop()
        self.assertEqual(len(self.drops), 1)
        self.assertFalse(self.overlay.on_table(x + 100, y + 50))

    def test_no_handle_without_a_table(self):
        self.draw()
        for remove in (self.overlay.clear, lambda: self.overlay.render([]), lambda: self.overlay.hold_table(True)):
            self.overlay.hold_table(False)
            self.draw()
            self.ShowWindow.reset_mock()
            remove()
            self.ShowWindow.assert_called_once_with(self.handle.hwnd, 0)

    def test_handle_hides_with_the_table_for_the_game_tooltip(self):
        box = self.draw()
        self.overlay.make_way(True, True)
        self.assertIsNone(self.handle._box)
        self.overlay.make_way(True, False)
        self.assertEqual(self.handle._box, box)

    def test_cursor_shows_what_a_drag_will_do(self):
        x, y, w, h = self.draw()
        self.handle._hover(self.mouse(x + 10, y + 10))
        self.assertEqual(str(self.handle.win.cget("cursor")), "fleur")
        self.handle._hover(self.mouse(x + w - 3, y + h - 3))
        self.assertEqual(str(self.handle.win.cget("cursor")), "size_nw_se")


class SecondScreenTests(HandleCase):
    monitor = Monitor(-1920, 200, *SCREEN)

    def test_moving(self):
        x, y, w, h = self.draw()
        self.assertEqual(self.SetWindowPos.call_args.args[2:4], (x - 1920 - MARGIN, y + 200 - MARGIN))
        self.drag(x + 100, y + 50, (-50, 30))
        self.assertEqual(self.overlay._rank_box, (x - 50, y + 30, w, h))


class AppTests(unittest.TestCase):
    def app(self, rows=()):
        app = App.__new__(App)
        app.config, app.overlay = AppConfig(auto_hide=20), mock.Mock()
        app._icon_rows, app._watching, app._hide_timer = rows, True, None
        app._save_config, app._hide_after, app._status = mock.Mock(), mock.Mock(), mock.Mock()
        return app

    def test_new_place_is_saved_and_the_countdown_starts_again(self):
        app, layout = self.app(), TableLayout(12, 130, (0.4, 0.1))
        app._table_dropped(layout)
        self.assertEqual(app.config.table, layout)
        app._save_config.assert_called_once()
        app._hide_after.assert_called_once_with(20)
        self.assertFalse(app._watching)  # การกดที่ใช้ลากไม่นับเป็นคลิกในเกม

    def test_plain_click_saves_nothing(self):
        app = self.app()
        app._table_dropped(None)
        app._save_config.assert_not_called()
        app._status.assert_not_called()
        app._hide_after.assert_called_once_with(20)

    def test_hiding_while_dragging_saves_but_starts_no_countdown(self):
        app, layout = self.app(), TableLayout(pos=(0.4, 0.1))
        app.overlay.clear.side_effect = lambda: app._table_dropped(layout)
        app._hide_all()
        self.assertEqual(app.config.table, layout)
        app._hide_after.assert_not_called()


if __name__ == "__main__":
    unittest.main()
