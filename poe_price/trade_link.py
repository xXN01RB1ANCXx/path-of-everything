"""แปลงไอเทมที่ก๊อปจากเกม (Ctrl+C) เป็นลิงก์ค้นหาของเว็บเทรด PoE2.

ฟังก์ชันบริสุทธิ์ ไม่แตะเน็ตเลย: อ่านม็อดจากข้อความ -> จับคู่กับรหัสใน trade_stats.py ->
ประกอบเป็นลิงก์. ผู้ใช้เป็นคนกดเปิดลิงก์ในเบราว์เซอร์ของตัวเอง.

ข้อความจากเกมมีสองแบบ รองรับทั้งคู่:
    +100 to maximum Life                                 <- แบบสั้น
    { Prefix Modifier "Athlete's" (Tier: 1) — Life }     <- แบบละเอียด (เปิด Advanced Item Descriptions)
    +153(140-159) to maximum Life
ชื่อม็อดในตารางเป็นอังกฤษ -> เกมภาษาไทยจับคู่ม็อดไม่ได้ (parse_mods คืนลิสต์ว่าง).
"""

from __future__ import annotations

import base64
import gzip
import json
import math
import re
from dataclasses import dataclass, replace
from functools import lru_cache
from urllib.parse import quote

from .item_text import ParsedItem, _sections
from .lang import tr

SEARCH_URL = "https://www.pathofexile.com/trade2/search/poe2/"
BROAD = 0.10  # "ใกล้เคียง" = ยอมให้แย่กว่าชิ้นนี้ได้ 10%

# ชนิดไอเทมในข้อความจากเกม -> หมวดของเว็บเทรด
CATEGORIES = {
    "Amulets": "accessory.amulet", "Belts": "accessory.belt", "Rings": "accessory.ring",
    "Body Armours": "armour.chest", "Boots": "armour.boots", "Gloves": "armour.gloves",
    "Helmets": "armour.helmet", "Shields": "armour.shield", "Bucklers": "armour.buckler",
    "Foci": "armour.focus", "Quivers": "armour.quiver",
    "Wands": "weapon.wand", "Staves": "weapon.staff", "Quarterstaves": "weapon.warstaff",
    "Sceptres": "weapon.sceptre", "Bows": "weapon.bow", "Crossbows": "weapon.crossbow",
    "Spears": "weapon.spear", "Talismans": "weapon.talisman", "Flails": "weapon.flail",
    "Daggers": "weapon.dagger", "Claws": "weapon.claw",
    "One Hand Maces": "weapon.onemace", "Two Hand Maces": "weapon.twomace",
    "One Hand Swords": "weapon.onesword", "Two Hand Swords": "weapon.twosword",
    "One Hand Axes": "weapon.oneaxe", "Two Hand Axes": "weapon.twoaxe",
    "Jewels": "jewel", "Life Flasks": "flask.life", "Mana Flasks": "flask.mana",
    "Waystones": "map.waystone",
}

GROUPS = {"e": "explicit", "i": "implicit", "f": "fractured", "c": "crafted",
          "n": "enchant", "r": "rune", "d": "desecrated", "s": "skill"}
# ม็อดเดียวกันบนของคนอื่นอาจมาจากการคราฟต์ / fractured / desecrated ก็ได้ -> นับว่าเหมือนกัน
_EXPLICIT = "efcd"

# ค่าที่โชว์บนตัวไอเทม (ไม่ใช่ม็อด) -> ชื่อช่องของเว็บ
_PROPERTIES = {"Armour": "ar", "Evasion Rating": "ev", "Energy Shield": "es"}

# ค่าบนตัว Waystone -> ชื่อช่องของเว็บ (เทียบกับป้ายบนเว็บแล้ว ธ.ค. 2026). "" = เว็บไม่มีช่องนี้ โชว์เฉย ๆ
_WAYSTONE = {"Monster Level": "", "Revives Available": "map_revives", "Item Rarity": "map_iir",
             "Monster Rarity": "map_rare_monsters", "Rare Monsters": "map_rare_monsters",
             "Pack Size": "map_packsize", "Monster Pack Size": "map_packsize",
             "Monster Effectiveness": "map_magic_monsters", "Magic Monsters": "map_magic_monsters",
             "Waystone Drop Chance": "map_bonus"}
_WAYSTONE_TIER = re.compile(r"Waystone \(Tier (\d+)\)")
_WAYSTONE_LINE = re.compile(r"^([A-Z][A-Za-z ]+):\s*([+-]?\d+(?:\.\d+)?)(%?)(?: \(augmented\))?$")

_HEADER = re.compile(r"^\{ (.+) \}$")
_TAG = re.compile(r" \((implicit|rune|crafted|enchant|fractured|desecrated)\)$")
_UNSCALABLE = re.compile(r" [—–-] Unscalable Value$")
# 45(40-50) / -10(-20--10) / 61(70-60) / 5(5) -> ค่าที่สุ่มได้จริง
_RANGE = re.compile(r"(?<=\d)\(-?\d+(?:\.\d+)?(?:-{1,2}\d+(?:\.\d+)?)?\)")
_ROLL = re.compile(r"([+-]?\d+(?:\.\d+)?)\((-?\d+(?:\.\d+)?)-(-?\d+(?:\.\d+)?)\)")
_NUMBER = re.compile(r"(?<![\w.#])[+-]?(?:\d+(?:,\d{3})*(?:\.\d+)?|#)|(?<=\+)#")
_MAGNITUDE = re.compile(r" (\d+)% Increased$")
_TIER = re.compile(r"\(Tier: (\d+)\)")
_SCOPE = re.compile(r" \((Local|Global|Jewel|Charm|Flask)\)$")
# เกมเขียนตามทิศที่เป็นจริง แต่ตารางของเว็บมีทิศเดียว -> กลับคำแล้วใส่ค่าติดลบ
_FLIPS = (("reduced", "increased"), ("increased", "reduced"), ("less", "more"), ("more", "less"),
          ("lose", "gain"), ("gain", "lose"))


@dataclass(frozen=True, slots=True)
class Mod:
    """ม็อดหนึ่งบรรทัดที่เอาไปค้นได้ (ids ว่าง = ค้นไม่ได้ โชว์ให้รู้เฉย ๆ)."""

    text: str
    kind: str                      # ชื่อกลุ่ม: explicit / implicit / rune / ... "property" | "waystone"
    ids: tuple[str, ...] = ()
    value: float | None = None     # None = ม็อดไม่มีตัวเลขให้กรอง
    decimals: int = 0
    at_most: bool = False          # True = ยิ่งน้อยยิ่งดี (เช่น ลด Attribute Requirements)
    tier: int | None = None        # 1 = ดีสุด (มีเฉพาะข้อความแบบละเอียด)
    roll: float | None = None      # สุ่มได้ดีแค่ไหนในช่วงของเทียร์นี้ 0-100 (มีเฉพาะข้อความแบบละเอียด)
    affix: str = ""                # "prefix" | "suffix" | "" = ไม่ใช่ affix หรือข้อความแบบสั้นไม่ได้บอก
    exact: bool = False            # True = ต้องเท่ากันพอดี (เช่น Tier ของ Waystone) ไม่ขึ้นกับ Broad / Exact
    continues: bool = False        # บรรทัดที่ 2 ขึ้นไปของ affix เดียวกัน (hybrid) — นับเป็นตัวเดียวกับบรรทัดบน

    def limit(self, broad: bool) -> float | None:
        """ค่าที่ใส่ในช่องกรอง. ปัดเข้าหาชิ้นนี้ -> ไม่มีทางหลวมกว่า 10%."""
        if self.value is None or not broad:
            return self.value
        slack = abs(self.value) * BROAD
        scale = 10 ** self.decimals
        if self.at_most:
            return math.floor(round((self.value + slack) * scale, 6)) / scale
        return math.ceil(round((self.value - slack) * scale, 6)) / scale

    def limits(self, broad: bool) -> tuple[float | None, float | None]:
        """ค่าเริ่มต้นของช่อง (ต่ำสุด, สูงสุด) — จำกัดแค่ด้านที่แย่กว่าชิ้นนี้."""
        if self.exact:
            return self.value, self.value
        limit = self.limit(broad)
        return (None, limit) if self.at_most else (limit, None)


@dataclass(frozen=True, slots=True)
class Listing:
    """ตัวกรองรายการขายของเว็บ. รหัสตรงกับช่องเลือกบนเว็บ (ลองเปิดจริงแล้ว ม.ค. 2027). "" = ค่าปกติของเว็บ."""

    status: str = "securable"      # วิธีซื้อ
    price: str = ""                # ขายเป็นเงินอะไร
    listed: str = ""               # ลงขายมานานแค่ไหน


STATUSES = ("securable", "available", "online", "any")
PRICES = ("", "exalted_divine", "exalted_chaos_divine", "divine", "exalted", "chaos")
LISTED = ("", "3hours", "12hours", "1day", "3days", "1week", "1month")


@dataclass(frozen=True, slots=True)
class _Stat:
    text: str
    scope: str                      # "Local" | "Global" | ... | ""
    numbers: tuple[float | None, ...]   # None = ช่องที่เป็นค่าสุ่ม, ตัวเลข = ต้องตรงเป๊ะ
    ids: tuple[tuple[str, str], ...]    # (ตัวอักษรกลุ่ม, เลข stat)


def _skeleton(text: str) -> str:
    return _NUMBER.sub("#", " ".join(text.lower().split()))


def _fold(skeleton: str) -> str:
    """ตัด s ท้ายคำ — เกมเขียน "2 Charm Slots" แต่ตารางมีแค่ "# Charm Slot"."""
    return re.sub(r"(?<=\w{3})s\b", "", skeleton)


@lru_cache(maxsize=1)
def _table() -> tuple[dict[str, list[_Stat]], dict[str, list[_Stat]]]:
    """แตกตารางครั้งแรกที่ใช้ (~5 พันม็อด) แล้วเก็บไว้."""
    from .trade_stats import STATS

    exact: dict[str, list[_Stat]] = {}
    folded: dict[str, list[_Stat]] = {}
    for line in STATS.splitlines():
        codes, text = line.split("\t", 1)
        scope = _SCOPE.search(text)
        plain = text[:scope.start()] if scope else text
        numbers = tuple(None if n.endswith("#") else float(n.replace(",", "")) for n in _NUMBER.findall(plain))
        ids = tuple((letter, stat) for code in codes.split(" ")
                    for letters, stat in (code.split(":", 1),) for letter in letters)
        entry = _Stat(text, scope.group(1) if scope else "", numbers, ids)
        key = _skeleton(plain)
        exact.setdefault(key, []).append(entry)
        folded.setdefault(_fold(key), []).append(entry)
    return exact, folded


def _candidates(text: str, letters: str) -> tuple[list[_Stat], list[float]]:
    """stat ทุกตัวที่ข้อความตรงและมีในกลุ่มที่ต้องการ พร้อมตัวเลขในข้อความ."""
    values = [float(n.replace(",", "")) for n in _NUMBER.findall(text)]
    key = _skeleton(text)
    exact, folded = _table()
    for found in (exact.get(key), folded.get(_fold(key))):
        hits = [s for s in found or ()
                if len(s.numbers) == len(values)
                and all(want is None or want == got for want, got in zip(s.numbers, values))
                and any(letter in letters for letter, _ in s.ids)]
        if hits:
            return hits, values
    return [], values


def _flip(text: str, old: str, new: str) -> str | None:
    """กลับทิศม็อด: "15% reduced X" -> "-15% increased X". กลับไม่ได้ -> None."""
    if old in ("lose", "gain"):
        m = re.match(rf"{old} (\d)", text, re.IGNORECASE)
        return f"{new.capitalize()} -{text[m.start(1):]}" if m else None
    flipped, count = re.subn(rf"(?<![\w.-])\+?(\d+(?:\.\d+)?%) {old}\b", rf"-\1 {new}", text, count=1)
    return flipped if count else None


def _pick_scope(hits: list[_Stat], item_class: str) -> list[_Stat]:
    """ม็อดชื่อเดียวกันมีทั้งแบบ Local (บวกที่ตัวของ) กับแบบทั่วไป -> เลือกตามชนิดไอเทม."""
    local = [s for s in hits if s.scope == "Local"]
    other = [s for s in hits if s.scope != "Local"]
    if not local or not other:
        return hits
    category = CATEGORIES.get(item_class, "")
    defence = re.search(r"Armour|Evasion|Energy Shield|Block|Ward", local[0].text) is not None
    is_local = category.startswith("weapon.") or (category.startswith("armour.") and defence)
    return local if is_local else other


def match_line(text: str, kind: str, item_class: str, tier: int | None = None,
               magnitude: int = 0) -> Mod:
    """ข้อความม็อดหนึ่งบรรทัด (มีช่วงค่าสุ่มในวงเล็บได้) -> Mod. หาไม่เจอ -> Mod ที่ ids ว่าง."""
    roll = _roll(text)
    text = " ".join(_RANGE.sub("", text).split())
    if magnitude:
        text = _magnify(text, magnitude)
    letters = next((k for k, name in GROUPS.items() if name == kind), "e")
    if kind in ("explicit", "fractured", "crafted", "desecrated"):
        letters = _EXPLICIT
    if text.startswith("Grants Skill:"):
        kind, letters = "skill", "s"
    hits, values = _candidates(text, letters)
    if not hits and kind == "skill":  # สกิลที่ไม่มีเลเวล (เช่น Parry) — เว็บเก็บไว้ในชื่อแบบมีเลเวล
        hits, _ = _candidates(text.replace(": ", ": Level 1 ", 1), letters)
        if hits:
            return Mod(text, kind, tuple(f"skill.{stat}" for _, stat in hits[0].ids[:1]))
    at_most = False
    if not hits:
        for old, new in _FLIPS:
            flipped = _flip(text, old, new)
            if flipped is None:
                continue
            hits, values = _candidates(flipped, letters)
            if hits:
                at_most = old == "reduced"  # ของที่ "ลด" มักเป็นข้อดี; less / lose มักเป็นข้อเสีย
                break
    if not hits:
        return Mod(text, kind, tier=tier, roll=roll)
    hits = _pick_scope(hits, item_class)
    ids = tuple(dict.fromkeys(
        f"{GROUPS[letter]}.{stat if letter == 's' else 'stat_' + stat}"
        for s in hits for letter, stat in s.ids if letter in letters))
    holes = [v for v, want in zip(values, hits[0].numbers) if want is None]
    value, decimals = _value(text, hits[0].text, holes)
    return Mod(text, kind, ids, value, decimals, at_most, tier, roll)


def _roll(text: str) -> float | None:
    """+9(7-13)% -> 33. หลายตัวเลขในบรรทัด = เฉลี่ย. ค่าตายตัวหรือไม่มีช่วง -> None."""
    less_is_worse = " reduced " in text  # เกมเขียน 25(25-15)% reduced — ยิ่งลดมากยิ่งดี ไม่ขึ้นกับลำดับที่เขียน
    parts = []
    for value, low, high in _ROLL.findall(text):
        value, low, high = float(value), float(low), float(high)
        if less_is_worse:
            low, high = min(low, high), max(low, high)
        if low != high:
            parts.append(min(1.0, max(0.0, (value - low) / (high - low))))
    return 100 * sum(parts) / len(parts) if parts else None


def _value(text: str, label: str, holes: list[float]) -> tuple[float | None, int]:
    if len(holes) == 1:
        value = holes[0]
    elif len(holes) == 2 and "# to #" in label:
        value = (holes[0] + holes[1]) / 2  # เว็บเทียบ "Adds 2 to 47" ด้วยค่าเฉลี่ย
    else:
        return None, 0
    decimals = len(f"{value:.2f}".rstrip("0").split(".")[1])
    return value, decimals


def _magnify(text: str, percent: int) -> str:
    """คุณภาพแหวน/สร้อยเพิ่มค่าม็อด: ข้อความแบบละเอียดให้ค่าก่อนเพิ่ม แต่เว็บกรองด้วยค่าหลังเพิ่ม."""
    def scale(m: re.Match) -> str:
        raw = m.group(0)
        digits = raw.lstrip("+-").replace(",", "")
        places = len(digits.partition(".")[2])
        unit = 10 ** places
        value = math.floor(round(float(digits) * unit * (100 + percent) / 100, 6)) / unit
        return raw[:len(raw) - len(raw.lstrip("+-"))] + f"{value:.{places}f}"
    return _NUMBER.sub(scale, text)


def _clean(line: str) -> tuple[str, str | None]:
    """ตัดหมายเหตุออก (ช่วงค่าสุ่มยังอยู่ — match_line ใช้). คืน (ข้อความ, ชนิดจากท้ายบรรทัด เช่น rune)."""
    line = _UNSCALABLE.sub("", line)
    tag = _TAG.search(line)
    if tag:
        line = line[:tag.start()]
    return " ".join(line.split()), tag.group(1) if tag else None


def _header_kind(name: str) -> str:
    words = name.split('"')[0].split()
    for kind in ("fractured", "crafted", "desecrated", "implicit"):
        if kind.capitalize() in words:
            return kind
    return "enchant" if "Enhancement" in words or "Enchant" in words else "explicit"


def _affix(name: str) -> str:
    words = name.split('"')[0].split()
    return next((side for side in ("prefix", "suffix") if side.capitalize() in words), "")


def _joined(lines: list[str], build) -> list[Mod]:
    """ม็อดเดียวอาจกินหลายบรรทัด -> ลองต่อบรรทัดให้ยาวที่สุดก่อน แล้วค่อยแยก."""
    mods: list[Mod] = []
    i = 0
    while i < len(lines):
        for end in range(len(lines), i, -1):
            mod = build(" ".join(lines[i:end]))
            if mod.ids or end == i + 1:
                mods.append(mod)
                i = end
                break
    return mods


def _without_reminders(section: list[str]) -> list[str]:
    """ตัดคำอธิบายในวงเล็บที่เกมแถมมา (อาจยาวหลายบรรทัด)."""
    kept: list[str] = []
    inside = False
    for line in section:
        if inside or re.match(r"^\([A-Za-z]", line):
            inside = not line.endswith(")")
        else:
            kept.append(line)
    return kept


def parse_mods(text: str, item_class: str) -> list[Mod]:
    """ข้อความ Ctrl+C -> ม็อดทุกบรรทัดตามลำดับในเกม."""
    mods: list[Mod] = []
    advanced = re.search(r"^\{ .+ \}\s*$", text, re.MULTILINE) is not None
    for section in _sections(text)[1:]:
        lines = _without_reminders(section)
        blocks: list[tuple[str | None, list[str]]] = [(None, [])]
        for line in lines:
            header = _HEADER.match(line)
            if header:
                blocks.append((header.group(1), []))
            else:
                blocks[-1][1].append(line)
        for name, body in blocks:
            if name is not None:
                mods += _advanced_block(name, body, item_class)
            else:
                mods += _plain_block(body, item_class, advanced)
    return mods


def _advanced_block(name: str, body: list[str], item_class: str) -> list[Mod]:
    tier = _TIER.search(name)
    magnitude = _MAGNITUDE.search(name)

    def build(line: str) -> Mod:
        return match_line(line, _header_kind(name), item_class,
                          int(tier.group(1)) if tier else None,
                          int(magnitude.group(1)) if magnitude else 0)
    mods = _joined([_clean(line)[0] for line in body], build)
    side = _affix(name)
    return [replace(mod, affix=side, continues=i > 0) for i, mod in enumerate(mods)] if side else mods


def _plain_block(body: list[str], item_class: str, advanced: bool) -> list[Mod]:
    """บรรทัดที่ไม่มีหัว { } : มีทั้งม็อด ค่าพื้นฐาน เรื่องเล่า คำอธิบาย -> เก็บเฉพาะที่มั่นใจว่าเป็นม็อด."""
    cleaned = [_clean(line) for line in body]
    mods: list[Mod] = []
    untagged: list[str] = []
    for line, tag in cleaned:
        if tag:
            mods.append(match_line(line, tag, item_class))
        elif line.startswith("Grants Skill:"):
            mods.append(match_line(line, "skill", item_class))
        else:
            untagged.append(line)
    if advanced or not untagged:
        return mods  # แบบละเอียด: ม็อดจริงมีหัวเสมอ ที่เหลือคือค่าพื้นฐาน/เรื่องเล่า
    plain = _joined(untagged, lambda line: match_line(line, "explicit", item_class))
    # ส่วนที่ไม่มีบรรทัดไหนจับคู่ได้เลย = ไม่ใช่ส่วนของม็อด
    return mods + (plain if any(m.ids for m in plain) else [])


def parse_properties(text: str) -> list[Mod]:
    """Armour / Evasion / Energy Shield รวมของชิ้นนี้ และจำนวนรูรูน."""
    found: list[Mod] = []
    for section in _sections(text)[1:]:
        for line in section:
            name, _, rest = line.partition(":")
            number = re.match(r"\s*([\d,]+)", rest)
            if name in _PROPERTIES and number:
                value = float(number.group(1).replace(",", ""))
                found.append(Mod(tr(f"{name} รวม {value:,.0f}", f"Total {name} {value:,.0f}"), "property",
                                 (_PROPERTIES[name],), value))
            elif name == "Sockets" and (count := rest.split().count("S")):
                found.append(Mod(tr(f"รูรูน {count} รู", f"Rune sockets: {count}"), "property", ("rune_sockets",),
                                 float(count)))
    return found


def is_waystone(item: ParsedItem) -> bool:
    """เกมไทยมีชนิดไอเทมเป็นไทย แต่ชื่อฐานถูกแปลงเป็นอังกฤษแล้ว -> ดูจากชื่อฐานด้วย."""
    return item.item_class == "Waystones" or _WAYSTONE_TIER.search(item.base_type) is not None


def parse_waystone(text: str, item: ParsedItem) -> list[Mod]:
    """Tier และค่าบนตัว Waystone (Item Rarity, Pack Size ...). บรรทัดไหนเกมไม่ได้เขียน = ไม่มีในผลลัพธ์."""
    if not is_waystone(item):
        return []
    found: dict[str, Mod] = {}
    tier = _WAYSTONE_TIER.search(item.base_type)
    if tier:
        found["map_tier"] = Mod(f"Waystone Tier: {tier.group(1)}", "waystone", ("map_tier",), float(tier.group(1)),
                                exact=True)
    for section in _sections(text)[1:]:
        for line in section:
            m = _WAYSTONE_LINE.match(line)
            if m is None or m.group(1) not in _WAYSTONE:
                continue
            code = _WAYSTONE[m.group(1)]
            value = float(m.group(2))
            found.setdefault(code, Mod(
                f"{m.group(1)}: {m.group(2)}{m.group(3)}", "waystone", (code,) if code else (), value,
                decimals=len(m.group(2).partition(".")[2]), at_most=code == "map_revives"))
    return list(found.values())


def item_type(item: ParsedItem) -> str | None:
    """ชื่อฐานที่เว็บรู้จัก. ของ magic มีแต่ชื่อเต็มรวม affix -> ไม่รู้ฐาน."""
    return None if item.rarity == "Magic" else item.base_type.removeprefix("Superior ")


def searchable(item: ParsedItem) -> bool:
    """ค้นตลาดแบบเลือกม็อดได้ไหม (เงิน/เจม/ของกองใช้ราคา ninja อยู่แล้ว)."""
    return item.rarity in ("Unique", "Rare", "Magic", "Normal") and not item.unidentified


def default_picks(item: ParsedItem, mods: list[Mod]) -> set[int]:
    """ติ๊กให้ก่อน: ของ rare/magic = ม็อดเทียร์ดีสุดไม่เกิน 3 ตัว. ยูนีคค้นด้วยชื่อก็พอ.
    Waystone = แค่ Tier: ติ๊กทุกค่าแล้วแทบไม่เหลือใบให้เทียบ ให้ผู้ใช้เลือกเองว่าสนใจค่าไหน."""
    if is_waystone(item):
        return {i for i, m in enumerate(mods) if m.exact}
    if item.rarity not in ("Rare", "Magic"):
        return set()
    ranked = sorted((m.tier, i) for i, m in enumerate(mods)
                    if m.tier is not None and m.ids and m.kind != "implicit")
    return {i for _, i in ranked[:3]}


def build_query(item: ParsedItem, picks: list[tuple[Mod, float | None, float | None]], same_base: bool = False,
                listing: Listing = Listing()) -> dict:
    """ตัวกรองแบบเดียวกับที่เว็บเทรดใช้. picks = (ม็อดที่ติ๊ก, ต่ำสุด, สูงสุด) — None = ไม่จำกัดด้านนั้น."""
    stats: list[dict] = []
    must: list[dict] = []
    equipment: dict[str, dict] = {}
    waystone: dict[str, dict] = {}
    for mod, low, high in picks:
        value = {side: _tidy(limit) for side, limit in (("min", low), ("max", high)) if limit is not None}
        if mod.kind == "property":
            equipment[mod.ids[0]] = value
            continue
        if mod.kind == "waystone":
            waystone[mod.ids[0]] = value
            continue
        ids = mod.ids
        if item.rarity == "Unique":  # ม็อดประจำตัวยูนีคเป็น explicit เสมอ — ตัวกรองน้อยลง เว็บรับได้มากขึ้น
            ids = tuple(i for i in ids if i.startswith("explicit.")) or ids
        filters = [{"id": i, "value": value} if value else {"id": i} for i in ids]
        if len(filters) == 1:
            must += filters
        else:
            stats.append({"type": "count", "value": {"min": 1}, "filters": filters})
    query: dict = {"status": {"option": listing.status},
                   "stats": [{"type": "and", "filters": must}, *stats]}
    filters: dict = {}
    category = CATEGORIES["Waystones"] if is_waystone(item) else CATEGORIES.get(item.item_class)
    base = item_type(item)
    if item.rarity == "Unique":
        query["name"], query["type"] = item.name, base
    elif base and (same_base or category is None or item.rarity == "Normal"):
        query["type"] = base
    elif category:
        filters["type_filters"] = {"filters": {"category": {"option": category}}}
    if equipment:
        filters["equipment_filters"] = {"filters": equipment}
    if waystone:
        filters["map_filters"] = {"filters": waystone}
    trade = {name: {"option": option} for name, option in (("price", listing.price), ("indexed", listing.listed)) if option}
    if trade:
        filters["trade_filters"] = {"filters": trade}
    if filters:
        query["filters"] = filters
    return query


def _tidy(value: float) -> int | float:
    return int(value) if value == int(value) else value


def build_url(league: str, query: dict) -> str:
    """ลิงก์ที่มีตัวกรองอยู่ในตัว — เว็บอ่านเอง ไม่ต้องส่งอะไรไปก่อน."""
    raw = json.dumps(query, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    token = base64.urlsafe_b64encode(gzip.compress(raw, mtime=0)).decode("ascii").rstrip("=")
    return f"{SEARCH_URL}{quote(league, safe='')}/{token}"
