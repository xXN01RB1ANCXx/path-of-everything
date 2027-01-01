"""เทสต์ภาษา: ไม่มีข้อความไทยหลุดไปหน้าจอตอนเลือกอังกฤษ + เลือกแล้วจำได้."""

import ast
import json
import os
import re
import tempfile
import unittest
from unittest import mock

import poe_price
from poe_price import app, lang, settings
from poe_price.config import AppConfig
from poe_price.help_text import HELP

_THAI = re.compile("[\u0e00-\u0e7f]")
# ข้อมูล/คำของเกม หรือข้อความที่ขึ้นแค่ใน console
_NOT_UI = {"thai_names.py", "trade_stats.py", "item_text.py", "__main__.py", "scan.py", "help_text.py", "lang.py"}
# (ไฟล์, ข้อความ): ค่าคงที่ที่ไม่ได้ขึ้นจอตรง ๆ
_ALLOWED = {
    "app.py": {"พร้อม!", "ลีก ", "กำลัง"},                      # คำขึ้นต้นไว้เช็คชนิดข้อความ
    "client.py": {"item overview ไม่ใช่ JSON object"},           # ลง log เท่านั้น
    "icon_match.py": None, "icons.py": None,                     # ความผิดพลาดภายใน ลง log เท่านั้น
}
_PAIRS = ("_TEXT_SCALE_LABELS", "_KINDS", "_STATUS", "_PRICE", "_LISTED", "_LEVELS")                        # ตารางคู่ (ไทย, อังกฤษ) ที่ส่งเข้า tr(*คู่)


def _stray_thai(path: str) -> list[str]:
    """ข้อความไทยในโค้ดที่ไม่ได้อยู่ใน tr(...) — ข้าม docstring, print, argparse, label คู่ของหน้าตั้งค่า."""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    found = []

    def visit(node):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            return
        if isinstance(node, ast.Call):
            name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "")
            if name in ("print", "add_argument", "write"):
                return
            if name in ("tr", "row_label"):
                english = node.args[-1]
                if not isinstance(english, ast.Starred):
                    found.extend(c.value for c in ast.walk(english)
                                 if isinstance(c, ast.Constant) and isinstance(c.value, str) and _THAI.search(c.value))
                return
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in _PAIRS:
            return
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and _THAI.search(node.value):
            found.append(node.value)
        for child in ast.iter_child_nodes(node):
            visit(child)

    visit(tree)
    return found


class TextTests(unittest.TestCase):
    def test_every_visible_text_has_english(self):
        folder = os.path.dirname(poe_price.__file__)
        for name in sorted(os.listdir(folder)):
            allowed = _ALLOWED.get(name, set())
            if not name.endswith(".py") or name in _NOT_UI or allowed is None:
                continue
            stray = [s for s in _stray_thai(os.path.join(folder, name)) if s not in allowed]
            if name == "settings.py":  # คู่ (ไทย, อังกฤษ, ตัวแปร) ของแถวปุ่มลัด ส่งเข้า row_label
                stray = [s for s in stray if s not in
                         ("แสดง / ซ่อนราคา", "สลับหน่วยเงิน", "จำรูปในช่อง", "เช็คไอเทม หลัง Ctrl+C", "เปิดหน้านี้")]
            if name == "app.py":       # last_icons.txt ไว้ไล่ปัญหา
                stray = [s for s in stray if s not in (" จอง", "จำไม่ได้")]
            self.assertEqual(stray, [], name)

    def test_help_is_english_line_by_line(self):
        for _, thai, english in HELP:
            self.assertTrue(thai and english)
            self.assertIsNone(_THAI.search(english), english)


class EnglishTests(unittest.TestCase):
    def setUp(self):
        self.addCleanup(lang.use, lang.DEFAULT_LANGUAGE)

    def fake_app(self, **repo):
        a = app.App.__new__(app.App)
        a.config = AppConfig(language="en")
        a.repo = mock.Mock(league="Test", item_count=12, types=("a", "b"), **repo)
        a._hotkeys = mock.Mock(failed={app._HK_SETTINGS})
        a._hotkeys.wait_ready.return_value = True
        a.queue = mock.Mock()
        return a

    def test_status_follows_language(self):
        a = self.fake_app()
        lang.use("en")
        text = a._ready_text("Old")
        self.assertIsNone(_THAI.search(text), text)
        self.assertIn("Ready! 12 prices", text)
        self.assertIn("F8", text)
        lang.use("th")
        self.assertIn("พร้อม!", a._ready_text(None))

    def test_switching_relabels_what_is_open(self):
        a = self.fake_app()
        a._tray, a._market_win = mock.Mock(), mock.Mock()
        a._market_win.winfo_exists.return_value = True
        a._use_language()
        tip, menu = a._tray.relabel.call_args.args
        labels = [label for label, _ in menu]
        self.assertIn("เปลี่ยนเป็นภาษาไทย", labels)  # เมนูกลับเป็นไทย ต้องเป็นตัวไทยเสมอ
        labels.remove("เปลี่ยนเป็นภาษาไทย")
        self.assertIsNone(_THAI.search(tip + "".join(labels)))
        a._market_win.destroy.assert_called_once()

    def switching_app(self):
        a = self.fake_app()
        a.config.language = "th"
        a._save_config, a._status = mock.Mock(), mock.Mock()
        a.overlay, a._leagues, a._settings_win = mock.Mock(), None, None
        a._popup = a._icon_rows = a._last_rows = None
        a._showing = False
        return a

    def test_tray_switches_back_and_forth_and_saves(self):
        a = self.switching_app()
        for code in ("en", "th"):
            a._handle("language", None)
            self.assertEqual((a.config.language, lang.current()), (code, code))
        self.assertEqual(a._save_config.call_count, 2)

    def test_same_language_does_nothing(self):
        a = self.switching_app()
        a._handle("language", "th")
        a._save_config.assert_not_called()

    def test_open_settings_page_keeps_unsaved_edits(self):
        a = self.switching_app()
        old = a._settings_win = mock.Mock()
        old.values.return_value = {"toggle_key": "F11", "currency": "chaos"}
        old.geometry.return_value = "1200x900+-30+40"
        with mock.patch.object(settings, "open_settings") as opened:
            a._handle("language", "en")
        old.destroy.assert_not_called()  # หน้าเดิมอยู่จนหน้าใหม่โชว์
        self.assertIs(a.overlay.root.after.call_args.args[1], old.destroy)
        shown = opened.call_args.args[1]
        self.assertEqual((shown.toggle_key, shown.currency, shown.language), ("F11", "chaos", "en"))
        self.assertEqual((a.config.toggle_key, a.config.currency), ("F9", "divine"))  # ยังไม่ได้กดบันทึก
        opened.return_value.geometry.assert_called_once_with("+-30+40")

    def test_unfinished_work_keeps_its_status(self):
        for text, stays in (("Reading…", True), ("กำลังอ่าน…", True), ("Ready! 1", False)):
            a = self.fake_app()
            a.overlay, a._status_timer = mock.Mock(), None
            a._status(text)
            self.assertEqual(a.overlay.root.after.called, not stays, text)

    def test_unknown_language_is_thai(self):
        lang.use("xx")
        self.assertEqual(lang.tr("ก", "a"), "ก")

    def test_choices_stay_distinct(self):
        for code in lang.LANGUAGES:
            lang.use(code)
            labels = [lang.tr(*pair) for pair in settings._TEXT_SCALE_LABELS.values()]
            self.assertEqual(len(set(labels)), len(labels))


class ConfigTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "config.json")
        self.addCleanup(lang.use, lang.DEFAULT_LANGUAGE)

    def test_saved_and_loaded(self):
        AppConfig(language="en").save(self.path)
        self.assertEqual(AppConfig.load(self.path).language, "en")

    def test_old_or_broken_config_is_thai(self):
        for data in ({}, {"language": "xx"}, {"language": 5}):
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            self.assertEqual(AppConfig.load(self.path).language, "th")

    def test_first_run_picks_by_country_later_runs_do_not(self):
        with mock.patch.object(app, "config_path", return_value=self.path), \
                mock.patch("poe_price.config.config_path", return_value=self.path), \
                mock.patch.object(lang, "first_language", return_value="en"):
            self.assertEqual(app._load_config().language, "en")
            self.assertEqual(lang.current(), "en")
            AppConfig().save(self.path)
            self.assertEqual(app._load_config().language, "th")

    def test_first_language_is_supported(self):
        self.assertIn(lang.first_language(), lang.LANGUAGES)


if __name__ == "__main__":
    unittest.main()
