"""ทดสอบตารางอันดับ/ผลรวมที่ผู้ใช้จัดเองได้: ค่าที่จำไว้ ตำแหน่ง ขนาด จำนวนแถว และหน้าจัดตาราง (offline)."""

import json
import os
import tempfile
import tkinter as tk
import unittest
from types import SimpleNamespace
from unittest import mock

from poe_price import rank_table
from poe_price.app import App
from poe_price.capture import Monitor
from poe_price.config import MAX_ROWS, MAX_SCALE, MIN_SCALE, AppConfig, TableLayout
from poe_price.overlay import Overlay
from poe_price.ranking import rank_rows, total_price
from poe_price.table_editor import TableEditor, bar_place, sample_rows

SCREEN = (1920, 1080)
STASH = (16.0, 126.0, 632.0, 632.0)


def make_overlay(monitor=Monitor(0, 0, *SCREEN), text_scale=1.0):
    overlay = Overlay.__new__(Overlay)  # ข้าม __init__ (เปิดหน้าต่างจริง)
    overlay.monitor, overlay._text_scale = monitor, text_scale
    overlay._icon = lambda unit, height: None
    return overlay


class ConfigTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "config.json")

    def load(self, **data):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return AppConfig.load(self.path).table

    def test_round_trip(self):
        AppConfig(table_rows=0, table_scale=130, table_pos=(0.25, 0.5)).save(self.path)
        self.assertEqual(AppConfig.load(self.path).table, TableLayout(0, 130, (0.25, 0.5)))

    def test_settings_of_an_older_version_give_the_old_table(self):
        self.assertEqual(self.load(league="Standard"), TableLayout(12, 100, None))

    def test_values_out_of_range_are_limited(self):
        self.assertEqual(self.load(table_rows=999, table_scale=9999), TableLayout(MAX_ROWS, MAX_SCALE, None))
        self.assertEqual(self.load(table_rows=-3, table_scale=1), TableLayout(0, MIN_SCALE, None))
        self.assertEqual(self.load(table_rows="x", table_scale=None), TableLayout())

    def test_bad_position_is_automatic(self):
        for bad in ([0.5], [0.5, 1.2], [-0.1, 0], ["a", 0], [float("nan"), 0], "ab", 5):
            self.assertIsNone(self.load(table_pos=bad).pos, bad)


class PlaceTests(unittest.TestCase):
    def test_chosen_place_wins_over_the_grids(self):
        self.assertEqual(make_overlay().rank_place(286, 400, [STASH], (0.1, 0.25)), (192, 270))

    def test_same_part_of_a_bigger_screen(self):
        overlay = make_overlay(Monitor(-3840, 0, 3840, 2160))  # พิกัดนับจากมุมจอนั้นเอง
        self.assertEqual(overlay.rank_place(572, 800, [STASH], (0.1, 0.25)), (384, 540))

    def test_table_that_grew_stays_on_the_screen(self):
        x, y = make_overlay().rank_place(600, 900, [STASH], (0.95, 0.95))
        self.assertEqual((x + 600, y + 900), (SCREEN[0] - rank_table.EDGE, SCREEN[1] - rank_table.EDGE))

    def test_row_count(self):
        self.assertEqual(rank_table.row_count(12, 30, True, 30), 12)
        self.assertEqual(rank_table.row_count(20, 30, True, 14.9), 14)  # จอรับไหวแค่นี้
        self.assertEqual(rank_table.row_count(12, 3, True, 30), 3)
        self.assertEqual(rank_table.row_count(0, 5, True, 30), 0)
        self.assertEqual(rank_table.row_count(0, 1, False, 30), 1)  # ไม่มีผลรวม = ต้องเหลือแถวให้ดู

    def test_dragging_the_corner(self):
        dragged_scale = rank_table.dragged_scale
        self.assertEqual(dragged_scale(100, 286, 0), 100)
        self.assertEqual(dragged_scale(100, 286, 143), 150)
        self.assertEqual(dragged_scale(150, 429, -143), 100)
        self.assertEqual((dragged_scale(100, 286, 5000), dragged_scale(100, 286, -5000)), (MAX_SCALE, MIN_SCALE))

    def test_buttons_never_cover_the_table_or_leave_the_screen(self):
        bar = (410, 200)
        for table in ((690, 130, 286, 446), (8, 8, 286, 446), (1626, 626, 286, 446), (1566, 790, 346, 32), (700, 8, 572, 1064)):
            x, y = bar_place(table, bar, SCREEN)
            self.assertTrue(0 <= x <= SCREEN[0] - bar[0] and 0 <= y <= SCREEN[1] - bar[1], table)
            apart = (x >= table[0] + table[2] or x + bar[0] <= table[0]
                     or y >= table[1] + table[3] or y + bar[1] <= table[1])
            self.assertTrue(apart, table)


class WindowCase(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        self.root.withdraw()
        self.addCleanup(self.root.destroy)
        self.overlay = make_overlay()
        self.overlay.root, self.overlay._pictures = self.root, []
        self.overlay.canvas = tk.Canvas(self.root)
        self.overlay._set_visible = mock.Mock()


class DrawTests(WindowCase):
    def texts(self, layout, rows=None, total=True):
        ranked = rank_rows(sample_rows() if rows is None else rows, "divine")
        canvas = self.overlay.canvas
        canvas.delete("all")
        self.overlay.set_table(layout)
        self.overlay.draw_ranking(ranked, [STASH], "title", total_price(ranked, "divine") if total else None)
        return [canvas.itemcget(i, "text") for i in canvas.find_all() if canvas.type(i) == "text"]

    def test_total_is_the_same_for_any_number_of_rows(self):
        seen = {rows: self.texts(TableLayout(rows)) for rows in (0, 5, 12, 20)}
        want = total_price(rank_rows(sample_rows(), "divine"), "divine")[0]
        for rows, texts in seen.items():
            self.assertIn(want, texts)
            self.assertIn("ผลรวมทั้งหมด (24 ช่อง)", texts)
            self.assertEqual(sum(t.isdigit() and 1 <= int(t) <= 24 for t in texts) >= rows, True)
        self.assertEqual(len(seen[0]), 2)  # ผลรวมอย่างเดียว = ชื่อแถวกับตัวเลข
        self.assertIn("อีก 19 ชิ้นที่ถูกกว่า", seen[5])

    def test_one_priced_item_still_shows_in_total_only_mode(self):
        self.assertIn("Hinekora's Lock", self.texts(TableLayout(0), sample_rows()[:1], total=False))

    def test_size_and_span_follow_the_layout(self):
        self.texts(TableLayout(12, 100))
        left, right = self.overlay._rank_span
        self.assertEqual(right - left, rank_table.WIDTH)
        self.texts(TableLayout(12, 150, (0.5, 0.1)))
        self.assertEqual(self.overlay._rank_span, (960, 960 + rank_table.WIDTH * 1.5))

    def test_nothing_is_drawn_while_the_editor_is_open(self):
        self.texts(TableLayout())
        self.overlay.hold_table(True)
        self.assertEqual(len(self.overlay.canvas.find_withtag("rank")), 0)
        self.assertIsNone(self.overlay._rank_span)
        self.assertEqual(self.texts(TableLayout()), [])
        self.overlay.hold_table(False)
        self.assertTrue(self.texts(TableLayout()))


class EditorTests(WindowCase):
    def editor(self, layout=TableLayout()):
        self.done = []
        with mock.patch("poe_price.theme.reveal"), mock.patch.object(tk.Misc, "grab_set"), \
                mock.patch.object(tk.Misc, "focus_force"):  # มองไม่เห็นและไม่แย่งแป้นพิมพ์จากเครื่องที่รันเทสต์
            editor = TableEditor(self.overlay, layout, self.done.append)
        return editor

    def drag(self, editor, tag, dx, dy):
        x, y, w, h = editor._table
        editor._press(tag, SimpleNamespace(x=x + w - 5, y=y + h - 5))
        editor._drag(SimpleNamespace(x=x + w - 5 + dx, y=y + h - 5 + dy))
        editor._grab = None

    def test_move_resize_rows_and_save(self):
        editor = self.editor()
        x, y = editor._table[:2]
        self.drag(editor, "rank", -200, 100)
        self.assertEqual(editor._table[:2], (x - 200, y + 100))
        self.drag(editor, "grip", 143, 0)
        self.assertEqual((editor._scale, editor._table[:2]), (150, (x - 200, y + 100)))
        editor._step_rows(-1)
        editor._finish()
        self.assertEqual(self.done, [TableLayout(11, 150, ((x - 200) / 1920, (y + 100) / 1080))])

    def test_size_buttons_go_to_round_steps(self):
        editor = self.editor(TableLayout(scale=121))
        editor._step_scale(1)
        self.assertEqual(editor._scale, 130)
        editor._scale = 121
        editor._step_scale(-1)
        self.assertEqual(editor._scale, 120)
        for _ in range(20):
            editor._step_scale(1)
        self.assertEqual(editor._scale, MAX_SCALE)

    def test_fold_and_unfold_keep_the_rows(self):
        editor = self.editor(TableLayout(rows=7))
        editor._toggle_fold()
        self.assertEqual(editor._rows, 0)
        editor._toggle_fold()
        self.assertEqual(editor._rows, 7)
        folded = self.editor(TableLayout(rows=0))
        folded._toggle_fold()
        self.assertEqual(folded._rows, 12)

    def test_reset_and_automatic_place(self):
        editor = self.editor(TableLayout(3, 180, (0.5, 0.5)))
        editor._automatic()
        self.assertEqual((editor._rows, editor._scale, editor._pos), (3, 180, None))
        editor._reset()
        editor._finish()
        self.assertEqual(self.done, [TableLayout()])

    def test_cancel_gives_nothing(self):
        editor = self.editor()
        editor._step_rows(1)
        editor.cancel()
        self.assertEqual(self.done, [None])


class AppTests(unittest.TestCase):
    def app(self):
        app = App.__new__(App)
        app.config, app.overlay = AppConfig(), mock.Mock()
        app._table_win, app._settings_win = object(), mock.Mock()
        app._save_config, app._redraw = mock.Mock(), mock.Mock()
        return app

    def test_save_is_kept_and_used_at_once(self):
        app, layout = self.app(), TableLayout(0, 120, (0.1, 0.2))
        app._table_done(layout)
        self.assertEqual(app.config.table, layout)
        app._save_config.assert_called_once()
        app.overlay.set_table.assert_called_once_with(layout)
        app.overlay.hold_table.assert_called_once_with(False)
        app._redraw.assert_called_once()
        app._settings_win.deiconify.assert_called_once()
        self.assertIsNone(app._table_win)

    def test_cancel_changes_nothing_but_brings_the_table_back(self):
        app = self.app()
        app._table_done(None)
        self.assertEqual(app.config.table, TableLayout())
        app._save_config.assert_not_called()
        app.overlay.set_table.assert_not_called()
        app.overlay.hold_table.assert_called_once_with(False)
        app._redraw.assert_called_once()


if __name__ == "__main__":
    unittest.main()
