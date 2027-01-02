"""ดึงราคาจากเซิร์ฟเวอร์ของโปรแกรมเอง (server/worker.js) แล้ว parse เป็น {key -> PriceEntry}.

ราคาเป็นของ poe.ninja: เซิร์ฟเวอร์ไปดึงมาเก็บชั่วโมงละครั้ง แล้วส่งต่อคำตอบเดิมของ poe.ninja ทุกหมวดในก้อนเดียว.
โปรแกรมบนเครื่องผู้ใช้ห้ามต่อ poe.ninja เอง ไม่ว่ากรณีไหน (เขาขอไว้ ม.ค. 2027) — เซิร์ฟเวอร์ล่มก็ใช้ราคาเดิมไปก่อน.
ใช้ urllib จาก standard library ล้วน ไม่มี dep.

ก้อนที่ได้: {"league", "fetchedAt", "types": {"Currency": {"at", "data": <คำตอบของ poe.ninja>}, ...}}

data ของหมวดแลกเปลี่ยน (EXCHANGE_TYPES):
  items[]      -> { id, name }            ใช้ map id -> ชื่อแสดงผล
  lines[]      -> { id, primaryValue }    ราคาในสกุล primary ของลีก
  core.primary -> "divine" | "exalted"    primaryValue คิดเป็นสกุลไหน
  core.rates   -> { exalted, divine, ... } กี่หน่วยของสกุลนั้น = 1 primary

data ของยูนีค (UNIQUE_TYPES): ไม่มี items[], ชื่ออยู่ใน lines[].name
(+ listingCount, corrupted) ส่วน core เหมือนกัน — ดู parse_item_response.
"""

from __future__ import annotations

import http.client
import json
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from dataclasses import dataclass, replace
from email.utils import parsedate_to_datetime

from . import __version__
from .icon_urls import icon_url
from .leagues import LeagueIndex, parse_league_index
from .models import PriceEntry
from .normalizer import normalize

# เซิร์ฟเวอร์ราคาของโปรแกรม (Cloudflare Worker). เปลี่ยนที่อยู่ = โปรแกรมเวอร์ชันเก่าดึงราคาไม่ได้
PRICE_SERVER = "https://prices.path-of-everything.workers.dev"

# หมวด "GENERAL" ของ poe.ninja ที่ยิง exchange API ได้จริง (ยืนยันครบ 15 หมวดกับลีก
# Conquerors of Wraeclast). รายชื่อหมวดไม่มี API ให้ดึง (ฝังอยู่ใน JS ของหน้าเว็บ) —
# เช็คหมวดใหม่ได้จาก sidebar หมวด General ที่ poe.ninja/poe2/economy. ชื่อไอเทมในแต่ละหมวดมาจาก API ทุกรอบ — ไอเทมใหม่ในหมวดเดิม
# ตีราคาได้เองโดยไม่ต้องแก้โค้ด; ต้องแก้ตรงนี้ (และใน server/worker.js) เฉพาะตอน poe.ninja เพิ่ม "หมวดใหม่".
# ครอบคลุมของที่โผล่ในเกือบทุก panel รวม alloy (อยู่ในหมวด Verisium). ต้นฉบับใช้แค่ 5
# หมวด (Currency/Runes/Expedition/Verisium/UncutGems) เพราะทำเฉพาะ panel Verisium Remnant —
# เราดึงกว้างกว่าเพื่อตีราคาของทั่วไปได้. ปรับชุดได้ผ่าน PriceRepository(types=...).
# ชื่อ type ภายในของ poe.ninja ไม่ตรงกับ slug บน URL เสมอไป — ที่ต่าง:
#   slug omens          -> type "Ritual"    (omen ได้จาก Ritual)
#   slug abyssal-bones  -> type "Abyss"
#   slug breach-catalyst-> type "Breach"
#   slug liquid-emotions-> type "Delirium"
#   slug forgemarks-and-bloodmarks -> type "Forgemarks" (ของลีก Conquerors: Sanguar/Iron/Hide/Gold/Bloodvial)
# (ที่เหลือ slug = PascalCase ของ slug ตรง ๆ). ทุก type ใช้ exchange endpoint + โครงสร้าง JSON เดียวกัน.
EXCHANGE_TYPES: tuple[str, ...] = (
    "Currency", "Fragments", "UncutGems", "LineageSupportGems", "Essences",
    "SoulCores", "Idols", "Runes", "Expedition", "Verisium",
    "Ritual", "Abyss", "Breach", "Delirium", "Forgemarks",
)

# ยูนีค + แท็บเล็ต — อยู่คนละ endpoint ("stash item overview") และ JSON คนละรูป (ชื่ออยู่ใน
# line ตรง ๆ ไม่มี items[] ให้ map id). ราคา = ราคาที่ poe.ninja โชว์ (ไม่ดู roll/corrupt ของชิ้นจริง)
# ชื่อซ้ำ (เช่น ฐานปกติ vs Runemastered, corrupted) เลือกตัวที่ขายกันเยอะสุด.
#   slug unique-relics -> type "UniqueSanctumRelics" (ที่เหลือ PascalCase ของ slug)
UNIQUE_TYPES: tuple[str, ...] = (
    "UniqueWeapons", "UniqueArmours", "UniqueAccessories", "UniqueFlasks",
    "UniqueCharms", "UniqueJewels", "UniqueSanctumRelics", "UniqueTablets",
)
# ไม่ดึง PrecursorTablets: เป็นแท็บเล็ตธรรมดา (~1c) ชื่อเป็นแค่ฐาน ("Expedition Tablet")
# ทำให้ป้ายเมนู "Expedition" ไป prefix-match ได้ราคาผิด ๆ และตัว magic/rare ในเกมมีชื่อ affix อยู่ดี.

# หมวด exchange ที่ซ้อนเป็นกองไม่ได้ (เจม) — ไม่มีเลขจำนวนในช่อง
SINGLE_TYPES: tuple[str, ...] = ("UncutGems", "LineageSupportGems")

# ทุกหมวดที่ดึง. ลำดับสำคัญ: ชื่อซ้ำข้ามหมวด หมวดที่มาก่อนชนะ (exchange ก่อนยูนีค).
ALL_TYPES: tuple[str, ...] = EXCHANGE_TYPES + UNIQUE_TYPES

# บอกชื่อโปรแกรมตรง ๆ ทุกที่ที่ต่อ (ไม่ปลอมเป็นเบราว์เซอร์) — เจ้าของเว็บจะได้รู้ว่าใครเรียก
USER_AGENT = f"PathOfEverything/{__version__} (modified copy of +https://github.com/nokranger/poe-price-check)"
_HEADERS = {"User-Agent": USER_AGENT, "Accept": "application/json", "Accept-Encoding": "gzip"}


# ราคาทั้งลีก ~1.7 MB (บีบแล้ว ~0.3 MB). เกินนี้มาก = ไม่ใช่ข้อมูลของเรา
_MAX_BYTES = 20_000_000


class PriceFetchError(RuntimeError):
    """ดึงข้อมูลไม่สำเร็จ (HTTP error / network / JSON เพี้ยน)."""


class PriceTimeout(PriceFetchError):
    """เซิร์ฟเวอร์เงียบเกินเวลา (ต่อใหม่ทันทีมักได้ ต่างจาก HTTP error ที่ถามซ้ำก็ได้คำตอบเดิม)."""


@dataclass(frozen=True)
class PriceFeed:
    """ราคาทั้งลีกจากเซิร์ฟเวอร์หนึ่งก้อน. หมวดที่ไม่มีใน parts = เซิร์ฟเวอร์ยังไม่มีให้."""

    fetched_at: float  # epoch ตามนาฬิกาเครื่องนี้ ที่เซิร์ฟเวอร์ดึงจาก poe.ninja
    parts: dict[str, dict[str, PriceEntry]]


def build_request(path: str) -> urllib.request.Request:
    return urllib.request.Request(PRICE_SERVER + path, headers=_HEADERS)


def _get(path: str, timeout: float) -> tuple[bytes, float]:
    """(เนื้อหา, เวลาของเซิร์ฟเวอร์). ทุกความผิดพลาด -> PriceFetchError.

    ต้องห่อทุกแบบ (เน็ตหลุดกลางทาง, gzip ขาด ฯลฯ) ไม่ใช่แค่ HTTP/URL error —
    ผู้เรียกรันบน background thread ตอนเปิดโปรแกรม ถ้ามี exception หลุดไป thread จะตาย
    แล้วสถานะบนจอค้างที่ "กำลังดึงราคาครั้งแรก…" ตลอด (บั๊กของ v0.1.8).
    """
    try:
        with urllib.request.urlopen(build_request(path), timeout=timeout) as resp:
            raw = resp.read(_MAX_BYTES + 1)
            zipped = resp.headers.get("Content-Encoding", "").lower() == "gzip"
            now = _http_date(resp.headers.get("Date"))
        if zipped:
            unzip = zlib.decompressobj(31)
            raw = unzip.decompress(raw, _MAX_BYTES + 1)
            if len(raw) <= _MAX_BYTES and not unzip.eof:
                raise ValueError("truncated gzip")
        if len(raw) > _MAX_BYTES:
            raise ValueError("response too large")
        return raw, now
    except urllib.error.HTTPError as exc:
        raise PriceFetchError(f"{path}: HTTP {exc.code}") from exc
    except (OSError, ValueError, zlib.error, http.client.HTTPException) as exc:
        late = isinstance(exc, TimeoutError) or isinstance(getattr(exc, "reason", None), TimeoutError)
        raise (PriceTimeout if late else PriceFetchError)(f"{path}: {exc!r}") from exc


def _http_date(value: str | None) -> float:
    try:
        return parsedate_to_datetime(value).timestamp()
    except (TypeError, ValueError):
        return time.time()


def fetch_prices(league: str, timeout: float = 30.0) -> PriceFeed:
    """ดึงราคาทั้งลีก (คำขอเดียว). ถ้า fail จะ raise PriceFetchError."""
    raw, server_now = _get(f"/v1/prices/{urllib.parse.quote(league, safe='')}.json", timeout)
    try:
        return parse_feed(raw, server_now)
    except ValueError as exc:
        raise PriceFetchError(f"{league}: {exc!r}") from exc


def parse_feed(raw: bytes | str, server_now: float) -> PriceFeed:
    """แปลงก้อนของเซิร์ฟเวอร์. หมวดไหนเพี้ยน ทิ้งเฉพาะหมวดนั้น. raise ValueError ถ้าใช้ไม่ได้ทั้งก้อน."""
    obj = json.loads(raw)
    if not isinstance(obj, dict) or not isinstance(obj.get("types"), dict):
        raise ValueError("price feed: expected an object with types")
    fetched_at = obj.get("fetchedAt")
    if isinstance(fetched_at, bool) or not isinstance(fetched_at, (int, float)):
        raise ValueError("price feed: no fetchedAt")
    parts: dict[str, dict[str, PriceEntry]] = {}
    for kind in ALL_TYPES:
        try:
            parts[kind] = _parse_type(kind, obj["types"][kind]["data"])
        except KeyError:
            continue
        except (TypeError, ValueError, AttributeError) as exc:
            print(f"[prices] {kind}: {exc!r}")
    # นับอายุด้วยนาฬิกาของเซิร์ฟเวอร์ แล้วค่อยแปลงเป็นเวลาของเครื่องนี้ (นาฬิกาผู้ใช้อาจเพี้ยน)
    return PriceFeed(time.time() - max(0.0, server_now - fetched_at), parts)


def _parse_type(kind: str, data: dict) -> dict[str, PriceEntry]:
    if kind in UNIQUE_TYPES:
        return parse_item_response(data)
    prices = parse_response(data)
    if kind in SINGLE_TYPES:
        return prices
    return {key: replace(entry, stackable=True) for key, entry in prices.items()}


def fetch_league_index(timeout: float = 10.0) -> LeagueIndex:
    """รายชื่อลีก (เล่นอยู่ + จบแล้ว) จากเซิร์ฟเวอร์ราคา. ทุกความผิดพลาด -> PriceFetchError."""
    raw, _ = _get("/v1/leagues.json", timeout)
    try:
        return parse_league_index(raw)
    except ValueError as exc:
        raise PriceFetchError(f"leagues: {exc!r}") from exc


def parse_response(raw: str | dict) -> dict[str, PriceEntry]:
    """แปลงคำตอบของ poe.ninja (JSON string หรือที่ parse แล้ว) -> {key -> PriceEntry}."""
    result: dict[str, PriceEntry] = {}
    obj = json.loads(raw) if isinstance(raw, str) else raw

    # id -> ชื่อแสดงผล
    name_map: dict[str, str] = {}
    for item in obj.get("items") or []:
        item_id = item.get("id")
        name = item.get("name")
        if item_id is not None and name is not None:
            name_map[item_id] = name

    to_entry = _entry_converter(obj.get("core") or {})
    for line in obj.get("lines") or []:
        line_id = line.get("id")
        if line_id is None or line_id not in name_map:
            continue
        key = normalize(name_map[line_id])
        if not key:
            continue
        result[key] = replace(to_entry(line.get("primaryValue"), icon_url(key)),
                              trend=_trend(line), traded=_traded(line))

    return result


def parse_item_response(raw: str | dict) -> dict[str, PriceEntry]:
    """แปลง JSON ของ stash item overview (ยูนีค/แท็บเล็ต) -> {key -> PriceEntry}.

    ชื่อเดียวกันมีได้หลายบรรทัด (ฐานต่าง / Runemastered / corrupted / Normal-Magic-Rare)
    แต่ OCR อ่านได้แค่ชื่อ — เลือกบรรทัดที่น่าจะเป็นชิ้นที่ผู้เล่นถืออยู่ที่สุด:
    ไม่ corrupted ก่อน, มีราคาก่อน, แล้วขายกันเยอะสุด (listingCount).
    """
    obj = json.loads(raw) if isinstance(raw, str) else raw
    if not isinstance(obj, dict):
        raise ValueError("item overview ไม่ใช่ JSON object")
    to_entry = _entry_converter(obj.get("core") or {})

    best: dict[str, tuple[tuple, dict]] = {}
    for line in obj.get("lines") or []:
        if not isinstance(line, dict):
            continue
        key = normalize(line.get("name") or "")
        if not key:
            continue
        rank = (
            not line.get("corrupted", False),
            line.get("primaryValue") is not None,
            line.get("listingCount") or 0,
        )
        # ราคาตามชื่ออย่างเดียว (OCR) + ราคาแยกตามฐาน (Ctrl+C รู้ฐาน) — เลือกแบบเดียวกัน
        keys = [key]
        base = normalize(line.get("baseType") or "")
        if base:
            keys.append(variant_key(key, base))
        for k in keys:
            if k not in best or rank > best[k][0]:
                best[k] = (rank, line)

    return {key: replace(to_entry(line.get("primaryValue"), line.get("icon")),
                         listings=line.get("listingCount"), trend=_trend(line))
            for key, (_, line) in best.items()}


def _trend(line: dict) -> tuple[float, ...]:
    """กราฟเล็ก 7 วันของ poe.ninja (ยูนีคใช้ชื่อ sparkLine, ของแลกเปลี่ยนใช้ sparkline). วันที่ไม่มีข้อมูลข้ามไป."""
    line = line.get("sparkLine") or line.get("sparkline") or {}
    return tuple(float(n) for n in line.get("data") or () if isinstance(n, (int, float)))


def _traded(line: dict) -> float | None:
    """ซื้อขายไปกี่ชิ้น = มูลค่าซื้อขายรวม / ราคาต่อชิ้น. ไม่มีข้อมูล -> None."""
    price, volume = line.get("primaryValue"), line.get("volumePrimaryValue")
    return volume / price if price and isinstance(volume, (int, float)) else None


# ตัวคั่นของ key ราคาแยกตามฐาน ("ชื่อ|ฐาน"). normalize() ลบ "|" ทิ้งเสมอ จึงไม่มีทาง
# ชนกับ key ปกติ/ชื่อจาก OCR — repository แยก key พวกนี้ไปเก็บใน snapshot.variants
VARIANT_SEP = "|"


def variant_key(name: str, base: str) -> str:
    """key ราคายูนีคแยกตามฐาน (normalize ให้เอง)."""
    return f"{normalize(name)}{VARIANT_SEP}{normalize(base)}"


def _entry_converter(core: dict):
    """คืนฟังก์ชัน primaryValue -> PriceEntry ตามอัตราใน core ของ response นั้น.

    rates[x] = กี่ x เท่ากับ 1 หน่วยของ primary. ถ้า primary คือ divine/exalted เอง
    rate ของมันคือ 1 โดยปริยาย (และมักไม่อยู่ใน rates).
    primaryValue = None -> poe.ninja รู้จักไอเทมแต่ยังไม่มีข้อมูลซื้อขาย (mark ไว้ ไม่ทิ้ง).
    """
    primary = core.get("primary") or "divine"
    rates = core.get("rates") or {}
    divine_per_primary = 1.0 if primary == "divine" else float(rates.get("divine") or 0.0)
    exalted_per_primary = 1.0 if primary == "exalted" else float(rates.get("exalted") or 1.0)
    chaos_per_primary = 1.0 if primary == "chaos" else float(rates.get("chaos") or 0.0)

    def to_entry(primary_value, icon: str | None = None) -> PriceEntry:
        if primary_value is None:
            return PriceEntry(0.0, 0.0, has_market_data=False, icon=icon)
        primary_value = float(primary_value)
        return PriceEntry(
            primary_value * divine_per_primary,
            primary_value * exalted_per_primary,  # ไม่ปัด — ของถูกคูณจำนวนกองแล้วต้องยังตรง
            primary_value * chaos_per_primary,
            icon=icon,
        )

    return to_entry
