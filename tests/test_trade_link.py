"""เทสต์เช็คไอเทม (Ctrl+C / F10): อ่านม็อดจากข้อความไอเทม -> ลิงก์เว็บเทรด -> หน้าต่าง (offline)."""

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
from poe_price.clip_price import ClipQuote
from poe_price.config import AppConfig
from poe_price.item_text import parse_item_text
from poe_price.models import PriceEntry, PriceSnapshot
from poe_price.trade_link import (LISTED, PRICES, STATUSES, Listing, build_query, build_url, default_picks, match_line,
                                  parse_mods, parse_properties, parse_waystone)
from poe_price.trade_window import TradeWindow, badge, read_limit, sections, show_limit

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

GLOVES = """Item Class: Gloves
Rarity: Rare
Test Grip
Ringmail Gauntlets
--------
Armour: 120 (augmented)
--------
Item Level: 80
--------
{ Suffix Modifier "of the Prefix" (Tier: 4) — Elemental, Fire, Resistance }
+28(26-30)% to Fire Resistance
{ Desecrated Prefix Modifier "Hybrid" (Tier: 2) — Life, Defences }
20(18-22)% increased Armour
+30(25-35) to maximum Life
{ Crafted Prefix Modifier "Blue" (Tier: 3) — Mana }
+50(45-55) to maximum Mana
"""

# ค่าเดียวกับสองใบในวิดีโอของผู้ใช้ (ใบแรกไม่มี Pack Size ใบที่สองไม่มี Monster Rarity)
WAYSTONE = """Item Class: Waystones
Rarity: Rare
Chaos Course
Waystone (Tier 16)
--------
Monster Level: 80
Revives Available: 0 (augmented)
Item Rarity: +26% (augmented)
Monster Rarity: +55% (augmented)
Monster Effectiveness: +13% (augmented)
Waystone Drop Chance: +80% (augmented)
--------
Item Level: 81
--------
{ Prefix Modifier "Stunning" (Tier: 1) }
Monsters have 96(90-100)% increased Stun Buildup
{ Suffix Modifier "of Armour" (Tier: 1) }
Monsters are Armoured
--------
Can be used in a Map Device, allowing you to enter a Map.
--------
Corrupted
"""
PACKED = WAYSTONE.replace("Monster Rarity: +55% (augmented)", "Pack Size: +19%").replace("+26%", "+28%")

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

    def test_prefix_and_suffix(self):
        _, mods = load(RING)
        self.assertEqual([m.affix for m in mods], ["", "prefix", "prefix", "suffix", "suffix"])
        _, mods = load(GLOVES)  # คำว่า Prefix ในชื่อม็อดไม่นับ
        self.assertEqual([(m.affix, m.continues) for m in mods],
                         [("suffix", False), ("prefix", False), ("prefix", True), ("prefix", False)])
        self.assertEqual({m.affix for m in load(SHIELD)[1]}, {""})

    def test_sections_group_the_rows(self):
        mods = load(GLOVES)[1] + parse_properties(GLOVES)
        self.assertEqual(sections(mods), [("prefix", [1, 2, 3]), ("suffix", [0]), ("property", [4])])
        self.assertEqual([name for name, _ in sections(load(RING)[1])], ["", "prefix", "suffix"])
        self.assertEqual(sections(load(SHIELD)[1]), [("", [0, 1, 2, 3])])

    def test_roll_quality_from_the_range(self):
        _, mods = load(RING)
        self.assertEqual([m.roll and round(m.roll) for m in mods], [50, 22, 79, 67, None])
        for text, want in (("+9(7-13)% to Chaos Resistance", 33), ("+115 to maximum Life", None),
                           ("25(15-25)% reduced Attribute Requirements", 100),
                           ("25(25-15)% reduced Attribute Requirements", 100),
                           ("Adds 2(1-3) to 8(8-10) Fire damage to Attacks", 25),
                           ("-15(-20--10)% to Fire Resistance", 50)):
            mod = match_line(text, "explicit", "Rings")
            self.assertEqual(mod.roll and round(mod.roll), want, text)
            self.assertNotIn("(", mod.text)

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
        query = build_query(item, [(mods[0], 20.0, None)])
        self.assertEqual(query["filters"]["type_filters"]["filters"]["category"]["option"], "accessory.ring")
        self.assertEqual(query["stats"][0]["filters"],
                         [{"id": "implicit.stat_4220027924", "value": {"min": 20}}])
        query = build_query(item, [], same_base=True)
        self.assertEqual(query["type"], "Sapphire Ring")
        self.assertNotIn("filters", query)

    def test_same_mod_from_any_source_counts(self):
        item, mods = load(RING)
        group = build_query(item, [(mods[2], 115.0, None)])["stats"][1]
        self.assertEqual((group["type"], group["value"]), ("count", {"min": 1}))

    def test_unique_is_searched_by_name_with_explicit_mods(self):
        item, mods = load(SHIELD)
        query = build_query(item, [(mods[2], 79.0, None), (parse_properties(SHIELD)[0], 1000.0, None)])
        self.assertEqual((query["name"], query["type"]), ("Test Ward", "Sigil Crest Shield"))
        ids = [f["id"] for group in query["stats"] for f in group["filters"]]
        self.assertTrue(ids and all(i.startswith("explicit.") for i in ids))
        self.assertEqual(query["filters"]["equipment_filters"]["filters"], {"es": {"min": 1000}})

    def test_min_and_max(self):
        item, mods = load(RING)
        query = build_query(item, [(mods[0], 20.0, 27.5)])
        self.assertEqual(query["stats"][0]["filters"][0]["value"], {"min": 20, "max": 27.5})

    def test_listing_filters(self):
        item, _ = load(RING)
        query = build_query(item, [])
        self.assertEqual(query["status"], {"option": "securable"})
        self.assertNotIn("trade_filters", query["filters"])
        query = build_query(item, [], listing=Listing("online", "divine", "1day"))
        self.assertEqual(query["status"], {"option": "online"})
        self.assertEqual(query["filters"]["trade_filters"]["filters"],
                         {"price": {"option": "divine"}, "indexed": {"option": "1day"}})

    def test_link_carries_the_query(self):
        item, mods = load(RING)
        query = build_query(item, [(mods[0], None, None)])
        with mock.patch("socket.socket", side_effect=AssertionError("network")):
            url = build_url(LEAGUE, query)
        self.assertTrue(url.startswith("https://www.pathofexile.com/trade2/search/poe2/Test%20League/"))
        self.assertEqual(decode(url), query)


class WaystoneTests(unittest.TestCase):
    def values(self, text):
        return {m.ids[0] if m.ids else None: m for m in parse_waystone(text, parse_item_text(text))}

    def test_reads_every_value_the_item_has_and_no_other(self):
        self.assertEqual({code: m.value for code, m in self.values(WAYSTONE).items()}, {
            "map_tier": 16, None: 80, "map_revives": 0, "map_iir": 26, "map_rare_monsters": 55,
            "map_magic_monsters": 13, "map_bonus": 80})
        packed = self.values(PACKED)
        self.assertEqual((packed["map_packsize"].value, packed["map_iir"].value), (19, 28))
        self.assertNotIn("map_rare_monsters", packed)
        self.assertEqual(packed["map_packsize"].text, "Pack Size: +19%")

    def test_limits(self):
        found = self.values(WAYSTONE)
        self.assertEqual(found["map_iir"].limits(True), (24, None))      # 26 - 10% = 23.4
        self.assertEqual(found["map_iir"].limits(False), (26, None))
        self.assertEqual(found["map_revives"].limits(True), (None, 0))   # น้อย = ม็อดเยอะ
        self.assertEqual(found["map_tier"].limits(True), (16, 16))       # Broad ไม่ลดเทียร์

    def test_other_items_have_none(self):
        self.assertEqual(self.values(RING.replace("Item Level: 80", "Item Rarity: +26%")), {})

    def test_magic_normal_and_thai_still_know_the_tier(self):
        magic = WAYSTONE.replace("Rarity: Rare\nChaos Course\nWaystone (Tier 16)",
                                 "Rarity: Magic\nStunning Waystone (Tier 15) of Armour")
        normal = "Item Class: Waystones\nRarity: Normal\nWaystone (Tier 3)\n--------\nItem Level: 68"
        thai = "ชนิดไอเทม: ศิลานำทาง\nความหายาก: แรร์\nChaos Course\nศิลานำทาง (ระดับ 16)\n--------\nระดับมอนสเตอร์: 80"
        for text, tier in ((magic, 15), (normal, 3), (thai, 16)):
            self.assertEqual(self.values(text)["map_tier"].value, tier)
            query = build_query(parse_item_text(text), [(m, *m.limits(True)) for m in self.values(text).values() if m.ids])
            self.assertEqual(query["filters"]["map_filters"]["filters"]["map_tier"], {"min": tier, "max": tier})

    def test_query_uses_the_waystone_category_and_filters(self):
        item, mods = load(PACKED)
        found = self.values(PACKED)
        picks = [(found[c], *found[c].limits(True)) for c in ("map_tier", "map_iir", "map_packsize", "map_magic_monsters")]
        query = build_query(item, [*picks, (mods[0], 87.0, None)])
        self.assertNotIn("type", query)
        self.assertEqual(query["filters"], {
            "type_filters": {"filters": {"category": {"option": "map.waystone"}}},
            "map_filters": {"filters": {"map_tier": {"min": 16, "max": 16}, "map_iir": {"min": 26},
                                        "map_packsize": {"min": 18}, "map_magic_monsters": {"min": 12}}}})
        ids = [f["id"] for group in query["stats"] for f in group["filters"]]
        self.assertTrue(ids and not any(i.startswith("map_") for i in ids))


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
        self.assertEqual((win.lows[2].get(), win.highs[2].get()), ("104", ""))
        win.lows[2].set("90")
        win.highs[2].set("110")
        win.open_site()
        limits = [f.get("value") for group in self.opened[0]["stats"] for f in group["filters"]]
        self.assertIn({"min": 90, "max": 110}, limits)

    def texts(self, widget):
        found = [str(widget.cget("text"))] if "text" in widget.keys() else []
        return found + [text for child in widget.winfo_children() for text in self.texts(child)]

    def test_prefix_and_suffix_headings(self):
        shown = self.texts(self.window(GLOVES))
        rows = [shown.index(text) for text in ("PREFIX", "2 ม็อด", "+30 to maximum Life", "+50 to maximum Mana", "SUFFIX",
                                               "1 ม็อด", "+28% to Fire Resistance", "ค่ารวมของชิ้นนี้")]
        self.assertEqual(rows, sorted(rows))
        self.assertIn("+ T2 desecrated", shown)
        self.assertNotIn("PREFIX", self.texts(self.window(SHIELD)))

    def test_waystone_values_come_first_and_only_the_tier_is_ticked(self):
        win = self.window(WAYSTONE)
        shown = self.texts(win)
        rows = [shown.index(text) for text in ("ค่าของ Waystone", "Waystone Tier: 16", "Item Rarity: +26%", "PREFIX", "SUFFIX")]
        self.assertEqual(rows, sorted(rows))
        self.assertIn("Monster Level: 80  (เว็บไม่มีตัวกรองนี้)", shown)
        self.assertFalse(any("เฉพาะฐานเดียวกัน" in text for text in shown))
        win.open_site()
        self.assertEqual(self.opened[0]["filters"]["map_filters"]["filters"], {"map_tier": {"min": 16, "max": 16}})
        self.assertEqual(self.opened[0]["stats"], [{"type": "and", "filters": []}])
        rarity = next(i for i, m in enumerate(win.mods) if m.ids == ("map_iir",))
        win.ticks[rarity].set(True)
        win.lows[rarity].set("20")
        win.open_site()
        self.assertEqual(self.opened[1]["filters"]["map_filters"]["filters"]["map_iir"], {"min": 20})

    def test_normal_waystone_does_not_complain_about_missing_mods(self):
        text = "Item Class: Waystones\nRarity: Normal\nWaystone (Tier 3)\n--------\nItem Level: 68"
        self.assertFalse(any("อ่านม็อดของชิ้นนี้ไม่ได้" in t for t in self.texts(self.window(text))))

    def test_reordered_rows_still_filter_their_own_mod(self):
        win = self.window(GLOVES)
        for i, tick in enumerate(win.ticks):
            tick.set(i == 0)  # suffix: มาก่อนในข้อความ แต่โชว์ทีหลัง
        win.open_site()
        ids = [f["id"] for group in self.opened[0]["stats"] for f in group["filters"]]
        self.assertIn("explicit.stat_3372524247", ids)  # Fire Resistance

    def test_short_text_explains_how_to_get_the_split(self):
        short = "\n".join(line for line in RING.splitlines() if not line.startswith("{"))
        self.assertTrue(any("Advanced Item Descriptions" in text for text in self.texts(self.window(short))))
        self.assertFalse(any("Advanced Item Descriptions" in text for text in self.texts(self.window(RING))))

    def test_reduced_mod_fills_the_max_box(self):
        win = self.window(SHIELD)
        self.assertEqual((win.lows[3].get(), win.highs[3].get()), ("", "-18"))

    def test_min_above_max_opens_nothing(self):
        win = self.window(RING)
        win.highs[2].set("50")
        win.open_site()
        self.assertEqual(self.opened, [])

    def test_chosen_listing_filters_go_into_the_link(self):
        win = self.window(SHIELD)
        for (codes, box), code in zip(win._choices, ("any", "chaos", "3days")):
            box.current(codes.index(code))
            win._choose(mock.Mock(widget=box))
        win.open_site()
        self.assertEqual(win.listing, Listing("any", "chaos", "3days"))
        self.assertEqual(self.opened[0]["status"], {"option": "any"})

    def test_every_listing_choice_has_a_label(self):
        from poe_price import trade_window

        for codes, names in ((STATUSES, trade_window._STATUS), (PRICES, trade_window._PRICE),
                             (LISTED, trade_window._LISTED)):
            self.assertEqual(set(codes), set(names))

    def test_price_box(self):
        entry = PriceEntry(2.0, 600.0, 50.0, listings=1053, trend=(0.0, -50.0, 0.0))
        win = self.window(SHIELD)
        win.show_price(ClipQuote("Test Ward", entry), "chaos", 0)
        self.assertEqual(win.price.cget("text"), "≈ 50 chaos")
        self.assertEqual(win.others.cget("text"), "=  2 divine  ·  600 exalted")
        self.assertIn("25 – 50 chaos", win.week.cget("text"))
        self.assertIn("1,053", win.trust.cget("text"))
        win.show_price(ClipQuote("Test Ward", None, note="no data"), "chaos", None)
        self.assertEqual((win.price.cget("text"), win.week.cget("text"), win.trust.cget("text")), ("no data", "", ""))

    def test_rare_says_there_is_no_price(self):
        win = self.window(RING)
        win.show_price(ClipQuote("Test Loop", None), "chaos", None)
        self.assertNotIn("≈", win.price.cget("text"))
        self.assertIn("rare / magic", win.price.cget("text"))

    def test_opens_beside_the_game_panel_under_the_mouse(self):
        monitor = Monitor(0, 0, 1920, 1080)
        for x, check in ((1700, lambda left, right: right <= 1920 - 669), (200, lambda left, right: left >= 669)):
            win = self.window(RING)
            with mock.patch.object(win, "geometry") as geometry:
                win.place(x, 500, monitor)
            left = int(geometry.call_args.args[0].split("+")[1])
            self.assertTrue(check(left, left + win.winfo_reqwidth()), (x, left))

    def test_exact_refills_the_limits(self):
        win = self.window(RING)
        win.broad.set(False)
        win.fill_limits()
        self.assertEqual(win.lows[2].get(), "115")

    def test_bad_number_or_nothing_ticked_opens_nothing(self):
        win = self.window(RING)
        win.lows[2].set("many")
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

    def test_window_of_another_item_is_replaced(self):
        old = self.app._market_win = mock.Mock(key=RING, league=self.app.config.league, listing=Listing("any"))
        self.app._last_item = (parse_item_text(SHIELD), SHIELD)
        with self.opening() as opened:
            self.app._open_market()
        old.destroy.assert_called_once_with()
        self.assertEqual(opened.call_args.kwargs["listing"], Listing("any"))  # ตัวกรองที่เลือกไว้ตามมาด้วย
        self.assertTrue(opened.call_args.kwargs["focus"])

    def opening(self):
        self.app.overlay = mock.Mock()
        self.app._follow_game = mock.Mock()
        self.app.repo = mock.Mock(snapshot=PriceSnapshot({}, {}, fetched_at=0.0))
        return mock.patch("poe_price.trade_window.open_trade_window")

    def copy(self, text):
        self.app._hide_all, self.app._render_popup = mock.Mock(), mock.Mock()
        with self.opening() as opened:
            self.app.overlay.root.clipboard_get.return_value = text
            self.app._on_clipboard()
        return opened

    def test_copied_item_opens_the_window_without_taking_the_keyboard(self):
        opened = self.copy(RING)
        self.assertFalse(opened.call_args.kwargs["focus"])
        self.app._render_popup.assert_not_called()
        self.assertFalse(self.app._watching)

    def test_copying_the_same_item_again_keeps_the_edits(self):
        win = self.app._market_win = mock.Mock(key=RING)
        self.copy(RING).assert_not_called()
        win.destroy.assert_not_called()
        win.winfo_viewable.return_value = False  # ซ่อนอยู่ = เปิดใหม่ตรงที่เมาส์อยู่
        self.copy(RING).assert_called_once()

    def test_small_label_for_currency_or_when_turned_off(self):
        self.copy("Item Class: Stackable Currency\nRarity: Currency\nDivine Orb\n--------\nStack Size: 1/10"
                  ).assert_not_called()
        self.app._render_popup.assert_called_once_with()
        self.app.config.card_on_copy = False
        self.copy(RING).assert_not_called()
        self.app._render_popup.assert_called_once_with()

    def press(self, inside, escaped=False, game=True):
        win = self.app._market_win = mock.Mock(covers=mock.Mock(return_value=inside))
        self.app._showing, self.app._watching = False, True
        with mock.patch("poe_price.clipboard.pressed", side_effect=lambda vk: (vk == 1) != escaped), \
                mock.patch("poe_price.clipboard.cursor_pos", return_value=(5, 5)), \
                mock.patch("poe_price.capture.game_in_foreground", return_value=game):
            self.app._drop_stale_labels()
        return win.withdraw.called

    def test_click_or_escape_in_the_game_hides_the_window(self):
        self.assertTrue(self.press(inside=False))
        self.assertTrue(self.press(inside=True, escaped=True))
        self.assertFalse(self.press(inside=True))
        self.assertFalse(self.press(inside=False, game=False))  # ไปคลิกโปรแกรมอื่น

    def load_config(self, data):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "config.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            return AppConfig.load(path)

    def test_opening_on_copy_can_be_turned_off(self):
        self.assertTrue(self.load_config({}).card_on_copy)
        self.assertFalse(self.load_config({"card_on_copy": False}).card_on_copy)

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
