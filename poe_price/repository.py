"""PriceRepository — เก็บราคาในหน่วยความจำ + cache + auto-refresh.

หน้าที่:
  - ดึงราคาทั้งลีกจากเซิร์ฟเวอร์ของเรา (คำขอเดียว) แล้ว merge ทุกหมวดเป็น snapshot เดียว
  - เผยแพร่ snapshot แบบ atomic (อ่านระหว่าง refresh ไม่เห็นข้อมูลครึ่ง ๆ กลาง ๆ)
  - auto-refresh ชั่วโมงละครั้ง หลังเซิร์ฟเวอร์ได้ราคาชุดใหม่ ด้วย background thread
  - ดึงไม่ได้ / บางหมวดไม่มีมา ใช้ราคาเดิมไปก่อน
  - ราคาของคนละลีกไม่ปนกัน: เปลี่ยนลีก = ทิ้งราคาเดิมทันที, ผลของลีกเก่าที่มาช้าถูกทิ้ง
  - ราคาที่กระโดดผิดปกติของของที่แทบไม่มีคนซื้อขาย ไม่เอามาโชว์ (spikes.py)
  - ค้นราคาด้วยชื่อไอเทม (normalize ให้อัตโนมัติ)

ใช้ standard library ล้วน.
"""

from __future__ import annotations

import random
import threading
import time
from dataclasses import replace

from . import spikes
from .client import ALL_TYPES, EXCHANGE_TYPES, VARIANT_SEP, PriceFeed, PriceTimeout, fetch_prices
from .leagues import DEFAULT_LEAGUE
from .matcher import MatchResult, resolve
from .models import PriceEntry, PriceSnapshot

# poe.ninja อัปเดตราว ๆ ชั่วโมงละครั้ง เซิร์ฟเวอร์ก็ดึงชั่วโมงละครั้ง -> มาเอาหลังชุดใหม่ออกเล็กน้อย
FRESH_SECONDS = 62 * 60
JITTER_SECONDS = 3 * 60  # กระจายเวลา ไม่ให้ทุกเครื่องมาพร้อมกัน
MIN_SECONDS = 10 * 60    # เซิร์ฟเวอร์ยังไม่มีชุดใหม่ -> ถามอีกทีไม่ถี่กว่านี้
RETRY_SECONDS = 60       # ดึงไม่ได้เลย -> ลองใหม่ใน 1, 2, 4, … นาที (ไม่เกินชั่วโมง)
FIRST_TIMEOUT = 10.0     # ปกติได้ใน 1 วินาที: เงียบนานเท่านี้ = ต่อใหม่อีกครั้งเลย ไม่ต้องรอรอบหน้า
_EMPTY = PriceSnapshot(prices={}, keys_by_length={}, fetched_at=None)


class PriceRepository:
    def __init__(
        self,
        league: str = DEFAULT_LEAGUE,
        timeout: float = 20.0,
        types: tuple[str, ...] | None = None,
    ) -> None:
        self._league = league
        self.timeout = timeout
        self.types = types if types is not None else ALL_TYPES
        self._lock = threading.Lock()
        self._snapshot = _EMPTY
        self._generation = 0
        self._parts: dict[str, dict[str, PriceEntry]] = {}  # ราคาล่าสุดแยกตามหมวด (ของลีกปัจจุบัน)
        self._held: spikes.Held = {}  # ราคาที่กำลังไม่เชื่ออยู่ (ของลีกปัจจุบัน)
        self._started = 0          # ลำดับของรอบดึงที่เริ่มล่าสุด
        self._applied = 0          # ลำดับของรอบดึงที่ใช้ผลล่าสุด
        self._retries = 0          # จำนวนรอบติดกันที่ดึงไม่ได้เลย
        self._stopped = False
        self._timer: threading.Timer | None = None
        self._on_update: list = []

    # ---- ลีก ---------------------------------------------------------------

    @property
    def league(self) -> str:
        with self._lock:
            return self._league

    @league.setter
    def league(self, value: str) -> None:
        """เปลี่ยนลีก = ล้างราคาเดิมทันที — ไม่มีราคา ดีกว่าโชว์ราคาผิดลีก."""
        with self._lock:
            self._set_league(value)

    def switch_league(self, old: str, new: str) -> bool:
        """ย้ายจาก old ไป new เฉพาะเมื่อยังใช้ old อยู่. คืน False = มีคนเปลี่ยนไปแล้ว ไม่ทับให้."""
        with self._lock:
            if self._league != old:
                return False
            self._set_league(new)
            return True

    def _set_league(self, league: str) -> None:
        """(เรียกตอนถือ lock อยู่)"""
        if league == self._league:
            return
        self._league = league
        self._parts = {}
        self._held = {}
        self._snapshot = _EMPTY
        self._retries = 0

    # ---- อ่านสถานะ (thread-safe) -------------------------------------------

    @property
    def snapshot(self) -> PriceSnapshot:
        with self._lock:
            return self._snapshot

    @property
    def generation(self) -> int:
        """เพิ่มขึ้น 1 ทุกครั้งที่ refresh สำเร็จ — ใช้เช็คว่าราคาเปลี่ยนไหม
        (มีประโยชน์ตอนทำ OCR cache ในอนาคต)."""
        with self._lock:
            return self._generation

    @property
    def item_count(self) -> int:
        return self.snapshot.item_count

    @property
    def last_fetched_at(self) -> float | None:
        return self.snapshot.fetched_at

    def on_update(self, callback) -> None:
        """ลงทะเบียน callback ที่จะถูกเรียกหลัง refresh สำเร็จทุกครั้ง.
        callback ถูกเรียกบน background thread — ฝั่ง UI ต้อง marshal เอง."""
        self._on_update.append(callback)

    # ---- ดึงราคา -----------------------------------------------------------

    def fetch(self) -> PriceSnapshot:
        """ดึงราคาทั้งลีก, merge, แล้ว publish snapshot ใหม่.

        หมวดไหนไม่มีมาจะใช้ราคาเดิมของหมวดนั้น (ลีกเดียวกัน) และมีชื่ออยู่ใน snapshot.failed.
        ลีกเปลี่ยนระหว่างดึง = ทิ้งผล แล้วดึงของลีกใหม่แทน. คืน snapshot ปัจจุบัน."""
        while (snapshot := self._fetch_once()) is None:
            pass
        return snapshot

    def _fetch_once(self) -> PriceSnapshot | None:
        """ดึงหนึ่งรอบ. None = ลีกถูกเปลี่ยนระหว่างดึง ผลรอบนี้ใช้ไม่ได้."""
        with self._lock:
            league = self._league
            self._started += 1
            ticket = self._started
        feed = self._safe_fetch(league)

        with self._lock:
            if league != self._league:
                print(f"[PriceRepository] dropped late result of league {league!a}")
                return None
            if ticket < self._applied:
                return self._snapshot  # รอบที่เริ่มทีหลังได้ผลไปก่อนแล้ว
            self._applied = ticket
            if feed is None:
                # ไม่ได้อะไรเลย (น่าจะเน็ตหลุด) -> คงราคาเดิม + เวลาเดิมไว้ แค่จดว่าพลาด
                self._retries += 1
                self._snapshot = replace(self._snapshot, failed=self.types)
                return self._snapshot
            self._retries = 0
            for t in self.types:
                part = feed.parts.get(t)
                if part and t in EXCHANGE_TYPES:
                    part = spikes.screen(part, self._parts.get(t, {}), self._held, feed.fetched_at)
                # ได้ผลว่าง ๆ ทั้งที่เคยมีราคา = poe.ninja น่าจะสะดุดชั่วคราว -> คงของเดิม
                if part or (part is not None and t not in self._parts):
                    self._parts[t] = part
            failed = tuple(t for t in self.types if t not in feed.parts)
            snapshot = self._merge(feed.fetched_at, failed)
            self._snapshot = snapshot
            self._generation += 1

        for callback in list(self._on_update):
            try:
                callback(snapshot)
            except Exception as exc:  # callback พังไม่ควรทำให้ refresh พัง
                print(f"[PriceRepository] on_update callback failed: {exc}")
        return snapshot

    def _merge(self, fetched_at: float, failed: tuple[str, ...]) -> PriceSnapshot:
        """รวมทุกหมวดเป็น snapshot เดียว (เรียกตอนถือ lock อยู่).
        ชื่อซ้ำข้ามหมวด: หมวดที่มาก่อนใน self.types ชนะ (exchange มาก่อนยูนีค —
        ราคา exchange เป็นของชิ้นเดียวกันเป๊ะ ส่วนยูนีคเป็นราคาคร่าว ๆ ตามชื่อ)."""
        merged: dict[str, PriceEntry] = {}
        variants: dict[str, PriceEntry] = {}
        for t in self.types:
            for key, entry in self._parts.get(t, {}).items():
                (variants if VARIANT_SEP in key else merged).setdefault(key, entry)
        keys_by_length: dict[int, list[str]] = {}
        for key in merged:
            keys_by_length.setdefault(len(key), []).append(key)
        return PriceSnapshot(prices=merged, keys_by_length=keys_by_length,
                             fetched_at=fetched_at, variants=variants, failed=failed)

    def _safe_fetch(self, league: str) -> PriceFeed | None:
        """None = ดึงไม่สำเร็จ."""
        try:
            try:
                feed = fetch_prices(league, min(FIRST_TIMEOUT, self.timeout))
            except PriceTimeout as exc:
                print(f"[PriceRepository] {exc} - trying once more")
                feed = fetch_prices(league, self.timeout)
        except Exception as exc:
            print(f"[PriceRepository] {exc}")
            return None
        return feed if any(t in feed.parts for t in self.types) else None

    # ---- auto-refresh ------------------------------------------------------

    def refresh(self) -> PriceSnapshot:
        """ดึงเดี๋ยวนี้ แล้วตั้งเวลารอบถัดไป (ครั้งแรก = เริ่ม auto-refresh)."""
        try:
            return self.fetch()
        finally:
            self._schedule()

    def _next_delay(self) -> float:
        """อีกกี่วินาทีถึงรอบถัดไป (เรียกตอนถือ lock อยู่)."""
        if self._retries:
            return min(FRESH_SECONDS, RETRY_SECONDS * 2 ** min(self._retries - 1, 10))
        fresh_in = (self._snapshot.fetched_at or 0.0) + FRESH_SECONDS - time.time()
        return max(MIN_SECONDS, fresh_in) + random.uniform(0, JITTER_SECONDS)

    def _schedule(self) -> None:
        """ตั้งเวลารอบถัดไป แทนที่ของเดิมเสมอ -> มีตัวจับเวลาแค่ตัวเดียว."""
        with self._lock:
            if self._timer is not None:
                self._timer.cancel()
                self._timer = None
            if self._stopped:
                return
            self._timer = threading.Timer(self._next_delay(), self.refresh)
            self._timer.daemon = True
            self._timer.start()

    def stop(self) -> None:
        with self._lock:
            self._stopped = True
            if self._timer is not None:
                self._timer.cancel()
                self._timer = None

    # ---- ค้นราคา -----------------------------------------------------------

    def get(self, name: str) -> PriceEntry | None:
        """ค้นราคาแบบ exact ด้วยชื่อไอเทม (จะ normalize ให้เอง). คืน None ถ้าไม่เจอเป๊ะ.
        ถ้าต้องการให้ทนชื่อเพี้ยน (OCR) ใช้ match() แทน."""
        from .normalizer import normalize

        return self.snapshot.prices.get(normalize(name))

    def match(self, name: str) -> MatchResult:
        """จับคู่ชื่อไอเทมเข้ากับราคาแบบ fuzzy: gem -> exact -> prefix -> fuzzy.
        คืน MatchResult เสมอ (แม้ miss) — ดู .matched(), .entry, .method, .exact."""
        return resolve(self.snapshot, name)

    # ---- context manager ---------------------------------------------------

    def __enter__(self) -> PriceRepository:
        return self

    def __exit__(self, *exc) -> None:
        self.stop()
