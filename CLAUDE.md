# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Path Of Everything (formerly Gildveil; a modified copy of PoE Price Check) — a Windows-only overlay tool for Path of Exile 2. It screenshots the screen, OCRs item names with the built-in Windows OCR, matches them against poe.ninja prices, and draws the prices next to each item in a transparent click-through overlay. It is a Python re-implementation (feature-by-feature) of PoeAncientsPriceHelper.

All comments, docstrings and docs are in **Thai** — keep that convention when editing. `README.en.md` is the short English guide; update it when user-visible behaviour changes.

Text the user sees is written in both languages where it is used: `tr("ไทย", "English")` from `lang.py` (help page: pairs in `help_text.py`). `config.language` picks one, Thai by default; a first run outside Thailand starts in English. Call `tr` when the text is made, never at import time. `tests/test_lang.py` fails on Thai text outside `tr`; console-only text (CLI help, `print`) stays Thai. The switch is the ไทย / English buttons in the Settings banner (`theme.Banner.put_right`) and a tray menu item; both end in `App._set_language`, which saves at once and reopens Settings with the unsaved edits (`win.values()`).

## Commands

```bash
py run.py                                  # run the full overlay app
py run.py --selftest                       # verify OCR works (must print "SELFTEST OK")
py -m unittest discover -s tests -v        # run all tests (offline: no network, no screen)
py -m unittest tests.test_matcher -v       # run a single test module
py -m poe_price -s "Divine Orb"            # CLI price lookup (no overlay); league defaults to DEFAULT_LEAGUE
node --test server/worker.test.mjs         # price server tests (offline)
py -m poe_price.scan                       # capture screen -> OCR -> prices in terminal
```

Build (.exe): double-click `build.bat` (onefile) or `build-onedir.bat` (onedir + zip + SHA256 — flagged far less by antivirus). Requires Python 3.13 on Windows 10/11.

CI: there is no workflow for pushes or PRs, by the owner's choice — run the tests locally and read outside PRs before merging. Only `.github/workflows/release.yml` runs the tests, before it builds a release. Its stdout is not UTF-8, so a `print` of Thai text reached from a test raises `UnicodeEncodeError` — keep log prints that tests can reach in ASCII. Actions are pinned to commit SHAs and PyInstaller in `requirements-build.txt`; bump those deliberately.

Release: bump `__version__` in `poe_price/__init__.py`, update `.github/whats-new.md` (this version's changelog section, replacing the previous one), commit, then push a `v*` tag — `.github/workflows/release.yml` checks the tag equals `v` + `__version__`, tests, builds (onedir), zips, attests provenance, and publishes the GitHub Release using `.github/release-template.md` as the body. Versions are plain `x.y.z` (no suffix). The zip and its folder are named `Path Of Everything - Overlay for Path of Exile 2`; the GitHub asset uses hyphens (`Path-Of-Everything-Overlay-for-Path-of-Exile-2.zip`) because GitHub turns spaces into dots, and the landing page links to that name. The onedir package ships a second copy of the exe named `Settings - Path Of Everything.exe`; `app._is_settings_exe` goes by file name. If PyInstaller flags, the copy step or the packaged documents change, update BOTH `build-onedir.bat` and the workflow.

## Hard build constraints

- Build from `run.py`, **not** `poe_price/app.py` — building from app.py breaks relative imports.
- `--collect-all winrt` is mandatory or OCR silently breaks in the .exe.
- `--windowed` builds log to `%LOCALAPPDATA%\RitualPriceOverlay\log.txt` (config JSON lives there too).

## Architecture

Two strictly separated layers:

1. **Price core** (`models.py`, `normalizer.py`, `client.py`, `leagues.py`, `matcher.py`, `repository.py`) — **zero dependencies**, pure stdlib. One request to our own price server (`client.PRICE_SERVER`, see Price server below) brings 15 exchange categories (`EXCHANGE_TYPES`) plus 8 unique categories (`UNIQUE_TYPES`, different JSON shape, parsed by `parse_item_response`; duplicate names resolve to the non-corrupted, most-listed line), normalizes names, fuzzy-matches OCR output. On a name collision across categories the earlier type in `ALL_TYPES` wins (exchange before uniques). `PriceRepository` is the public entry (cache + auto-refresh just after the server's hourly round, `FRESH_SECONDS` plus random jitter + `get`/`match`; a missing category keeps its previous prices; only a total failure is retried early, 60 s and doubling; changing `league` drops all prices). Keep this layer dependency-free. Item names come from the API each fetch, so new items in existing categories need no code change; only a new poe.ninja category needs an `EXCHANGE_TYPES`/`UNIQUE_TYPES` entry, in `client.py` and `server/worker.js` (poe.ninja has no API listing categories — check the site sidebar). Adding categories with generic names can cause false prefix matches on UI labels (why `PrecursorTablets` is excluded: "Expedition" → "Expedition Tablet").
2. **Windows layer** — Ctrl+C mode (`clipboard.py` polls `GetClipboardSequenceNumber` from the Tk loop → `item_text.py` parses the game's copied text → `clip_price.py` prices it exactly, uniques by name+base via `snapshot.variants`), icon mode (F7, for name-less grids like Ritual: `icon_scan.py` chains capture → rescale so one inventory cell = 32px → `icon_match.py` finds 12-column grids by their lines and matches icons by normalized correlation, pure stdlib, tuned on a few real screenshots + synthetic renders; controller UI draws the bag 2.5% larger than the Ritual grid, hence `CELL_SCALES` → prices via `PriceEntry.icon`; `icons.py` downloads/caches the icons; links of exchange items come from `icon_urls.py`, generated by `tools/update_icon_urls.py`, never edited by hand — rerun it when a league adds currency; Lineage gems have none), screen capture via raw ctypes/GDI (`capture.py`), OCR via the community PyWinRT `winrt-*` bindings (`ocr/`, pluggable engine behind `ocr/base.py`), overlay via tkinter + ctypes window styles (`overlay.py`), global hotkeys via `RegisterHotKey` (`hotkeys.py`). `scan.py` chains capture → OCR → match. `app.py` wires everything.

The only third-party deps in the whole project are the `winrt-*` OCR bindings.

### Rules that cross files (easy to break)

- **Threading:** tkinter lives on the main thread ONLY. Hotkey/worker threads communicate back exclusively through a `queue.Queue` that Tk polls with `root.after`. Never touch Tk objects from another thread.
- **DPI:** `set_dpi_aware()` must be called **before** creating Tk (done in `App.__init__`), otherwise capture/overlay coordinates diverge on scaled displays.
- **Monitors:** `capture.game_monitor()` finds the screen the game window is on (foreground game → `FindWindow` by class → foreground window → primary). Before each scan/popup `App._follow_game()` moves the overlay there and hands the same `Monitor` to the capture, so everything drawn is relative to that screen's corner; convert desktop coordinates (mouse, window rects) with `Overlay.local()`. Never use `winfo_screenwidth` for overlay layout — it is the primary screen.
- **Overlay sizes:** constants in `overlay.py` are pixels on a 1080p screen at 100%; always go through `Overlay.px()` (screen height/DPI × the user's `text_scale`). Icon-mode labels are fitted to their slot by `_fit_slot`.
- **Overlay window styles:** `WS_EX_TRANSPARENT` (click-through) + `WS_EX_NOACTIVATE` (never steals focus from the game) are load-bearing safety properties documented in SECURITY.md — don't remove them.
- **Overlay visibility:** the overlay hides its real window (`Overlay._set_visible`) whenever nothing is drawn, so DWM doesn't blend a full-screen layer over the game. Draw only through `Overlay` methods, and never make another window `transient` to `overlay.root` — it would vanish with it.
- **Leagues:** `leagues.DEFAULT_LEAGUE` is the single default (config, repository, CLIs, Settings fallback all import it). On startup and on manual refresh, `App._sync_leagues` reads `/v1/leagues.json` of our server; if the configured league is in `ended` it moves to a current league with the same hardcore flag, a seasonal one before Standard/Hardcore. Background threads that touch the network must never let an exception escape before posting their final status — an escaped exception silently kills the thread and freezes the status line (the v0.1.8 "won't open" bug).
- **Thai client:** `item_text.py` accepts Thai headers, and `thai_names.py` (generated by `tools/update_thai_names.py`, never edited by hand) maps Thai item names to the English ones poe.ninja uses. Rerun the tool when a league adds items. Unique and base names stay English in the Thai client.
- **Matching order:** gem (type+level pinned) → exact → prefix (≥10 chars) → fuzzy Levenshtein (>0.84), plus OCR digit-confusion fixes (1↔l/I) in `parse_quantity`. Tests in `tests/` encode this behavior.

- **Price server (`server/worker.js`, a Cloudflare Worker with KV `PRICES` and cron `*/5 * * * *`):** poe.ninja allowed the program on conditions (1 Jan 2027): users' computers never call poe.ninja; our server fetches each league once an hour and passes the prices on; leagues come from `/poe2/api/economy/leagues`, not `index-state` (the league's `id` goes in the price request, its `name` is what we serve); no use of `assets.poe.ninja`; a link to https://poe.ninja stays visible (Settings). Do not loosen any of these. A user's request reads KV only and must never cause a fetch. Free plan: 50 subrequests and ~10 ms CPU per run, so one league per tick and prices are joined as raw bytes, never parsed. As https://poe.ninja/docs/api asks, requests are conditional (ETags are kept in the `state` key; a 304 reuses the stored body) and the User-Agent carries a contact (the Worker variable `CONTACT`).

### Ritual additions in this modified copy

- `ranking.py` (pure, no Tk) decides order, shown unit and which grid is ranked; `Overlay.draw_ranking` only draws it.
- `icon_text.py` reads the stack number and the II/III orb mark. An unsure read is `None` (price shown as `n+`), never a guess.
- `pick_grids` drops an overlapping grid with less than half the clear cells: background texture can form a better-fitting false grid.
- `_drop_stale_labels` asks Windows for the state of the left mouse button and Esc while labels are visible; it never sends input and never re-scans by itself (one capture per key press). F9 prices go on any click (choosing a Runeshape reward closes that window at once); the rumour table stays until Esc; F7 keeps its labels for clicks inside the grid.
- `_make_way_for_tooltip` hides labels and the gold frame while the mouse is over a labelled item (cursor position only), and the ranking table too when the game's tooltip is expected to reach it (`Overlay.tooltip_meets_ranking`). Touching unknown cells share one `?`; `IconRow.spots` keeps every cell so all of them count.
- `icon_scan.doubtful`: a match under `MIN_SCORE` on a stackable item whose stack number cannot be read is treated as unknown (half a helmet once read as a Breach Splinter).
- GGG's pictures are 64 px per cell (uniques 47) and fill the cell slightly more than the game draws, hence `icons.pad_corner`; without it omens are not recognised.
- `_has_frame` finds the deferred-item frame at depth 0-4 of the cell; keep its colour check, or bluish picture edges read as frames.
- `match_grid` runs a second, `wide` pass on cells still unrecognised: pictures can sit 2 px diagonally off the measured grid. It is stricter than the first pass (`WIDE_SURE`, `CLEAR_GAP`) because it tries more positions: a `?` is better than a wrong price.
- Item check window: Ctrl+C on a unique/rare/magic item opens it at once (`config.card_on_copy`; other items keep the small label), F10 brings it back. One manual Ctrl+C = one clipboard read = one window (GGG's rule); never simulate the key. After a copy it opens with `focus=False`, and a copy must build a fresh window: Tk's `deiconify` takes the keyboard from the game. `_drop_stale_labels` withdraws it on Esc or a click in the game, outside it. Price box: poe.ninja only (`clip_price.week_range` is the 7-day movement of the average, not the spread of listings — label it so). No live listings: GGG gives third parties no PoE2 market API.
- Its market search: `trade_link.py` (pure, offline) turns the copied item text into trade filters and a `trade2` URL (`Listing` ids were checked against the site's own dropdowns, Jan 2027; `Mod.roll` = % within the tier's range; `Mod.affix` comes from the `{ Prefix Modifier … }` header, so only the advanced text has it, and `Mod.continues` marks the further lines of a hybrid affix so counts are of affixes, not lines); `trade_window.py` is the Tk window (`sections` decides the display order only; `mods`, `ticks`, `lows`, `highs` keep the game's order); `App._open_link` hands the URL to the user's browser, only on a click. The program itself sends no request — keep it that way without the user's approval.
- `trade_stats.py` is generated by `tools/update_trade_stats.py` from a local Path of Building PoE2 install (MIT, credited in README) — never edit by hand; rerun it when a league adds mods. English client only.
- `tray.py` shows the notification-area icon (its own thread and hidden window; clicks go to Tk through the queue). It must be a normal hidden window, not message-only, or `TaskbarCreated` never arrives and the icon stays gone after Explorer restarts. `App.run` removes the icon in a `finally`, because `main` ends with `os._exit`. `img/app.ico` is drawn by `tools/make_icon.py` (own artwork) and is also the exe (`--icon`) and window icon.
- A mod that exists from several sources (explicit, fractured, crafted, desecrated…) becomes one `count` group, so any source matches. Uniques use `explicit.` ids only.

- Look: `art.py` (pure, no Tk) holds every colour and draws the emblem, controls and banner; `theme.py` is the ttk theme `gildveil` for windows. Call `theme.dress(win)` before adding widgets and `theme.darken_title(win)` after layout. `dress` makes the window invisible so it never flashes white; end with `theme.reveal(win)` or it stays invisible, and call `update_idletasks()` right after `geometry()` or a queued event moves it back. Take colours from `art`, never write new literals in windows, and never use the overlay's transparent key `#010101`.
- The program is shown as `config.DISPLAY_NAME` (Path Of Everything; `config.TAGLINE` is the descriptor), but the data folder, mutex and event keep the old `RitualPriceOverlay` name: changing them loses users' settings and lets two copies run at once.
- `config.NOT_AFFILIATED` is the exact sentence GGG's developer policy requires in every public app; keep it word for word and visible.

### Security posture (from SECURITY.md — preserve it)

The program only screenshots, OCRs, reads the clipboard after the player presses Ctrl+C themselves, and talks HTTPS to our price server (`client.py`), never to poe.ninja itself. Every request identifies itself with `client.USER_AGENT` — never impersonate a browser. There is no GGG trade lookup: it was removed in ritual.8 because GGG does not document that API for third parties — don't bring it back without written permission. Icon mode additionally downloads item icons from `web.poecdn.com` (`icons.ICON_HOSTS`), only after the user presses the icon key; screenshots never leave the machine. Don't add hosts beyond these without the user's approval. It must never read/write game memory, inject/hook, send input to the game (including simulating Ctrl+C), write to the clipboard, sniff packets, add telemetry, or download-and-execute code. New features must stay inside "read-only screen overlay".

## Tests

`unittest` (stdlib, no pytest). Tests are offline by design — no network calls, no screen capture; API responses are faked. New tests must follow this.
