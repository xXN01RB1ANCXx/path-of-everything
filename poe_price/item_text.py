"""แยกข้อความไอเทมที่ "เกม" คัดลอกให้ตอนผู้เล่นกด Ctrl+C บนไอเทม (ฟีเจอร์ของเกมเอง).

โปรแกรมแค่อ่านข้อความนี้จาก clipboard — ไม่ส่งปุ่ม/ไม่จำลอง Ctrl+C เข้าเกม.
ได้ชื่อ + ฐาน + rarity + จำนวนกอง แบบเป๊ะ (ไม่ต้องเดาจาก OCR) จึงตีราคายูนีคตามฐานได้ถูก.

รูปแบบ (แต่ละส่วนคั่นด้วย "--------"):

    Item Class: Belts
    Rarity: Unique
    Mageblood            <- ชื่อ (unique/rare ที่ identify แล้ว)
    Utility Belt         <- ฐาน
    --------
    Requires: Level 55
    --------
    ...
    --------
    Corrupted

currency / normal / gem มีบรรทัดชื่อบรรทัดเดียว (= ฐาน). magic มีชื่อเต็มรวม affix บรรทัดเดียว.
ยูนีค/แรร์ที่ยังไม่ identify มีแค่ฐาน + บรรทัด "Unidentified".

เกมภาษาไทย: หัวข้อเป็นไทย ("ชนิดไอเทม:" / "ความหายาก: ยูนิค"). ชื่อยูนีคกับฐานยังเป็นอังกฤษ
แต่ currency / rune / เจมหยาบ ฯลฯ เป็นชื่อไทย -> แปลงกลับเป็นอังกฤษด้วย thai_names.py ก่อนไปหาราคา.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .thai_names import THAI_TO_ENGLISH

SEPARATOR = "--------"

_CLASS = ("Item Class:", "ชนิดไอเทม:")
_RARITY = ("Rarity:", "ความหายาก:")
_REQUIRES = ("Requires", "Requirements", "ต้องการ")
_CORRUPTED = ("Corrupted", "มีมลทิน")
_THAI_RARITY = {"ธรรมดา": "Normal", "เมจิก": "Magic", "แรร์": "Rare", "ยูนิค": "Unique",
                "เงินตรา": "Currency", "หิน": "Gem"}

_STACK = re.compile(r"^(?:Stack Size|ขนาดกอง):\s*([\d,.\s]+)/")
_ITEM_LEVEL = re.compile(r"^Item Level:\s*(\d+)")
_NEEDS_LEVEL = re.compile(r"^Require[sd]?:? Level (\d+)")
_GEM_LEVEL = re.compile(r"^(?:Level|เลเวล):\s*(\d+)")


@dataclass(frozen=True, slots=True)
class ParsedItem:
    item_class: str
    rarity: str        # Normal | Magic | Rare | Unique | Currency | Gem | ...
    name: str          # ชื่อที่โชว์ (unique/rare = ชื่อเฉพาะ, อื่น ๆ = บรรทัดชื่อบรรทัดเดียว)
    base_type: str     # ฐาน (ถ้ามีบรรทัดเดียว = เท่ากับ name)
    stack: int = 1
    gem_level: int | None = None
    corrupted: bool = False
    unidentified: bool = False
    item_level: int | None = None      # สองตัวนี้อ่านจากเกมภาษาอังกฤษเท่านั้น
    needs_level: int | None = None


def looks_like_item(text: str) -> bool:
    """เช็คถูก ๆ ว่าข้อความใน clipboard น่าจะเป็นไอเทมจากเกม (กันอ่านของอื่นที่ผู้ใช้ก๊อป)."""
    return text.lstrip().startswith(_CLASS)


def _sections(text: str) -> list[list[str]]:
    sections: list[list[str]] = [[]]
    for raw in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        line = raw.strip()
        if line == SEPARATOR:
            sections.append([])
        elif line:
            sections[-1].append(line)
    return [s for s in sections if s]


def parse_item_text(text: str) -> ParsedItem | None:
    """ข้อความ Ctrl+C -> ParsedItem. ไม่ใช่ไอเทม/รูปแบบไม่รู้จัก -> None."""
    if not looks_like_item(text):
        return None
    sections = _sections(text)
    item_class = rarity = ""
    names: list[str] = []
    for i, line in enumerate(sections[0]):
        if line.startswith(_CLASS):
            item_class = line.split(":", 1)[1].strip()
        elif line.startswith(_RARITY):
            rarity = line.split(":", 1)[1].strip()
            rarity = _THAI_RARITY.get(rarity, rarity)
            names = sections[0][i + 1:]
            break
    if not rarity or not names:
        return None
    names = [THAI_TO_ENGLISH.get(" ".join(n.split()), n) for n in names]
    name = names[0]
    base = names[1] if len(names) >= 2 else names[0]

    stack = 1
    gem_level = None
    item_level = needs_level = None
    corrupted = False
    # ยูนีคที่ identify แล้วมีสองบรรทัดเสมอ (ชื่อ + ฐาน) — ใช้ได้ทุกภาษา ไม่ต้องรู้คำว่า Unidentified
    unidentified = rarity == "Unique" and len(names) == 1
    is_gem = rarity == "Gem" or "gem" in item_class.lower() or "หิน" in item_class
    for section in sections[1:]:
        # ส่วน "Requires"/"Requirements" มี "Level: N" ที่เป็นเลเวลตัวละคร ไม่ใช่เลเวลเจม
        if section[0].startswith(_REQUIRES):
            if (m := _NEEDS_LEVEL.match(section[0])):
                needs_level = int(m.group(1))
            continue
        for line in section:
            if line in _CORRUPTED:
                corrupted = True
            elif line == "Unidentified":
                unidentified = True
            elif (m := _ITEM_LEVEL.match(line)):
                item_level = int(m.group(1))
            elif (m := _STACK.match(line)):
                digits = re.sub(r"[^\d]", "", m.group(1))
                stack = max(1, int(digits)) if digits else 1
            elif is_gem and gem_level is None and (m := _GEM_LEVEL.match(line)):
                gem_level = int(m.group(1))

    return ParsedItem(item_class=item_class, rarity=rarity, name=name, base_type=base,
                      stack=stack, gem_level=gem_level, corrupted=corrupted,
                      unidentified=unidentified, item_level=item_level, needs_level=needs_level)
