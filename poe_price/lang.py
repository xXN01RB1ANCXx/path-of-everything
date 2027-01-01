"""ภาษาของข้อความที่ผู้ใช้เห็น (ไทย / อังกฤษ) — ไม่แตะ Tk.

เขียนสองภาษาคู่กันตรงที่ใช้: tr("ตั้งค่า", "Settings"). ไม่มีไฟล์คำแปลแยก จึงไม่มีคำแปลตกหล่น
และ f-string ใช้ได้ตามปกติ. เปลี่ยนภาษาแล้วมีผลกับข้อความที่สร้างหลังจากนั้นทันที.
"""

from __future__ import annotations

LANGUAGES = {"th": "ไทย", "en": "English"}
DEFAULT_LANGUAGE = "th"
_THAILAND = 227  # รหัสประเทศของ Windows (GEOID)

_current = DEFAULT_LANGUAGE


def use(language: str) -> None:
    global _current
    _current = language if language in LANGUAGES else DEFAULT_LANGUAGE


def current() -> str:
    return _current


def tr(thai: str, english: str) -> str:
    return english if _current == "en" else thai


def other() -> str:
    """อีกภาษาหนึ่ง (เมนูข้างนาฬิกาใช้สลับไปมา)."""
    return "th" if _current == "en" else "en"


def switch_label() -> str:
    """ชื่อเมนูสลับภาษา เขียนเป็นภาษาปลายทาง — คนที่อ่านภาษาปัจจุบันไม่ออกต้องหาเจอ."""
    return "เปลี่ยนเป็นภาษาไทย" if _current == "en" else "Switch to English"


def first_language() -> str:
    """ภาษาตอนเปิดครั้งแรก (ยังไม่มี config): เครื่องที่ตั้งประเทศไทยหรือใช้ Windows ไทย = ไทย นอกนั้นอังกฤษ."""
    import ctypes

    windows = ctypes.windll.kernel32
    thai = windows.GetUserGeoID(16) == _THAILAND or windows.GetUserDefaultUILanguage() & 0x3FF == 0x1E
    return "th" if thai else "en"
