"""จับราคาที่กระโดดผิดปกติของของแลกเปลี่ยน (stdlib ล้วน ไม่แตะจอ/เน็ต).

ของที่แทบไม่มีคนซื้อขาย แค่รายการเดียวที่ตั้งราคาเพี้ยนก็ดันราคากลางของ poe.ninja ได้
(ผู้ใช้เคยเห็น Lesser Ward Rune 616.8 chaos ทั้งที่ปกติไม่ถึง 1). โชว์ ? ดีกว่าโชว์เลขผิด.

ตั้งใจให้จับยาก: ต้องซื้อขายน้อย "และ" สูงกว่าปกติเกิน 10 เท่า ไม่งั้นจะไปซ่อนราคาที่ขึ้นจริง.
"""

from __future__ import annotations

from dataclasses import replace
from statistics import median

from .models import PriceEntry

THIN_UNITS = 50         # ซื้อขายน้อยกว่านี้ (ชิ้น) = รายการเดียวดันราคาได้
TIMES = 10              # สูงกว่าราคาปกติเกินกี่เท่าถึงไม่เชื่อ
HOLD_SECONDS = 3 * 3600  # กราฟ 7 วันดูปกติ แต่ต่างจากรอบก่อนมาก: อยู่ระดับใหม่นานเท่านี้แล้ว = ราคาขึ้นจริง

Held = dict[str, tuple[float, float]]  # key -> (ราคาปกติเป็น divine, เวลาที่เริ่มกระโดด)


def trend_ratio(trend: tuple[float, ...]) -> float:
    """ราคาตอนนี้เป็นกี่เท่าของราคากลางวันก่อน ๆ ในกราฟ 7 วัน. ข้อมูลไม่พอ -> 0."""
    if len(trend) < 4:
        return 0.0
    usual = 1 + median(trend[:-1]) / 100
    return (1 + trend[-1] / 100) / usual if usual > 0 else 0.0


def screen(part: dict[str, PriceEntry], before: dict[str, PriceEntry], held: Held, now: float) -> dict[str, PriceEntry]:
    """คืนราคาของหมวดนี้ โดยตัวที่กระโดดผิดปกติถูกทำเป็น "ไม่มีราคา" พร้อม jump = กี่เท่าของปกติ.

    before = ราคารอบก่อนของหมวดเดียวกัน, held = ตัวที่กำลังไม่เชื่ออยู่ (ฟังก์ชันนี้แก้ให้)."""
    out = {}
    for key, entry in part.items():
        jump = _jump(key, entry, before.get(key), held, now)
        out[key] = replace(entry, has_market_data=False, jump=jump) if jump else entry
    return out


def _jump(key: str, entry: PriceEntry, old: PriceEntry | None, held: Held, now: float) -> float:
    """กี่เท่าของราคาปกติ. 0 = ราคาใช้ได้."""
    price = entry.divine_value
    if not entry.has_market_data or entry.traded is None or entry.traded >= THIN_UNITS or price <= 0:
        held.pop(key, None)
        return 0.0
    ratio = trend_ratio(entry.trend)
    if ratio > TIMES:
        held.setdefault(key, (price / ratio, now))
        return ratio
    if key not in held and old is not None and old.has_market_data and old.divine_value > 0:
        held[key] = old.divine_value, now
    if key not in held:
        return 0.0
    usual, since = held[key]
    if price / usual > TIMES and now - since < HOLD_SECONDS:
        return price / usual
    del held[key]
    return 0.0
