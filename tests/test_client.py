"""เทสต์ parse_response — ป้อน JSON ตัวอย่าง ไม่ยิงเน็ตจริง."""

import gzip
import http.client
import io
import json
import os
import re
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from poe_price import client
from poe_price.client import (
    ALL_TYPES,
    EXCHANGE_TYPES,
    UNIQUE_TYPES,
    parse_item_response,
    parse_response,
    variant_key,
)

# จำลองรูปร่าง response ของ poe.ninja PoE2 exchange/current/overview
# ลีกนี้ primary = divine, มี rate exalted ต่อ 1 divine.
_SAMPLE_DIVINE = json.dumps(
    {
        "items": [
            {"id": "a1", "name": "Divine Orb"},
            {"id": "a2", "name": "Exalted Orb"},
            {"id": "a3", "name": "Mirror of Kalandra"},
            {"id": "a4", "name": "Brand New Item"},  # ยังไม่มีข้อมูลซื้อขาย
        ],
        "lines": [
            {"id": "a1", "primaryValue": 1.0},
            {"id": "a2", "primaryValue": 0.005},
            {"id": "a3", "primaryValue": 250.0},
            {"id": "a4", "primaryValue": None},
        ],
        "core": {"primary": "divine", "rates": {"exalted": 200.0, "chaos": 1.0}},
    }
)

# ลีก hardcore: primary = exalted, divine แพงเกินจึงคิดราคาเป็น exalted.
_SAMPLE_EXALTED = json.dumps(
    {
        "items": [{"id": "b1", "name": "Divine Orb"}],
        "lines": [{"id": "b1", "primaryValue": 200.0}],
        "core": {"primary": "exalted", "rates": {"divine": 0.005}},
    }
)


class TestParseResponse(unittest.TestCase):
    def test_divine_primary_prices(self):
        prices = parse_response(_SAMPLE_DIVINE)
        self.assertEqual(prices["divine orb"].divine_value, 1.0)
        self.assertEqual(prices["divine orb"].exalted_value, 200.0)

    def test_exalted_value_rounding(self):
        prices = parse_response(_SAMPLE_DIVINE)
        # 0.005 divine * 200 exalted/divine = 1.0 exalted
        self.assertEqual(prices["exalted orb"].exalted_value, 1.0)
        self.assertEqual(prices["exalted orb"].divine_value, 0.005)

    def test_high_value_item(self):
        prices = parse_response(_SAMPLE_DIVINE)
        self.assertEqual(prices["mirror of kalandra"].divine_value, 250.0)

    def test_chaos_value_from_rate(self):
        prices = parse_response(_SAMPLE_DIVINE)
        # divine orb: 1.0 divine * chaos_rate(1.0) = 1.0 chaos
        self.assertEqual(prices["divine orb"].chaos_value, 1.0)
        # mirror: 250 divine * 1.0 = 250 chaos
        self.assertEqual(prices["mirror of kalandra"].chaos_value, 250.0)

    def test_null_primary_value_marked_no_market_data(self):
        prices = parse_response(_SAMPLE_DIVINE)
        entry = prices["brand new item"]
        self.assertFalse(entry.has_market_data)
        self.assertEqual(entry.divine_value, 0.0)

    def test_exalted_primary_league(self):
        prices = parse_response(_SAMPLE_EXALTED)
        # primaryValue 200 exalted -> divine = 200 * 0.005 = 1.0
        self.assertEqual(prices["divine orb"].exalted_value, 200.0)
        self.assertEqual(prices["divine orb"].divine_value, 1.0)

    def test_keys_are_normalized(self):
        prices = parse_response(_SAMPLE_DIVINE)
        self.assertIn("mirror of kalandra", prices)
        self.assertNotIn("Mirror of Kalandra", prices)


# จำลองรูปร่าง response ของ stash/current/item/overview (ยูนีค/แท็บเล็ต):
# ชื่ออยู่ใน line ตรง ๆ และชื่อเดียวกันมีได้หลายบรรทัด.
def _item_sample(lines, core=None):
    return json.dumps({
        "core": core or {"primary": "divine", "rates": {"exalted": 300.0, "chaos": 25.0}},
        "lines": lines,
    })


class TestParseItemResponse(unittest.TestCase):
    def test_name_and_rate_conversion(self):
        prices = parse_item_response(_item_sample([
            {"name": "Mageblood", "primaryValue": 400.0, "listingCount": 2000, "corrupted": False},
        ]))
        entry = prices["mageblood"]
        self.assertEqual(entry.divine_value, 400.0)
        self.assertEqual(entry.exalted_value, 120000.0)
        self.assertEqual(entry.chaos_value, 10000.0)

    def test_duplicate_name_picks_most_listed(self):
        # ฐานปกติขายเยอะกว่า Runemastered มาก -> ผู้เล่นน่าจะถือฐานปกติ
        prices = parse_item_response(_item_sample([
            {"name": "Indigon", "baseType": "Runemastered Magus Tiara", "primaryValue": 29.0,
             "listingCount": 3, "corrupted": False},
            {"name": "Indigon", "baseType": "Magus Tiara", "primaryValue": 0.5,
             "listingCount": 743, "corrupted": False},
        ]))
        self.assertEqual(prices["indigon"].divine_value, 0.5)

    def test_non_corrupted_preferred_over_more_listings(self):
        prices = parse_item_response(_item_sample([
            {"name": "Headhunter", "primaryValue": 100.0, "listingCount": 900, "corrupted": True},
            {"name": "Headhunter", "primaryValue": 360.0, "listingCount": 191, "corrupted": False},
        ]))
        self.assertEqual(prices["headhunter"].divine_value, 360.0)

    def test_priced_line_preferred_over_unpriced(self):
        prices = parse_item_response(_item_sample([
            {"name": "Overseer Tablet", "variant": "Magic", "primaryValue": None, "listingCount": 10000},
            {"name": "Overseer Tablet", "variant": "Normal", "primaryValue": 2.5, "listingCount": 6},
        ]))
        self.assertTrue(prices["overseer tablet"].has_market_data)
        self.assertEqual(prices["overseer tablet"].divine_value, 2.5)

    def test_unpriced_only_is_marked_no_data(self):
        prices = parse_item_response(_item_sample([{"name": "Brand New Unique", "primaryValue": None}]))
        self.assertFalse(prices["brand new unique"].has_market_data)

    def test_listings_and_week(self):
        entry = parse_item_response(_item_sample([
            {"name": "Mageblood", "primaryValue": 400.0, "listingCount": 2000,
             "sparkLine": {"totalChange": 5, "data": [0, None, -20.5, 5]}}]))["mageblood"]
        self.assertEqual((entry.listings, entry.trend), (2000, (0.0, -20.5, 5.0)))
        entry = parse_response(json.dumps({
            "items": [{"id": "a", "name": "Divine Orb"}],
            "lines": [{"id": "a", "primaryValue": 1.0, "sparkline": {"data": [0, 3]}}],
            "core": {"primary": "divine", "rates": {"exalted": 200.0, "chaos": 1.0}}}))["divine orb"]
        self.assertEqual((entry.listings, entry.trend), (None, (0.0, 3.0)))

    def test_bad_lines_skipped(self):
        prices = parse_item_response(_item_sample([
            "not a dict", {"primaryValue": 1.0}, {"name": "", "primaryValue": 1.0},
            {"name": "Ingenuity", "primaryValue": 1.0},
        ]))
        self.assertEqual(list(prices), ["ingenuity"])

    def test_non_object_raises(self):
        with self.assertRaises(ValueError):
            parse_item_response("[]")

    def test_variant_keys_per_base(self):
        # ราคาแยกตามฐาน (ใช้กับ Ctrl+C) — ชื่ออย่างเดียวยังได้ฐานยอดนิยมเหมือนเดิม
        prices = parse_item_response(_item_sample([
            {"name": "Indigon", "baseType": "Runemastered Magus Tiara", "primaryValue": 29.0,
             "listingCount": 3, "corrupted": False},
            {"name": "Indigon", "baseType": "Magus Tiara", "primaryValue": 0.5,
             "listingCount": 743, "corrupted": False},
        ]))
        self.assertEqual(prices["indigon"].divine_value, 0.5)
        self.assertEqual(prices[variant_key("Indigon", "Runemastered Magus Tiara")].divine_value, 29.0)
        self.assertEqual(prices[variant_key("Indigon", "Magus Tiara")].divine_value, 0.5)


class TestTypes(unittest.TestCase):
    def test_exchange_types_come_first(self):
        # ชื่อซ้ำข้ามหมวด หมวดแรกชนะ — ราคา exchange ต้องชนะราคายูนีคแบบคร่าว ๆ
        self.assertEqual(ALL_TYPES[: len(EXCHANGE_TYPES)], EXCHANGE_TYPES)
        self.assertEqual(set(ALL_TYPES), set(EXCHANGE_TYPES) | set(UNIQUE_TYPES))


def _feed(**changes) -> dict:
    sample = json.loads(_SAMPLE_DIVINE)
    return {"league": "L", "fetchedAt": 1000, "types": {
        "Currency": {"at": 1000, "data": sample},
        "UncutGems": {"at": 1000, "data": sample},
        "UniqueArmours": {"at": 1000, "data": {"core": {}, "lines": [{"name": "Indigon", "primaryValue": 1.0}]}},
    }, **changes}


class TestParseFeed(unittest.TestCase):
    def test_every_category_goes_to_its_parser(self):
        parts = client.parse_feed(json.dumps(_feed()), 1000).parts
        self.assertEqual(set(parts), {"Currency", "UncutGems", "UniqueArmours"})
        self.assertTrue(parts["Currency"]["divine orb"].stackable)
        self.assertFalse(parts["UncutGems"]["divine orb"].stackable)
        self.assertIn("indigon", parts["UniqueArmours"])

    def test_age_is_measured_with_the_servers_clock(self):
        with mock.patch.object(client.time, "time", lambda: 500_000.0):  # นาฬิกาเครื่องผู้ใช้เพี้ยน
            self.assertEqual(client.parse_feed(json.dumps(_feed()), 1600).fetched_at, 500_000 - 600)
            self.assertEqual(client.parse_feed(json.dumps(_feed()), 900).fetched_at, 500_000)

    def test_broken_or_unknown_category_only_drops_itself(self):
        feed = _feed()
        feed["types"].update({"Runes": {"data": None}, "Idols": {"data": {"lines": [1]}},
                              "Essences": 3, "Future": {"data": {}}})
        self.assertEqual(set(client.parse_feed(json.dumps(feed), 1000).parts),
                         {"Currency", "UncutGems", "UniqueArmours"})

    def test_useless_answers_raise_value_error(self):
        for raw in ("[]", "{}", "<html>", json.dumps(_feed(fetchedAt=None)), json.dumps(_feed(types=[]))):
            with self.subTest(raw=raw[:20]), self.assertRaises(ValueError):
                client.parse_feed(raw, 1000)


class FakeResponse(io.BytesIO):
    def __init__(self, body: bytes, **headers):
        super().__init__(body)
        self.headers = {key.replace("_", "-"): value for key, value in headers.items()}


class TestServerRequests(unittest.TestCase):
    def fetch(self, answer, call=lambda: client.fetch_prices("HC New / Ü")):
        """คืน (ผล, คำขอที่ส่ง)."""
        with mock.patch.object(client.urllib.request, "urlopen", side_effect=[answer]) as urlopen:
            return call(), urlopen.call_args.args[0]

    def test_one_gzip_request_to_our_server(self):
        body = gzip.compress(json.dumps(_feed()).encode())
        feed, req = self.fetch(FakeResponse(body, Content_Encoding="gzip", Date="Thu, 01 Jan 1970 00:20:00 GMT"))
        self.assertEqual(req.full_url, f"{client.PRICE_SERVER}/v1/prices/HC%20New%20%2F%20%C3%9C.json")
        self.assertAlmostEqual(client.time.time() - feed.fetched_at, 200, delta=5)
        self.assertIn("divine orb", feed.parts["Currency"])

    def test_requests_name_the_program_not_a_browser(self):
        headers = client.build_request("/v1/leagues.json").headers
        self.assertTrue(headers["User-agent"].startswith("PathOfEverything/"))
        self.assertNotIn("Referer", headers)

    def test_every_failure_is_a_price_fetch_error(self):
        # exception ที่หลุดไปจะฆ่า thread ตอนเปิดโปรแกรม (บั๊กของ v0.1.8)
        zipped = gzip.compress(b"{}" * 5000)
        answers = (lambda: OSError("down"), TimeoutError, lambda: http.client.IncompleteRead(b""),
                   lambda: FakeResponse(b"<html>"), lambda: FakeResponse(b"\xff"),
                   lambda: FakeResponse(zipped[:-9], Content_Encoding="gzip"),
                   lambda: FakeResponse(b"junk", Content_Encoding="gzip"),
                   lambda: urllib.error.HTTPError("u", 404, "no", {}, None))
        for number, make in enumerate(answers):
            for call in (lambda: client.fetch_prices("L"), client.fetch_league_index):
                with self.subTest(answer=number), self.assertRaises(client.PriceFetchError):
                    self.fetch(make(), call)

    def test_silence_is_told_apart_from_other_failures(self):
        for answer in (TimeoutError("read"), urllib.error.URLError(TimeoutError("connect"))):
            with self.subTest(answer=answer), self.assertRaises(client.PriceTimeout):
                self.fetch(answer)
        with self.assertRaises(client.PriceFetchError) as caught:
            self.fetch(OSError("down"))
        self.assertNotIsInstance(caught.exception, client.PriceTimeout)

    def test_huge_answers_are_refused(self):
        bomb = gzip.compress(bytes(3000))
        with mock.patch.object(client, "_MAX_BYTES", 2000), self.assertRaises(client.PriceFetchError):
            self.fetch(FakeResponse(bomb, Content_Encoding="gzip"))

    def test_league_list(self):
        index, req = self.fetch(FakeResponse(b'{"current":[{"name":"New","hardcore":false}],"ended":[]}'),
                                client.fetch_league_index)
        self.assertEqual((index.names, req.full_url), (["New"], f"{client.PRICE_SERVER}/v1/leagues.json"))


class TestPriceServer(unittest.TestCase):
    """poe.ninja ขอไว้: เครื่องผู้ใช้ไม่ต่อเว็บเขาเอง มีแต่เซิร์ฟเวอร์ของเราที่ดึง."""

    ROOT = Path(__file__).resolve().parent.parent

    def test_address_is_set_and_is_not_poe_ninja(self):
        url = urlsplit(client.PRICE_SERVER)
        self.assertEqual((url.scheme, url.path, url.query), ("https", "", ""))
        self.assertFalse(url.netloc.endswith((".invalid", "poe.ninja")))

    def test_program_has_no_poe_ninja_endpoint(self):
        for path in (self.ROOT / "poe_price").rglob("*.py"):
            source = path.read_text(encoding="utf-8")
            with self.subTest(path=path.name):
                self.assertNotIn("poe.ninja/poe2/api", source)
                self.assertNotIn("https://assets.poe.ninja", source)

    def test_server_fetches_the_same_categories(self):
        source = (self.ROOT / "server" / "worker.js").read_text(encoding="utf-8")
        for name, types in (("EXCHANGE_TYPES", EXCHANGE_TYPES), ("UNIQUE_TYPES", UNIQUE_TYPES)):
            block = re.search(rf"{name} = \[(.*?)\]", source, re.S).group(1)
            self.assertEqual(tuple(re.findall(r'"(\w+)"', block)), types)


if __name__ == "__main__":
    unittest.main()
