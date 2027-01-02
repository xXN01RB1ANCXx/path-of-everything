"""หน้าต่างตั้งค่า (Settings) + หน้าวิธีใช้งาน (Help).

เป็นหน้าต่าง Tk ปกติ (มีกรอบ คลิกได้) แยกจาก overlay ที่คลิกทะลุ. เปิดด้วยปุ่ม F8
(เปลี่ยนได้) หรือเปิดโปรแกรมซ้ำ.
ใช้ฟอนต์ Leelawadee UI (ไทยคมชัด) + ตัวหนา ให้อ่านง่าย.
"""

from __future__ import annotations

import tkinter as tk
import webbrowser
from tkinter import font as tkfont
from tkinter import ttk

from . import __version__, art, theme
from .config import AUTO_HIDE_CHOICES, TEXT_SCALE_CHOICES, DISPLAY_NAME, NOT_AFFILIATED, AppConfig
from .help_text import HELP
from .hotkeys import KEY_ORDER
from .lang import LANGUAGES, current, tr
from .leagues import DEFAULT_LEAGUE

_CURRENCIES = ["divine", "exalted", "chaos"]
# fallback เมื่อยังดึงรายชื่อลีกไม่ได้ (เพิ่งเปิด/เน็ตพัง) —
# ปกติรายการจริงมาจาก client.fetch_league_index() ผ่านพารามิเตอร์ leagues ของ open_settings
_LEAGUE_SUGGESTIONS = [DEFAULT_LEAGUE, f"HC {DEFAULT_LEAGUE}", "Standard", "Hardcore"]

# ลิงก์สนับสนุน (YouTube membership) — เปิดในเบราว์เซอร์ ไม่ล็อกฟีเจอร์ใด ๆ
SUPPORT_URL = "https://www.youtube.com/c/NokrangerChannel/join"
# ที่มาของราคา — poe.ninja ขอให้ใส่ลิงก์นี้
PRICE_SOURCE_URL = "https://poe.ninja"


def _hide_label(seconds: int) -> str:
    return (tr(f"{seconds} วินาที", f"{seconds} seconds") if seconds
            else tr("ไม่หายเอง (กดปุ่มซ้ำ)", "Never (press again)"))


_TEXT_SCALE_LABELS = {100: ("ปกติ", "Normal"), 125: ("ใหญ่", "Large"), 150: ("ใหญ่มาก", "Larger"),
                      200: ("ใหญ่สุด", "Largest")}


def _fonts():
    return {
        "small": tkfont.Font(family=theme.FONT, size=10),
        "base": tkfont.Font(family=theme.FONT, size=12),
        "btn": tkfont.Font(family=theme.FONT, size=12, weight="bold"),
        "head": tkfont.Font(family=theme.FONT, size=14, weight="bold"),
    }


def open_help(parent: tk.Misc) -> tk.Toplevel:
    """หน้าต่าง 'วิธีใช้งาน' — ข้อความอยู่ใน help_text.py."""
    win = tk.Toplevel(parent)
    win.title(f"{tr('วิธีใช้งาน', 'Help')} — {DISPLAY_NAME}")
    win.attributes("-topmost", True)
    win.resizable(False, False)
    style = theme.dress(win)
    f = win.fonts = _fonts()
    win.columnconfigure(0, weight=1)
    theme.Banner(win, tr("วิธีใช้งาน", "Help")).grid(row=0, column=0, columnspan=2, sticky="ew")

    txt = tk.Text(win, width=56, height=26, wrap="word", font=f["base"],
                  bg=art.NIGHT, fg=art.PARCHMENT, padx=26, pady=6, relief="flat", bd=0, highlightthickness=0,
                  selectbackground=art.RAISED, selectforeground=art.GOLD_BRIGHT,
                  cursor="arrow", spacing1=2, spacing2=2)
    txt.tag_configure("h", font=f["head"], foreground=art.GOLD, spacing1=16, spacing3=6)

    def add(text: str, tag: str | None = None):
        txt.insert("end", f"✦  {text}\n", tag) if tag else txt.insert("end", text + "\n")

    for heading, *texts in HELP:
        add(tr(*texts), "h" if heading else None)

    add(NOT_AFFILIATED)

    txt.configure(state="disabled")
    txt.grid(row=1, column=0, sticky="nsew")
    bar = ttk.Scrollbar(win, orient="vertical", command=txt.yview)
    bar.grid(row=1, column=1, sticky="ns", padx=(0, 4))
    txt.configure(yscrollcommand=bar.set)

    style.configure("Help.TButton", font=f["btn"], padding=(30, 6))
    ttk.Button(win, text=tr("ปิด (Close)", "Close"), style="Help.TButton",
               command=win.destroy).grid(row=2, column=0, columnspan=2, pady=14)

    win.update_idletasks()  # จอเตี้ย: ย่อช่องข้อความ (เลื่อนอ่านได้) ไม่ให้ปุ่มปิดตกขอบจอ
    while win.winfo_reqheight() > win.winfo_screenheight() - win.winfo_fpixels("1i") and txt.cget("height") > 8:
        txt.configure(height=txt.cget("height") - 1)
        win.update_idletasks()

    win.transient(parent)
    theme.darken_title(win)
    win.grab_set()
    win.focus_force()
    win.update_idletasks()
    theme.reveal(win)
    return win


def open_settings(parent: tk.Misc, config: AppConfig, on_save, on_refresh=None, on_quit=None,
                  leagues: list[str] | None = None, on_language=None, on_table=None) -> tk.Toplevel:
    """หน้าตั้งค่า. on_language(รหัสภาษา) ถูกเรียกทันทีที่กดปุ่มภาษา — ผู้เรียกเปิดหน้านี้ใหม่เป็นภาษานั้นเอง
    โดยอ่านค่าที่แก้ค้างไว้จาก win.values() ก่อนปิดหน้าเดิม. on_table() = เปิดหน้าจัดตารางอันดับ (ผู้เรียกซ่อน
    หน้านี้ระหว่างนั้นเอง; หน้าจัดตารางบันทึกของมันเอง จึงไม่อยู่ใน values())."""
    win = tk.Toplevel(parent)
    win.title(f"{DISPLAY_NAME} — {tr('ตั้งค่า (Settings)', 'Settings')}")
    win.attributes("-topmost", True)
    win.resizable(False, False)
    style = theme.dress(win)
    f = win.fonts = _fonts()

    # ชื่อ style เฉพาะของหน้านี้ — ttk style ใช้ร่วมกันทั้งโปรแกรม
    for name, font in (("TLabel", "base"), ("Dim.TLabel", "small"), ("Head.Gold.TLabel", "head"),
                       ("TCheckbutton", "base"), ("TButton", "btn"), ("Primary.TButton", "btn"),
                       ("Quiet.TButton", "base"), ("Lang.TButton", "small"), ("Lang.Primary.TButton", "small")):
        style.configure(f"Set.{name}", font=f[font])
    style.configure("Set.TButton", padding=(14, 4))
    style.configure("Set.Primary.TButton", padding=(34, 7))
    style.configure("Set.Quiet.TButton", padding=(14, 7))
    for name in ("Set.Lang.TButton", "Set.Lang.Primary.TButton"):
        style.configure(name, padding=(10, 2), width=7)
    win.option_add("*TCombobox*Listbox.font", f["base"])

    win.columnconfigure(0, weight=1)
    banner = theme.Banner(win, tr("ตั้งค่า", "Settings"))
    banner.grid(row=0, column=0, sticky="ew")
    if on_language is not None:
        # มุมขวาบน เห็นทันทีที่เปิด. ชื่อภาษาเขียนด้วยภาษาของมันเองเสมอ; สีทอง = ภาษาที่ใช้อยู่
        switch = ttk.Frame(banner)
        for column, (code, name) in enumerate(LANGUAGES.items()):
            ttk.Button(switch, text=name, command=lambda code=code: code != current() and on_language(code),
                       style="Set.Lang.Primary.TButton" if code == current() else "Set.Lang.TButton").grid(row=0, column=column)
        banner.put_right(switch)
    frm = ttk.Frame(win, padding=(26, 14, 26, 14))
    frm.grid(row=1, column=0)
    # สองคอลัมน์: ราคา+การแสดงผล | ปุ่มลัด+ตัวเลือก — เตี้ยพอสำหรับจอโน้ตบุ๊ก
    left, right = ttk.Frame(frm), ttk.Frame(frm)
    left.grid(row=0, column=0, sticky="n")
    tk.Frame(frm, width=1, bg=art.GOLD_DIM).grid(row=0, column=1, sticky="ns", padx=26, pady=8)
    right.grid(row=0, column=2, sticky="n")

    def section(box: ttk.Frame, row: int, text: str) -> None:
        ttk.Label(box, text=f"✦  {text}", style="Set.Head.Gold.TLabel").grid(
            row=row, column=0, columnspan=2, sticky="w", pady=(10 if row else 0, 6))

    def row_label(box: ttk.Frame, row: int, thai: str, english: str) -> None:
        cell = ttk.Frame(box)
        cell.grid(row=row, column=0, sticky="w", padx=(0, 22), pady=4)
        ttk.Label(cell, text=tr(thai, english), style="Set.TLabel").grid(row=0, column=0)
        if current() == "th":  # ไทยมีคำอังกฤษกำกับ
            ttk.Label(cell, text=english, style="Set.Dim.TLabel").grid(row=0, column=1, padx=(8, 0))

    def choice(box: ttk.Frame, row: int, variable: tk.StringVar, values, state: str = "readonly", width: int = 21):
        box_ = ttk.Combobox(box, textvariable=variable, values=values, state=state, width=width, font=f["base"])
        box_.grid(row=row, column=1, sticky="e", pady=4)
        # เลือกแล้วตัวหนังสือไม่ต้องค้างเป็นแถบเลือก
        box_.bind("<<ComboboxSelected>>", lambda _e: box_.selection_clear())

    # ---- ซ้าย: ราคา ----
    section(left, 0, tr("ราคา", "Prices"))
    # ลีก — รายการจากเซิร์ฟเวอร์ราคา (ถ้าดึงได้) ไม่งั้นใช้ fallback; ยังพิมพ์ชื่อเองได้เสมอ
    row_label(left, 1, "ลีก", "League")
    league_values = list(leagues) if leagues else list(_LEAGUE_SUGGESTIONS)
    if config.league not in league_values:
        league_values.insert(0, config.league)
    league_var = tk.StringVar(value=config.league)
    choice(left, 1, league_var, league_values, state="normal")

    row_label(left, 2, "หน่วยเงิน", "Currency")
    currency_var = tk.StringVar(value=config.currency)
    choice(left, 2, currency_var, _CURRENCIES)

    if on_refresh is not None:
        def refresh() -> None:
            refresh_btn.state(["disabled"])  # กันกดซ้ำระหว่างดึง
            msg.config(text=tr("กำลังดึงราคาใหม่… (refreshing)", "Refreshing…"), foreground=art.MIST)
            on_refresh()

        def refresh_done(text: str, ok: bool) -> None:
            """App เรียกเมื่อดึงเสร็จ (Tk thread) — ไม่งั้นข้อความ "กำลังดึง…" ค้างเหมือนยังไม่เสร็จ."""
            refresh_btn.state(["!disabled"])
            msg.config(text=("✓ " if ok else "") + text, foreground=art.GREEN if ok else art.RED)

        refresh_btn = ttk.Button(left, text=tr("ดึงราคาใหม่ตอนนี้ (Refresh prices)", "Refresh prices now"),
                                 style="Set.TButton", command=refresh)
        refresh_btn.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(6, 4))
        win.refresh_done = refresh_done

    # ---- ซ้าย: การแสดงผลบนจอเกม ----
    section(left, 5, tr("การแสดงผลบนเกม", "On-screen display"))
    row_label(left, 6, "ความทึบ", "Opacity")
    alpha_var = tk.IntVar(value=config.window_alpha)
    ttk.Scale(left, from_=60, to=255, variable=alpha_var, orient="horizontal").grid(
        row=6, column=1, sticky="ew", pady=4)

    row_label(left, 7, "ขนาดตัวหนังสือราคา", "Price text size")  # ไม่ใช่ของหน้านี้
    scale_choices = {tr(*_TEXT_SCALE_LABELS[n]): n for n in TEXT_SCALE_CHOICES}
    scale_var = tk.StringVar(value=tr(*_TEXT_SCALE_LABELS[config.text_scale]))
    choice(left, 7, scale_var, list(scale_choices))

    # หายเอง (F9/F7) — ป้าย Ctrl+C หายเองใน 15 วินาทีอยู่แล้ว
    row_label(left, 8, "ราคาหายเอง", "Auto-hide")
    hide_choices = {_hide_label(n): n for n in sorted({*AUTO_HIDE_CHOICES, config.auto_hide})}
    hide_var = tk.StringVar(value=_hide_label(config.auto_hide))
    choice(left, 8, hide_var, list(hide_choices))

    if on_table is not None:
        ttk.Button(left, text=tr("จัดตารางอันดับ / ผลรวม (Price table)", "Arrange the price table / total"),
                   style="Set.TButton", command=on_table).grid(row=9, column=0, columnspan=2, sticky="ew", pady=(6, 4))

    # ---- ขวา: ปุ่มลัด ----
    section(right, 0, tr("ปุ่มลัด", "Hotkeys"))
    toggle_var = tk.StringVar(value=config.toggle_key)
    currkey_var = tk.StringVar(value=config.currency_key)
    setkey_var = tk.StringVar(value=config.settings_key)
    iconkey_var = tk.StringVar(value=config.icon_key)
    marketkey_var = tk.StringVar(value=config.market_key)
    for r, (thai, english, var) in enumerate([
        ("แสดง / ซ่อนราคา", "Show / hide", toggle_var),
        ("สลับหน่วยเงิน", "Currency", currkey_var),
        ("จำรูปในช่อง", "Icon scan", iconkey_var),
        ("เช็คไอเทม หลัง Ctrl+C", "Item check", marketkey_var),
        ("เปิดหน้านี้", "Open this page", setkey_var),
    ], start=1):
        row_label(right, r, thai, english)
        choice(right, r, var, KEY_ORDER, width=9)
    row_label(right, 6, "ปิดโปรแกรม", "Quit")
    ttk.Label(right, text="Ctrl+Alt+Q", style="Set.Dim.TLabel").grid(row=6, column=1, sticky="w")

    # ---- ขวา: ตัวเลือก ----
    section(right, 7, tr("ตัวเลือก", "Options"))
    clip_var = tk.BooleanVar(value=config.clipboard_mode)
    card_var = tk.BooleanVar(value=config.card_on_copy)
    clip_text = tr("โหมด Ctrl+C — กด Ctrl+C บนไอเทมในเกม\n= ขึ้นราคาข้างเมาส์",
                   "Ctrl+C mode — press Ctrl+C on an item\n= price next to the mouse")
    card_text = tr("unique / rare / magic = เปิดหน้าต่าง\nเช็คไอเทมทันที", "unique / rare / magic = open the\nitem check window at once")
    for r, text, var in ((8, clip_text, clip_var), (9, card_text, card_var)):
        box = ttk.Checkbutton(right, text=f" {text}".replace("\n", "\n "), variable=var, style="Set.TCheckbutton")
        box.grid(row=r, column=0, columnspan=2, sticky="w", padx=(26 * (r - 8), 0), pady=3)

    def card_needs_clip(*_):  # ปิดโหมด Ctrl+C = โปรแกรมไม่เห็นว่าก๊อปอะไร หน้าต่างก็เปิดเองไม่ได้
        box.state(["!disabled" if clip_var.get() else "disabled"])

    clip_var.trace_add("write", card_needs_clip)
    card_needs_clip()

    msg = ttk.Label(frm, text="", style="Set.TLabel", foreground=art.RED, wraplength=round(640 * theme.scale(win)))
    msg.grid(row=1, column=0, columnspan=3, pady=(8, 0))

    def values() -> dict:
        """ค่าที่เห็นอยู่บนหน้านี้ตอนนี้ (อาจยังไม่ได้บันทึก)."""
        return {
            "league": league_var.get().strip() or config.league,
            "currency": currency_var.get(),
            "toggle_key": toggle_var.get(),
            "currency_key": currkey_var.get(),
            "icon_key": iconkey_var.get(),
            "settings_key": setkey_var.get(),
            "market_key": marketkey_var.get(),
            "window_alpha": int(alpha_var.get()),
            "text_scale": scale_choices[scale_var.get()],
            "auto_hide": hide_choices[hide_var.get()],
            "clipboard_mode": bool(clip_var.get()),
            "card_on_copy": bool(card_var.get()),
        }

    win.values = values

    def save() -> None:
        result = values()
        keys = [result[name] for name in ("toggle_key", "currency_key", "icon_key", "settings_key", "market_key")]
        if len(set(keys)) < len(keys):
            msg.config(text=tr("ปุ่มลัดซ้ำกัน — เลือกไม่ให้ซ้ำ  (duplicate keys)", "Two hotkeys are the same — pick different ones"),
                       foreground=art.RED)
            return
        win.destroy()
        on_save(result)

    # ---- แถวล่าง: วิธีใช้ | บันทึก ยกเลิก | ปิดโปรแกรม ----
    bottom = ttk.Frame(frm)
    bottom.grid(row=2, column=0, columnspan=3, sticky="ew", pady=(8, 10))
    bottom.columnconfigure((0, 3), weight=1, uniform="side")
    ttk.Button(bottom, text=tr("วิธีใช้งาน (Help)", "Help"), style="Set.TButton",
               command=lambda: open_help(win)).grid(row=0, column=0, sticky="w")
    ttk.Button(bottom, text=tr("บันทึก (Save)", "Save"), style="Set.Primary.TButton", command=save).grid(row=0, column=1)
    ttk.Button(bottom, text=tr("ยกเลิก (Cancel)", "Cancel"), style="Set.Quiet.TButton", command=win.destroy).grid(
        row=0, column=2, padx=(8, 0))
    if on_quit is not None:
        def quit_app() -> None:
            win.destroy()
            on_quit()

        ttk.Button(bottom, text=tr("ปิดโปรแกรม (Quit)", "Quit"), style="Set.TButton", command=quit_app).grid(
            row=0, column=3, sticky="e")

    theme.Divider(frm).grid(row=3, column=0, columnspan=3, sticky="ew", pady=(0, 6))
    support = ttk.Label(frm, text=tr("❤  สนับสนุนผู้พัฒนาต้นฉบับ — สมัครสมาชิกช่อง Nokranger (YouTube)",
                                   "❤  Support the original developer — join the Nokranger channel (YouTube)"),
                        cursor="hand2", style="Set.TLabel", foreground=art.RED)
    support.grid(row=4, column=0, columnspan=3)
    support.bind("<Button-1>", lambda _e: webbrowser.open(SUPPORT_URL))
    source = ttk.Label(frm, text=f"{DISPLAY_NAME} {__version__}  ·  {tr('ข้อมูลราคาจาก', 'Price data from')} {PRICE_SOURCE_URL}",
                       cursor="hand2", style="Set.Dim.TLabel")
    source.grid(row=5, column=0, columnspan=3, pady=(2, 0))
    source.bind("<Button-1>", lambda _e: webbrowser.open(PRICE_SOURCE_URL))
    ttk.Label(frm, text=NOT_AFFILIATED, style="Set.Dim.TLabel").grid(
        row=6, column=0, columnspan=3)

    # จอเล็ก (โน้ตบุ๊ก 1080p ที่ scale 125-150%): ลดตัวหนังสือจนปุ่มบันทึกไม่ตกขอบจอ
    inch = round(win.winfo_fpixels("1i"))  # เผื่อแถบชื่อ + taskbar ~1 นิ้ว
    theme.shrink_to_fit(win, (f["base"], f["small"], f["btn"], f["head"]),
                        win.winfo_screenwidth() - inch // 4, win.winfo_screenheight() - inch)

    # ห้าม transient(parent): parent คือ overlay ซึ่งซ่อนตัวเองเมื่อไม่มีอะไรโชว์ — หน้านี้จะหายตามไปด้วย
    theme.darken_title(win)
    win.grab_set()
    win.focus_force()
    win.update_idletasks()
    theme.reveal(win)
    return win
