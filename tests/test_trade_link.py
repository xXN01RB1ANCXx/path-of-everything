"""เทสต์ค้นตลาด (F10): อ่านม็อดจากข้อความไอเทม -> ลิงก์เว็บเทรด -> หน้าต่างเลือกม็อด (offline)."""

import base64
import gzip
import json
import os
import tempfile
import tkinter as tk
import unittest
from unittest import mock

from poe_price import app, trade_link
from poe_price.capture import Monitor
from poe_price.config import AppConfig
from poe_price.item_text import parse_item_text
from poe_price.trade_link import build_query, build_url, default_picks, match_line, parse_mods, parse_properties
from poe_price.trade_window import TradeWindow, badge, read_limit, show_limit

RING = """Item Class: Rings
Rarity: Rare
Test Loop
Sapphire Ring
--------
Quality (Mana Modifiers): +20% (augmented)
--------
Requires: Level 60
--------
Item Level: 80
--------
{ Implicit Modifier — Elemental, Cold, Resistance }
+25(20-30)% to Cold Resistance
--------
{ Prefix Modifier "Blue" (Tier: 2) — Mana — 20% Increased }
+142(140-149) to maximum Mana
{ Fractured Prefix Modifier "Athlete's" (Tier: 1) — Life }
+115(100-119) to maximum Life
{ Suffix Modifier "of Skill" (Tier: 3) — Caster, Speed }
15(13-16)% increased Cast Speed
{ Suffix Modifier "of Nothing" (Tier: 4) }
12% increased Imaginary Sock Size
"""

SHIELD = """Item Class: Shields
Rarity: Unique
Test Ward
Sigil Crest Shield
--------
Block chance: 25%
Energy Shield: 1,204 (augmented)
--------
Requires: Level 54, 66 Int
--------
Sockets: S S
--------
Item Level: 70
--------
+1 to Level of all Curse Skills (rune)
--------
Grants Skill: Parry
--------
88% increased Energy Shield
20% reduced Attribute Requirements
--------
A story that is not a modifier.
"""

LEAGUE = "Test League"


def load(text):
    item = parse_item_text(text)
    return item, parse_mods(text, item.item_class)


def decode(url):
    token = url.rsplit("/", 1)[1]
    return json.loads(gzip.decompress(base64.urlsafe_b64decode(token + "=" * (-len(token) % 4))))


class ModTests(unittest.TestCase):
    def by_text(self, mods, words):
        return next(m for m in mods if words in m.text)

    def test_advanced_text(self):
        _, mods = load(RING)
        self.assertEqual([m.kind for m in mods], ["implicit", "explicit", "fractured", "explicit", "explicit"])
        life = self.by_text(mods, "Life")
        self.assertEqual((life.value, life.tier), (115, 1))
        self.assertIn("explicit.stat_3299347043", life.ids)
        self.assertIn("fractured.stat_3299347043", life.ids)
        self.assertEqual(self.by_text(mods, "Cold").ids, ("implicit.stat_4220027924",))

    def test_catalyst_quality_is_added(self):
        _, mods = load(RING)
        self.assertEqual(self.by_text(mods, "Mana").value, 170)  # 142 * 1.2 = 170.4

    def test_unknown_mod_is_kept_but_not_searchable(self):
        _, mods = load(RING)
        self.assertEqual(self.by_text(mods, "Sock").ids, ())

    def test_plain_text_skips_story_and_requirements(self):
        _, mods = load(SHIELD)
        self.assertEqual([m.text for m in mods], [
            "+1 to Level of all Curse Skills", "Grants Skill: Parry",
            "88% increased Energy Shield", "20% reduced Attribute Requirements"])
        self.assertTrue(all(m.ids for m in mods))
        self.assertEqual(mods[1].ids, ("skill.parry",))

    def test_reduced_is_searched_as_negative_increase(self):
        _, mods = load(SHIELD)
        self.assertEqual((mods[3].value, mods[3].at_most), (-20, True))
        self.assertEqual(mods[3].limit(True), -18)

    def test_damage_range_uses_the_average(self):
        mod = match_line("Adds 3 to 8 Fire damage to Attacks", "explicit", "Rings")
        self.assertEqual(mod.value, 5.5)

    def test_broad_never_allows_more_than_ten_percent(self):
        mod = match_line("+115 to maximum Life", "explicit", "Rings")
        self.assertEqual((mod.limit(False), mod.limit(True)), (115, 104))

    def test_thai_text_matches_nothing(self):
        self.assertEqual(parse_mods("ชนิดไอเทม: แหวน\n--------\nพลังชีวิตสูงสุด +100", "แหวน"), [])

    def test_properties(self):
        self.assertEqual([(m.ids, m.value) for m in parse_properties(SHIELD)],
                         [(("es",), 1204), (("rune_sockets",), 2)])

    def test_best_tiers_are_ticked_for_rares_only(self):
        item, mods = load(RING)
        self.assertEqual(default_picks(item, mods), {1, 2, 3})
        item, mods = load(SHIELD)
        self.assertEqual(default_picks(item, mods), set())

    def test_every_group_letter_in_the_table_is_known(self):
        from poe_price.trade_stats import STATS

        letters = {c for line in STATS.splitlines() for code in line.split("\t")[0].split(" ")
                   for c in code.split(":")[0]}
        self.assertLessEqual(letters, set(trade_link.GROUPS))


class QueryTests(unittest.TestCase):
    def test_rare_is_searched_by_category_or_base(self):
        item, mods = load(RING)
        query = build_query(item, [(mods[0], 20.0)])
        self.assertEqual(query["filters"]["type_filters"]["filters"]["category"]["option"], "accessory.ring")
        self.assertEqual(query["stats"][0]["filters"],
                         [{"id": "implicit.stat_4220027924", "value": {"min": 20}}])
        query = build_query(item, [], same_base=True)
        self.assertEqual(query["type"], "Sapphire Ring")
        self.assertNotIn("filters", query)

    def test_same_mod_from_any_source_counts(self):
        item, mods = load(RING)
        group = build_query(item, [(mods[2], 115.0)])["stats"][1]
        self.assertEqual((group["type"], group["value"]), ("count", {"min": 1}))

    def test_unique_is_searched_by_name_with_explicit_mods(self):
        item, mods = load(SHIELD)
        query = build_query(item, [(mods[2], 79.0), (parse_properties(SHIELD)[0], 1000.0)])
        self.assertEqual((query["name"], query["type"]), ("Test Ward", "Sigil Crest Shield"))
        ids = [f["id"] for group in query["stats"] for f in group["filters"]]
        self.assertTrue(ids and all(i.startswith("explicit.") for i in ids))
        self.assertEqual(query["filters"]["equipment_filters"]["filters"], {"es": {"min": 1000}})

    def test_link_carries_the_query(self):
        item, mods = load(RING)
        query = build_query(item, [(mods[0], None)])
        with mock.patch("socket.socket", side_effect=AssertionError("network")):
            url = build_url(LEAGUE, query)
        self.assertTrue(url.startswith("https://www.pathofexile.com/trade2/search/poe2/Test%20League/"))
        self.assertEqual(decode(url), query)


class LimitTests(unittest.TestCase):
    def test_read_and_show(self):
        self.assertEqual((read_limit(" 1,204 "), read_limit("5.5"), read_limit("-18")), (1204, 5.5, -18))
        self.assertIsNone(read_limit(" "))
        for bad in ("abc", "inf", "nan", "1-2"):
            with self.assertRaises(ValueError):
                read_limit(bad)
        self.assertEqual((show_limit(None), show_limit(100.0), show_limit(5.5)), ("", "100", "5.5"))


class WindowTests(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        self.root.withdraw()
        self.addCleanup(self.root.destroy)
        self.opened = []

    def window(self, text):
        win = TradeWindow(self.root, parse_item_text(text), text, LEAGUE,
                          lambda url: self.opened.append(decode(url)) or True)
        win.withdraw()  # เทสต์ไม่ต้องให้หน้าต่างโผล่จริง
        return win

    def test_opens_with_ticked_mods_and_edited_limit(self):
        win = self.window(RING)
        self.assertEqual(win.limits[2].get(), "104")
        win.limits[2].set("90")
        win.open_site()
        limits = [f.get("value") for group in self.opened[0]["stats"] for f in group["filters"]]
        self.assertIn({"min": 90}, limits)

    def test_exact_refills_the_limits(self):
        win = self.window(RING)
        win.broad.set(False)
        win.fill_limits()
        self.assertEqual(win.limits[2].get(), "115")

    def test_bad_number_or_nothing_ticked_opens_nothing(self):
        win = self.window(RING)
        win.limits[2].set("many")
        win.open_site()
        for tick in win.ticks:
            tick.set(False)
        win.open_site()
        self.assertEqual(self.opened, [])
        win.same_base.set(True)
        win.open_site()
        self.assertEqual(self.opened[0]["type"], "Sapphire Ring")

    def test_unique_needs_no_tick(self):
        win = self.window(SHIELD)
        win.open_site()
        self.assertEqual(self.opened[0]["name"], "Test Ward")

    def test_window_stays_on_the_game_monitor(self):
        win = self.window(RING)
        with mock.patch.object(win, "geometry") as geometry:
            win.place(-10, 1070, Monitor(-1920, 0, 1920, 1080))
        x, y = (int(n) for n in geometry.call_args.args[0][1:].split("+"))
        self.assertLessEqual(x + win.winfo_reqwidth(), 0)
        self.assertLessEqual(y + win.winfo_reqheight(), 1080)
        self.assertGreaterEqual(x, -1920)

    def test_badge(self):
        _, mods = load(RING)
        self.assertEqual([badge(m) for m in mods[:3]], ["ติดฐาน", "T2", "T1 fractured"])


class MarketKeyTests(unittest.TestCase):
    def setUp(self):
        self.app = app.App.__new__(app.App)
        self.app.config = AppConfig()
        self.app._status = mock.Mock()

    def test_key_without_item_explains_what_to_do(self):
        self.app._open_market()
        self.assertIn("Ctrl+C", self.app._status.call_args.args[0])

    def test_currency_is_not_searched_by_mods(self):
        text = "Item Class: Stackable Currency\nRarity: Currency\nDivine Orb\n--------\nStack Size: 1/10"
        self.app._last_item = (parse_item_text(text), text)
        self.app._open_market()
        self.assertIn("Divine Orb", self.app._status.call_args.args[0])
        self.assertIsNone(self.app._market_win)

    def test_same_item_reuses_the_window(self):
        win = self.app._market_win = mock.Mock(key=RING, league=self.app.config.league)
        self.app._last_item = (parse_item_text(RING), RING)
        self.app._open_market()
        win.raise_up.assert_called_once_with()
        win.destroy.assert_not_called()

    def load_config(self, data):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "config.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            return AppConfig.load(path)

    def test_old_config_gets_a_free_key(self):
        self.assertEqual(self.load_config({}).market_key, "F10")
        keys = ("toggle_key", "currency_key", "icon_key", "settings_key", "market_key")
        for data in ({"settings_key": "F10"}, {"settings_key": "F7"},
                     {"toggle_key": "F7", "currency_key": "F10"},
                     {"toggle_key": "F10", "currency_key": "F11", "settings_key": "F12"}):
            cfg = self.load_config(data)
            self.assertEqual(len({getattr(cfg, k) for k in keys}), 5, data)


if __name__ == "__main__":
    unittest.main()
