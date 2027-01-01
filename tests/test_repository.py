"""เทสต์ PriceRepository.fetch — แทน fetch_prices ด้วยของปลอม ไม่ยิงเน็ตจริง."""

import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from poe_price import repository
from poe_price.client import PriceFeed, PriceFetchError, variant_key
from poe_price.models import PriceEntry
from poe_price.repository import PriceRepository


def _fake_fetch(data):
    return lambda league, timeout: PriceFeed(1000.0, data)


class TestFetchMerge(unittest.TestCase):
    def test_earlier_type_wins_on_duplicate_name(self):
        # exchange (มาก่อน) ต้องชนะยูนีคแบบคร่าว ๆ ที่ชื่อชนกัน ไม่ว่า thread ไหนเสร็จก่อน
        data = {
            "Fragments": {"shared name": PriceEntry(1.0, 1.0, 1.0)},
            "UniqueTablets": {"shared name": PriceEntry(99.0, 99.0, 99.0),
                              "only unique": PriceEntry(2.0, 2.0, 2.0)},
        }
        repo = PriceRepository(league="X", types=("Fragments", "UniqueTablets"))
        with mock.patch.object(repository, "fetch_prices", _fake_fetch(data)):
            snap = repo.fetch()
        self.assertEqual(snap.prices["shared name"].divine_value, 1.0)
        self.assertEqual(snap.prices["only unique"].divine_value, 2.0)

    def test_variant_keys_go_to_snapshot_variants(self):
        data = {"UniqueArmours": {"indigon": PriceEntry(0.5, 1, 1),
                                  variant_key("Indigon", "Magus Tiara"): PriceEntry(0.5, 1, 1)}}
        repo = PriceRepository(league="X", types=("UniqueArmours",))
        with mock.patch.object(repository, "fetch_prices", _fake_fetch(data)):
            snap = repo.fetch()
        self.assertEqual(list(snap.prices), ["indigon"])  # OCR ไม่เห็น key แยกฐาน
        self.assertIn(variant_key("Indigon", "Magus Tiara"), snap.variants)

    def test_missing_type_skipped(self):
        data = {
            "Currency": {"divine orb": PriceEntry(1.0, 300.0, 25.0)},
        }
        repo = PriceRepository(league="X", types=("Currency", "UniqueWeapons"))
        with mock.patch.object(repository, "fetch_prices", _fake_fetch(data)):
            snap = repo.fetch()
        self.assertEqual(list(snap.prices), ["divine orb"])
        self.assertEqual((snap.failed, snap.fetched_at), (("UniqueWeapons",), 1000.0))


class TestLeagueChange(unittest.TestCase):
    """ราคาในมือต้องเป็นของลีกที่ตั้งไว้เท่านั้น."""

    TYPES = ("Currency", "Runes")

    def _prices(self, league):
        return PriceFeed(1000.0, {t: {f"{league} item".lower(): PriceEntry(1.0, 300.0, 25.0)} for t in self.TYPES})

    def test_changing_league_during_a_fetch_never_publishes_the_old_league(self):
        repo = PriceRepository(league="Old", types=self.TYPES)

        def fetch(league, timeout):
            if league == "Old":
                repo.league = "New"  # ผู้ใช้เปลี่ยนลีกระหว่างที่ยังดึงของเดิมไม่เสร็จ
            return self._prices(league)

        with mock.patch.object(repository, "fetch_prices", fetch):
            snap = repo.fetch()
        self.assertEqual(list(snap.prices), ["new item"])
        self.assertIs(repo.snapshot, snap)

    def test_new_league_that_cannot_be_fetched_does_not_keep_old_prices(self):
        def fetch(league, timeout):
            if league == "New":
                raise PriceFetchError("offline")
            return self._prices(league)

        repo = PriceRepository(league="Old", types=self.TYPES)
        with mock.patch.object(repository, "fetch_prices", fetch):
            repo.fetch()
            repo.league = "New"
            self.assertEqual(repo.fetch().item_count, 0)

    def test_failed_refresh_of_the_same_league_keeps_prices(self):
        repo = PriceRepository(league="Old", types=self.TYPES)
        with mock.patch.object(repository, "fetch_prices", lambda league, timeout: self._prices(league)):
            repo.fetch()
        repo.league = "Old"  # บันทึก Settings โดยไม่ได้เปลี่ยนลีก
        with mock.patch.object(repository, "fetch_prices", mock.Mock(side_effect=PriceFetchError("offline"))):
            self.assertEqual(list(repo.fetch().prices), ["old item"])


if __name__ == "__main__":
    unittest.main()
