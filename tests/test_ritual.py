"""ทดสอบส่วนที่เพิ่มสำหรับหน้าต่าง Ritual: อันดับ หน่วยเงิน จำนวนในกอง และการเก็บป้ายเก่า (offline ล้วน)."""

import unittest
from unittest import mock

from poe_price.app import App
from poe_price.capture import Capture
from poe_price.icon_match import CELL, Grid, _has_frame
from poe_price.icon_scan import IconRow, _groups, doubtful, fix_tier, pick_grids
from poe_price.icon_text import DIGITS, read_count, read_tier
from poe_price.models import PriceEntry
from poe_price.overlay import Overlay
from poe_price.capture import Monitor
from poe_price.ranking import details, display_name, main_rows, rank_rows, show_price, thumbnail, total_price

RITUAL = (300.0, 260.0, 632.0, 527.0)
BAG = (1270.0, 590.0, 632.0, 263.0)


def price(divine):
    return PriceEntry(divine, divine * 360, divine * 24)


def row(name, *divines, at=(0, 0), quantity=1, area=RITUAL, reserved=False):
    return IconRow(area[0] + at[0] * 52, area[1] + at[1] * 52, 52, 52, (name,),
                   tuple(price(d) for d in divines), 0.9, quantity, reserved, area)


class RankTests(unittest.TestCase):
    def test_total_of_the_stack_decides_not_the_price_of_one(self):
        ranked = rank_rows([row("omen", 0.2), row("orb", 0.05, quantity=8, at=(1, 0))], "divine")
        self.assertEqual([(r.place, r.row.names[0], r.price) for r in ranked], [(1, "orb", "0.4"), (2, "omen", "0.2")])
        self.assertEqual(details(ranked[0]), "×8 · ชิ้นละ 0.05")

    def test_same_shown_price_shares_a_place_in_grid_order(self):
        ranked = rank_rows([row("c", 0.1), row("b", 1, at=(3, 1)), row("a", 1.0001, at=(1, 2))], "divine")
        self.assertEqual([(r.place, r.row.names[0]) for r in ranked], [(1, "b"), (1, "a"), (3, "c")])

    def test_unknown_item_never_gets_a_place(self):
        nothing = IconRow(300, 260, 52, 52, (), (), 0.0, area=RITUAL)
        no_market = IconRow(400, 260, 52, 52, ("x",), (PriceEntry(0, 0, 0, has_market_data=False),), 0.9, area=RITUAL)
        ranked = rank_rows([nothing, no_market, row("cheap", 0.0001)], "divine")
        self.assertEqual([r.place for r in ranked], [1, None, None])
        self.assertEqual(ranked[1].price, "?")

    def test_unsure_price_is_marked_and_uses_the_lowest(self):
        self.assertEqual(show_price(row("x", 1, 5), "divine"), ("1+", "divine"))
        self.assertEqual(show_price(row("x", 1, quantity=None), "divine"), ("1+", "divine"))

    def test_cheap_items_use_a_smaller_unit_and_stay_below(self):
        ranked = rank_rows([row("b", 0.003, at=(1, 0)), row("a", 0.02), row("c", 0.0002)], "divine")
        self.assertEqual([(r.row.names[0], r.price, r.unit) for r in ranked],
                         [("a", "0.02", "divine"), ("b", "1.08", "exalted"), ("c", "0.072", "exalted")])

    def total(self, rows, unit="divine"):
        return total_price(rank_rows(main_rows(rows), unit), unit)

    def test_total_counts_every_priced_row_not_only_the_shown_ones(self):
        rows = [row("x", 0.25, at=(n % 12, n // 12), quantity=2) for n in range(40)]
        self.assertEqual(self.total(rows), ("20", "divine"))
        self.assertEqual(self.total(rows, "exalted"), ("7,200", "exalted"))
        self.assertEqual(self.total(rows + [row("bag item", 9, area=BAG)]), ("20", "divine"))

    def test_total_adds_full_values_across_units(self):
        rows = [row("a", 1.004), row("b", 0.004, at=(1, 0)), row("c", 0.004, at=(2, 0))]  # b, c โชว์เป็น exalted
        self.assertEqual(self.total(rows), ("1.012", "divine"))

    def test_total_of_cheap_things_uses_the_unit_of_the_top_row(self):
        self.assertEqual(self.total([row("a", 0.004), row("b", 0.008, at=(1, 0))]), ("0.288", "chaos"))
        many = [row("x", 0.005, at=(n % 12, n // 12)) for n in range(40)]  # แต่ละชิ้นถูก รวมกันถึง divine
        self.assertEqual(self.total(many), ("0.2", "divine"))

    def test_total_is_unsure_when_any_price_is(self):
        unknown = IconRow(400, 360, 52, 52, (), (), 0.0, area=RITUAL)
        self.assertEqual(self.total([row("a", 1), row("b", 2, at=(1, 0)), unknown]), ("3", "divine"))
        self.assertEqual(self.total([row("a", 1), row("b", 2, 5, at=(1, 0))]), ("3+", "divine"))
        self.assertIsNone(self.total([row("a", 1), unknown]))  # แถวเดียว ผลรวมไม่บอกอะไรเพิ่ม

    def test_only_the_ritual_grid_is_ranked(self):
        rows = [row("bag item", 9, area=BAG), row("favour", 1)]
        self.assertEqual([r.names[0] for r in main_rows(rows)], ["favour"])
        self.assertEqual(main_rows(rows[:1]), [])
        self.assertEqual(main_rows([IconRow(0, 0, 52, 52, ("x",), (), 0.9)]), [])

    def test_names(self):
        self.assertEqual(display_name(("kitoko s current|jewelled gloves", "kitoko s current|other")), "Kitoko's Current")
        self.assertEqual(display_name(("omen of the ancients",)), "Omen of the Ancients")
        self.assertEqual(display_name(("greater chaos orb", "chaos orb")), "Chaos Orb")
        self.assertEqual(display_name(()), "จำไม่ได้")

    def test_thumbnail_fits_and_shows_the_back_through(self):
        art = bytes((0, 0, 200, 255)) * 32 * 64 + bytes(4) * 32 * 32  # แดงทึบสองในสาม ล่างใส
        ppm = thumbnail(art, 32, 96, 24, (1, 2, 3))
        self.assertTrue(ppm.startswith(b"P6 8 24 255\n"))
        self.assertEqual((ppm[12:15], ppm[-3:]), (bytes((200, 0, 0)), bytes((1, 2, 3))))


class StackTests(unittest.TestCase):
    def slot(self, text="", strokes=0, cell=52.67, shift=(0.0, 0.0)):
        """ช่องมืดที่มีเลขมุมซ้ายบน (วาดจากแม่แบบ) และขีดโรมันมุมขวาล่าง."""
        size, scale = int(cell) + 30, cell / 52.67
        light = [[20] * size for _ in range(size)]

        def dot(x, y, v):
            for yy in range(size):
                for xx in range(size):
                    if x * scale <= xx + 0.5 - shift[0] < (x + 1) * scale and y * scale <= yy + 0.5 - shift[1] < (y + 1) * scale:
                        light[yy][xx] = max(light[yy][xx], v)

        at = 3
        for digit in text:
            art = DIGITS[digit].split()
            for j, line in enumerate(art):
                for i, c in enumerate(line):
                    if c != "0":
                        dot(at + i, 4 + j, int(c, 16) * 17)
            at += len(art[0]) - 2
        for n in range(strokes):
            for y in range(34, 46):
                dot(44 - 5 * n, y, 240)
        return Capture(b"".join(bytes((v, v, v, 255)) for line in light for v in line), size, size), cell

    def test_reads_every_digit(self):
        for text in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "20", "14"):
            with self.subTest(text):
                cap, cell = self.slot(text)
                self.assertEqual(read_count(cap, 0, 0, cell), int(text))

    def test_a_digit_is_never_lost_from_the_number(self):
        """หลักหลังที่ชัดกว่าเคยถูกนับเป็นหลักแรก: 15 กลายเป็น 5 และ 171 กลายเป็น 1."""
        for text in ("15", "19", "17", "82", "171", "815"):
            with self.subTest(text):
                cap, cell = self.slot(text)
                self.assertEqual(read_count(cap, 0, 0, cell), int(text))
        # หลักท้ายถูกบังครึ่งล่าง: บอกว่าอ่านไม่ออก ดีกว่าบอกว่ามี 2
        cap, cell = self.slot("28")
        px = bytearray(cap.pixels)
        for y in range(12, cap.height):
            px[(y * cap.width + 10) * 4:(y + 1) * cap.width * 4] = bytes((20, 20, 20, 255)) * (cap.width - 10)
        self.assertIsNone(read_count(Capture(bytes(px), cap.width, cap.height), 0, 0, cell))

    def test_reads_numbers_on_a_larger_screen_and_off_by_part_of_a_pixel(self):
        cap, cell = self.slot("8", cell=70.2)
        self.assertEqual(read_count(cap, 0, 0, cell), 8)
        cap, cell = self.slot("8")
        self.assertEqual(read_count(cap, 0.4, 0.4, cell), 8)

    def test_no_number_is_not_guessed(self):
        cap, cell = self.slot()
        self.assertIsNone(read_count(cap, 0, 0, cell))

    def test_roman_mark_gives_the_tier(self):
        for strokes, tier in ((0, 1), (2, 2), (3, 3), (1, None)):
            with self.subTest(strokes):
                cap, cell = self.slot(strokes=strokes)
                self.assertEqual(read_tier(cap, 0, 0, cell), tier)

    def test_tier_picks_one_of_three_orbs_with_the_same_picture(self):
        orbs = {"chaos orb": price(1), "greater chaos orb": price(2), "perfect chaos orb": price(3)}
        self.assertEqual(list(fix_tier(orbs, 2)), ["greater chaos orb"])
        self.assertEqual(fix_tier(orbs, None), orbs)
        other = {"a": price(1), "b": price(2)}
        self.assertEqual(fix_tier(other, 1), other)

    def test_touching_cells_are_one_unknown_item(self):
        groups = _groups([(1, 1), (0, 0), (0, 1), (5, 5)])
        self.assertEqual([g[0] for g in groups], [(0, 0), (5, 5)])  # ? อยู่ช่องแรก
        self.assertEqual([sorted(g) for g in groups], [[(0, 0), (0, 1), (1, 1)], [(5, 5)]])

    def test_weak_match_without_its_stack_number_is_not_believed(self):
        self.assertTrue(doubtful(0.802, None, False))   # รองเท้าที่เคยขึ้นราคา Breach Splinter
        self.assertFalse(doubtful(0.802, 1, False))     # เห็นเลขจำนวน
        self.assertFalse(doubtful(0.802, None, True))   # ชิ้นที่จองไว้ กรอบทับเลข
        self.assertFalse(doubtful(0.972, None, False))  # รูปตรงชัดเจน


class GridChoiceTests(unittest.TestCase):
    """ตัวเลขจากเฟรมจริงที่ตารางหลอกจากลายฉากหลังเคยชนะตาราง Ritual (จำไม่ได้สักชิ้น)."""

    REAL = (Grid(186.0, 162.0, 12, 10, 32.01, 32.07, 91), None, 0.6076)
    FALSE = (Grid(367.0, 154.0, 12, 15, 31.98, 32.03, 16), None, 0.5926)

    def test_grid_with_many_clear_cells_beats_a_better_fitting_false_one(self):
        self.assertEqual(pick_grids([self.FALSE, self.REAL]), [self.REAL])
        self.assertEqual(pick_grids([self.REAL, self.FALSE]), [self.REAL])

    def test_full_bag_away_from_ritual_is_kept(self):
        bag = (Grid(772.0, 358.0, 12, 5, 32.0, 32.0, 3), None, 0.6076)
        self.assertEqual(len(pick_grids([self.REAL, bag])), 2)

    def test_same_grid_at_two_sizes_still_goes_by_fit(self):
        worse = (Grid(186.0, 162.0, 12, 10, 31.2, 31.2, 60), None, 0.5926)
        self.assertEqual(pick_grids([worse, self.REAL]), [self.REAL])


class StaleLabelTests(unittest.TestCase):
    """คลิกที่เปลี่ยนชุดของ -> เก็บป้าย. พิกัดปุ่มวัดจากหน้าต่าง Favours จริงบนจอ 1080p."""

    def click(self, x, y, clicked=True, escaped=False, game=True, popup=None, rows=True, rumours=False,
              on_table=False):
        app = App.__new__(App)
        app._showing, app._rumours = True, rumours
        app._popup, app._icon_rows, app._watching = popup, [row("x", 1, area=(307, 267, 632, 527))] if rows else None, True
        app.overlay = mock.Mock(local=lambda a, b: (a, b), on_table=lambda a, b: on_table)
        app._hide_all = mock.Mock()
        with mock.patch("poe_price.clipboard.pressed", side_effect=lambda vk: clicked if vk == 1 else escaped), \
                mock.patch("poe_price.clipboard.cursor_pos", return_value=(x, y)), \
                mock.patch("poe_price.capture.game_in_foreground", return_value=game):
            app._drop_stale_labels()
        return app._hide_all.called

    def test_reroll_and_close_buttons_clear(self):
        self.assertTrue(self.click(386, 221))  # สุ่มของใหม่
        self.assertTrue(self.click(948, 157))  # ปิดหน้าต่าง

    def test_choosing_and_deferring_items_keeps(self):
        self.assertFalse(self.click(330, 290))
        self.assertFalse(self.click(860, 221))  # ปุ่มจอง (นาฬิกาทราย)

    def test_escape_clears_and_other_windows_do_not(self):
        self.assertTrue(self.click(330, 290, clicked=False, escaped=True))
        self.assertFalse(self.click(386, 221, game=False))
        self.assertFalse(self.click(386, 221, clicked=False))

    def test_dragging_our_own_table_keeps(self):
        self.assertFalse(self.click(1100, 400, on_table=True))
        self.assertTrue(self.click(1100, 400))
        self.assertTrue(self.click(1100, 400, clicked=False, escaped=True, on_table=True))

    def test_any_click_clears_a_ctrl_c_label(self):
        self.assertTrue(self.click(330, 290, popup=object(), rows=False))

    def test_any_click_or_escape_clears_f9_prices(self):
        """คลิกแถวรางวัล Runeshape แล้วหน้าต่างปิด ป้ายเคยลอยค้างอยู่บนแมพ."""
        self.assertTrue(self.click(480, 180, rows=False))  # บนแถวรางวัล
        self.assertTrue(self.click(558, 53, rows=False))   # ปุ่มปิดหน้าต่าง
        self.assertTrue(self.click(480, 180, clicked=False, escaped=True, rows=False))
        self.assertFalse(self.click(480, 180, clicked=False, rows=False))
        self.assertFalse(self.click(480, 180, game=False, rows=False))

    def test_rumour_table_stays_while_choosing_a_map(self):
        self.assertFalse(self.click(900, 500, rows=False, rumours=True))
        self.assertTrue(self.click(900, 500, clicked=False, escaped=True, rows=False, rumours=True))
        self.assertTrue(self.click(900, 500, popup=object(), rows=False, rumours=True))  # ป้าย Ctrl+C มาแทนแล้ว

    def test_new_f9_result_ignores_the_press_before_it(self):
        app = App.__new__(App)
        app._watching, app._render_rows = True, mock.Mock()
        app._handle("show", [])
        self.assertTrue(app._showing)
        self.assertFalse(app._watching)

    def test_keys_are_not_asked_when_nothing_is_shown(self):
        app = App.__new__(App)
        app._popup = app._icon_rows = None
        app._showing = False
        with mock.patch("poe_price.clipboard.pressed") as pressed:
            app._drop_stale_labels()
        pressed.assert_not_called()

    def test_press_from_before_the_labels_is_ignored(self):
        app = App.__new__(App)
        app._popup, app._icon_rows, app._hide_all = None, [row("x", 1)], mock.Mock()
        app._showing = True
        with mock.patch("poe_price.clipboard.pressed", return_value=True):
            app._drop_stale_labels()
        app._hide_all.assert_not_called()
        self.assertTrue(app._watching)


class FrameTests(unittest.TestCase):
    """กรอบทองของชิ้นที่จอง — เคยหาไม่เจอเมื่อขอบช่องเหลื่อม หรือเมื่อรูปสว่างชิดกรอบ (Exalted Orb)."""

    def framed(self, depth, line=(60, 150, 190), picture=(20, 15, 15), gap=2):
        """ช่อง 32x32 ที่ (4, 4) มีเส้นกรอบลึก depth พิกเซล แล้วเว้น gap ก่อนถึงรูป. สีเป็น B, G, R."""
        pixels = bytearray()
        for y in range(40):
            for x in range(40):
                d = min(x - 4, y - 4, 35 - x, 35 - y)
                color = line if d == depth else picture if d > depth + gap else (12, 12, 12)
                pixels += bytes((*color, 255))
        return _has_frame(bytes(pixels), 40, 40, 4, 4, 32, 32)

    def test_found_wherever_the_line_falls(self):
        for depth in range(5):
            with self.subTest(depth):
                self.assertTrue(self.framed(depth))

    def test_greyed_frame_counts(self):
        self.assertTrue(self.framed(1, line=(95, 95, 95)))

    def test_bluish_edge_of_a_picture_is_not_a_frame(self):
        self.assertFalse(self.framed(1, line=(190, 150, 90)))

    def test_no_line_or_no_room_is_not_a_frame(self):
        self.assertFalse(self.framed(1, line=(20, 20, 20)))
        self.assertFalse(_has_frame(bytes(32 * 32 * 4), 32, 32, 0, 0, 32, 32))


class TooltipTests(unittest.TestCase):
    """เมาส์อยู่บนของ -> ป้ายหลบให้กล่องข้อมูลของเกม. ตารางอันดับหลบเฉพาะเมื่อกล่องไปถึง (จอ 1080p)."""

    TABLE = (968, 1254)

    def hover(self, x, y, rows, monitor=Monitor(0, 0, 1920, 1080), before=(False, False)):
        app = App.__new__(App)
        app._icon_rows, app._covered = rows, before
        app.overlay = Overlay.__new__(Overlay)
        app.overlay.monitor, app.overlay._rank_span = monitor, self.TABLE
        app.overlay.make_way = mock.Mock()
        with mock.patch("poe_price.clipboard.cursor_pos", return_value=(x, y)):
            app._make_way_for_tooltip()
        calls = app.overlay.make_way.call_args_list
        return calls[0].args if calls else None

    def test_small_item_on_the_left_hides_labels_only(self):
        self.assertEqual(self.hover(310, 270, [row("omen", 1)]), (True, False))

    def test_tall_item_or_one_near_the_table_hides_the_table_too(self):
        tall = IconRow(352, 260, 104, 208, ("shield",), (price(1),), 0.9, 1, False, RITUAL)
        self.assertEqual(self.hover(400, 300, [tall]), (True, True))
        self.assertEqual(self.hover(300 + 52 * 10 + 5, 270, [row("omen", 1, at=(10, 0))]), (True, True))
        self.assertEqual(self.hover(1275, 600, [row("omen", 1, area=BAG)]), (True, True))

    def test_every_cell_of_an_unknown_group_counts(self):
        # Omen ที่จำไม่ได้เรียงกันหลายช่องมี ? ตัวเดียว แต่เกมเปิดกล่องข้อมูลได้ทุกช่อง
        group = IconRow(300, 260, 52, 52, (), (), 0.0, area=RITUAL, spots=((300, 260), (300, 312), (300, 364)))
        self.assertEqual(self.hover(310, 380, [group]), (True, False))
        self.assertIsNone(self.hover(310, 420, [group]))
        self.assertIsNone(self.hover(360, 380, [group]))

    def test_everything_comes_back_when_the_mouse_leaves(self):
        self.assertEqual(self.hover(700, 270, [row("omen", 1)], before=(True, True)), (False, False))

    def test_nothing_is_redrawn_while_the_mouse_stays(self):
        self.assertIsNone(self.hover(310, 270, [row("omen", 1)], before=(True, False)))
        self.assertIsNone(self.hover(700, 270, [row("omen", 1)]))
        self.assertIsNone(self.hover(310, 270, None))

    def test_second_screen_uses_its_own_corner(self):
        self.assertEqual(self.hover(310 - 1920, 270, [row("omen", 1)], Monitor(-1920, 0, 1920, 1080)), (True, False))


class TablePlaceTests(unittest.TestCase):
    def place(self, monitor, areas, size=(286, 300)):
        overlay = Overlay.__new__(Overlay)
        overlay.monitor, overlay._text_scale = monitor, 1.0
        return overlay.rank_place(*size, areas)

    def test_right_of_ritual_between_it_and_the_bag(self):
        x, y = self.place(Monitor(0, 0, 1920, 1080), [RITUAL, BAG])
        self.assertGreater(x, RITUAL[0] + RITUAL[2])
        self.assertLess(x + 286, BAG[0])
        self.assertEqual(y, 260)

    def test_left_when_the_right_side_is_taken(self):
        x, _ = self.place(Monitor(0, 0, 1920, 1080), [(700.0, 260.0, 632.0, 527.0), (1400.0, 260.0, 500.0, 300.0)])
        self.assertLess(x + 286, 700)

    def test_never_leaves_the_screen(self):
        x, y = self.place(Monitor(0, 0, 1024, 768), [(200.0, 600.0, 632.0, 160.0)], (400, 500))
        self.assertTrue(0 <= x <= 624 and 0 <= y <= 268)


if __name__ == "__main__":
    unittest.main()