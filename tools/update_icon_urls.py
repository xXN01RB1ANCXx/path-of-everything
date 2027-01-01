"""สร้าง poe_price/icon_urls.py ใหม่ — รันเองตอนพัฒนา เมื่อเกมมีไอเทมใหม่ (โปรแกรมหลักไม่เรียกไฟล์นี้).

    py tools/update_icon_urls.py [static.json]

ลิงก์รูปของแลกเปลี่ยนมาจากรายการไอเทมใน trade API ของ GGG (หนึ่งคำขอ; ใส่ไฟล์ที่โหลดไว้แล้ว = ไม่ต่อเน็ต).
เจมที่ GGG ไม่ใส่ไว้ในรายการนี้ (Lineage Support) ไม่มีรูป -> ปุ่มจำรูปไม่รู้จัก แต่อ่านชื่อ / Ctrl+C ได้ตามปกติ.
"""

import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from poe_price.normalizer import normalize  # noqa: E402

PREFIX = "/gen/image/"


def load(path: str | None) -> dict:
    if path:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    from poe_price.client import USER_AGENT

    req = urllib.request.Request("https://www.pathofexile.com/api/trade2/data/static", headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main() -> None:
    table: dict[str, str] = {}
    for group in load(sys.argv[1] if len(sys.argv) > 1 else None)["result"]:
        for entry in group["entries"]:
            image = entry.get("image") or ""
            if image.startswith(PREFIX):
                table.setdefault(normalize(entry["text"]), image[len(PREFIX):])
    lines = ['"""ลิงก์รูปของแลกเปลี่ยน (currency / omen / rune ฯลฯ) บนเซิร์ฟเวอร์รูปของ GGG.', "",
             "ไฟล์นี้สร้างจาก tools/update_icon_urls.py — อย่าแก้มือ.", '"""', "",
             'BASE = "https://web.poecdn.com/gen/image/"', "", "",
             "def icon_url(key: str) -> str | None:",
             '    """key = ชื่อไอเทมที่ normalize แล้ว. ไม่มีรูปในรายการ -> None."""',
             "    path = _PATHS.get(key)", "    return BASE + path if path else None", "", "",
             "_PATHS = {"]
    lines += [f"    {json.dumps(key, ensure_ascii=False)}: {json.dumps(path)}," for key, path in sorted(table.items())]
    lines += ["}", ""]
    (ROOT / "poe_price" / "icon_urls.py").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"written {len(table)}")


if __name__ == "__main__":
    main()
