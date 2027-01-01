"""เทสต์ของพิเศษ/มุกปั่น ๆ (specials) — จับชื่อกว้าง ๆ ให้เป็นไอคอนเฉพาะ."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from poe_price import art
from poe_price.app import App
from poe_price.matcher import MatchResult
from poe_price.models import PriceEntry
from poe_price.ocr.base import OcrLine, OcrWord
from poe_price.scan import ScanRow
from poe_price.specials import match_special


class TestSpecials(unittest.TestCase):
    def test_random_currency_to_mirror(self):
        s = match_special("5x Random Currency")
        self.assertIsNotNone(s)
        self.assertEqual(s.icon, "mirror")

    def test_unique_variants_show_a_question_mark(self):
        for name in ("Rare Unique Item", "Unique Belt", "Unique Jewellery", "Unique Jewelry"):
            with self.subTest(name=name):
                s = match_special(name)
                self.assertIsNotNone(s)
                self.assertEqual((s.icon, s.text, s.color), (None, "?", art.UNKNOWN))

    def test_substring_and_ocr_noise(self):
        # เจอเป็น substring กลางบรรทัด + มีอักขระแปลกจาก OCR ก็ยังจับได้
        self.assertIsNotNone(match_special(">> 5x  Random-Currency <<"))

    def test_normal_item_is_none(self):
        self.assertIsNone(match_special("Chaos Orb"))
        self.assertIsNone(match_special("Prismatic Alloy"))


class TestLabels(unittest.TestCase):
    """ข้อความบนป้ายราคาของ F9."""

    def label(self, text, quantity=1, entry=None):
        line = OcrLine(text, (OcrWord(text, 100, 40, 80, 20),))
        result = MatchResult(key=text.lower() if entry else None, entry=entry)
        [item] = App._rows_to_items(None, [ScanRow(line, quantity, result)], None, "chaos")
        return item.text, item.unit

    def test_a_stack_shows_only_its_total(self):
        entry = PriceEntry(0.01, 2.0, 0.05)
        self.assertEqual(self.label("Orb of Alchemy", 3, entry), ("0.15", "chaos"))
        self.assertEqual(self.label("Orb of Alchemy", 1, entry), ("0.05", "chaos"))

    def test_a_reward_that_could_be_any_unique_has_no_price_and_no_icon(self):
        self.assertEqual(self.label("Unique Belt"), ("?", None))


if __name__ == "__main__":
    unittest.main()
