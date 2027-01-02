"""ตั้งค่าโปรแกรม (league, พื้นที่จับภาพ ฯลฯ) — เก็บเป็น JSON ด้วย stdlib ล้วน.

เก็บไว้ที่ %LOCALAPPDATA%\\RitualPriceOverlay\\config.json (ถ้าไม่มีก็ใช้โฮมไดเรกทอรี)
เพื่อให้ค่า calibration อยู่รอดข้ามการอัปเดตเวอร์ชัน.
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass

from .lang import DEFAULT_LANGUAGE, LANGUAGES
from .leagues import DEFAULT_LEAGUE

APP_NAME = "RitualPriceOverlay"  # ชื่อเดิมของโปรแกรม — คงไว้ ค่าที่ตั้งกับรูปที่โหลดแล้วจะได้ไม่หาย.
# โฟลเดอร์แยกจาก PoE Price Check ตัวต้นฉบับ (PoePriceHelper)
DISPLAY_NAME = "Path Of Everything"
TAGLINE = "Overlay for Path of Exile 2"
# ประโยคที่ GGG บังคับให้แอปสาธารณะแสดง — ห้ามแก้คำ (pathofexile.com/developer/docs)
NOT_AFFILIATED = "This product isn't affiliated with or endorsed by Grinding Gear Games in any way."
AUTO_HIDE_CHOICES = (0, 10, 20, 30, 60)  # วินาที; 0 = ไม่หายเอง
TEXT_SCALE_CHOICES = (100, 125, 150, 200)  # % ของขนาดตัวหนังสือปกติบนจอ


def data_dir() -> str:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    path = os.path.join(base, APP_NAME)
    os.makedirs(path, exist_ok=True)
    return path


def config_path() -> str:
    return os.path.join(data_dir(), "config.json")


DEFAULT_ROWS, MAX_ROWS = 12, 20       # แถวในตารางอันดับ
MIN_SCALE, MAX_SCALE = 70, 200        # % ของขนาดตารางอันดับ


@dataclass(frozen=True, slots=True)
class TableLayout:
    """ตารางอันดับ/ผลรวมที่ผู้ใช้จัดไว้. rows 0 = ผลรวมอย่างเดียว; scale = % คูณกับขนาดตัวหนังสือบนจอ;
    pos = มุมซ้ายบนเป็นสัดส่วนของจอ (เปลี่ยนความละเอียดแล้วยังอยู่ที่เดิม), None = โปรแกรมเลือกให้."""

    rows: int = DEFAULT_ROWS
    scale: int = 100
    pos: tuple[float, float] | None = None


@dataclass
class AppConfig:
    league: str = DEFAULT_LEAGUE  # ลีกจบเมื่อไหร่ app ย้ายให้เองตอนเปิด (ดู leagues.py)
    # พื้นที่จับภาพ (left, top, width, height); None = ยังไม่ได้ calibrate
    region: tuple[int, int, int, int] | None = None
    scan_interval: float = 1.0          # วินาทีต่อรอบสแกน
    currency: str = "divine"            # หน่วยที่จะแสดง: "divine" | "exalted" | "chaos"
    show_unmatched: bool = False        # โชว์บรรทัดที่จับคู่ไม่ได้ด้วยไหม
    window_alpha: int = 190             # ความโปร่งแสงของ overlay (0-255; มาก=ทึบ)
    text_scale: int = 100               # ขนาดตัวหนังสือบนจอเป็น % (TEXT_SCALE_CHOICES)
    # ตารางอันดับ/ผลรวม (F7) ที่จัดไว้ในหน้าจัดตาราง — ความหมายดู TableLayout
    table_rows: int = DEFAULT_ROWS
    table_scale: int = 100
    table_pos: tuple[float, float] | None = None
    # ปุ่มลัด (ชื่อปุ่ม เช่น "F9") — ตั้งได้ผ่านหน้า Settings.
    # default เลี่ยง F5 (มักชนปุ่มในเกม) ใช้ F9/F6
    toggle_key: str = "F9"
    currency_key: str = "F6"
    icon_key: str = "F7"                # จำรูปไอคอนในตาราง (Ritual / กระเป๋า / stash)
    settings_key: str = "F8"            # เปิดหน้าตั้งค่า (F8 ชนปุ่มถ่ายภาพหน้าจอของเกม -> ให้เปลี่ยนได้)
    market_key: str = "F10"             # เปิดหน้าต่างเช็คไอเทมของชิ้นที่เพิ่งกด Ctrl+C
    auto_hide: int = 30                 # ราคาจาก F9/F7 หายเองกี่วินาที (0 = ค้างจนกดปุ่มซ้ำ)
    # โหมด Ctrl+C: ผู้เล่นกด Ctrl+C บนไอเทมเอง -> ขึ้นราคาข้างเมาส์ (อ่าน clipboard อย่างเดียว)
    clipboard_mode: bool = True
    card_on_copy: bool = True           # Ctrl+C บน unique/rare/magic = เปิดหน้าต่างเช็คไอเทมเลย (ไม่เอา = ป้ายราคาเล็ก)
    language: str = DEFAULT_LANGUAGE   # ภาษาของโปรแกรม (lang.LANGUAGES)

    @property
    def table(self) -> TableLayout:
        return TableLayout(self.table_rows, self.table_scale, self.table_pos)

    def save(self, path: str | None = None) -> None:
        path = path or config_path()
        data = asdict(self)
        if self.region is not None:
            data["region"] = list(self.region)
        # เขียนไฟล์ชั่วคราวให้เสร็จก่อนค่อยสลับ — ถูกฆ่ากลางทาง ไฟล์เดิมต้องไม่ขาดครึ่ง
        temp = path + ".tmp"
        with open(temp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(temp, path)

    @classmethod
    def load(cls, path: str | None = None) -> "AppConfig":
        """อ่าน config. ไฟล์เสีย -> ค่าเริ่มต้นทั้งหมด; ค่าไหนเพี้ยน -> ค่าเริ่มต้นเฉพาะค่านั้น."""
        path = path or config_path()
        if not os.path.exists(path):
            return cls()
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):  # ValueError = JSON เสีย หรือไม่ใช่ utf-8
            return cls()
        if not isinstance(data, dict):
            return cls()
        default = cls()

        def text(name: str) -> str:
            value = data.get(name)
            return value if isinstance(value, str) and value.strip() else getattr(default, name)

        def number(name: str, kind=int):
            try:
                return kind(data[name])
            except (KeyError, TypeError, ValueError, OverflowError):
                return getattr(default, name)

        def flag(name: str) -> bool:
            value = data.get(name)
            return value if isinstance(value, bool) else getattr(default, name)

        region = data.get("region")
        if not (isinstance(region, list) and len(region) == 4 and all(isinstance(n, int) for n in region)):
            region = None
        pos = data.get("table_pos")
        if not (isinstance(pos, list) and len(pos) == 2
                and all(isinstance(n, (int, float)) and 0 <= n <= 1 for n in pos)):  # NaN ก็ไม่ผ่าน
            pos = None
        currency = text("currency")
        language = text("language")
        text_scale = number("text_scale")
        cfg = cls(
            league=text("league"),
            region=tuple(region) if region else None,
            scan_interval=number("scan_interval", float),
            currency=currency if currency in ("divine", "exalted", "chaos") else default.currency,
            show_unmatched=flag("show_unmatched"),
            window_alpha=number("window_alpha"),
            text_scale=text_scale if text_scale in TEXT_SCALE_CHOICES else default.text_scale,
            table_rows=max(0, min(MAX_ROWS, number("table_rows"))),
            table_scale=max(MIN_SCALE, min(MAX_SCALE, number("table_scale"))),
            table_pos=tuple(pos) if pos else None,
            toggle_key=text("toggle_key"),
            currency_key=text("currency_key"),
            icon_key=text("icon_key"),
            settings_key=text("settings_key"),
            market_key=text("market_key"),
            auto_hide=max(0, number("auto_hide")),
            clipboard_mode=flag("clipboard_mode"),
            card_on_copy=flag("card_on_copy"),
            language=language if language in LANGUAGES else default.language,
        )
        # ผู้ใช้เดิมอาจตั้ง F7 เป็นปุ่มอื่นไว้ก่อนมีโหมดจำรูป -> ย้ายปุ่มจำรูปไปปุ่มที่ว่าง
        used = (cfg.toggle_key, cfg.currency_key, cfg.settings_key)
        if cfg.icon_key in used:
            cfg.icon_key = next(k for k in ("F7", "F10", "F11", "F12") if k not in used)
        used += (cfg.icon_key,)
        if cfg.market_key in used:
            cfg.market_key = next(k for k in ("F10", "F11", "F12", "F7", "F6") if k not in used)
        return cfg
