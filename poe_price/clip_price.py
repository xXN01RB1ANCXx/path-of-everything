"""ตีราคาไอเทมจากข้อความ Ctrl+C (ParsedItem) ด้วยราคา poe.ninja ใน snapshot.

ฟังก์ชันบริสุทธิ์ (ไม่แตะเน็ต/หน้าจอ) — ทดสอบ offline ได้.
ข้อความจากเกมเป็นชื่อเป๊ะ จึงจับคู่แบบ exact (+ เจมแบบปักเลเวล) เท่านั้น ไม่ใช้ fuzzy
(fuzzy มีไว้ทนชื่อเพี้ยนจาก OCR — ที่นี่ไม่มีอะไรเพี้ยน ใช้แล้วมีแต่เสี่ยงได้ราคาผิดชิ้น).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from .client import variant_key
from .item_text import ParsedItem
from .lang import tr
from .matcher import resolve
from .models import PriceEntry, PriceSnapshot
from .normalizer import normalize


@dataclass(frozen=True, slots=True)
class ClipQuote:
    """ผลตีราคาไอเทมที่ก๊อปมา.

    - title:   ข้อความหัวป้าย (เช่น "Mageblood" / "20x Divine Orb")
    - entry:   ราคาต่อชิ้นจาก poe.ninja (None = ไม่มีราคา -> ดู note)
    - quantity: จำนวนกอง
    - note:    ข้อความแทนราคาเมื่อตีราคาไม่ได้ (None = มีราคา)
    """

    title: str
    entry: PriceEntry | None
    quantity: int = 1
    note: str | None = None

    def total(self, unit: str) -> float | None:
        if self.entry is None or not self.entry.has_market_data:
            return None
        return entry_value(self.entry, unit) * self.quantity


def entry_value(entry: PriceEntry, unit: str) -> float:
    """ราคาต่อชิ้นตามหน่วย 'divine' | 'exalted' | 'chaos'."""
    if unit == "exalted":
        return entry.exalted_value
    if unit == "chaos":
        return entry.chaos_value
    return entry.divine_value


def week_range(entry: PriceEntry, unit: str) -> tuple[float, float] | None:
    """(ต่ำสุด, สูงสุด) ของราคากลางใน 7 วัน. ไม่ใช่ช่วงราคาที่คนตั้งขาย — poe.ninja ไม่ได้ให้มา. ข้อมูลไม่พอ -> None."""
    if not entry.has_market_data or len(entry.trend) < 2 or min(entry.trend) <= -100:
        return None
    first_day = entry_value(entry, unit) / (1 + entry.trend[-1] / 100)
    return first_day * (1 + min(entry.trend) / 100), first_day * (1 + max(entry.trend) / 100)


def reliability(entry: PriceEntry) -> int | None:
    """ราคากลางเชื่อได้แค่ไหน: 2 สูง / 1 กลาง / 0 ต่ำ. ดูจำนวนรายการขาย แล้วลดหนึ่งขั้นถ้าราคาใน 7 วันเหวี่ยงเกิน 3 เท่า.
    ไม่รู้จำนวนรายการ -> None."""
    if not entry.has_market_data or entry.listings is None:
        return None
    level = 2 if entry.listings >= 100 else 1 if entry.listings >= 20 else 0
    week = week_range(entry, "divine")
    return max(0, level - 1) if week and week[1] > week[0] * 3 else level


def fmt_price(value: float) -> str:
    """ตัวเลขราคาบนป้าย: 4 หลักสำคัญ (0.0031 / 25.3), ค่ามากใส่คอมมา (134,054),
    ไม่มีเลขแบบ 1e+05 / 6.7e-05 ที่คนอ่านไม่ออก. ปัดแค่ตอนโชว์ — ตัวราคาเก็บละเอียดไว้คูณจำนวน."""
    if abs(value) >= 1000:
        return f"{value:,.0f}"
    return f"{Decimal(f'{value:.4g}'):f}"


def quote_item(snapshot: PriceSnapshot, item: ParsedItem) -> ClipQuote:
    rarity = item.rarity

    if item.unidentified:
        return ClipQuote(item.base_type, None, note=tr("ยังไม่ identify — ตีราคาไม่ได้",
                                                   "unidentified — cannot be priced"))

    if rarity == "Unique":
        # รู้ฐาน -> ใช้ราคาของฐานนั้นก่อน (เช่น Runemastered แพงกว่าฐานปกติหลายเท่า)
        entry = snapshot.variants.get(variant_key(item.name, item.base_type))
        if entry is None:
            entry = snapshot.prices.get(normalize(item.name))
        note = None if entry is not None else tr("ไม่มีราคาใน poe.ninja", "no price on poe.ninja")
        title = f"{item.name} (corrupted)" if item.corrupted else item.name
        return ClipQuote(title, entry, note=note)

    if rarity in ("Rare", "Magic"):
        return ClipQuote(item.name, None, note=tr("ของ rare/magic ตีราคาตาม mod ไม่ได้",
                                              "rare/magic items have no set price"))

    # currency / normal / gem — ชื่อบรรทัดเดียว. เจมเติมเลเวลให้ตรง key ของ poe.ninja
    lookup = item.name
    if item.gem_level is not None and "level" not in lookup.lower():
        lookup = f"{lookup} Level {item.gem_level}"
    result = resolve(snapshot, lookup)
    entry = result.entry if result.method in ("exact", "gem") else None
    title = f"{item.stack}x {item.name}" if item.stack > 1 else item.name
    note = None if entry is not None else tr("ไม่มีราคาใน poe.ninja", "no price on poe.ninja")
    if entry is not None and entry.jump:
        note = tr(f"ราคาผิดปกติ (สูงกว่าเดิม {entry.jump:,.0f} เท่า) จึงไม่โชว์",
                  f"unusual price ({entry.jump:,.0f}× its usual one), not shown")
    return ClipQuote(title, entry, quantity=item.stack, note=note)
