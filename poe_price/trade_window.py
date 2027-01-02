"""หน้าต่างเช็คไอเทม: ราคาประเมิน + ม็อดของชิ้นที่เพิ่งก๊อป ตั้งค่าต่ำสุด/สูงสุด แล้วเปิดเว็บเทรดในเบราว์เซอร์.

เป็นหน้าต่าง Tk ปกติ (คลิกได้ พิมพ์ได้) แยกจาก overlay ที่คลิกทะลุ. ไฟล์นี้ไม่ต่อเน็ตเอง —
ประกอบลิงก์ให้ (trade_link.py) แล้วส่งให้ on_open ตอนผู้ใช้กดปุ่มเท่านั้น.
ไม่มีตารางรายการขายสด: GGG ไม่เปิด API ตลาด PoE2 ให้โปรแกรมภายนอก จึงให้ดูบนเว็บของเขาเอง.
"""

from __future__ import annotations

import math
import time
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

from . import art, theme
from .clip_price import entry_value, fmt_price, reliability, week_range
from .config import DISPLAY_NAME, NOT_AFFILIATED
from .item_text import ParsedItem
from .lang import tr
from .trade_link import (LISTED, PRICES, STATUSES, Listing, Mod, build_query, build_url, default_picks, is_waystone,
                         item_type, parse_mods, parse_properties, parse_waystone)

_DIM = art.MIST
_RED = art.RED
_GREEN = art.GREEN
_COLUMNS = 6       # ติ๊ก | ป้าย | ม็อด | คุณภาพ roll | ต่ำสุด | สูงสุด
_GOOD_ROLL = 80    # % ขึ้นไป = สีเขียว
_PANEL = 0.62      # หน้าต่างกระเป๋า (ขวา) / stash (ซ้าย) ของเกมกว้างเท่านี้ของความสูงจอ

_KINDS = {"explicit": ("", ""), "implicit": ("ติดฐาน", "implicit"), "crafted": ("คราฟต์", "crafted"),
          "rune": ("รูน", "rune"), "skill": ("สกิล", "skill"), "property": ("รวม", "total"),
          "waystone": ("", "")}  # ที่เหลือใช้คำของเกม
# ป้ายของช่องเลือก — รหัสอยู่ใน trade_link
_STATUS = {"securable": ("ซื้อได้ทันที", "Instant buyout"), "available": ("ซื้อทันที + นัดเจอ", "Instant + in person"),
           "online": ("นัดเจอ (ออนไลน์)", "In person (online)"), "any": ("ทุกแบบ", "Any way to buy")}
_PRICE = {"": ("ขายเป็นเงินอะไรก็ได้", "Any currency"), "exalted_divine": ("Exalted / Divine", "Exalted / Divine"),
          "exalted_chaos_divine": ("Ex / Chaos / Div", "Ex / Chaos / Div"), "divine": ("Divine", "Divine"),
          "exalted": ("Exalted", "Exalted"), "chaos": ("Chaos", "Chaos")}
_LISTED = {"": ("ลงขายเมื่อไหร่ก็ได้", "Listed any time"), "3hours": ("ใน 3 ชั่วโมง", "Last 3 hours"),
           "12hours": ("ใน 12 ชั่วโมง", "Last 12 hours"), "1day": ("ใน 1 วัน", "Last day"),
           "3days": ("ใน 3 วัน", "Last 3 days"), "1week": ("ใน 1 สัปดาห์", "Last week"),
           "1month": ("ใน 1 เดือน", "Last month")}
_LEVELS = (("ต่ำ", "low"), ("กลาง", "medium"), ("สูง", "high"))  # ตาม clip_price.reliability
_LEVEL_COLORS = (art.RED, art.GOLD, art.GREEN)
_SIDES = {"prefix": ("PREFIX", art.PREFIX), "suffix": ("SUFFIX", art.SUFFIX)}  # คำของเกม ใช้เหมือนกันทั้งสองภาษา


def badge(mod: Mod) -> str:
    """ป้ายสั้นหน้าม็อด เช่น "T1", "รูน", "T2 คราฟต์". "+ T2" = อีกบรรทัดของ affix ตัวบน (hybrid)."""
    tier = f"T{mod.tier}" if mod.tier is not None else ""
    return " ".join(part for part in ("+" if mod.continues else "", tier, tr(*_KINDS.get(mod.kind, (mod.kind, mod.kind)))) if part)


def sections(mods: list[Mod]) -> list[tuple[str, list[int]]]:
    """ลำดับที่โชว์: ค่าของ Waystone -> ม็อดติดฐาน/รูน -> prefix -> suffix -> ค่ารวมของชิ้น. คืน (ชื่อกลุ่ม, เลขม็อดใน mods).
    ข้อความที่ไม่บอกว่าเป็น prefix หรือ suffix (ยูนีค / แบบสั้น) = กลุ่มเดียว ไม่มีหัวข้อ."""
    if not any(m.affix or m.kind == "waystone" for m in mods):
        return [("", list(range(len(mods))))]
    groups: dict[str, list[int]] = {"waystone": [], "": [], "prefix": [], "suffix": [], "property": []}
    for i, mod in enumerate(mods):
        groups[mod.affix or (mod.kind if mod.kind in ("property", "waystone") else "")].append(i)
    return [(name, rows) for name, rows in groups.items() if rows]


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


def _rough(value: float) -> str:
    """ตัวเลขโดยประมาณ 2 หลักสำคัญ — ช่วงราคาไม่ได้แม่นกว่านี้."""
    return fmt_price(float(f"{value:.2g}"))


class TradeWindow(tk.Toplevel):
    """หนึ่งหน้าต่างต่อหนึ่งชิ้น. key = ข้อความไอเทม ใช้เช็คว่ากดปุ่มซ้ำกับชิ้นเดิมไหม."""

    def __init__(self, parent: tk.Misc, item: ParsedItem, text: str, league: str, on_open,
                 listing: Listing | None = None) -> None:
        super().__init__(parent)
        self.key = text
        self.item = item
        self.league = league
        self.listing = listing or Listing()
        self._on_open = on_open
        self.mods = parse_mods(text, item.item_class) + parse_properties(text) + parse_waystone(text, item)
        picked = default_picks(item, self.mods)
        self.ticks = [tk.BooleanVar(self, value=i in picked) for i in range(len(self.mods))]
        self.lows = [tk.StringVar(self) for _ in self.mods]
        self.highs = [tk.StringVar(self) for _ in self.mods]
        self.broad = tk.BooleanVar(self, value=True)
        self.same_base = tk.BooleanVar(self, value=False)

        self.title(f"{tr('เช็คไอเทม', 'Item check')} — {DISPLAY_NAME}")
        self.attributes("-topmost", True)
        self.resizable(False, False)
        english = item.name.isascii()
        self._fonts = {
            "base": tkfont.Font(self, family=theme.FONT, size=11),
            "bold": tkfont.Font(self, family=theme.FONT, size=11, weight="bold"),
            "small": tkfont.Font(self, family=theme.FONT, size=9),
            "price": tkfont.Font(self, family=theme.FONT, size=17, weight="bold"),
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
        style.configure("Market.Dim.TLabel", font=self._fonts["base"])
        style.configure("Market.Small.Dim.TLabel", font=self._fonts["small"])
        style.configure("Market.Primary.TButton", font=self._fonts["bold"], padding=(22, 6))
        style.configure("Market.Quiet.TButton", font=self._fonts["base"], padding=(18, 6))
        self.option_add("*TCombobox*Listbox.font", self._fonts["base"])
        frm = ttk.Frame(self, padding=(22, 12))
        frm.grid()
        frm.columnconfigure(2, weight=1)
        rows = iter(range(1000))

        def wide(widget: tk.Misc, **grid) -> None:
            widget.grid(row=next(rows), column=0, columnspan=_COLUMNS, **grid)

        wide(ttk.Label(frm, text=self.item.name, font=self._fonts["head"],
                       foreground=art.RARITY.get(self.item.rarity, art.PARCHMENT)))
        about = ttk.Frame(frm)
        ttk.Label(about, text=self._subtitle(), style="Market.Dim.TLabel").grid(row=0, column=0)
        if self.item.corrupted:
            ttk.Label(about, text=" · Corrupted", style="Market.TLabel", foreground=_RED).grid(row=0, column=1)
        wide(about)
        wide(theme.Divider(frm), sticky="ew", pady=(6, 6))
        wide(self._price_box(frm), sticky="ew")
        wide(theme.Divider(frm), sticky="ew", pady=(6, 6))

        modes = ttk.Frame(frm)
        for column, (label, value) in enumerate((
                (tr(" ใกล้เคียง ต่ำกว่าได้ 10% (Broad)", " Broad: up to 10% lower"), True),
                (tr(" เท่าชิ้นนี้ขึ้นไป (Exact)", " Exact: this item or better"), False))):
            ttk.Radiobutton(modes, text=label, variable=self.broad, value=value, style="Market.TRadiobutton",
                            command=self.fill_limits).grid(row=0, column=column, padx=(0, 16))
        wide(modes, sticky="w", pady=(0, 4))

        if any(m.ids and m.value is not None for m in self.mods):
            row = next(rows)
            heads = (tr("ต่ำสุด", "min"), tr("สูงสุด", "max"))
            if any(m.roll is not None for m in self.mods):
                heads = ("roll", *heads)
            for column, text in zip(range(_COLUMNS - len(heads), _COLUMNS), heads):
                ttk.Label(frm, text=text, style="Market.Small.Dim.TLabel").grid(row=row, column=column, padx=(8, 0))
        for name, indexes in sections(self.mods):
            if name:
                wide(self._section_head(frm, name, indexes), sticky="ew", pady=(8, 2))
            for i in indexes:
                self._mod_row(frm, next(rows), i, self.mods[i])
        plain_waystone = is_waystone(self.item) and self.item.rarity == "Normal"  # ไม่มีม็อดอยู่แล้ว
        if not plain_waystone and not any(m.ids and m.kind not in ("property", "waystone") for m in self.mods):
            wide(ttk.Label(frm, text=tr("อ่านม็อดของชิ้นนี้ไม่ได้ (อ่านได้เฉพาะเกมภาษาอังกฤษ)",
                                        "Could not read this item's mods (English game client only)"),
                           style="Market.Dim.TLabel"), sticky="w")
        elif self.item.rarity in ("Rare", "Magic") and not any(m.affix for m in self.mods):
            wide(ttk.Label(frm, text=tr("อยากให้แยก Prefix / Suffix: เปิด Advanced Item Descriptions ในเกม แล้วก๊อปใหม่",
                                        "To split prefixes and suffixes, turn on Advanced Item Descriptions in the game "
                                        "and copy again"),
                           style="Market.Small.Dim.TLabel"), sticky="w", pady=(4, 0))
        if self._can_pick_base():
            wide(ttk.Checkbutton(frm, text=tr(f" เฉพาะฐานเดียวกัน ({item_type(self.item)})",
                                              f" Same base only ({item_type(self.item)})"),
                                 variable=self.same_base, style="Market.TCheckbutton"), sticky="w", pady=(6, 0))

        wide(self._listing_row(frm), sticky="ew", pady=(10, 0))
        self.msg = ttk.Label(frm, text=tr("เว้นช่องตัวเลขว่าง = ค่าเท่าไหร่ก็ได้ · กดปุ่มแล้วรายการขายเปิดในเบราว์เซอร์",
                                          "Empty number = any value · the button opens the listings in your browser"),
                             style="Market.Dim.TLabel")
        wide(self.msg, sticky="w", pady=(8, 0))

        buttons = ttk.Frame(frm)
        ttk.Button(buttons, text=tr("ดูรายการขาย", "See listings"), style="Market.Primary.TButton",
                   command=self.open_site).grid(row=0, column=0, padx=8)
        ttk.Button(buttons, text=tr("ปิด (Esc)", "Close (Esc)"), style="Market.Quiet.TButton",
                   command=self.destroy).grid(row=0, column=1, padx=8)
        wide(buttons, pady=(10, 8))
        self.source = ttk.Label(frm, style="Market.Small.Dim.TLabel")
        wide(self.source)
        wide(ttk.Label(frm, text=NOT_AFFILIATED, style="Market.Small.Dim.TLabel"))

    def _price_box(self, frm: ttk.Frame) -> ttk.Frame:
        """ราคาประเมิน. rare/magic ไม่มีราคากลาง = บรรทัดเดียว."""
        box = ttk.Frame(frm)
        box.columnconfigure(1, weight=1)
        self.price = ttk.Label(box, style="Market.Dim.TLabel")
        self.price.grid(row=0, column=0, sticky="w")
        self.others = ttk.Label(box, style="Market.Dim.TLabel")
        self.week = ttk.Label(box, style="Market.TLabel")
        self.trust = ttk.Label(box, style="Market.TLabel")
        if self.item.rarity not in ("Rare", "Magic"):
            self.others.grid(row=0, column=1, sticky="w", padx=(12, 0))
            self.week.grid(row=1, column=0, columnspan=2, sticky="w")
            self.trust.grid(row=2, column=0, columnspan=2, sticky="w")
        return box

    def show_price(self, quote, unit: str, fetched_at: float | None) -> None:
        """quote = clip_price.ClipQuote. เรียกซ้ำได้ตอนราคามาใหม่หรือเปลี่ยนหน่วยเงิน."""
        when = tr("ราคา poe.ninja เมื่อ ", "poe.ninja prices from ") + (
            time.strftime("%H:%M", time.localtime(fetched_at)) if fetched_at else "—")
        self.source.configure(text=f"{when} · {tr('ลีก', 'league')} {self.league}")
        entry, total = quote.entry, quote.total(unit)
        if total is None:
            if self.item.rarity in ("Rare", "Magic"):
                note = tr("ของ rare / magic ไม่มีราคากลาง — ติ๊กม็อดแล้วเทียบกับชิ้นที่ขายอยู่",
                          "Rare / magic items have no set price — tick mods and compare the listings")
            else:
                note = quote.note or tr("poe.ninja ยังไม่มีราคาของชิ้นนี้", "poe.ninja has no price for this item yet")
            self.price.configure(text=note, font=self._fonts["base"], foreground=_DIM)
            for label in (self.others, self.week, self.trust):
                label.configure(text="")
            return
        self.price.configure(text=f"≈ {fmt_price(total)} {unit}", font=self._fonts["price"], foreground=art.PRICE)
        self.others.configure(text="=  " + "  ·  ".join(
            f"{fmt_price(entry_value(entry, u))} {u}" for u in ("divine", "exalted", "chaos") if u != unit))
        week = week_range(entry, unit)
        self.week.configure(text=tr(f"ราคากลางใน 7 วัน: {_rough(week[0])} – {_rough(week[1])} {unit}",
                                    f"Average price over 7 days: {_rough(week[0])} – {_rough(week[1])} {unit}")
                            if week else "")
        level = reliability(entry)
        ignored = tr("ไม่ดู roll / corrupted ของชิ้นนี้", "ignores this copy's rolls / corruption")
        if level is None:
            self.trust.configure(text=ignored[:1].upper() + ignored[1:], foreground=_DIM)
        else:
            word = tr(*_LEVELS[level])
            self.trust.configure(text=tr(f"ความน่าเชื่อถือ: {word} ({entry.listings:,} รายการขาย) · {ignored}",
                                         f"Reliability: {word} ({entry.listings:,} listings) · {ignored}"),
                                 foreground=_LEVEL_COLORS[level])

    def _section_head(self, frm: ttk.Frame, name: str, indexes: list[int]) -> ttk.Frame:
        """หัวข้อกลุ่ม: PREFIX  3 ม็อด ————. hybrid หลายบรรทัดนับเป็นตัวเดียว."""
        title, color = _SIDES.get(name) or ((tr("ค่าของ Waystone", "Waystone values"), art.GOLD) if name == "waystone"
                                            else (tr("ค่ารวมของชิ้นนี้", "Item totals"), _DIM))
        box = ttk.Frame(frm)
        box.columnconfigure(2, weight=1)
        ttk.Label(box, text=title, style="Market.TLabel", font=self._fonts["bold"], foreground=color).grid(
            row=0, column=0)
        if name in _SIDES:
            count = sum(not self.mods[i].continues for i in indexes)
            ttk.Label(box, text=tr(f"{count} ม็อด", f"{count} mod{'s' if count != 1 else ''}"),
                      style="Market.Small.Dim.TLabel").grid(row=0, column=1, padx=(8, 0))
        tk.Frame(box, height=1, bg=color).grid(row=0, column=2, sticky="ew", padx=(10, 0))
        return box

    def _mod_row(self, frm: ttk.Frame, row: int, i: int, mod: Mod) -> None:
        tick = ttk.Checkbutton(frm, variable=self.ticks[i], style="Market.TCheckbutton")
        tick.grid(row=row, column=0, sticky="w")
        ttk.Label(frm, text=badge(mod), style="Market.TLabel",
                  foreground=_SIDES[mod.affix][1] if mod.affix else art.AMETHYST).grid(
            row=row, column=1, sticky="w", padx=(0, 8))
        label = ttk.Label(frm, text=mod.text, style="Market.TLabel",
                          wraplength=round(self.winfo_fpixels("1i") * 3.9))
        label.grid(row=row, column=2, sticky="w", pady=2)
        if mod.roll is not None:
            ttk.Label(frm, text=f"{mod.roll:.0f}%", style="Market.TLabel",
                      foreground=_GREEN if mod.roll >= _GOOD_ROLL else _DIM).grid(
                row=row, column=3, sticky="e", padx=(8, 0))
        if not mod.ids:
            tick.state(["disabled"])
            label.configure(foreground=_DIM, text=f"{mod.text}  {tr('(เว็บไม่มีตัวกรองนี้)', '(no such filter on the site)')}")
            return

        def highlight(*_) -> None:
            label.configure(foreground=art.GOLD_BRIGHT if self.ticks[i].get() else art.PARCHMENT)

        self.ticks[i].trace_add("write", highlight)
        highlight()
        label.bind("<Button-1>", lambda _e: self.ticks[i].set(not self.ticks[i].get()))
        if mod.value is not None:
            for column, var in ((4, self.lows[i]), (5, self.highs[i])):
                entry = ttk.Entry(frm, textvariable=var, width=6, justify="right", font=self._fonts["base"])
                entry.grid(row=row, column=column, padx=(8 if column == 4 else 4, 0))
                entry.bind("<Key>", lambda e: self._typed(i, e))

    def _listing_row(self, frm: ttk.Frame) -> ttk.Frame:
        """ช่องเลือก วิธีซื้อ | สกุลเงิน | ลงขายเมื่อไหร่ — ใส่ไปในลิงก์เท่านั้น."""
        box = ttk.Frame(frm)
        self._choices = []
        for column, (codes, names, chosen) in enumerate((
                (STATUSES, _STATUS, self.listing.status), (PRICES, _PRICE, self.listing.price),
                (LISTED, _LISTED, self.listing.listed))):
            box.columnconfigure(column, weight=1, uniform="listing")
            choice = ttk.Combobox(box, values=[tr(*names[c]) for c in codes], state="readonly", width=17,
                                  font=self._fonts["base"])
            choice.current(codes.index(chosen))
            choice.grid(row=0, column=column, sticky="ew", padx=(8 if column else 0, 0))
            choice.bind("<<ComboboxSelected>>", self._choose)
            self._choices.append((codes, choice))
        return box

    def _choose(self, event) -> None:
        event.widget.selection_clear()
        self.listing = Listing(*(codes[choice.current()] for codes, choice in self._choices))

    def _typed(self, i: int, event) -> None:
        """พิมพ์ตัวเลขในช่องไหน = อยากกรองช่องนั้น -> ติ๊กให้เลย."""
        if event.char and event.char in "0123456789.-":
            self.ticks[i].set(True)

    def _subtitle(self) -> str:
        item, base = self.item, item_type(self.item)
        parts = [item.rarity]
        if base and base != item.name:
            parts.append(base)
        if item.item_level is not None:
            parts.append(tr(f"ไอเทมเลเวล {item.item_level}", f"item level {item.item_level}"))
        if item.needs_level is not None:
            parts.append(tr(f"ใส่ได้ที่เลเวล {item.needs_level}", f"requires level {item.needs_level}"))
        return " · ".join(parts)

    def _can_pick_base(self) -> bool:
        """มีทางเลือกจริงไหม: ยูนีคใช้ฐานเสมอ, ของ magic ไม่รู้ฐาน, ของที่ไม่มีหมวดใช้ฐานอยู่แล้ว,
        ฐานของ Waystone คือ Tier ซึ่งมีช่องของตัวเอง."""
        if is_waystone(self.item):
            return False
        query = build_query(self.item, [])
        return self.item.rarity != "Unique" and item_type(self.item) is not None and "type" not in query

    def place(self, x: int, y: int, monitor) -> None:
        """วางใกล้เมาส์ (พิกัดเดสก์ท็อป) ไม่ให้ล้นจอที่เกมอยู่. เมาส์อยู่บนกระเป๋า/stash = วางชิดขอบหน้าต่างนั้น
        จะได้ไม่บังของในช่อง. ยาวเกินจอ = ลดตัวหนังสือ."""
        bar = round(self.winfo_fpixels("1i") * 0.45)  # แถบชื่อหน้าต่าง + ขอบ
        theme.shrink_to_fit(self, list(self._fonts.values()), monitor.width, monitor.height - bar)
        width, panel = self.winfo_reqwidth() + bar // 3, round(monitor.height * _PANEL)
        right = monitor.left + monitor.width
        if x >= right - panel:
            left = right - panel - width
        elif x < monitor.left + panel:
            left = monitor.left + panel
        else:
            left = x + 24
        left = min(left, right - width)
        top = min(y - 40, monitor.top + monitor.height - self.winfo_reqheight() - bar)
        theme.darken_title(self)
        self.geometry(f"+{max(left, monitor.left)}+{max(top, monitor.top)}")
        self.update_idletasks()  # ย้ายเดี๋ยวนี้ ไม่งั้นเหตุการณ์ตอนเปิดที่ค้างคิวทับตำแหน่งนี้
        theme.reveal(self)

    def covers(self, x: int, y: int) -> bool:
        """จุดนี้ (พิกัดเดสก์ท็อป) อยู่บนหน้าต่างนี้ไหม รวมแถบชื่อ."""
        left, top, inner = self.winfo_x(), self.winfo_y(), self.winfo_rooty()
        return (left <= x < self.winfo_rootx() + self.winfo_width() + (self.winfo_rootx() - left)
                and top <= y < inner + self.winfo_height())

    def raise_up(self) -> None:
        """ดึงขึ้นหน้าเกม (ซ่อนอยู่ หรือหลังเปิดเว็บหน้านี้เลิกอยู่บนสุด ให้เบราว์เซอร์ทับได้)."""
        self.attributes("-topmost", True)
        self.deiconify()
        self.lift()
        self.focus_force()

    # ---- การทำงาน -----------------------------------------------------------

    def fill_limits(self) -> None:
        for mod, low, high in zip(self.mods, self.lows, self.highs):
            for var, value in zip((low, high), mod.limits(self.broad.get())):
                var.set(show_limit(value))

    def _say(self, text: str, color: str) -> None:
        self.msg.configure(text=text, foreground=color)

    def query(self) -> dict | None:
        """ตัวกรองจากที่ติ๊กอยู่. ยังใช้ไม่ได้ -> บอกเหตุผลในหน้าต่าง คืน None."""
        picks: list[tuple[Mod, float | None, float | None]] = []
        for mod, tick, *fields in zip(self.mods, self.ticks, self.lows, self.highs):
            if not (tick.get() and mod.ids):
                continue
            limits: list[float | None] = []
            for field in fields:
                try:
                    limits.append(read_limit(field.get()))
                except ValueError:
                    self._say(tr(f"ค่านี้ไม่ใช่ตัวเลข: {field.get()}", f"Not a number: {field.get()}"), _RED)
                    return None
            low, high = limits
            if low is not None and high is not None and low > high:
                self._say(tr(f"ต่ำสุดมากกว่าสูงสุด: {mod.text}", f"Min is above max: {mod.text}"), _RED)
                return None
            picks.append((mod, low, high))
        query = build_query(self.item, picks, self.same_base.get(), self.listing)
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
                      pos: tuple[int, int], monitor, price: tuple | None = None, listing: Listing | None = None,
                      focus: bool = True) -> TradeWindow:
    """price = ค่าของ show_price. focus=False = เด้งขึ้นโดยไม่แย่งแป้นพิมพ์จากเกม."""
    # ห้าม transient(parent): overlay ซ่อนตัวเองเมื่อไม่มีอะไรโชว์ หน้านี้จะหายตามไปด้วย
    win = TradeWindow(parent, item, text, league, on_open, listing)
    if price is not None:
        win.show_price(*price)
    win.place(*pos, monitor)
    if focus:
        win.focus_force()
    return win
