"""หน้าต่างเล็ก "ค้นตลาด": ติ๊กม็อดของชิ้นที่เพิ่งก๊อป ตั้งค่าต่ำสุด แล้วเปิดเว็บเทรดในเบราว์เซอร์.

เป็นหน้าต่าง Tk ปกติ (คลิกได้ พิมพ์ได้) แยกจาก overlay ที่คลิกทะลุ. ไฟล์นี้ไม่ต่อเน็ตเอง —
ประกอบลิงก์ให้ (trade_link.py) แล้วส่งให้ on_open ตอนผู้ใช้กดปุ่มเท่านั้น.
"""

from __future__ import annotations

import math
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

from . import art, theme
from .config import DISPLAY_NAME
from .item_text import ParsedItem
from .lang import tr
from .trade_link import Mod, build_query, build_url, default_picks, item_type, parse_mods, parse_properties

_DIM = art.MIST
_RED = art.RED
_GREEN = art.GREEN

_KINDS = {"explicit": ("", ""), "implicit": ("ติดฐาน", "implicit"), "crafted": ("คราฟต์", "crafted"),
          "rune": ("รูน", "rune"), "skill": ("สกิล", "skill"), "property": ("รวม", "total")}  # ที่เหลือใช้คำของเกม


def badge(mod: Mod) -> str:
    """ป้ายสั้นหน้าม็อด เช่น "T1", "รูน", "T2 คราฟต์"."""
    tier = f"T{mod.tier}" if mod.tier is not None else ""
    return " ".join(part for part in (tier, tr(*_KINDS.get(mod.kind, (mod.kind, mod.kind)))) if part)


def read_limit(text: str) -> float | None:
    """ค่าในช่องกรอง. ว่าง = ไม่จำกัดค่า (ขอแค่มีม็อดนี้). ไม่ใช่ตัวเลข -> ValueError."""
    text = text.strip().replace(",", "")
    if not text:
        return None
    value = float(text)
    if not math.isfinite(value):
        raise ValueError(text)
    return value


def show_limit(value: float | None) -> str:
    return "" if value is None else f"{value:.2f}".rstrip("0").rstrip(".")


class TradeWindow(tk.Toplevel):
    """หนึ่งหน้าต่างต่อหนึ่งชิ้น. key = ข้อความไอเทม ใช้เช็คว่ากดปุ่มซ้ำกับชิ้นเดิมไหม."""

    def __init__(self, parent: tk.Misc, item: ParsedItem, text: str, league: str, on_open) -> None:
        super().__init__(parent)
        self.key = text
        self.item = item
        self.league = league
        self._on_open = on_open
        mods = parse_mods(text, item.item_class)
        self.mods = mods + parse_properties(text)
        picked = default_picks(item, mods)
        self.ticks = [tk.BooleanVar(self, value=i in picked) for i in range(len(self.mods))]
        self.limits = [tk.StringVar(self) for _ in self.mods]
        self.broad = tk.BooleanVar(self, value=True)
        self.same_base = tk.BooleanVar(self, value=False)

        self.title(f"{tr('ค้นตลาด', 'Market search')} — {DISPLAY_NAME}")
        self.attributes("-topmost", True)
        self.resizable(False, False)
        english = item.name.isascii()
        self._fonts = {
            "base": tkfont.Font(self, family=theme.FONT, size=11),
            "bold": tkfont.Font(self, family=theme.FONT, size=11, weight="bold"),
            "head": tkfont.Font(self, family=theme.TITLE_FONT if english else theme.FONT, size=18, weight="bold"),
        }
        self._build()
        self.fill_limits()
        self.bind("<Return>", lambda _e: self.open_site())
        self.bind("<Escape>", lambda _e: self.destroy())

    # ---- หน้าตา -------------------------------------------------------------

    def _build(self) -> None:
        # ชื่อ style เฉพาะของหน้านี้ — ttk style ใช้ร่วมกันทั้งโปรแกรม ห้ามไปเปลี่ยนของหน้าตั้งค่า
        style = theme.dress(self)
        for name in ("TLabel", "TCheckbutton", "TRadiobutton"):
            style.configure(f"Market.{name}", font=self._fonts["base"])
        style.configure("Market.Primary.TButton", font=self._fonts["bold"], padding=(22, 6))
        style.configure("Market.Quiet.TButton", font=self._fonts["base"], padding=(18, 6))
        frm = ttk.Frame(self, padding=(22, 14))
        frm.grid()
        rows = iter(range(1000))

        ttk.Label(frm, text=self.item.name, font=self._fonts["head"],
                  foreground=art.RARITY.get(self.item.rarity, art.PARCHMENT)).grid(
            row=next(rows), column=0, columnspan=4)
        ttk.Label(frm, text=f"{self._subtitle()} · {tr('ลีก', 'league')} {self.league}", style="Market.TLabel",
                  foreground=_DIM).grid(row=next(rows), column=0, columnspan=4)
        theme.Divider(frm).grid(row=next(rows), column=0, columnspan=4, sticky="ew", pady=(6, 8))

        modes = ttk.Frame(frm)
        modes.grid(row=next(rows), column=0, columnspan=4, sticky="w", pady=(0, 6))
        for column, (label, value) in enumerate((
                (tr(" ใกล้เคียง ต่ำกว่าได้ 10% (Broad)", " Broad: up to 10% lower"), True),
                (tr(" เท่าชิ้นนี้ขึ้นไป (Exact)", " Exact: this item or better"), False))):
            ttk.Radiobutton(modes, text=label, variable=self.broad, value=value, style="Market.TRadiobutton",
                            command=self.fill_limits).grid(row=0, column=column, padx=(0, 16))

        for i, mod in enumerate(self.mods):
            self._mod_row(frm, next(rows), i, mod)
        if not any(m.ids and m.kind != "property" for m in self.mods):
            ttk.Label(frm, text=tr("อ่านม็อดของชิ้นนี้ไม่ได้ (อ่านได้เฉพาะเกมภาษาอังกฤษ)",
                                         "Could not read this item's mods (English game client only)"), style="Market.TLabel",
                      foreground=_DIM).grid(row=next(rows), column=0, columnspan=4, sticky="w")

        if self._can_pick_base():
            ttk.Checkbutton(frm, text=tr(f" เฉพาะฐานเดียวกัน ({item_type(self.item)})",
                                                  f" Same base only ({item_type(self.item)})"), variable=self.same_base,
                            style="Market.TCheckbutton").grid(row=next(rows), column=0, columnspan=4,
                                                              sticky="w", pady=(8, 0))
        self.msg = ttk.Label(frm, text=tr("ค้นเฉพาะของที่ซื้อได้ทันที · เว้นช่องตัวเลขว่าง = ค่าเท่าไหร่ก็ได้",
                                            "Instant-buyout listings only · empty number = any value"),
                             style="Market.TLabel", foreground=_DIM)
        self.msg.grid(row=next(rows), column=0, columnspan=4, sticky="w", pady=(8, 0))

        buttons = ttk.Frame(frm)
        buttons.grid(row=next(rows), column=0, columnspan=4, pady=(12, 0))
        ttk.Button(buttons, text=tr("เปิดเว็บตลาด (Enter)", "Open trade site (Enter)"), style="Market.Primary.TButton",
                   command=self.open_site).grid(row=0, column=0, padx=8)
        ttk.Button(buttons, text=tr("ปิด (Esc)", "Close (Esc)"), style="Market.Quiet.TButton",
                   command=self.destroy).grid(row=0, column=1, padx=8)

    def _mod_row(self, frm: ttk.Frame, row: int, i: int, mod: Mod) -> None:
        tick = ttk.Checkbutton(frm, variable=self.ticks[i], style="Market.TCheckbutton")
        tick.grid(row=row, column=0, sticky="w")
        ttk.Label(frm, text=badge(mod), style="Market.TLabel", foreground=art.AMETHYST).grid(
            row=row, column=1, sticky="w", padx=(0, 8))
        label = ttk.Label(frm, text=mod.text, style="Market.TLabel",
                          wraplength=round(self.winfo_fpixels("1i") * 4.2))
        label.grid(row=row, column=2, sticky="w", pady=2)
        if not mod.ids:
            tick.state(["disabled"])
            label.configure(foreground=_DIM, text=f"{mod.text}  {tr('(เว็บไม่มีตัวกรองนี้)', '(no such filter on the site)')}")
            return
        label.bind("<Button-1>", lambda _e: self.ticks[i].set(not self.ticks[i].get()))
        if mod.value is not None:
            box = ttk.Frame(frm)
            box.grid(row=row, column=3, sticky="e", padx=(12, 0))
            ttk.Label(box, text="≤" if mod.at_most else "≥", style="Market.TLabel").grid(row=0, column=0, padx=(0, 4))
            entry = ttk.Entry(box, textvariable=self.limits[i], width=7, justify="right", font=self._fonts["base"])
            entry.grid(row=0, column=1)
            entry.bind("<Key>", lambda e: self._typed(i, e))

    def _typed(self, i: int, event) -> None:
        """พิมพ์ตัวเลขในช่องไหน = อยากกรองช่องนั้น -> ติ๊กให้เลย."""
        if event.char and event.char in "0123456789.-":
            self.ticks[i].set(True)

    def _subtitle(self) -> str:
        base = item_type(self.item)
        return f"{self.item.rarity} · {base}" if base and base != self.item.name else self.item.rarity

    def _can_pick_base(self) -> bool:
        """มีทางเลือกจริงไหม: ยูนีคใช้ฐานเสมอ, ของ magic ไม่รู้ฐาน, ของที่ไม่มีหมวดใช้ฐานอยู่แล้ว."""
        query = build_query(self.item, [])
        return self.item.rarity != "Unique" and item_type(self.item) is not None and "type" not in query

    def place(self, x: int, y: int, monitor) -> None:
        """วางข้างเมาส์ (พิกัดเดสก์ท็อป) ไม่ให้ล้นจอที่เกมอยู่. ยาวเกินจอ = ลดตัวหนังสือ."""
        self.update_idletasks()
        bar = round(self.winfo_fpixels("1i") * 0.45)  # แถบชื่อหน้าต่าง + ขอบ
        while self.winfo_reqheight() + bar > monitor.height and self._fonts["base"].cget("size") > 7:
            for font in self._fonts.values():
                font.configure(size=font.cget("size") - 1)
            self.update_idletasks()
        left = min(x + 24, monitor.left + monitor.width - self.winfo_reqwidth() - bar // 3)
        top = min(y - 40, monitor.top + monitor.height - self.winfo_reqheight() - bar)
        theme.darken_title(self)
        self.geometry(f"+{max(left, monitor.left)}+{max(top, monitor.top)}")

    def raise_up(self) -> None:
        """ดึงขึ้นหน้าเกม (หลังเปิดเว็บหน้านี้เลิกอยู่บนสุด ให้เบราว์เซอร์ทับได้)."""
        self.attributes("-topmost", True)
        self.deiconify()
        self.lift()
        self.focus_force()

    # ---- การทำงาน -----------------------------------------------------------

    def fill_limits(self) -> None:
        for mod, var in zip(self.mods, self.limits):
            var.set(show_limit(mod.limit(self.broad.get())))

    def _say(self, text: str, color: str) -> None:
        self.msg.configure(text=text, foreground=color)

    def query(self) -> dict | None:
        """ตัวกรองจากที่ติ๊กอยู่. ยังใช้ไม่ได้ -> บอกเหตุผลในหน้าต่าง คืน None."""
        picks: list[tuple[Mod, float | None]] = []
        for mod, tick, limit in zip(self.mods, self.ticks, self.limits):
            if not (tick.get() and mod.ids):
                continue
            try:
                picks.append((mod, read_limit(limit.get()) if mod.value is not None else None))
            except ValueError:
                self._say(tr(f"ค่านี้ไม่ใช่ตัวเลข: {limit.get()}", f"Not a number: {limit.get()}"), _RED)
                return None
        query = build_query(self.item, picks, self.same_base.get())
        if not picks and "type" not in query:
            self._say(tr("ติ๊กม็อดอย่างน้อย 1 อย่างก่อน — ไม่งั้นเว็บจะขึ้นของทั้งหมวด",
                         "Tick at least one mod first — otherwise the site lists the whole category"), _RED)
            return None
        return query

    def open_site(self) -> None:
        query = self.query()
        if query is None:
            return
        self.attributes("-topmost", False)
        if self._on_open(build_url(self.league, query)):
            self._say(tr("เปิดในเบราว์เซอร์แล้ว", "Opened in your browser"), _GREEN)
        else:
            self._say(tr("เปิดเบราว์เซอร์ไม่ได้", "Could not open the browser"), _RED)


def open_trade_window(parent: tk.Misc, item: ParsedItem, text: str, league: str, on_open,
                      pos: tuple[int, int], monitor) -> TradeWindow:
    # ห้าม transient(parent): overlay ซ่อนตัวเองเมื่อไม่มีอะไรโชว์ หน้านี้จะหายตามไปด้วย
    win = TradeWindow(parent, item, text, league, on_open)
    win.place(*pos, monitor)
    win.focus_force()
    return win
