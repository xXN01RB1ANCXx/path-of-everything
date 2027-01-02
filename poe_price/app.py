"""ตัวโปรแกรมหลัก — overlay เช็คราคา PoE2 แบบครบวงจร.

ผูกทุกชิ้นเข้าด้วยกัน:
  - PriceRepository  : ดึง/รีเฟรชราคาเบื้องหลัง
  - HotkeyListener   : F9 แสดง/ซ่อนราคา, F7 จำรูปในตาราง, F6 สลับหน่วยเงิน, F8 ตั้งค่า,
                       F10 เช็คไอเทม, Ctrl+Alt+Q ออก
  - one-shot scan    : กด F5 = จับภาพ -> OCR -> จับคู่ราคา "ครั้งเดียว" แล้วค้างไว้ (ไม่วน = ไม่กะพริบ)
  - จำรูป (icon_scan)  : กด F7 = จับภาพ -> จำไอคอนในช่อง Ritual/กระเป๋า/stash -> ราคาในแต่ละช่อง
  - เช็คไอเทม (trade_window) : ผู้เล่นกด Ctrl+C บนไอเทม = หน้าต่างราคา/ม็อดเด้งขึ้น (F10 เปิดซ้ำ)
                       กดปุ่มในนั้นเอง = เปิดเว็บเทรดในเบราว์เซอร์ของผู้ใช้
  - Overlay (Tk)     : วาดราคาข้างขวาของแต่ละชิ้น
  - TrayIcon         : ไอคอนข้างนาฬิกา บอกว่าโปรแกรมเปิดอยู่ (คลิก = ตั้งค่า, คลิกขวา = เมนู)

threading: Tk อยู่ main thread เท่านั้น. hotkey/worker thread สื่อสารกลับ Tk
ผ่าน queue ที่ Tk คอยอ่านด้วย root.after — กัน race และไม่แตะ Tk ข้าม thread.

ความปลอดภัย: โปรแกรมแค่จับ "ภาพหน้าจอ" + อ่าน clipboard หลังผู้เล่นกด Ctrl+C เอง +
ขอราคาจากเซิร์ฟเวอร์ของโปรแกรมผ่าน HTTPS (ไม่ต่อ poe.ninja เอง). เว็บเทรดของ GGG โปรแกรมไม่ต่อเอง ผู้ใช้กดเปิดในเบราว์เซอร์.
ไม่อ่าน/เขียนหน่วยความจำเกม ไม่ยิงคีย์/คลิกเข้าเกม ไม่ดักแพ็กเก็ต. ดู SECURITY.md
"""

from __future__ import annotations

import queue
import threading
import time
from dataclasses import replace

from . import __version__, art
from .config import AppConfig, DISPLAY_NAME, config_path
from .hotkeys import MOD_ALT, MOD_CONTROL, HotkeyListener, key_name_to_vk
from . import lang
from .lang import tr
from .overlay import Overlay, OverlayItem, app_icon_file
from .tray import TrayIcon

# id ปุ่มลัด
_HK_TOGGLE = 1
_HK_QUIT = 3
_HK_CURRENCY = 4
_HK_SETTINGS = 5
_HK_ICONS = 6
_HK_MARKET = 7
_VK_Q = 0x51
_VK_F8 = 0x77

# ลำดับหน่วยเงินที่สลับด้วยปุ่ม currency
_CURRENCIES = ("divine", "exalted", "chaos")

_POPUP_SECONDS = 15  # ป้าย Ctrl+C หายเองใน
_STATUS_SECONDS = 10  # ข้อความสถานะหายเองใน (จอว่าง = ซ่อนหน้าต่าง overlay ไม่กิน GPU)
_NOTICE_SECONDS = 30  # ข้อความที่ผู้ใช้ต้องได้เห็น (พร้อม / คำเตือน / เปลี่ยนลีก) — เผื่อเวลาสลับจอเข้าเกม
_NOTICES = ("พร้อม!", "Ready!", "⚠", "ลีก ", "League ")
_WORKING = ("กำลัง", "Fetching", "Reading", "Recognising", "Downloading")  # งานยังไม่เสร็จ ข้อความค้างไว้
_ICON_KEEP_SECONDS = 180  # ไม่ได้กดจำรูปนานเท่านี้ = คืน RAM ของคลังไอคอน (~40 MB, โหลดใหม่ <1 วิ)


def _switched_text(old: str, new: str) -> str:
    return tr(f"ลีก {old} จบแล้ว → เปลี่ยนเป็น {new} ให้อัตโนมัติ", f"League {old} has ended → switched to {new}")


class App:
    _icon_time: float | None = None  # เวลาของราคาที่ใช้กับ _icon_rows
    _last_item = None                # (ไอเทม, ข้อความ) ที่ก๊อปล่าสุด ไว้ค้นตลาด — อยู่ในหน่วยความจำเท่านั้น ไม่ log
    _market_win = None               # หน้าต่างเช็คไอเทมล่าสุด (อาจซ่อนอยู่ F10 เรียกกลับได้)
    _tray: TrayIcon | None = None
    _rumours = False                 # ผล F9 ที่โชว์อยู่มีตารางข่าวลือไหม
    _table_win = None                # หน้าจัดตารางอันดับที่เปิดอยู่
    _watching = False                # เคยถามสถานะปุ่มเมาส์ตั้งแต่ป้ายชุดนี้ขึ้นแล้วไหม

    def __init__(self, config: AppConfig) -> None:
        self.config = config
        from .capture import game_monitor, set_dpi_aware
        from .repository import PriceRepository

        # สำคัญ: ตั้ง DPI aware "ก่อน" สร้าง Tk เสมอ ไม่งั้นบนจอ scale != 100%
        # พิกัด calibration/capture/overlay จะไม่ตรงกัน
        set_dpi_aware()
        self.repo = PriceRepository(league=config.league)
        self.overlay = Overlay(game_monitor(), alpha=config.window_alpha, text_scale=config.text_scale)
        self.overlay.set_table(config.table)
        self.overlay.on_table_grab, self.overlay.on_table_drop = self._cancel_hide, self._table_dropped
        self.queue: queue.Queue = queue.Queue()
        self._engine = None
        self._hotkeys: HotkeyListener | None = None
        self._running = True
        self._showing = False       # กำลังโชว์ราคาค้างอยู่ไหม (one-shot toggle)
        self._busy = False          # กำลังสแกนอยู่ (กันกดซ้อน)
        self._last_rows = None       # ผลสแกนล่าสุด (re-render ตอนสลับหน่วยเงินโดยไม่ต้องสแกนใหม่)
        self._icon_rows = None       # ผลจำรูปล่าสุดที่โชว์อยู่ (None = ไม่ได้โชว์)
        self._covered = (False, False)  # (ป้าย, ตารางอันดับ) ที่หลบให้กล่องข้อมูลของเกมอยู่
        self._icon_store = None      # IconStore (สร้างตอนกดปุ่มจำรูป, ทิ้งเมื่อไม่ได้ใช้สักพัก)
        self._icon_timer = None      # after-id ของการทิ้ง _icon_store
        self._status_timer = None    # after-id ของการซ่อนข้อความสถานะ
        self._leagues: list[str] | None = None  # รายชื่อลีกจากเซิร์ฟเวอร์ราคา (None = ยังดึงไม่ได้ -> ใช้ fallback)
        # โหมด Ctrl+C: เลขลำดับ clipboard ล่าสุด (None = ยังไม่เริ่ม -> ไม่ตีราคาของที่ค้างอยู่ก่อนเปิด)
        self._clip_seq: int | None = None
        self._popup: dict | None = None   # ป้ายราคาของชิ้นที่ก๊อปล่าสุด {quote, pos}
        self._settings_win = None         # หน้าตั้งค่าที่เปิดอยู่ (กันเปิดซ้อน)
        self._settings_event = None       # สัญญาณจากการเปิดโปรแกรมซ้ำ = ขอเปิดหน้าตั้งค่า
        self._hide_timer = None           # after-id ของการซ่อนอัตโนมัติ (ใช้ร่วมกันทุกโหมด)
        self._no_prices = False           # บอกผู้ใช้ไปแล้วว่าดึงราคาไม่ได้ -> ได้เมื่อไหร่ต้องบอกอีกที
        # repo.league อาจถูก worker (_sync_leagues) เปลี่ยนตอนย้ายลีกอัตโนมัติ — ส่วน config
        # ต้องแก้/บันทึกบน Tk thread เท่านั้น ผ่าน queue ("league_switched")

    # ---- lifecycle ---------------------------------------------------------

    def run(self, open_settings: bool = False) -> None:
        tray = self._tray = self._make_tray()
        tray.start()
        try:
            self._run(open_settings)
        finally:
            tray.stop()

    def _make_tray(self) -> TrayIcon:
        return TrayIcon(app_icon_file(), *self._tray_text())

    def _tray_text(self) -> tuple[str, list]:
        """(ข้อความตอนชี้, เมนู) ของไอคอนข้างนาฬิกา ตามภาษาปัจจุบัน."""
        return f"{DISPLAY_NAME} v{__version__}", [
            (tr("ตั้งค่า / วิธีใช้งาน", "Settings / Help"), lambda: self.queue.put(("settings", None))),
            (lang.switch_label(), lambda: self.queue.put(("language", None))),
            (tr("ปิดโปรแกรม", "Quit"), lambda: self.queue.put(("quit", None))),
        ]

    def _run(self, open_settings: bool) -> None:
        self._start_hotkeys()
        self.repo.on_update(self._on_prices)
        # ดึงราคาครั้งแรกแบบ background (ไม่บล็อกหน้าจอ) + บอกสถานะจริงว่าได้/ไม่ได้
        # เดิมดึงแบบบล็อกก่อนเปิดจอ + ขึ้น "พร้อม" เสมอ ทำให้ถ้าดึงพลาดผู้ใช้ไม่รู้ ต้องไปกด refresh เอง
        self._status(tr(f"กำลังดึงราคาครั้งแรก ({self.config.league})… รอสักครู่",
                        f"Fetching prices for the first time ({self.config.league})… one moment"))
        self.overlay.root.after(50, self._poll)
        self.overlay.root.after(300, self._poll_clipboard)
        self.overlay.root.after(150, lambda: threading.Thread(target=self._initial_fetch, daemon=True).start())
        if open_settings:
            self.overlay.root.after(400, self._open_settings)
        self.overlay.root.mainloop()

    def _initial_fetch(self) -> None:
        """เช็คลีก (ย้ายให้ถ้าลีกเดิมจบแล้ว) -> ดึงราคาครั้งแรก + เริ่ม auto-refresh.
        ต้องโพสต์สถานะสุดท้ายเสมอ ไม่งั้นจอค้างที่ "กำลังดึงราคาครั้งแรก…"."""
        switched_from = self._sync_leagues()
        try:
            self.repo.refresh()
        except Exception as exc:
            print(f"[initial fetch] {exc!r}")
        self._no_prices = self.repo.item_count == 0
        self.queue.put(("status", self._ready_text(switched_from)))

    def _on_prices(self, _snapshot) -> None:
        """รอบก่อนดึงไม่ได้ แล้วลองใหม่เองจนได้ -> เปลี่ยนสถานะบนจอ (รันบน background thread)."""
        self.queue.put(("prices", None))
        if self._no_prices and self.repo.item_count > 0:
            self._no_prices = False
            self.queue.put(("status", self._ready_text(None)))

    def _sync_leagues(self) -> str | None:
        """ดึงรายชื่อลีกไปเติมดรอปดาวน์ + ถ้าลีกที่ตั้งไว้จบแล้ว ย้ายไปลีกปัจจุบันประเภทเดียวกัน.
        คืนชื่อลีกเดิมถ้ามีการย้าย. รันบน background thread; พลาดได้ไม่เป็นไร (ใช้ลีกเดิมต่อ)."""
        from .client import fetch_league_index

        try:
            index = fetch_league_index()
        except Exception as exc:
            print(f"[leagues] {exc}")
            return None
        self.queue.put(("leagues", index.names))
        old = self.repo.league
        new = index.successor(old)
        # ผู้ใช้อาจเพิ่งเลือกลีกอื่นใน Settings — ย้ายเฉพาะเมื่อยังใช้ลีกเดิมอยู่
        if new is None or not self.repo.switch_league(old, new):
            return None
        self.queue.put(("league_switched", (old, new)))
        return old

    def _ready_text(self, switched_from: str | None) -> str:
        c = self.config
        league = self.repo.league
        n = self.repo.item_count
        if n > 0:
            text = tr(f"พร้อม! ได้ราคา {n} รายการ (ลีก {league}) — {c.toggle_key} แสดง/ซ่อน · "
                      f"{c.currency_key} หน่วยเงิน · {c.settings_key} ตั้งค่า",
                      f"Ready! {n} prices loaded (league {league}) — {c.toggle_key} show/hide · "
                      f"{c.currency_key} currency · {c.settings_key} settings")
        else:
            text = tr(f"⚠ ดึงราคาลีก {league} ไม่ได้ (เช็คเน็ต/ชื่อลีก) — จะลองใหม่ให้เอง "
                      f"หรือกด {c.settings_key} → 'ดึงราคาใหม่ตอนนี้'",
                      f"⚠ Could not fetch prices for {league} (check internet / league name) — will retry by itself, "
                      f"or press {c.settings_key} → 'Refresh prices now'")
        if switched_from:
            text = f"{_switched_text(switched_from, league)} · {text}"
        # ต้องพ่วงคำเตือนปุ่มไว้ด้วย ไม่งั้น "พร้อม!" ทับคำเตือนหายไปก่อนผู้ใช้ทันเห็น
        warning = self._hotkey_warning()
        return f"⚠ {warning} · {text}" if warning else text

    def _start_hotkeys(self) -> None:
        """สร้าง+เริ่ม HotkeyListener จากปุ่มใน config (เรียกซ้ำได้ตอนเปลี่ยนปุ่ม)."""
        if self._hotkeys is not None:
            self._hotkeys.stop()
            self._hotkeys.join(timeout=1.5)  # รอให้ตัวเก่าปล่อยปุ่มก่อน กันชนกับปุ่มเดิม
        c = self.config
        # ลงทะเบียน "ทางออกฉุกเฉิน" (เปิด Settings, ออก = Ctrl+Alt+Q) ก่อนเสมอ —
        # ถ้าปุ่มอื่นใน config ชนปุ่ม Settings ตัวที่ลงก่อนจะชนะ -> ยังเปิด Settings ไปแก้ได้
        self._hotkeys = HotkeyListener({
            _HK_SETTINGS: (0, key_name_to_vk(c.settings_key, _VK_F8), lambda: self.queue.put(("settings", None))),
            _HK_QUIT: (MOD_CONTROL | MOD_ALT, _VK_Q, lambda: self.queue.put(("quit", None))),
            _HK_TOGGLE: (0, key_name_to_vk(c.toggle_key, 0x78),
                         lambda: self.queue.put(("toggle", None))),
            _HK_CURRENCY: (0, key_name_to_vk(c.currency_key, 0x75),
                           lambda: self.queue.put(("currency", None))),
            _HK_ICONS: (0, key_name_to_vk(c.icon_key, 0x76),
                        lambda: self.queue.put(("icons", None))),
            _HK_MARKET: (0, key_name_to_vk(c.market_key, 0x79),
                         lambda: self.queue.put(("market", None))),
        })
        self._hotkeys.start()
        # ถ้าจองปุ่มไหนไม่ได้ (โปรแกรมอื่นจองไว้) เตือนผู้ใช้ แทนที่จะเงียบแล้วปุ่มตาย
        self.overlay.root.after(900, self._warn_failed_hotkeys)

    def _warn_failed_hotkeys(self) -> None:
        warning = self._hotkey_warning()
        if warning:
            self._status(f"⚠ {warning}")

    def _hotkey_warning(self) -> str:
        """ข้อความบอกปุ่มที่จองไม่ได้ ("" = จองได้ครบ)."""
        hk = self._hotkeys
        if hk is None or not hk.wait_ready(0):
            return ""
        names = {
            _HK_TOGGLE: self.config.toggle_key, _HK_CURRENCY: self.config.currency_key,
            _HK_ICONS: self.config.icon_key, _HK_SETTINGS: self.config.settings_key, _HK_QUIT: "Ctrl+Alt+Q",
            _HK_MARKET: self.config.market_key,
        }
        bad = [names.get(i, str(i)) for i in sorted(hk.failed)]
        if not bad:
            return ""
        keys = ", ".join(bad)
        return tr(f"ปุ่มลัดถูกโปรแกรมอื่นใช้อยู่: {keys} — เปิดไฟล์ Settings ในโฟลเดอร์โปรแกรม แล้วเปลี่ยนปุ่ม",
                  f"Hotkeys already used by another program: {keys} — open the Settings file in the program "
                  f"folder and pick other keys")

    def stop(self) -> None:
        self._running = False
        self.repo.stop()
        if self._hotkeys:
            self._hotkeys.stop()
            # รอให้ thread ปุ่มลัด "ถอนทะเบียนปุ่ม (UnregisterHotKey)" ให้เสร็จก่อน —
            # ไม่งั้นปุ่ม global อาจค้างถูกจองไว้ ทำให้เปิดรอบหน้าจองปุ่มไม่ได้/ปิดไม่ได้
            self._hotkeys.join(timeout=1.5)
        self.overlay.destroy()

    # ---- queue pump (รันบน Tk thread) -------------------------------------

    def _poll(self) -> None:
        """อ่าน queue ทุก 50ms. พังแล้วต้องไม่หยุดวน — ปุ่มลัดทุกปุ่มรวมถึง Ctrl+Alt+Q เข้าทางนี้."""
        try:
            while self._running:
                try:
                    action, payload = self.queue.get_nowait()
                except queue.Empty:
                    break
                try:
                    self._handle(action, payload)
                except Exception as exc:
                    print(f"[poll] {action}: {exc!r}")
            if self._running and _settings_requested(self._settings_event):
                self._open_settings()
            self._drop_stale_labels()
            self._make_way_for_tooltip()
        except Exception as exc:
            print(f"[poll] {exc!r}")
        finally:
            if self._running:
                self.overlay.root.after(50, self._poll)

    def _handle(self, action: str, payload) -> None:
        if action == "toggle":
            self._toggle()
        elif action == "icons":
            self._toggle_icons()
        elif action == "show_icons":
            self._busy = False
            self._release_icons_later()
            self._show_icons(*payload)
        elif action == "currency":
            self._cycle_currency()
        elif action == "settings":
            self._open_settings()
        elif action == "language":
            self._set_language(payload or lang.other())
        elif action == "market":
            self._open_market()
        elif action == "quit":
            self.stop()
        elif action == "show":
            # ผลสแกนกลับมาแล้ว — วาดค้างไว้ (one-shot ไม่วน = ไม่กะพริบเลย)
            self._busy = False
            self._popup = None
            self._icon_rows = None
            self._watching = False
            self._last_rows = payload
            self._render_rows()
            self._showing = True
        elif action == "status":
            if not self._showing and not self._busy:
                self._follow_game()  # เปิดโปรแกรมก่อนเกม = เพิ่งรู้ตอนนี้ว่าเกมอยู่จอไหน
            self._status(payload)
        elif action == "refreshed":
            text, ok = payload
            self._status(text)
            win = self._settings_win
            if win is not None and win.winfo_exists():
                win.refresh_done(text, ok)
        elif action == "prices":
            self._price_card()
        elif action == "leagues":
            self._leagues = payload
        elif action == "league_switched":
            old, new = payload
            if self._showing:
                self._hide_all()  # ราคาที่โชว์อยู่เป็นของลีกเก่า
            self._close_card()
            if self.config.league == old:  # ผู้ใช้ไม่ได้เปลี่ยนลีกเองระหว่างนั้น
                self.config.league = new
                self._save_config()

    def _save_config(self) -> None:
        """บันทึก config. เขียนไฟล์ไม่ได้ก็ใช้ค่าใหม่ต่อไปในรอบนี้ได้ แค่บอกผู้ใช้."""
        try:
            self.config.save()
        except OSError as exc:
            print(f"[config] {exc!r}")
            self.queue.put(("status", tr(f"⚠ บันทึกการตั้งค่าลงไฟล์ไม่ได้: {exc}",
                                         f"⚠ Could not save the settings file: {exc}")))

    # ---- actions -----------------------------------------------------------

    def _toggle(self) -> None:
        # toggle one-shot: โชว์อยู่ -> ซ่อน. ไม่งั้น -> สแกนทั้งจอ "ครั้งเดียว" แล้วค้างไว้ (ไม่วน = ไม่กะพริบ)
        if self._showing:
            self._hide_all()
            self._status(tr(f"ซ่อนแล้ว ({self.config.currency}) — {self.config.toggle_key} แสดงราคา",
                            f"Hidden ({self.config.currency}) — {self.config.toggle_key} shows prices"))
            return
        if self._busy:
            return
        self._busy = True
        monitor = self._follow_game()
        self._status(tr("กำลังอ่าน…", "Reading…"))
        threading.Thread(target=self._scan_once, args=(monitor,), daemon=True).start()

    def _follow_game(self):
        """ย้าย overlay ไปจอที่เกมอยู่ตอนนี้ แล้วคืนจอนั้น (ให้จับภาพจอเดียวกับที่จะวาด)."""
        from .capture import game_monitor

        monitor = game_monitor()
        self.overlay.move_to(monitor)
        return monitor

    def _toggle_icons(self) -> None:
        """ปุ่มจำรูป: โชว์ผลจำรูปอยู่ -> ซ่อน. ไม่งั้นจำรูปใหม่หนึ่งครั้ง."""
        if self._busy:
            return
        showing_icons = self._icon_rows is not None
        # ล้างป้ายเดิมก่อนเสมอ ไม่งั้นป้ายของเราเองจะติดไปในภาพที่จับ
        self._hide_all()
        if showing_icons:
            self._status(tr(f"ซ่อนแล้ว ({self.config.currency}) — {self.config.icon_key} จำรูปใหม่",
                            f"Hidden ({self.config.currency}) — {self.config.icon_key} scans icons again"))
            return
        self._busy = True
        monitor = self._follow_game()
        self._status(tr("กำลังจำรูป…", "Recognising icons…"))
        # รอให้จอวาดใหม่โดยไม่มีป้ายเดิมก่อนค่อยจับภาพ
        self.overlay.root.after(80, lambda: threading.Thread(
            target=self._icon_scan_once, args=(monitor,), daemon=True).start())

    def _release_icons_later(self) -> None:
        """นับเวลาทิ้งคลังไอคอนใหม่ทุกครั้งที่จำรูปเสร็จ."""
        if self._icon_timer is not None:
            self.overlay.root.after_cancel(self._icon_timer)
        self._icon_timer = self.overlay.root.after(_ICON_KEEP_SECONDS * 1000, self._release_icons)

    def _release_icons(self) -> None:
        self._icon_timer = None
        if self._busy:
            self._release_icons_later()
        else:
            self._icon_store = None

    def _hide_all(self) -> None:
        """ล้างป้ายทุกแบบออกจากจอ + ยกเลิกตัวจับเวลา."""
        self._cancel_hide()
        self._showing = False
        self._popup = None
        self._icon_rows = None
        self.overlay.clear()  # หลังสุด: ถ้าลากตารางค้างอยู่ จะเรียก _table_dropped ซึ่งต้องรู้ว่าไม่มีป้ายแล้ว

    def _drop_stale_labels(self) -> None:
        """ผู้เล่นคลิก/กด Esc แล้วป้ายเดิมอาจไม่ตรงกับของบนจอ (สุ่มของใหม่ ปิดหน้าต่าง) -> เก็บป้าย.
        หน้าต่างเช็คไอเทมซ่อนด้วยกติกาเดียวกัน (คลิกในตัวมันเองไม่นับ).
        ถามแค่สถานะปุ่มเมาส์ซ้ายกับ Esc และเฉพาะตอนมีป้าย/หน้าต่างอยู่ ไม่จับภาพหน้าจอซ้ำ."""
        card = self._card()
        if card is not None and not card.winfo_viewable():
            card = None
        if not self._showing and card is None:
            self._watching = False
            return
        from .capture import game_in_foreground
        from .clipboard import VK_ESCAPE, VK_LBUTTON, cursor_pos, pressed

        clicked, escaped = pressed(VK_LBUTTON), pressed(VK_ESCAPE)
        if not self._watching:  # รอบแรก: ทิ้งการกดที่ค้างมาจากก่อนป้ายขึ้น
            self._watching = True
            return
        if not (clicked or escaped) or not game_in_foreground():
            return
        if card is not None and (escaped or not card.covers(*cursor_pos())):
            card.withdraw()  # ไม่ทำลาย: ปุ่ม F10 เรียกกลับมาได้ พร้อมค่าที่แก้ไว้
        if not self._showing or (
                clicked and not escaped and self._keeps_labels(*self.overlay.local(*cursor_pos()))):
            return
        self._hide_all()

    def _keeps_labels(self, x: float, y: float) -> bool:
        """คลิกนี้ไม่ทำให้ป้ายเก่า -> ป้ายยังใช้ได้.
        F7: คลิก/ลากตารางอันดับของเราเอง เกมไม่ได้รับคลิกนั้น
        คลิกในช่องของ (เลือก/จอง) หรือปุ่มจองของ Ritual ไม่ได้เปลี่ยนชุดของ
        ปุ่มนาฬิกาทรายอยู่เหนือตาราง ช่องที่ 10-11 จากซ้าย (วัดจากหน้าต่าง Favours จริง).
        F9: เก็บทุกคลิก เพราะคลิกแถวรางวัล Runeshape = เลือกแล้วหน้าต่างปิดทันที
        ยกเว้นตารางข่าวลือ ที่ต้องอ่านต่อระหว่างคลิกเลือกแมพ."""
        if self._icon_rows is None:
            return self._popup is None and self._rumours
        if self.overlay.on_table(x, y):
            return True
        for (left, top, width, height), special in {(r.area, r.special) for r in self._icon_rows
                                                    if r.area is not None}:
            if special:  # แท็บเฉพาะทางมีปุ่มสลับหมวดอยู่ในแผงเดียวกัน -> เก็บเฉพาะคลิกที่ตัวของ
                if any(r.special and r.under(x, y) for r in self._icon_rows):
                    return True
                continue
            cell = width / 12
            if left <= x < left + width and top <= y < top + height:
                return True
            if left + 9.8 * cell <= x <= left + 11.3 * cell and top - 1.6 * cell <= y <= top - 0.2 * cell:
                return True
        return False

    def _make_way_for_tooltip(self) -> None:
        """เมาส์อยู่บนของที่มีป้าย = เกมเปิดกล่องข้อมูลทับแถวนั้น ป้ายเราจะบังตัวหนังสือ -> หลบจนกว่าเมาส์จะออก.
        ตารางอันดับอยู่ข้าง ๆ จึงหลบเฉพาะตอนที่กล่องน่าจะไปถึง. ใช้แค่ตำแหน่งเมาส์ ไม่จับภาพ.
        เมาส์อยู่บนตารางเอง = ไม่หลบ ไม่งั้นตารางที่วางทับช่องของจะจับลากกลับไม่ได้อีกเลย."""
        if self._icon_rows is None:
            return
        from .clipboard import cursor_pos

        x, y = self.overlay.local(*cursor_pos())
        item = None if self.overlay.on_table(x, y) else next((r for r in self._icon_rows if r.under(x, y)), None)
        covered = (False, False)
        if item is not None:
            cell = item.area[2] / 12 if item.area is not None else item.w
            covered = (True, self.overlay.tooltip_meets_ranking(item.x, item.w, item.h > 2.5 * cell))
        if covered != self._covered:
            self._covered = covered
            self.overlay.make_way(*covered)

    def _cancel_hide(self) -> None:
        if self._hide_timer is not None:
            self.overlay.root.after_cancel(self._hide_timer)
            self._hide_timer = None

    def _hide_after(self, seconds: int) -> None:
        """ซ่อนเองเมื่อครบเวลา (0 = ไม่ซ่อน). วาดใหม่ทุกครั้ง (เช่น F6 สลับหน่วย) = เริ่มนับใหม่."""
        self._cancel_hide()
        if seconds > 0:
            self._hide_timer = self.overlay.root.after(seconds * 1000, self._hide_all)

    def _hide_hint(self) -> str:
        """ข้อความต่อท้ายปุ่มซ่อนในบรรทัดสถานะ."""
        seconds = self.config.auto_hide
        return tr(f" (หายเองใน {seconds} วิ)", f" (auto-hides in {seconds}s)") if seconds > 0 else ""

    def _cycle_currency(self) -> None:
        cur = self.config.currency if self.config.currency in _CURRENCIES else "divine"
        self.config.currency = _CURRENCIES[(_CURRENCIES.index(cur) + 1) % len(_CURRENCIES)]
        self._save_config()
        self._redraw()
        self._price_card()
        self._status(tr(f"หน่วยเงิน: {self.config.currency} — {self.config.currency_key} สลับ",
                        f"Currency: {self.config.currency} — {self.config.currency_key} switches"))

    def _redraw(self) -> bool:
        """วาดป้ายที่โชว์อยู่ใหม่จากผลเดิม (หน่วยเงิน/ภาษาเปลี่ยน) ไม่ต้องสแกนใหม่. False = ไม่มีป้ายโชว์อยู่."""
        if self._popup is not None:
            self._render_popup()
        elif self._icon_rows is not None:
            self._render_icons()
        elif self._showing and self._last_rows is not None:
            self._render_rows()
        else:
            return False
        return True

    # ---- settings ----------------------------------------------------------

    def _open_settings(self, draft: dict | None = None) -> None:
        """draft = ค่าที่แก้ค้างไว้แต่ยังไม่บันทึก (ตอนสลับภาษา) ให้โชว์แทนค่าจริง."""
        from .settings import open_settings

        win = self._table_win or self._settings_win  # จัดตารางอยู่ = หน้าตั้งค่าซ่อนรออยู่ข้างหลัง
        if win is not None and win.winfo_exists():
            win.lift()
            win.focus_force()
            return
        self._settings_win = open_settings(
            self.overlay.root, replace(self.config, **(draft or {})), self._apply_settings,
            self._refresh_now, lambda: self.queue.put(("quit", None)), leagues=self._leagues,
            # ผ่าน queue: หน้านี้จะถูกปิดแล้วเปิดใหม่ ต้องรอให้ปุ่มที่กดทำงานจบก่อน
            on_language=lambda code: self.queue.put(("language", code)), on_table=self._arrange_table)

    def _arrange_table(self) -> None:
        """เปิดหน้าจัดตารางอันดับบนจอเกม. หน้าตั้งค่าซ่อนไว้ (ค่าที่แก้ค้างไม่หาย) แล้วกลับมาเมื่อเสร็จ."""
        from .table_editor import open_table_editor

        self._follow_game()
        self.overlay.hold_table(True)
        win = self._settings_win
        win.grab_release()
        win.withdraw()
        self._table_win = open_table_editor(self.overlay, self.config.table, self._table_done)

    def _table_done(self, layout) -> None:
        """layout = ที่จัดใหม่ (บันทึกทันที), None = ยกเลิก."""
        self._table_win = None
        if layout is not None:
            self._keep_table(layout)
            self.overlay.set_table(layout)
        self.overlay.hold_table(False)
        self._redraw()
        win = self._settings_win
        if win is not None and win.winfo_exists():
            win.deiconify()
            win.grab_set()
            win.focus_force()

    def _keep_table(self, layout) -> None:
        c = self.config
        c.table_rows, c.table_scale, c.table_pos = layout.rows, layout.scale, layout.pos
        self._save_config()

    def _table_dropped(self, layout) -> None:
        """ผู้ใช้ปล่อยตารางที่ลากบนเกม. layout = ที่จัดใหม่ (บันทึกทันที), None = แค่คลิก."""
        self._watching = False  # การกดเมาส์ครั้งนี้เป็นของตาราง ไม่ใช่คลิกในเกม
        if self._icon_rows is not None:
            self._hide_after(self.config.auto_hide)
        if layout is not None:
            self._keep_table(layout)
            key = self.config.settings_key
            self._status(tr(f"จำที่และขนาดตารางแล้ว — คืนค่าเดิม: {key} → จัดตาราง",
                            f"Table place and size saved — to reset: {key} → arrange the table"))

    def _apply_settings(self, new: dict) -> None:
        c = self.config
        league_changed = new["league"] != c.league
        keys_changed = (
            new["toggle_key"] != c.toggle_key or new["currency_key"] != c.currency_key
            or new["icon_key"] != c.icon_key or new["settings_key"] != c.settings_key
            or new["market_key"] != c.market_key
        )
        c.league = new["league"]
        c.currency = new["currency"]
        c.toggle_key = new["toggle_key"]
        c.currency_key = new["currency_key"]
        c.icon_key = new["icon_key"]
        c.settings_key = new["settings_key"]
        c.market_key = new["market_key"]
        c.window_alpha = new["window_alpha"]
        c.text_scale = new["text_scale"]
        c.auto_hide = new["auto_hide"]
        c.clipboard_mode = new["clipboard_mode"]
        c.card_on_copy = new["card_on_copy"]
        self._save_config()

        self.overlay.set_alpha(c.window_alpha)
        self.overlay.set_text_scale(c.text_scale)
        if keys_changed:
            self._start_hotkeys()  # ลงทะเบียนปุ่มใหม่
        if league_changed:
            self.repo.league = c.league
            self._hide_all()  # ราคาที่โชว์อยู่เป็นของลีกเก่า
            self._close_card()
            self._refresh_now()
            return
        self._price_card()
        if not self._redraw():  # วาดใหม่เพราะหน่วยเงินอาจเปลี่ยน
            self._status(tr(f"บันทึกการตั้งค่าแล้ว ({c.currency})", f"Settings saved ({c.currency})"))

    def _set_language(self, code: str) -> None:
        """เปลี่ยนภาษาทันที + จำไว้ ไม่ต้องกดบันทึก. หน้าตั้งค่าเปิดอยู่ = เปิดใหม่ที่เดิมโดยค่าที่แก้ค้างไว้ไม่หาย."""
        if code == self.config.language:
            return
        if self._table_win is not None:
            self._table_win.cancel()  # ข้อความบนหน้านั้นเป็นภาษาเดิม
        self.config.language = code
        self._use_language()
        if not self._redraw():
            self._status(tr("เปลี่ยนเป็นภาษาไทยแล้ว", "Language changed to English"))
        self._save_config()
        win = self._settings_win
        if win is not None and win.winfo_exists():
            from . import theme

            draft, place = win.values(), win.geometry()
            self._settings_win = None
            self._open_settings(draft)
            self._settings_win.geometry(place[place.index("+"):])  # ที่เดิม แต่ขนาดตามข้อความภาษาใหม่
            self._settings_win.update_idletasks()  # ย้ายเดี๋ยวนี้ ไม่งั้นเหตุการณ์ตอนเปิดที่ค้างคิวทับตำแหน่งนี้
            self.overlay.root.after(theme.SHOW_MS + 20, win.destroy)  # หน้าใหม่โชว์ก่อน จอจึงไม่วูบ

    def _use_language(self) -> None:
        """เปลี่ยนภาษาของส่วนที่เปิดค้างอยู่: ไอคอนข้างนาฬิกา กับหน้าต่างเช็คไอเทม (ปิด เปิดใหม่ได้ภาษาใหม่)."""
        lang.use(self.config.language)
        if self._tray is not None:
            self._tray.relabel(*self._tray_text())
        self._close_card()

    def _refresh_now(self) -> None:
        """เอาราคาชุดล่าสุดจากเซิร์ฟเวอร์ทันที (ไม่ต้องรอรอบถัดไป). เรียกจากปุ่มใน Settings."""
        self._status(tr(f"กำลังดึงราคาลีก {self.config.league} ใหม่…",
                        f"Fetching {self.config.league} prices…"))
        threading.Thread(target=self._refetch, daemon=True).start()

    def _refetch(self) -> None:
        # เช็คลีกทุกครั้งที่กด refresh: เติมดรอปดาวน์ถ้าตอนเปิดพลาด + จับลีกที่จบระหว่างเปิดค้างไว้
        switched_from = self._sync_leagues()
        try:
            league = self.repo.league
            snap = self.repo.refresh()
            if league != self.repo.league:
                return  # ผู้ใช้เปลี่ยนลีกอีกรอบระหว่างดึง — รอบใหม่จะรายงานเอง
            text = self._refetch_text(snap)
            if switched_from:
                text = f"{_switched_text(switched_from, self.repo.league)} · {text}"
            self.queue.put(("refreshed", (text, not snap.failed and snap.item_count > 0)))
        except Exception as exc:
            self.queue.put(("refreshed", (tr(f"ดึงราคาไม่ได้: {exc}", f"Could not fetch prices: {exc}"), False)))

    def _refetch_text(self, snap) -> str:
        """ผลการกดดึงราคาใหม่ ตามจริง: ได้ครบ / ได้บางหมวด / ไม่ได้เลย."""
        if snap.item_count == 0:
            self._no_prices = True
            return self._ready_text(None)
        at = time.strftime("%H:%M", time.localtime(snap.fetched_at))
        if snap.failed and len(snap.failed) == len(self.repo.types):
            return tr(f"⚠ ดึงราคาใหม่ไม่ได้ (เช็คเน็ต) — ใช้ราคาเดิมเมื่อ {at} ไปก่อน จะลองใหม่ให้เอง",
                      f"⚠ Could not refresh (check internet) — using the prices from {at}, will retry by itself")
        failed, n, league, key = len(snap.failed), snap.item_count, self.repo.league, self.config.toggle_key
        partial = tr(f" · ขาด {failed} หมวด ใช้ราคาเดิมไปก่อน",
                     f" · {failed} categories missing, keeping their last prices") if failed else ""
        return tr(f"ได้ราคาล่าสุดแล้ว ({n} รายการ ณ {at}, ลีก {league}){partial} — {key} แสดงราคา",
                  f"Latest prices loaded ({n} items as of {at}, league {league}){partial} — {key} shows prices")

    # ---- โหมด Ctrl+C (รันบน Tk thread) -------------------------------------

    def _poll_clipboard(self) -> None:
        """เช็คเลขลำดับ clipboard ทุก 150ms (ถูกมาก ไม่ต้องเปิด clipboard). เปลี่ยน = ผู้เล่นก๊อปอะไรมา."""
        try:
            if self.config.clipboard_mode:
                from .capture import game_in_foreground
                from .clipboard import clipboard_sequence

                seq = clipboard_sequence()
                if self._clip_seq is None:
                    self._clip_seq = seq      # ของที่ค้างใน clipboard ก่อนเปิดโหมด ไม่ต้องตีราคา
                elif seq != self._clip_seq:
                    self._clip_seq = seq
                    if game_in_foreground():  # ของที่ก๊อปจากโปรแกรมอื่น ไม่เปิดดูเลย
                        self._on_clipboard()
            else:
                self._clip_seq = None
        except Exception as exc:  # พังแล้วต้องไม่หยุดวน
            print(f"[clipboard] {exc!r}")
        if self._running:
            self.overlay.root.after(150, self._poll_clipboard)

    def _on_clipboard(self) -> None:
        import tkinter as tk

        from .clipboard import cursor_pos
        from .item_text import parse_item_text
        from .trade_link import searchable

        try:
            text = self.overlay.root.clipboard_get()
        except tk.TclError:
            return  # clipboard ไม่ใช่ข้อความ (รูป/ไฟล์)
        item = parse_item_text(text)
        if item is None:
            return  # ไม่ใช่ไอเทมจากเกม -> ทิ้งทันที ไม่เก็บ ไม่ log
        self._last_item = (item, text)
        if self.config.card_on_copy and searchable(item) and item.rarity != "Normal":
            self._hide_all()  # ป้ายของชิ้นก่อน
            card = self._card()
            # ก๊อปชิ้นเดิมซ้ำตอนหน้าต่างยังโชว์อยู่ = ปล่อยไว้ ค่าที่แก้ไว้ไม่หาย
            if card is None or card.key != text or not card.winfo_viewable():
                self._open_card(item, text, focus=False)
            key = self.config.market_key
            self._status(tr(f"Ctrl+C: {item.name} — คลิกในเกมหรือกด Esc = ซ่อน · {key} เรียกกลับ",
                            f"Ctrl+C: {item.name} — click in the game or press Esc to hide · {key} brings it back"))
            return
        quote = self._quote(item)
        self._follow_game()
        self._popup = {"quote": quote, "pos": self.overlay.local(*cursor_pos()),
                       "market": searchable(item),
                       "rolled": searchable(item) and item.rarity in ("Rare", "Magic")}
        self._render_popup()

    def _quote(self, item):
        from .clip_price import ClipQuote, quote_item

        snap = self.repo.snapshot
        if snap.item_count == 0:
            return ClipQuote(item.name, None, note=tr("ยังดึงราคาไม่เสร็จ", "prices still loading"))
        return quote_item(snap, item)

    def _render_popup(self) -> None:
        from .clip_price import fmt_price

        popup = self._popup
        q = popup["quote"]
        unit = self.config.currency
        line = self.overlay.px(30)
        x, y = popup["pos"][0] + 24, min(popup["pos"][1], self.overlay.monitor.height - line)
        total = q.total(unit)
        if total is not None:
            items = [OverlayItem(x, y, fmt_price(total), unit=unit, label=f"{q.title} · ninja")]
        elif popup.get("rolled"):  # rare/magic: ไม่มีราคากลาง มีแต่ให้ไปเทียบในตลาด
            key = self.config.market_key
            items = [OverlayItem(x, y, tr(f"กด {key} เลือกม็อดค้นตลาด", f"press {key} to pick mods and search"),
                                 color=art.UNKNOWN, label=q.title)]
        else:
            items = [OverlayItem(x, y, q.note or "?", color=art.UNKNOWN, label=q.title)]
        self.overlay.render(items)
        self._showing = True
        self._last_rows = None
        self._icon_rows = None
        market = f" · {self.config.market_key} {tr('เช็คไอเทม', 'item check')}" if popup.get("market") else ""
        self._status(f"Ctrl+C: {q.title} — {self.config.toggle_key} {tr('ซ่อน', 'hides')}{market}")
        # ป้ายไม่ควรค้างบังจอตอนเล่น — ซ่อนเองเสมอ ไม่ขึ้นกับ auto_hide ของ F9/F7
        self._hide_after(_POPUP_SECONDS)

    def _open_market(self) -> None:
        """ปุ่มเช็คไอเทม: เปิดหน้าต่างของชิ้นที่ก๊อปล่าสุด (ซ่อนอยู่ = เรียกกลับ)."""
        from .trade_link import searchable

        c = self.config
        if self._last_item is None:
            self._status(tr(f"ชี้ไอเทม กด Ctrl+C ก่อน แล้วกด {c.market_key}",
                            f"Point at an item, press Ctrl+C, then {c.market_key}") if c.clipboard_mode
                         else tr(f"เปิดโหมด Ctrl+C ในหน้าตั้งค่า ({c.settings_key}) ก่อน",
                                 f"Turn on Ctrl+C mode in the settings ({c.settings_key}) first"))
            return
        item, text = self._last_item
        if not searchable(item):
            self._status(tr(
                f"{item.name}: ค้นตลาดแบบเลือกม็อดไม่ได้ — ใช้ได้กับ unique / rare / magic ที่ identify แล้ว",
                f"{item.name}: cannot be searched by mods — works with identified unique / rare / magic items"))
            return
        win = self._card()
        if win is not None and win.key == text and win.league == c.league:
            self._watching = False  # การกดที่ค้างมาจากตอนซ่อนอยู่ ไม่นับ
            win.raise_up()
            return
        self._open_card(item, text)

    def _card(self):
        """หน้าต่างเช็คไอเทมที่ยังไม่ถูกปิด (อาจซ่อนอยู่) หรือ None."""
        win = self._market_win
        return win if win is not None and win.winfo_exists() else None

    def _open_card(self, item, text: str, focus: bool = True) -> None:
        """เปิดหน้าต่างเช็คไอเทม. เด้งเองหลัง Ctrl+C = focus=False แป้นพิมพ์ยังอยู่กับเกม.
        โปรแกรมไม่ต่อเว็บเทรดเอง — ปุ่มในหน้าต่างส่งลิงก์ให้เบราว์เซอร์ของผู้ใช้."""
        from .clipboard import cursor_pos
        from .trade_window import open_trade_window

        old = self._market_win
        self._close_card()
        self._watching = False
        self._market_win = open_trade_window(
            self.overlay.root, item, text, self.config.league, self._open_link, cursor_pos(), self._follow_game(),
            price=self._card_price(item), listing=old.listing if old is not None else None, focus=focus)

    def _card_price(self, item) -> tuple:
        return self._quote(item), self.config.currency, self.repo.snapshot.fetched_at

    def _price_card(self) -> None:
        """ราคามาใหม่ หรือเปลี่ยนหน่วยเงิน -> แก้ตัวเลขในหน้าต่างเช็คไอเทม."""
        win = self._card()
        if win is not None:
            win.show_price(*self._card_price(win.item))

    def _close_card(self) -> None:
        win = self._card()
        if win is not None:
            win.destroy()

    def _open_link(self, url: str) -> bool:
        import webbrowser

        self._hide_all()
        return webbrowser.open(url)

    # ---- worker (รันบน background thread) ----------------------------------

    def _scan_once(self, monitor) -> None:
        """สแกนทั้งจอ "ครั้งเดียว" แล้วส่งผลกลับ Tk thread. ไม่วนลูป ไม่ล้างจอซ้ำ = ไม่กะพริบ."""
        if self._engine is None:
            try:
                from .ocr import create_default_engine

                self._engine = create_default_engine()
            except Exception as exc:
                self._busy = False
                self.queue.put(("status", tr(f"OCR ใช้ไม่ได้: {exc}", f"OCR is not available: {exc}")))
                return
        try:
            from .capture import capture_screen
            from .scan import scan_lines

            rows = scan_lines(self.repo, self._engine.recognize(capture_screen(monitor)))
            self._dump_debug(rows)
            self.queue.put(("show", rows))
        except Exception as exc:
            self._busy = False
            self.queue.put(("status", tr(f"สแกนพลาด: {exc}", f"Scan failed: {exc}")))

    def _icon_scan_once(self, monitor) -> None:
        """จำรูปทั้งจอครั้งเดียว. ครั้งแรกสุดต้องโหลดรูปไอคอนก่อน (เก็บไว้ในเครื่อง)."""
        try:
            import os

            from .capture import capture_screen, foreground_window_rect
            from .config import data_dir
            from .icon_scan import icon_index, scan_icons
            from .icons import IconStore

            snapshot = self.repo.snapshot
            index = icon_index(snapshot)
            if not index:
                raise RuntimeError(tr("ยังไม่มีราคา — รอดึงราคาให้เสร็จก่อน",
                                      "no prices yet — wait for them to load"))
            store = self._icon_store
            if store is None:
                store = self._icon_store = IconStore(os.path.join(data_dir(), "icons"))
            library = store.load(index, lambda done, total: self.queue.put(
                ("status", tr(f"กำลังโหลดรูปไอคอน {done}/{total} (โหลดครั้งแรกครั้งเดียว)…",
                             f"Downloading icons {done}/{total} (first time only)…"))))
            if len(library) == 0:
                raise RuntimeError(tr("โหลดรูปไอคอนไม่ได้ — เช็คเน็ต แล้วกดใหม่",
                                      "could not download the icons — check internet and try again"))
            window = foreground_window_rect()
            if window is not None:  # พิกัดเดสก์ท็อป -> พิกัดในภาพของจอนี้
                window = (window[0] - monitor.left, window[1] - monitor.top, *window[2:])
            grids, rows = scan_icons(capture_screen(monitor), library, index, window)
            self._dump_icons(grids, rows)
            self._icon_time = snapshot.fetched_at
            self.queue.put(("show_icons", (grids, rows)))
        except Exception as exc:
            print(f"[icons] {exc!r}")
            self._busy = False
            self.queue.put(("status", tr(f"จำรูปไม่ได้: {exc}", f"Icon scan failed: {exc}")))

    def _dump_icons(self, grids: int, rows) -> None:
        """เขียนผลจำรูปล่าสุดลง last_icons.txt (เขียนทับ) — ไว้ดูว่าช่องไหนจำเป็นอะไร."""
        try:
            import os

            from .config import data_dir

            lines = [f"({r.x:.0f},{r.y:.0f})  {r.score:.3f}  x{r.quantity or '?'}{' จอง' if r.reserved else ''}  "
                     f"{' / '.join(r.names) or 'จำไม่ได้'}" for r in rows]
            with open(os.path.join(data_dir(), "last_icons.txt"), "w", encoding="utf-8") as f:
                f.write(f"เจอ {grids} ตาราง จำได้ {sum(1 for r in rows if r.names)} ชิ้น:\n\n" + "\n".join(lines) + "\n")
        except OSError:
            pass

    def _dump_debug(self, rows) -> None:
        """เขียนผลสแกนล่าสุดลง last_scan.txt (เขียนทับทุกครั้ง) — ไว้ดูว่า OCR อ่านอะไร
        และ match อะไร เวลาราคาบางตัวไม่ขึ้น. อยู่ที่ %LOCALAPPDATA%\\RitualPriceOverlay\\last_scan.txt"""
        try:
            import os

            from .config import data_dir

            lines = []
            for r in rows:
                if r.matched:
                    e = r.result.entry
                    val = f"jump x{e.jump:.0f}" if e.jump else "no-market" if not e.has_market_data else f"{e.exalted_value:g}ex"
                    tag = f"-> {r.result.key} [{r.result.method}] {val}"
                elif r.result.is_gem:
                    tag = "-> gem unknown (?)"
                else:
                    tag = "-> MISS"
                lines.append(f"{r.line.text!r}  {tag}")
            with open(os.path.join(data_dir(), "last_scan.txt"), "w", encoding="utf-8") as f:
                f.write(f"OCR อ่านได้ {len(rows)} บรรทัด:\n\n" + "\n".join(lines) + "\n")
        except Exception:
            pass

    # ---- rendering (Tk thread) ---------------------------------------------

    def _show_icons(self, grids: int, rows) -> None:
        if not any(r.names for r in rows):
            self._status(tr("ไม่เจอตารางช่องของ — เปิดหน้าต่าง Ritual / กระเป๋า / stash แล้วกดใหม่",
                            "No item grid found — open the Ritual / inventory / stash window and try again")
                         if not grids else
                         tr("จำของในช่องไม่ได้เลย — เลื่อนเมาส์ออกจากไอเทมแล้วกดใหม่ หรือใช้ Ctrl+C",
                            "No items recognised — move the mouse off the items and try again, or use Ctrl+C"))
            return
        self._popup = None  # อาจกด Ctrl+C ระหว่างรอผลสแกน
        self._icon_rows = rows
        self._watching = False
        self._last_rows = None
        self._showing = True
        self._render_icons()

    def _render_icons(self) -> None:
        """ราคารวมทั้งกอง มุมล่างซ้ายของแต่ละช่อง + ตารางอันดับ + กรอบทองที่ชิ้นแพงสุด.
        ลงท้าย + = รูปนี้เป็นได้หลายอย่าง ราคาอย่างน้อยเท่านี้."""
        from .ranking import main_rows, rank_rows, show_price, total_price

        c = self.config
        items = []
        unsure = False
        for r in self._icon_rows:
            shown = show_price(r, c.currency)
            x, y = r.x + 4, r.y + r.h
            if shown is None:
                items.append(OverlayItem(x, y, "?", color=art.UNKNOWN, slot=r.w))
                continue
            text, unit = shown
            sure = not text.endswith("+")
            unsure = unsure or not sure
            items.append(OverlayItem(x, y, text, slot=r.w, unit=unit, keep_icon=unit != c.currency,
                                     color=art.PRICE if sure else art.PRICE_UNSURE))
        # บอกหน่วย + ปุ่มสลับ ติดกับตารางเลย — ข้อความมุมซ้ายบนอยู่ไกลสายตาจนไม่มีใครเห็น
        left = min(r.x for r in self._icon_rows)
        top = min(r.y for r in self._icon_rows)
        items.append(OverlayItem(left + 2, top - self.overlay.px(16),
                                 tr(f"{c.currency} รวมทั้งกอง · {c.currency_key} เปลี่ยนหน่วย",
                                    f"{c.currency}, whole stack · {c.currency_key} changes currency"),
                                 unit=c.currency, color=art.PARCHMENT))
        self.overlay.render(items)
        ranked = rank_rows(main_rows(self._icon_rows), c.currency)
        self._render_ranking(ranked, total_price(ranked, c.currency))
        self._covered = (False, False)  # เพิ่งวาดใหม่ทั้งหมด
        self._make_way_for_tooltip()
        hint = tr(" · + = อาจแพงกว่านี้ กด Ctrl+C ดูตัวจริง",
                  " · + = may be worth more, check with Ctrl+C") if unsure else ""
        known = sum(1 for r in self._icon_rows if r.names)
        self._status(tr(
            f"จำได้ {known} ชิ้น (ราคารวมทั้งกอง, {c.currency}){hint} — {c.icon_key} ซ่อน{self._hide_hint()} · "
            f"{c.currency_key} หน่วยเงิน",
            f"{known} items recognised (whole stack, {c.currency}){hint} — {c.icon_key} hides{self._hide_hint()} · "
            f"{c.currency_key} currency"))
        self._hide_after(c.auto_hide)

    def _render_ranking(self, ranked, total) -> None:
        best = [r for r in ranked if r.place == 1]
        if not best:
            return
        for r in best:
            self.overlay.draw_gold_frame(r.row.x, r.row.y, r.row.w, r.row.h)
        main = best[0].row.area
        areas = [main, *{r.area for r in self._icon_rows if r.area not in (None, main)}]
        at = time.strftime("%H:%M", time.localtime(self._icon_time)) if self._icon_time else ""
        when = tr(f" · ราคาเมื่อ {at}", f" · prices from {at}") if at else ""
        self.overlay.draw_ranking(ranked, areas, tr("แพงสุดก่อน (รวมทั้งกอง)", "Most valuable first (whole stack)") + when,
                                  total)

    def _render_rows(self) -> None:
        items = self._rows_to_items(self._last_rows, None, self.config.currency)
        self.overlay.render(items)
        rumours = self._find_rumours(self._last_rows)
        self._rumours = bool(rumours)
        if rumours:
            top = min(line.bbox[1] for _, line in rumours)
            right = max(line.bbox[0] + line.bbox[2] for _, line in rumours)
            self.overlay.draw_rumour_panel([r for r, _ in rumours], right + 40, top)
        priced = sum(1 for r in self._last_rows if r.matched and r.result.entry.has_market_data)
        c = self.config
        extra = tr(f" · ข่าวลือ {len(rumours)}", f" · {len(rumours)} rumours") if rumours else ""
        self._status(tr(
            f"เจอ {priced} ราคา ({c.currency}){extra} — {c.toggle_key} ซ่อน{self._hide_hint()} · {c.currency_key} หน่วยเงิน",
            f"{priced} prices found ({c.currency}){extra} — {c.toggle_key} hides{self._hide_hint()} · "
            f"{c.currency_key} currency"))
        self._hide_after(self.config.auto_hide)

    def _find_rumours(self, rows):
        """หาข่าวลือ Expedition จากบรรทัด OCR. คืน list ของ (Rumour, OcrLine) ไม่ซ้ำชื่อ.
        จับเฉพาะช่วง "Island Rumours".."Requires" (กัน false positive จากหัวหน้าต่าง/
        หน้าเช็คราคา). เรียงตามตำแหน่งบนลงล่างก่อน เพื่อหาขอบเขตให้ถูก."""
        from .expedition import find_in_lines

        ordered = sorted(rows, key=lambda r: r.line.center_y)
        matches = find_in_lines([r.line.text for r in ordered])
        return [(rumour, ordered[i].line) for i, rumour in matches]

    def _rows_to_items(self, rows, region, unit) -> list[OverlayItem]:
        """แปลงผลสแกนเป็นป้ายราคา — วาด "ข้างขวาของแต่ละชิ้น" (ใช้ได้ทั้ง list และ grid).
        พิกัด OCR อิงมุมซ้ายบนของภาพที่จับ จึงบวก offset ของ region (ถ้าล็อกพื้นที่ไว้)
        ให้กลายเป็นพิกัดจอจริง."""
        from .clip_price import fmt_price
        from .specials import match_special

        off_x, off_y = (region[0], region[1]) if region is not None else (0, 0)
        items: list[OverlayItem] = []
        for r in rows:
            bx, by, bw, bh = r.line.bbox
            x = off_x + bx + bw + 8       # ชิดขวาของชื่อชิ้นนั้น
            y = off_y + by + bh / 2
            # ของที่ชื่อกว้างเกินจะมีราคา (เช่น Random Currency -> กระจก, Unique Belt -> ?)
            # เช็คก่อนราคาปกติ เพราะชื่อพวกนี้ไม่มีใน poe.ninja อยู่แล้ว
            special = match_special(r.line.text)
            if special is not None:
                items.append(OverlayItem(x, y, special.text, unit=special.icon,
                                         color=special.color))
                continue
            if r.matched:
                e = r.result.entry
                if not e.has_market_data:
                    items.append(OverlayItem(x, y, "?", color=art.UNKNOWN))
                    continue
                value = r.total(unit)
                # text = ราคารวมทั้งกองล้วน ๆ (ไม่ใส่ "3x" นำหน้า เดี๋ยวเข้าใจว่าต้องคูณเอง),
                # unit = ไว้ให้ overlay เลือกไอคอน (ไม่โชว์เป็นตัวอักษร)
                items.append(OverlayItem(x, y, fmt_price(value), unit=unit))
            elif r.result.is_gem:
                items.append(OverlayItem(x, y, "?", color=art.UNKNOWN))
        return items

    # ---- ui helper ---------------------------------------------------------

    def _status(self, text: str) -> None:
        """สถานะมุมซ้ายบน หายเองเมื่อครบเวลา — ยกเว้นงานที่ยังไม่เสร็จ ("กำลัง…") ค้างจนมีผล."""
        self.overlay.show_status(f"{DISPLAY_NAME} · {text}")
        if self._status_timer is not None:
            self.overlay.root.after_cancel(self._status_timer)
            self._status_timer = None
        if not text.startswith(_WORKING):
            seconds = _NOTICE_SECONDS if text.startswith(_NOTICES) else _STATUS_SECONDS
            self._status_timer = self.overlay.root.after(seconds * 1000, self._fade_status)

    def _fade_status(self) -> None:
        self._status_timer = None
        self.overlay.clear_status()


_MUTEX_NAME = "RitualPriceOverlay_SingleInstance_Mutex_v1"
# ตัวต้นฉบับใช้ปุ่มลัดชุดเดียวกัน เปิดพร้อมกันไม่ได้ — จองชื่อของมันด้วย ตัวไหนเปิดทีหลังจะเตือนเอง
_ORIGINAL_MUTEX_NAME = "PoePriceCheck_SingleInstance_Mutex_v1"
_ERROR_ALREADY_EXISTS = 183
_SETTINGS_EVENT_NAME = "RitualPriceOverlay_OpenSettings_Event_v1"


def _acquire_single_instance(name: str = _MUTEX_NAME):
    """จองชื่อ mutex ของ Windows. คืน handle ถ้าเป็นอินสแตนซ์แรก; คืน None ถ้ามี
    โปรแกรมเปิดอยู่แล้ว. ป้องกันเปิดซ้อน — ซึ่งทำให้ตัวที่ 2+ จองปุ่มลัด (รวม Ctrl+Alt+Q)
    ไม่ได้เลย แล้วกลายเป็นปิดไม่ได้ ต้องไปฆ่าใน Task Manager."""
    import ctypes

    kernel32 = ctypes.windll.kernel32
    handle = kernel32.CreateMutexW(None, False, name)
    if not handle:
        return True  # จอง mutex ไม่ได้ด้วยเหตุผลแปลก ๆ -> อย่าบล็อก ปล่อยให้รันต่อ
    if kernel32.GetLastError() == _ERROR_ALREADY_EXISTS:
        return None
    return handle


def _yield_to_game() -> None:
    """ลดลำดับความสำคัญของโปรแกรมลงหนึ่งขั้น — แย่ง CPU กันเมื่อไหร่ ให้เกมได้ก่อน."""
    import ctypes

    kernel32 = ctypes.windll.kernel32
    kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    kernel32.SetPriorityClass(ctypes.c_void_p(kernel32.GetCurrentProcess()), 0x4000)  # BELOW_NORMAL


def _is_running() -> bool:
    """มีตัวที่เปิดอยู่แล้วไหม (แค่ดู ไม่จอง)."""
    import ctypes

    kernel32 = ctypes.windll.kernel32
    kernel32.OpenMutexW.restype = ctypes.c_void_p
    handle = kernel32.OpenMutexW(0x00100000, False, _MUTEX_NAME)  # SYNCHRONIZE
    if handle:
        kernel32.CloseHandle(ctypes.c_void_p(handle))
    return bool(handle)


def _is_settings_exe(path: str) -> bool:
    """ในชุดแจกมี .exe สองไฟล์ที่เป็นโปรแกรมเดียวกัน ต่างแค่ชื่อ: ไฟล์ที่ชื่อขึ้นต้นด้วย
    "Settings" = เปิดหน้าตั้งค่า (ถ้าโปรแกรมยังไม่เปิดก็เปิดให้ด้วย) — คลิกไฟล์ไหนก่อนก็ไม่ผิด."""
    import os

    return os.path.basename(path).lower().startswith("settings")


def _create_settings_event():
    """ตัวที่เปิดอยู่สร้างสัญญาณ (named event) ไว้ให้ตัวที่เปิดซ้ำสะกิด. None = สร้างไม่ได้."""
    import ctypes

    create = ctypes.windll.kernel32.CreateEventW
    create.restype = ctypes.c_void_p
    return create(None, False, False, _SETTINGS_EVENT_NAME)  # auto-reset: อ่านแล้วดับเอง


def _settings_requested(event) -> bool:
    if not event:
        return False
    import ctypes

    return ctypes.windll.kernel32.WaitForSingleObject(ctypes.c_void_p(event), 0) == 0


def _ask_running_app_for_settings() -> bool:
    """บอกตัวที่เปิดอยู่ให้เปิดหน้าตั้งค่า — ทางเข้าที่ไม่ต้องพึ่งปุ่มลัดเลย.
    คืน False ถ้าตัวที่เปิดอยู่เป็นเวอร์ชันเก่าที่ไม่มีสัญญาณนี้."""
    import ctypes

    kernel32 = ctypes.windll.kernel32
    kernel32.OpenEventW.restype = ctypes.c_void_p
    event = kernel32.OpenEventW(0x0002, False, _SETTINGS_EVENT_NAME)  # EVENT_MODIFY_STATE
    if not event:
        return False
    # ผู้ใช้เพิ่งคลิกเรา เราจึงมีสิทธิ์โฟกัส -> ยกสิทธิ์ให้ตัวเดิมดึงหน้าตั้งค่าขึ้นมาได้
    ctypes.windll.user32.AllowSetForegroundWindow(-1)
    ok = bool(kernel32.SetEvent(ctypes.c_void_p(event)))
    kernel32.CloseHandle(ctypes.c_void_p(event))
    return ok


def _warn_original_running() -> None:
    import ctypes

    ctypes.windll.user32.MessageBoxW(
        None,
        tr("PoE Price Check ตัวเดิมเปิดอยู่ และใช้ปุ่ม F6-F9 ชุดเดียวกัน\n\n"
           f"กด Ctrl+Alt+Q เพื่อปิดตัวเดิมก่อน แล้วเปิด {DISPLAY_NAME} อีกครั้ง",
           "The original PoE Price Check is running and uses the same F6-F9 keys.\n\n"
           f"Press Ctrl+Alt+Q to close it, then open {DISPLAY_NAME} again."),
        DISPLAY_NAME,
        0x40,  # MB_ICONINFORMATION
    )


def _warn_already_running() -> None:
    import ctypes

    ctypes.windll.user32.MessageBoxW(
        None,
        tr(f"{DISPLAY_NAME} กำลังเปิดอยู่แล้ว\n\n"
           "ปิดตัวเดิมก่อน แล้วค่อยเปิดใหม่ — กด Ctrl+Alt+Q "
           "หรือคลิกขวาที่ไอคอนข้างนาฬิกาแล้วเลือกปิดโปรแกรม",
           f"{DISPLAY_NAME} is already running.\n\n"
           "Close it before opening it again — press Ctrl+Alt+Q, "
           "or right-click the icon next to the clock and choose Quit."),
        DISPLAY_NAME,
        0x40,  # MB_ICONINFORMATION
    )


def _warn_startup_failed(log_path: str | None) -> None:
    import ctypes

    where = (tr(f"รายละเอียดอยู่ในไฟล์:\n{log_path}\n\nส่งไฟล์นี้ให้ผู้พัฒนาได้เลย",
                f"The details are in this file:\n{log_path}\n\nYou can send it to the developer.")
             if log_path else tr("รายละเอียดอยู่ในหน้าต่าง console", "The details are in the console window."))
    ctypes.windll.user32.MessageBoxW(
        None,
        tr(f"{DISPLAY_NAME} เปิดไม่สำเร็จ", f"{DISPLAY_NAME} could not start") + f"\n\n{where}",
        DISPLAY_NAME,
        0x10,  # MB_ICONERROR
    )


def _load_config() -> AppConfig:
    """อ่านค่าที่ตั้งไว้ แล้วใช้ภาษานั้นทันที. เปิดครั้งแรก = เลือกภาษาตามประเทศของเครื่อง."""
    import os

    first = not os.path.exists(config_path())
    config = AppConfig.load()
    if first:
        config.language = lang.first_language()
    lang.use(config.language)
    return config


def main() -> int:
    import argparse
    import os
    import sys

    # โหมด --windowed (ไม่มี console) ทำให้ sys.stdout/stderr เป็น None -> print() จะพัง
    # จึง redirect ไปไฟล์ log แทน (อยู่ที่ %LOCALAPPDATA%\RitualPriceOverlay\log.txt) เผื่อ debug.
    # buffering=1 (เขียนทีละบรรทัด): ไม่งั้นถ้าโปรแกรมพัง/ถูกฆ่า log จะว่างเปล่า ไม่เหลือเบาะแส
    log_path = None
    if sys.stdout is None or sys.stderr is None:
        try:
            from .config import data_dir
            log_path = os.path.join(data_dir(), "log.txt")
            # มีตัวเดิมเปิดอยู่ = เราแค่มาสะกิดให้เปิดหน้าตั้งค่า -> อย่าล้าง log ของตัวเดิม
            logf = open(log_path, "a" if _is_running() else "w", encoding="utf-8", buffering=1)
        except Exception:
            log_path = None
            logf = open(os.devnull, "w")
        if sys.stdout is None:
            sys.stdout = logf
        if sys.stderr is None:
            sys.stderr = logf

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    parser = argparse.ArgumentParser(prog="poe_price.app", description="PoE2 price overlay")
    parser.add_argument("--league", help="ระบุชื่อลีก (ทับค่าใน config)")
    parser.add_argument("--selftest", action="store_true",
                        help="ทดสอบ capture+OCR ครั้งเดียวแล้วออก (เช็คว่า winrt ใช้ได้ โดยเฉพาะในไฟล์ .exe)")
    parser.add_argument("--settings", action="store_true", help="เปิดพร้อมหน้าตั้งค่า")
    args = parser.parse_args()

    if args.selftest:
        from .capture import capture_screen, set_dpi_aware
        from .ocr import create_default_engine
        set_dpi_aware()
        try:
            res = create_default_engine().recognize(capture_screen())
            print(f"SELFTEST OK: OCR อ่านได้ {len(res.lines)} บรรทัด")
            return 0
        except Exception as exc:
            print(f"SELFTEST FAIL: {exc}")
            return 1

    # กันเปิดซ้อน: ถ้ามีตัวเปิดอยู่แล้ว เด้งเตือนสั้น ๆ แล้วออก (อย่าเปิดตัวที่ 2
    # ที่จองปุ่มลัดไม่ได้ -> ปิดไม่ได้ -> ค้างใน Task Manager). ถือ handle ไว้ทั้งโปรเซส
    try:  # ก่อนกล่องข้อความแรก ไม่งั้นคำเตือนขึ้นผิดภาษา. อ่านไม่ได้ = ไปแจ้งตอนเปิดจริงข้างล่าง
        _load_config()
    except Exception as exc:
        print(f"[config] {exc!r}")
    _mutex = _acquire_single_instance()
    if _mutex is None:
        print("มีโปรแกรมเปิดอยู่แล้ว — ไม่เปิดซ้อน")
        if not _ask_running_app_for_settings():
            _warn_already_running()
        return 0

    _original = _acquire_single_instance(_ORIGINAL_MUTEX_NAME)
    if _original is None:
        print("PoE Price Check ตัวต้นฉบับเปิดอยู่ — ใช้ปุ่มลัดชุดเดียวกัน จึงไม่เปิด")
        _warn_original_running()
        return 0

    _yield_to_game()
    exit_code = 0
    try:
        config = _load_config()
        if args.league:
            config.league = args.league

        print(f"league={config.league}  (สแกนทั้งจอ)")
        print(f"เปิด overlay — {config.toggle_key} แสดง/ซ่อน · {config.currency_key} หน่วยเงิน · "
              f"{config.settings_key} ตั้งค่า · Ctrl+Alt+Q ออก")
        app = App(config)
        app._settings_event = _create_settings_event()
        app.run(open_settings=args.settings or _is_settings_exe(sys.executable))
    except Exception:
        # .exe แบบ --windowed ไม่มีหน้าต่าง cmd ให้เห็น error — ถ้าไม่เด้งบอก ผู้ใช้จะเห็นแค่
        # "กดเปิดแล้วไม่มีอะไรขึ้น" แล้วไม่มีใครรู้ว่าพังเพราะอะไร
        import traceback
        traceback.print_exc()
        _warn_startup_failed(log_path)
        exit_code = 1

    # การันตีปิดสนิท: หลัง mainloop จบ บังคับจบโปรเซสทันที กัน native thread (message
    # loop ของปุ่มลัด ฯลฯ) ค้างจน .exe ไม่ยอมหายไปจาก Task Manager
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except Exception:
            pass
    os._exit(exit_code)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
