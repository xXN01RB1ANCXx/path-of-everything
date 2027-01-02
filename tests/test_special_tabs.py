"""เทสต์ F7 กับแท็บ stash เฉพาะทาง (ขวดยา แก่นสาร เศษเสี้ยว เดลิเรียม) — ภาพสร้างเองทั้งหมด."""

import unittest
from unittest import mock

from poe_price.app import App
from poe_price.capture import Capture, Monitor
from poe_price.icon_match import CELL, IconLibrary, find_sections, match_slots, slot_size
from poe_price.icon_scan import IconRow, drop_taken, scan_icons
from poe_price.icon_text import DIGITS, read_slot_count
from poe_price.models import PriceEntry
from poe_price.ranking import main_rows
from tests.test_icon_match import Screen, make_icon

BACK = (52, 6, 6)        # พื้นช่องที่มีของ (B, G, R)
LINE = (30, 52, 62)
BIG = 52.67              # ช่องบนจอ 1080p


def slot(screen, icon, x, y, dim=1.0):
    """ช่องเดียวลอย ๆ ไม่มีเส้นตาราง. dim < 1 = เงาจาง ๆ ในช่องว่าง."""
    screen.rect(x, y, CELL, CELL, BACK)
    screen.paste(icon, x, y)
    if dim < 1:
        for j in range(y, y + CELL):
            at = (j * screen.w + x) * 4
            for k in range(at, at + CELL * 4):
                if k % 4 < 3:
                    screen.px[k] = round(screen.px[k] * dim)


class SlotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.icons = [make_icon(f"item{n}", seed=n) for n in range(8)]
        cls.library = IconLibrary(cls.icons)

    def find(self, screen):
        return {(h.x, h.y): h.icons for h in match_slots(screen.pixels, screen.w, screen.h, self.library)}

    def test_finds_items_that_are_not_in_a_grid(self):
        s = Screen(320, 200)
        places = [(20, 31), (97, 24), (180, 77), (41, 140)]
        for icon, at in zip(self.icons, places):
            slot(s, icon, *at)
        self.assertEqual(self.find(s), {at: (icon.key,) for icon, at in zip(self.icons, places)})
        self.assertLessEqual(abs(slot_size(s.pixels, s.w, s.h) - CELL), 3)

    def test_half_covered_slot_is_still_found(self):
        """กล่องหรือของข้าง ๆ บังพื้นหลังไปบางส่วน: ก้อนที่เห็นเล็กกว่าช่อง ตำแหน่งจึงต้องค้นทั้งสองทาง."""
        for side in ((0, 0, 4, CELL), (CELL - 4, 0, 4, CELL)):
            s = Screen(240, 120)
            slot(s, self.icons[0], 30, 40)
            slot(s, self.icons[1], 120, 40)
            s.rect(120 + side[0], 40 + side[1], side[2], side[3], (10, 12, 14))
            self.assertEqual(self.find(s), {(30, 40): ("item0",), (120, 40): ("item1",)}, side)

    def test_dim_picture_of_an_empty_slot_is_not_an_item(self):
        s = Screen(240, 120)
        slot(s, self.icons[0], 30, 40)
        slot(s, self.icons[1], 120, 40, dim=0.5)
        self.assertEqual(self.find(s), {(30, 40): ("item0",)})

    def test_stranger_and_plain_screen_give_nothing(self):
        s = Screen(240, 120)
        self.assertEqual((self.find(s), slot_size(s.pixels, s.w, s.h)), ({}, 0))
        slot(s, make_icon("stranger", seed=999), 30, 40)
        self.assertEqual(self.find(s), {})


class SectionTests(unittest.TestCase):
    """แท็บขวดยา: ตาราง 12 ช่องหลายตาราง คั่นด้วยแถบ "Level xx-yy"."""

    X = 18

    def tab(self, rows, top=20):
        """คืน (ภาพ, y ของแถวแรกในแต่ละหมวด)."""
        s = Screen(520, 420)
        starts, y = [], top
        for count in rows:
            for line in (y, y + 14):
                s.rect(self.X, line, 12 * CELL, 1, LINE)
            y += 15
            starts.append(y)
            for i in range(13):
                s.rect(self.X + i * CELL, y, 1, count * CELL, LINE)
            for j in range(1, count + 1):
                s.rect(self.X, y + j * CELL, 12 * CELL, 1, LINE)
            y += count * CELL + 4
        return s, starts

    def test_every_section_is_a_grid_of_its_own(self):
        s, starts = self.tab((2, 3, 1))
        grids = find_sections(s.pixels, s.w, s.h)
        self.assertEqual([(g.cols, g.rows) for g in grids], [(12, 2), (12, 3), (12, 1)])
        for grid, y in zip(grids, starts):
            self.assertLessEqual(abs(grid.y - y), 2)

    def test_normal_grid_has_no_sections(self):
        s = Screen(520, 420)
        s.grid(self.X, 20, 12, 12)
        self.assertEqual(find_sections(s.pixels, s.w, s.h), [])


def number(px, width, x, y, text):
    """เขียนเลขจำนวนแบบเกม (ขาว ขอบดำ) ลงบนภาพจอ 1080p."""
    at = x + 3
    for digit in text:
        art = DIGITS[digit].split()
        for j, line in enumerate(art):
            for i, c in enumerate(line):
                v = int(c, 16) * 17
                edge = any(near.strip("0") for near in (row[max(0, i - 1):i + 2] for row in art[max(0, j - 1):j + 2]))
                if v or edge:
                    k = ((y + 3 + j) * width + at + i) * 4
                    px[k:k + 3] = bytes((v,) * 3)
        at += len(art[0]) - 2


class ScanTests(unittest.TestCase):
    """ทั้งเส้นทาง: ภาพจอ 1080p -> ย่อ -> หาช่อง -> ราคาและจำนวน."""

    W, H = 1280, 1080

    @classmethod
    def setUpClass(cls):
        cls.icons = [make_icon(f"item{n}", seed=n) for n in range(6)]
        cls.library = IconLibrary(cls.icons)
        cls.index = {i.key: {i.key: PriceEntry(1, 300, 30, stackable=n < 3)} for n, i in enumerate(cls.icons)}

    def screen(self, items, cell=BIG):
        """items = (เลขไอคอน, x, y, ข้อความจำนวน)."""
        px = bytearray(bytes((10, 12, 14, 255)) * (self.W * self.H))
        size = round(cell)
        for n, left, top, text in items:
            pixels = self.icons[n].pixels
            for j in range(size):
                for i in range(size):
                    s = (min(CELL - 1, int(j * CELL / cell)) * CELL + min(CELL - 1, int(i * CELL / cell))) * 4
                    d = ((top + j) * self.W + left + i) * 4
                    px[d:d + 3] = pixels[s:s + 3] if pixels[s + 3] else bytes(BACK)
            number(px, self.W, left, top, text)
        return Capture(bytes(px), self.W, self.H)

    def scan(self, items, cell=BIG):
        return scan_icons(self.screen(items, cell), self.library, self.index)

    def test_items_get_their_price_count_and_the_stash_area(self):
        for cell in (BIG, 48.45):  # สองขนาดช่องที่เกมใช้
            with self.subTest(cell=cell):
                count, rows = self.scan([(0, 60, 200, "31"), (1, 300, 260, "7"), (4, 200, 420, "")], cell)
                self.assertEqual(count, 1)
                self.assertEqual({r.names[0]: r.quantity for r in rows}, {"item0": 31, "item1": 7, "item4": 1})
                self.assertTrue(all(r.special for r in rows))
                place = next(r for r in rows if r.names == ("item0",))
                self.assertLessEqual(max(abs(place.x - 60), abs(place.y - 200)), 3)
                self.assertEqual(len({r.area for r in rows}), 1)
                left, top, width, height = rows[0].area
                self.assertEqual((round(left), round(top), round(width)), (17, 127, 632))
                self.assertEqual(len(main_rows(rows)), 3)  # เข้าตารางอันดับและผลรวมด้วย

    def test_stack_without_a_number_is_not_believed(self):
        _, rows = self.scan([(0, 60, 200, ""), (4, 200, 420, "")])
        self.assertEqual([r.names for r in rows], [("item4",)])

    def test_nothing_found_outside_the_stash_panel(self):
        self.assertEqual(self.scan([(4, 900, 420, "")]), (0, []))

    def test_slot_count_keeps_its_size_in_smaller_slots(self):
        for text in ("1", "594", "20"):
            cap = self.screen([(4, 60, 200, text)], 48.45)
            self.assertEqual(read_slot_count(cap, 60, 200, BIG), int(text))

    def test_number_over_a_white_picture(self):
        """Orb of Annulment 23 ชิ้น: เลข 3 ทับหน้าขาว เคยอ่านได้แค่ 2 (ราคากองผิดสิบเท่า)."""
        for text in ("23", "5", "187", "3"):
            for white in (150, 190, 225):
                with self.subTest(text=text, white=white):
                    px = bytearray(bytes((10, 12, 14, 255)) * (200 * 200))
                    for j in range(52):
                        for i in range(52):
                            # รูปสว่างมีลาย เริ่มกลางเลขหลักแรก
                            v = white - (i * 7 + j * 5) % 40 if i > 8 else 12
                            k = ((60 + j) * 200 + 60 + i) * 4
                            px[k:k + 3] = bytes((v,) * 3)
                    number(px, 200, 60, 60, text)
                    self.assertEqual(read_slot_count(Capture(bytes(px), 200, 200), 60, 60, BIG), int(text))

    def test_white_picture_without_a_number_stays_unknown(self):
        px = bytearray(bytes((10, 12, 14, 255)) * (200 * 200))
        for j in range(52):
            for i in range(52):
                v = 210 - (i * 7 + j * 5) % 40 if i > 8 else 12
                k = ((60 + j) * 200 + 60 + i) * 4
                px[k:k + 3] = bytes((v,) * 3)
        self.assertIsNone(read_slot_count(Capture(bytes(px), 200, 200), 60, 60, BIG))

    def test_small_grid_with_touching_items(self):
        """หมวด Tablet: ตาราง 12 ช่อง ช่องเล็ก ของชิดกัน พื้นหลังต่อเป็นก้อนเดียว."""
        cell, left, top = 48.6, 42, 319
        px = bytearray(bytes((10, 12, 14, 255)) * (self.W * self.H))

        def dot(x, y, colour):
            px[(y * self.W + x) * 4:(y * self.W + x) * 4 + 3] = bytes(colour)

        for k in range(13):
            for along in range(round(12 * cell)):
                dot(left + round(k * cell), top + min(along, round(9 * cell)), LINE)
                if k < 10:
                    dot(left + along, top + round(k * cell), LINE)
        places = {(0, 0): 3, (1, 0): 4, (2, 0): 5, (0, 1): 4, (1, 1): 5, (2, 1): 3, (0, 2): 5, (7, 5): 4}
        for (i, j), n in places.items():
            x0, y0, pixels = left + round(i * cell), top + round(j * cell), self.icons[n].pixels
            for b in range(1, 48):
                for a in range(1, 48):
                    s = (min(CELL - 1, int(b * CELL / cell)) * CELL + min(CELL - 1, int(a * CELL / cell))) * 4
                    dot(x0 + a, y0 + b, pixels[s:s + 3] if pixels[s + 3] else BACK)
        _, rows = scan_icons(Capture(bytes(px), self.W, self.H), self.library, self.index)
        found = {(round((r.x - left) / cell), round((r.y - top) / cell)): r.names for r in rows}
        self.assertEqual(found, {at: (f"item{n}",) for at, n in places.items()})
        self.assertTrue(all(r.special for r in rows))


class TakenTests(unittest.TestCase):
    """แท็บที่แต่ละชนิดมีช่องประจำ: ชื่อที่อยู่ช่องอื่นแน่แล้ว ไม่ใช่ของช่องที่ยังกำกวม."""

    def rows(self, *names):
        return [IconRow(n * 60, 0, 52, 52, group, tuple(PriceEntry(1, 1, 1) for _ in group), 0.9)
                for n, group in enumerate(names)]

    def names(self, *names):
        return [r.names for r in drop_taken(self.rows(*names), IconLibrary([]))]

    def test_known_items_are_ruled_out_step_by_step(self):
        self.assertEqual(self.names(("a", "b", "c"), ("a",), ("a", "b")), [("c",), ("a",), ("b",)])

    def test_nothing_known_or_nothing_left_changes_nothing(self):
        self.assertEqual(self.names(("a", "b"), ("c",)), [("a", "b"), ("c",)])
        self.assertEqual(self.names(("a", "b"), ("a",), ("b",)), [("a", "b"), ("a",), ("b",)])


class ClickTests(unittest.TestCase):
    AREA = (17.0, 127.0, 632.0, 632.0)

    def keeps(self, x, y):
        app = App.__new__(App)
        app._icon_rows = [IconRow(60, 200, 52, 52, ("a",), (PriceEntry(1, 1, 1),), 0.9, area=self.AREA, special=True)]
        app._popup, app._rumours, app.overlay = None, False, mock.Mock(on_table=lambda *_: False)
        return app._keeps_labels(x, y)

    def test_labels_go_when_another_sub_tab_is_chosen(self):
        self.assertTrue(self.keeps(70, 210))    # ตัวของ
        self.assertFalse(self.keeps(400, 140))  # ปุ่มสลับหมวดในแผงเดียวกัน


if __name__ == "__main__":
    unittest.main()