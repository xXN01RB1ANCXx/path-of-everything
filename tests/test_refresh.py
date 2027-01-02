"""เทสต์รอบดึงราคา: ราคาไม่ปนลีก, หมวดที่ขาดใช้ราคาเดิม, ชั่วโมงละครั้ง, ลองใหม่เมื่อพลาด (offline)."""

import threading
import time
import unittest
from unittest import mock

from poe_price import repository
from poe_price.client import PriceFeed, PriceFetchError, PriceTimeout
from poe_price.models import PriceEntry
from poe_price.repository import FRESH_SECONDS, MIN_SECONDS, PriceRepository

TYPES = ("Currency", "Runes")


class FakeServer:
    def __init__(self):
        self.missing: set[str] = set()
        self.down = False
        self.age = 0.0
        self.value = 1.0

    def __call__(self, league, timeout):
        if self.down:
            raise PriceFetchError("HTTP 503")
        return PriceFeed(time.time() - self.age, {t: {f"{league} {t}".lower(): PriceEntry(self.value, 1.0, 1.0)}
                                                  for t in TYPES if t not in self.missing})


class RefreshTests(unittest.TestCase):
    def setUp(self):
        self.server = FakeServer()
        for patch in (mock.patch.object(repository, "fetch_prices", self.server),
                      mock.patch.object(repository.random, "uniform", lambda low, high: low)):
            patch.start()
            self.addCleanup(patch.stop)
        self.repo = PriceRepository("old", types=TYPES)
        self.addCleanup(self.repo.stop)

    def keys(self):
        return sorted(self.repo.snapshot.prices)

    def test_missing_category_keeps_previous_prices(self):
        self.repo.fetch()
        self.server.missing = {"Currency"}
        snap = self.repo.fetch()
        self.assertEqual(self.keys(), ["old currency", "old runes"])
        self.assertEqual(snap.failed, ("Currency",))

    def test_total_failure_keeps_prices_and_their_time(self):
        before = self.repo.fetch()
        for broken in ({"down": True}, {"missing": set(TYPES)}):
            with self.subTest(broken=broken), mock.patch.multiple(self.server, **broken):
                snap = self.repo.fetch()
                self.assertEqual((snap.prices, snap.fetched_at, snap.failed),
                                 (before.prices, before.fetched_at, TYPES))

    def test_changing_league_never_shows_old_prices(self):
        self.repo.fetch()
        self.server.down = True
        self.repo.league = "new"
        self.assertEqual(self.keys(), [])
        self.repo.fetch()
        self.assertEqual(self.keys(), [])

    def slow_first_round(self, between):
        """รอบแรกค้างอยู่กลางทาง ระหว่างนั้นทำ between() แล้วค่อยปล่อยให้จบ."""
        started, release = threading.Event(), threading.Event()

        def slow(league, timeout):
            feed = self.server(league, timeout)
            if not started.is_set():
                started.set()
                release.wait(5)
            return feed

        with mock.patch.object(repository, "fetch_prices", slow):
            worker = threading.Thread(target=self.repo.fetch)
            worker.start()
            self.assertTrue(started.wait(5))
            between()
            release.set()
            worker.join(5)

    def test_late_result_of_old_league_is_dropped(self):
        def switch():
            self.repo.league = "new"
            self.repo.fetch()

        self.slow_first_round(switch)
        self.assertEqual(self.keys(), ["new currency", "new runes"])

    def test_late_round_does_not_overwrite_a_newer_one(self):
        def newer():
            self.server.value = 2.0
            self.repo.fetch()

        self.slow_first_round(newer)
        self.assertEqual(self.repo.snapshot.prices["old runes"].divine_value, 2.0)

    def test_next_round_comes_after_the_servers_hourly_one(self):
        self.repo.refresh()
        self.assertAlmostEqual(self.repo._timer.interval, FRESH_SECONDS, delta=2)
        self.server.age = 1800
        self.repo.refresh()
        self.assertAlmostEqual(self.repo._timer.interval, FRESH_SECONDS - 1800, delta=2)
        self.server.age = 5 * 3600  # เซิร์ฟเวอร์ไม่มีของใหม่ -> ไม่ถามถี่
        self.repo.refresh()
        self.assertEqual(self.repo._timer.interval, MIN_SECONDS)

    def test_missing_category_does_not_ask_again_early(self):
        self.server.missing = {"Runes"}
        self.repo.refresh()
        self.assertAlmostEqual(self.repo._timer.interval, FRESH_SECONDS, delta=2)

    def test_retry_backs_off_but_not_past_the_normal_round(self):
        self.server.down = True
        waits = []
        for _ in range(9):
            self.repo.refresh()
            waits.append(self.repo._timer.interval)
        self.assertEqual(waits[:3], [60, 120, 240])
        self.assertEqual(waits[-1], FRESH_SECONDS)
        self.server.down = False
        self.repo.refresh()
        self.assertEqual(self.repo._retries, 0)

    def test_silent_server_is_asked_once_more_at_once(self):
        for answers, tries, found in (([PriceTimeout("late"), None], 2, True),
                                      ([PriceTimeout("late")] * 2, 2, False),
                                      ([PriceFetchError("HTTP 503")], 1, False)):  # ตอบมาแล้ว ไม่ถามซ้ำ
            fake = mock.Mock(side_effect=[self.server("old", 1) if a is None else a for a in answers])
            with self.subTest(answers=answers), mock.patch.object(repository, "fetch_prices", fake):
                self.assertEqual(not self.repo.fetch().failed, found)
                self.assertEqual(fake.call_count, tries)
                self.assertEqual(fake.call_args_list[0].args[1], repository.FIRST_TIMEOUT)

    def test_manual_refresh_replaces_the_running_timer(self):
        self.repo.refresh()
        old = self.repo._timer
        self.repo.refresh()
        self.assertTrue(old.finished.is_set())  # ตัวเดิมถูกยกเลิก

    def test_stopped_repo_does_not_schedule_again(self):
        self.repo.refresh()
        self.repo.stop()
        self.repo.refresh()
        self.assertIsNone(self.repo._timer)


if __name__ == "__main__":
    unittest.main()
