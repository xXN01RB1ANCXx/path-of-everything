# Path Of Everything - Overlay for Path of Exile 2

[ภาษาไทย](README.md) | **English**

A modified copy of [PoE Price Check v0.1.15](https://github.com/nokranger/poe-price-check), created and open-sourced by nokranger (MIT, see [LICENSE](LICENSE)). This is not an official release of the original.

This product isn't affiliated with or endorsed by Grinding Gear Games in any way.

The program reads item names and icons from your screen and shows poe.ninja prices next to each item. It only reads the screen: it does not touch game memory, game files or game input. Details (in Thai): [SECURITY.md](SECURITY.md).

## Start

1. Set the game to **Windowed** or **Borderless** (never Exclusive Fullscreen).
2. Unzip the download and open `Path Of Everything.exe`. There is nothing to install.
3. Wait for **"Ready!"** at the top left of the screen.
4. In the game, open a window with items, currency or rewards and press **F9**.

The program is not code-signed, so Windows SmartScreen may show "Unknown publisher". Choose **More info**, then **Run anyway**, only if you downloaded it from this project's Releases page.

## Language

The program has Thai and English. Press **F8** and use the **ไทย / English** buttons at the top right, or right-click the icon next to the clock. The change is immediate and is remembered.

## Hotkeys

| Key | What it does |
|---|---|
| **F9** | Show or hide prices |
| **F7** | Recognise item icons in a grid (Ritual, inventory, stash) |
| **Ctrl+C** on an item | Unique, rare, magic: open the item check window. Currency and gems: show the price next to the mouse |
| **F10** after Ctrl+C | Bring the item check window back |
| **F6** | Switch currency: divine, exalted, chaos |
| **F8** | Settings and help |
| **Ctrl+Alt+Q** | Quit |

F9 prices hide when you click or press Esc in the game (the rumour table hides on Esc). F9 and F7 prices also hide after 30 seconds; change this in the settings.

F6 to F10 can be changed in the settings. If F8 takes a game screenshot instead, open `Settings - Path Of Everything.exe` and choose another key.

## Icon mode (F7)

The table beside the grid lists the most valuable items first. Its last row, **Total**, adds up every priced slot in the open tab, not only the rows shown. It leaves out the inventory and items marked `?`. A `+` at the end means some of the items may be worth more.

Drag this table on the game to move it, or drag its bottom-right corner to resize it. The program remembers it when you let go. While the table is shown, clicks on it do not reach the game: if it covers a slot you need, drag it away or press F7 to hide it. Everything outside the table still lets clicks through.

For more choices, press **F8**, then **Arrange the price table / total**. An example table appears on the screen. Drag it to move it, drag its bottom-right corner or use the Size buttons to resize it (70 to 200%), and use the Rows buttons to show 0 to 20 rows. **Total only** leaves just the Total row, **Automatic position** lets the program choose a free place beside the stash, and **Save** keeps your choice.

F7 also works in the specialised stash tabs: Currency, Flask (flasks and charms), Essence, Fragment (also its Tablet page) and Delirium. The dim pictures of empty slots are not counted. Prices go away when you choose another sub-tab; press F7 again.

## Item check window

Point at a unique, rare or magic item in the game and press **Ctrl+C**. The window opens at once and the game keeps the keyboard.

- **Estimated price** (uniques only, from poe.ninja), how its average moved over 7 days, and how reliable it is (number of listings). It ignores the rolls and corruption of your copy.
- **Mods** with tier and roll quality (100% = top of the range; needs Advanced Item Descriptions in the game). Tick the ones to compare and set min / max. **Broad** allows 10% lower, **Exact** means this item or better.
- **PREFIX** (blue) and **SUFFIX** (orange) are separate groups with a count (needs Advanced Item Descriptions). A label with **+** in front, such as `+ T2`, is another line of the mod above it and counts as the same mod.
- **Waystone values** come first on a Waystone: Tier, Item Rarity, Pack Size, Monster Rarity, Monster Effectiveness, Waystone Drop Chance and Revives. Only Tier is ticked at the start. The trade site has no filter for Monster Level. With the Thai client only Tier works.
- **Filters** for how to buy, the currency and how long ago it was listed.
- **See listings** opens the official trade site in your browser with these filters. The program does not contact the trade site itself, so it shows no live listings.

Click in the game or press Esc to hide the window; **F10** brings it back with your edits. To stop it opening by itself, untick it in the settings (F8).

## Limits

- F9 and the mods in the item check window need the English game client. Ctrl+C prices also work with the Thai client.
- Rare and magic items have no price in poe.ninja. Use the item check window to compare them on the trade site.
- F7 does not support quad tabs. The Trials page of the Fragment tab has not been tested on real screenshots.
- Currency-type items with fewer than 50 units traded whose price is over 10 times the usual one show `?` instead of a number that is probably wrong. Ctrl+C on the item says why.
- F7 totals cover the open tab only.
- Prices of uniques are averages and ignore the rolls of your item.

## Remove

Quit the program, then delete its folder and `%LOCALAPPDATA%\RitualPriceOverlay` (settings, log and icons).

## Run from source

Needs Windows 10/11 and Python 3.13.

```bash
py -m pip install -r requirements.txt
py run.py
```

## Credits

- Original program: [nokranger](https://github.com/nokranger), with [Sup-Film](https://github.com/Sup-Film) and [KEWI-hub](https://github.com/KEWI-hub). Support the original developer by [joining the Nokranger channel](https://www.youtube.com/c/NokrangerChannel/join).
- Prices: [poe.ninja](https://poe.ninja), used with permission. A small server of this program ([server/worker.js](server/worker.js)) fetches them once an hour and passes them on, so your computer does not contact poe.ninja. This program is not affiliated with poe.ninja.
- Mod table for the item check window: [Path of Building (PoE2)](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) (MIT).

Free and open source under the [MIT License](LICENSE).
