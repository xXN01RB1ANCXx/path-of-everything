"""รายชื่อลีกจาก poe.ninja + ตัดสินใจย้ายลีกอัตโนมัติเมื่อลีกที่ตั้งไว้จบแล้ว.

เซิร์ฟเวอร์ราคาของเรา (server/worker.js) อ่านรายชื่อลีกของ poe.ninja ชั่วโมงละครั้ง แล้วแบ่งเป็น 2 กอง:
  current -> ลีกที่ยังเล่นอยู่ (ตามลำดับของ poe.ninja: ลีกใหม่สุดมาก่อน แล้วตามด้วยลีกถาวร)
  ended   -> ลีกที่หายจากรายชื่อของ poe.ninja ครบหนึ่งวันแล้ว

กติกาย้ายลีก: ถ้าลีกที่ผู้ใช้ตั้งไว้ไปอยู่ในกอง "จบแล้ว" -> ย้ายไปลีกปัจจุบันตัวแรก
ที่เป็นประเภทเดียวกัน (softcore -> softcore, HC -> HC). ลีกที่ยังเล่นอยู่ ลีกถาวร
และชื่อที่ผู้ใช้พิมพ์เอง (ไม่อยู่ในกองไหนเลย) จะไม่ถูกแตะ.

ช่วงที่ลีกใหม่เปิดแล้วแต่ลีกเก่ายังไม่จบ ลีกเก่ายังอยู่ในกอง "เล่นอยู่" จึงไม่ย้าย.

ฟังก์ชันบริสุทธิ์ทั้งหมด (ไม่ต่อเน็ต) — ส่วนดึงจริงอยู่ที่ client.fetch_league_index().
"""

from __future__ import annotations

import json
from dataclasses import dataclass

# ใช้เฉพาะตอนยังไม่มี config / ต่อเน็ตไม่ได้. ลีกจบเมื่อไหร่ โปรแกรมย้ายให้เอง
# จึงไม่จำเป็นต้องออกเวอร์ชันใหม่แค่เพื่อเปลี่ยนค่านี้
DEFAULT_LEAGUE = "Conquerors of Wraeclast"

# ลีกถาวร: ลีกที่จบแล้วย้ายมาที่นี่เฉพาะเมื่อไม่มีลีกตามฤดูกาลให้ไป
_PERMANENT = frozenset({"standard", "hardcore", "early access", "hc early access"})


@dataclass(frozen=True)
class League:
    name: str
    hardcore: bool


@dataclass(frozen=True)
class LeagueIndex:
    current: tuple[League, ...]
    ended: tuple[League, ...]

    @property
    def names(self) -> list[str]:
        """ชื่อลีกที่ยังเล่นอยู่ ตามลำดับของ poe.ninja (ใช้เติมดรอปดาวน์)."""
        return [league.name for league in self.current]

    def successor(self, league: str) -> str | None:
        """ถ้า league จบแล้ว คืนชื่อลีกปัจจุบันประเภทเดียวกัน; ไม่ต้องย้าย -> None."""
        key = league.strip().casefold()
        if any(lg.name.casefold() == key for lg in self.current):
            return None
        ended = next((lg for lg in self.ended if lg.name.casefold() == key), None)
        if ended is None:
            return None
        same = [lg.name for lg in self.current if lg.hardcore == ended.hardcore]
        return min(same, key=lambda name: name.casefold() in _PERMANENT, default=None)


def _is_hardcore(entry: dict, name: str) -> bool:
    flag = entry.get("hardcore")
    if isinstance(flag, bool):
        return flag
    lowered = name.casefold()
    return lowered.startswith("hc ") or "hardcore" in lowered


def _parse_group(entries) -> tuple[League, ...]:
    leagues: list[League] = []
    seen: set[str] = set()
    for entry in entries or []:
        if not isinstance(entry, dict):
            continue
        name = entry.get("name")
        if not isinstance(name, str) or not name or name.casefold() in seen:
            continue
        seen.add(name.casefold())
        leagues.append(League(name, _is_hardcore(entry, name)))
    return tuple(leagues)


def parse_league_index(raw: str) -> LeagueIndex:
    """แปลง JSON ของ /v1/leagues.json -> LeagueIndex. raise ValueError ถ้าไม่ใช่ JSON object."""
    obj = json.loads(raw)
    if not isinstance(obj, dict):
        raise ValueError("leagues: expected a JSON object")
    return LeagueIndex(
        current=_parse_group(obj.get("current")),
        ended=_parse_group(obj.get("ended")),
    )
