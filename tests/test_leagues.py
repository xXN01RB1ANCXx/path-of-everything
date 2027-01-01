"""เทสต์รายชื่อลีก + การย้ายลีกอัตโนมัติ — ป้อน JSON ตัวอย่าง ไม่ยิงเน็ตจริง."""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from poe_price.leagues import parse_league_index

# รูปร่างเดียวกับ /v1/leagues.json ของเซิร์ฟเวอร์ราคา ณ ช่วงลีก Conquerors of Wraeclast
_NOW = json.dumps(
    {
        "current": [
            {"name": "Conquerors of Wraeclast", "hardcore": False},
            {"name": "HC Conquerors of Wraeclast", "hardcore": True},
            {"name": "Standard", "hardcore": False},
            {"name": "Hardcore", "hardcore": True},
        ],
        "ended": [
            {"name": "Forbidden Rites", "hardcore": False},
            {"name": "Runes of Aldur", "hardcore": False},
            {"name": "HC Forbidden Rites", "hardcore": True},
        ],
    }
)

# ช่วงประกาศลีกใหม่แล้ว แต่ลีกเก่ายังไม่จบ: ทั้งสองลีกยังอยู่ในกอง "เล่นอยู่"
_OVERLAP = json.dumps(
    {
        "current": [
            {"name": "Forbidden Rites", "hardcore": False},
            {"name": "Runes of Aldur", "hardcore": False},
            {"name": "Standard", "hardcore": False},
        ],
        "ended": [],
    }
)


class TestSuccessor(unittest.TestCase):
    def setUp(self):
        self.index = parse_league_index(_NOW)

    def test_ended_softcore_moves_to_current_softcore(self):
        self.assertEqual(self.index.successor("Forbidden Rites"), "Conquerors of Wraeclast")

    def test_ended_hardcore_moves_to_current_hardcore(self):
        self.assertEqual(self.index.successor("HC Forbidden Rites"), "HC Conquerors of Wraeclast")

    def test_older_ended_league_also_moves(self):
        self.assertEqual(self.index.successor("Runes of Aldur"), "Conquerors of Wraeclast")

    def test_current_league_stays(self):
        self.assertIsNone(self.index.successor("Conquerors of Wraeclast"))
        self.assertIsNone(self.index.successor("HC Conquerors of Wraeclast"))

    def test_permanent_leagues_stay(self):
        self.assertIsNone(self.index.successor("Standard"))
        self.assertIsNone(self.index.successor("Hardcore"))

    def test_unknown_custom_name_left_alone(self):
        # ชื่อที่ผู้ใช้พิมพ์เอง / ลีกส่วนตัว — ไม่อยู่ในกองไหน ห้ามไปทับ
        self.assertIsNone(self.index.successor("My Private League (PL1234)"))

    def test_match_ignores_case_and_spaces(self):
        self.assertEqual(self.index.successor("  forbidden rites "), "Conquerors of Wraeclast")

    def test_no_move_while_old_league_still_running(self):
        overlap = parse_league_index(_OVERLAP)
        self.assertIsNone(overlap.successor("Runes of Aldur"))

    def test_seasonal_league_wins_over_permanent_ones(self):
        leagues = [{"name": "Standard"}, {"name": "Early Access"}, {"name": "New"}]
        ended = [{"name": "Old"}]
        index = parse_league_index(json.dumps({"current": leagues, "ended": ended}))
        self.assertEqual(index.successor("Old"), "New")
        between_seasons = parse_league_index(json.dumps({"current": leagues[:2], "ended": ended}))
        self.assertEqual(between_seasons.successor("Old"), "Standard")

    def test_no_current_league_of_same_type(self):
        only_softcore = parse_league_index(json.dumps({
            "current": [{"name": "Standard", "hardcore": False}],
            "ended": [{"name": "HC Forbidden Rites", "hardcore": True}],
        }))
        self.assertIsNone(only_softcore.successor("HC Forbidden Rites"))


class TestParseLeagueIndex(unittest.TestCase):
    def test_names_keep_api_order(self):
        self.assertEqual(
            parse_league_index(_NOW).names,
            ["Conquerors of Wraeclast", "HC Conquerors of Wraeclast", "Standard", "Hardcore"],
        )

    def test_skips_bad_entries_and_duplicates(self):
        index = parse_league_index(json.dumps({
            "current": [
                {"name": "Standard"},
                {"name": "standard"},   # ชื่อซ้ำ (ต่างแค่ตัวพิมพ์)
                {"url": "no-name"},
                {"name": ""},
                "not-a-dict",
                None,
            ],
        }))
        self.assertEqual(index.names, ["Standard"])

    def test_hardcore_guessed_from_name_when_flag_missing(self):
        index = parse_league_index(json.dumps({
            "current": [{"name": "New League"}, {"name": "HC New League"}],
            "ended": [{"name": "HC Old League"}],
        }))
        self.assertEqual(index.successor("HC Old League"), "HC New League")

    def test_empty_or_missing_groups(self):
        self.assertEqual(parse_league_index("{}").names, [])
        self.assertEqual(parse_league_index('{"current": null}').names, [])

    def test_non_json_raises_value_error(self):
        # อาจได้หน้า HTML (เช่นหน้าล็อกอิน Wi-Fi) — ต้องเป็น ValueError ให้ client ห่อเป็น
        # PriceFetchError ได้ ไม่ใช่ exception แปลก ๆ ที่หลุดไปฆ่า thread
        with self.assertRaises(ValueError):
            parse_league_index("<!DOCTYPE html><html>challenge</html>")
        with self.assertRaises(ValueError):
            parse_league_index("[]")


if __name__ == "__main__":
    unittest.main()
