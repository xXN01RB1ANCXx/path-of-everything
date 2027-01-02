"""เทสต์ราคาที่กระโดดผิดปกติ: ของซื้อขายน้อยไม่โชว์เลขเพี้ยน แต่ของที่ขึ้นจริงต้องไม่ถูกซ่อน (offline)."""

import json
import unittest
from unittest import mock

from poe_price import repository
from poe_price.client import PriceFeed, parse_response
from poe_price.clip_price import quote_item
from poe_price.item_text import ParsedItem
from poe_price.models import PriceEntry
from poe_price.repository import PriceRepository
from poe_price.spikes import HOLD_SECONDS, screen, trend_ratio

KEY = "lesser ward rune"
NORMAL = (89.39, 120.8, 163.3, 67.14, 290.2, 125.0, 182.9)  # กราฟจริงของ Lesser Ward Rune (1 ม.ค. 2027)


def entry(divine, traded=3.0, trend=NORMAL):
    return PriceEntry(divine, divine * 360, divine * 19.4, trend=trend, traded=traded, stackable=True)


class SpikeTests(unittest.TestCase):
    def setUp(self):
        self.held = {}

    def see(self, new, old=None, now=0.0):
        return screen({KEY: new}, {KEY: old} if old else {}, self.held, now)[KEY]

    def test_jump_from_the_last_round_is_not_shown(self):
        bad = self.see(entry(31.8), entry(0.0146))  # 616.8 chaos ที่ผู้ใช้เจอ ปกติ ~0.28
        self.assertFalse(bad.has_market_data)
        self.assertAlmostEqual(bad.jump, 31.8 / 0.0146)
        self.assertTrue(self.see(entry(0.0147), bad, 3600).has_market_data)  # กลับมาปกติ = โชว์เลย
        self.assertEqual(self.held, {})

    def test_jump_seen_in_the_week_graph_needs_no_earlier_round(self):
        bad = self.see(entry(31.8, trend=(*NORMAL[:-1], 600_000.0)))
        self.assertGreater(bad.jump, 1000)

    def test_bad_price_never_becomes_the_usual_one(self):
        bad = self.see(entry(31.8), entry(0.0146))
        again = self.see(entry(31.0), bad, 3600)
        self.assertAlmostEqual(again.jump, 31.0 / 0.0146)

    def test_new_level_that_stays_is_believed(self):
        bad = self.see(entry(1.0), entry(0.01))
        later = self.see(entry(1.0), bad, HOLD_SECONDS)
        self.assertTrue(later.has_market_data)
        self.assertTrue(self.see(entry(1.1), later, HOLD_SECONDS + 3600).has_market_data)

    def test_real_rises_stay_visible(self):
        for new in (entry(0.14),                 # ขึ้น 9.6 เท่า
                    entry(31.8, traded=400.0),   # คนซื้อขายกันเยอะ
                    entry(31.8, traded=None)):   # ไม่รู้ปริมาณ ไม่ตัดสิน
            with self.subTest(new=new):
                self.held.clear()
                self.assertEqual(self.see(new, entry(0.0146)), new)

    def test_price_drop_is_shown(self):
        self.assertTrue(self.see(entry(0.01), entry(5.0)).has_market_data)

    def test_graph_without_enough_days(self):
        self.assertEqual(trend_ratio((0.0, 1.0, 9999.0)), 0.0)
        self.assertEqual(trend_ratio((-100.0, -100.0, -100.0, 5.0)), 0.0)
        self.assertEqual(trend_ratio((0.0, 0.0, 0.0, 100.0)), 2.0)

    def test_units_traded_come_from_the_feed(self):
        line = {"id": "a", "primaryValue": 0.02, "volumePrimaryValue": 0.1}
        feed = {"items": [{"id": "a", "name": "Lesser Ward Rune"}], "core": {"primary": "divine"}}
        for changes, units in (({}, 5.0), ({"volumePrimaryValue": None}, None), ({"primaryValue": None}, None),
                               ({"primaryValue": 0}, None)):
            with self.subTest(changes):
                self.assertEqual(parse_response(json.dumps({**feed, "lines": [line | changes]}))[KEY].traded, units)


class RepositoryTests(unittest.TestCase):
    def rounds(self, kind, key, *prices):
        """คืน repository ที่แต่ละรอบได้ราคาตามลำดับ."""
        values = iter(prices)
        fake = mock.patch.object(repository, "fetch_prices",
                                 lambda league, timeout: PriceFeed(1000.0, {kind: {key: entry(next(values))}}))
        fake.start()
        self.addCleanup(fake.stop)
        return PriceRepository("L", types=(kind,))

    def test_rounds_hide_the_spike_and_ctrl_c_says_why(self):
        repo = self.rounds("Runes", KEY, 0.0146, 31.8, 31.8, 0.0147)
        self.assertTrue(repo.fetch().prices[KEY].has_market_data)
        for _ in range(2):
            snap = repo.fetch()
            self.assertFalse(snap.prices[KEY].has_market_data)
        item = ParsedItem("Augment", "Currency", "Lesser Ward Rune", "Lesser Ward Rune", stack=3)
        quote = quote_item(snap, item)
        self.assertIsNone(quote.total("chaos"))
        self.assertIn("2,178", quote.note)
        self.assertTrue(repo.fetch().prices[KEY].has_market_data)

    def test_uniques_are_left_alone(self):
        repo = self.rounds("UniqueArmours", "x", 0.01, 50.0)
        repo.fetch()
        self.assertTrue(repo.fetch().prices["x"].has_market_data)


if __name__ == "__main__":
    unittest.main()
