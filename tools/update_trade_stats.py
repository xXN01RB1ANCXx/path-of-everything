"""สร้าง poe_price/trade_stats.py — ตารางจับคู่ข้อความม็อดกับรหัส (stat id) ของเว็บเทรด PoE2.

อ่านไฟล์ TradeSiteStats.lua ที่มากับ Path of Building Community (PoE2) ซึ่งติดตั้งในเครื่องอยู่แล้ว
ไม่ต่อเน็ต. รันใหม่เมื่ออัปเดต Path of Building หลังเกมออกม็อดใหม่:

    py tools/update_trade_stats.py
    py tools/update_trade_stats.py "D:\\PoB\\Data\\TradeSiteStats.lua"
"""

from __future__ import annotations

import os
import re
import sys
from datetime import date

# กลุ่มของเว็บเทรด -> ตัวอักษรในตาราง. ไม่เอา pseudo (ค่ารวม) กับ sanctum (ไม่ใช่ม็อดบนของที่ขายกัน)
GROUPS = {"explicit": "e", "implicit": "i", "fractured": "f", "crafted": "c",
          "enchant": "n", "rune": "r", "desecrated": "d", "skill": "s"}

_ENTRY = re.compile(r'\["id"\] = "(\w+)\.([\w|]+)",\s*\["text"\] = "((?:[^"\\]|\\.)*)"')

_HEADER = '''"""ตารางม็อดของเว็บเทรด PoE2 — สร้างโดย tools/update_trade_stats.py ห้ามแก้ด้วยมือ.

ที่มา: TradeSiteStats.lua ของ Path of Building Community (PoE2) (สัญญาอนุญาต MIT)
ข้อความม็อดเป็นของ Grinding Gear Games. ไฟล์ต้นทางลงวันที่ {source}, สร้างเมื่อ {today}.

หนึ่งบรรทัด = "รหัส<TAB>ข้อความ" โดยรหัสคือ "ตัวอักษรกลุ่ม:เลข stat" คั่นด้วยช่องว่าง
(e explicit, i implicit, f fractured, c crafted, n enchant, r rune, d desecrated, s skill)
"""

STATS = """\\
'''


def read_stats(text: str) -> dict[str, dict[str, list[str]]]:
    """ข้อความม็อด -> {เลข stat: [ตัวอักษรกลุ่ม]}."""
    found: dict[str, dict[str, list[str]]] = {}
    for group, stat, label in _ENTRY.findall(text):
        letter = GROUPS.get(group)
        if letter is None:
            continue
        label = " ".join(label.replace('\\"', '"').replace("\\n", " ").split())
        if group == "skill":
            pass  # รหัสกลุ่มนี้เป็นชื่อสกิล ไม่มี stat_
        elif stat.startswith("stat_"):
            stat = stat[5:]
        else:
            continue  # เช่น forgemarked|1: รอยตี ไม่ใช่ม็อดที่มีค่าให้ค้น
        letters = found.setdefault(label, {}).setdefault(stat, [])
        if letter not in letters:
            letters.append(letter)
    return found


def render(found: dict[str, dict[str, list[str]]], source: str) -> str:
    lines = []
    for label in sorted(found):
        ids = " ".join(f"{''.join(sorted(letters))}:{stat}" for stat, letters in found[label].items())
        line = f"{ids}\t{label}"
        if "\\" in line or '"""' in line:
            raise ValueError(f"unexpected character in {label!a}")
        lines.append(line)
    return _HEADER.format(source=source, today=date.today()) + "\n".join(lines) + '\n"""\n'


def main() -> int:
    default = os.path.join(os.environ.get("APPDATA", ""), "Path of Building Community (PoE2)",
                           "Data", "TradeSiteStats.lua")
    path = sys.argv[1] if len(sys.argv) > 1 else default
    with open(path, encoding="utf-8") as f:
        found = read_stats(f.read())
    if len(found) < 1000:
        print(f"only {len(found)} stats found - file format changed? nothing written")
        return 1
    target = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                          "poe_price", "trade_stats.py")
    source = str(date.fromtimestamp(os.path.getmtime(path)))
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(render(found, source))
    print(f"wrote {len(found)} stats")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
