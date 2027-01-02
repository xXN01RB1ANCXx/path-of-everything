> **ภาษาไทย** | [English](README.en.md)
>
> **Path Of Everything - Overlay for Path of Exile 2** เป็นฉบับดัดแปลงของ [PoE Price Check v0.1.15](https://github.com/nokranger/poe-price-check)
> ที่ nokranger สร้างและเปิดซอร์สไว้ (MIT ดู [LICENSE](LICENSE)) ขอบคุณ nokranger และผู้ร่วมพัฒนาทุกคน. ฉบับนี้ไม่ใช่รุ่นทางการของต้นฉบับ.
> This product isn't affiliated with or endorsed by Grinding Gear Games in any way.
>
> **หน้าแนะนำ:** https://path-of-everything-exile-interactive-qb6uf7gs4z.openbot.site
>
> เพิ่มจากต้นฉบับ: ตารางอันดับราคาและกรอบทองในโหมด F7,
> ราคารวมทั้งกอง, จำของที่จองไว้, เก็บป้ายเก่าเอง, ป้ายหลบให้กล่องข้อมูลของเกมตอนเมาส์ชี้ของ,
> **หน้าต่างเช็คไอเทม** เด้งเมื่อกด Ctrl+C (ราคาประเมิน เลือกม็อด แล้วเปิดเว็บเทรดให้), เมนูภาษาอังกฤษ, ไอคอนข้างนาฬิกาบอกว่าโปรแกรมเปิดอยู่,
> หน้าตาธีมดาร์คแฟนตาซี
>
> เอาออกจากต้นฉบับ: การถามราคาเทรดจริงจาก pathofexile.com
>
> เนื้อหาด้านล่างเขียนต่อจาก README ของต้นฉบับ ภาพในเกมเป็นภาพจากต้นฉบับ (ภาพหน้าตั้งค่าเป็นของฉบับนี้)

# Path Of Everything

ตัวช่วยเช็คราคา currency / รางวัล / alloy ของ **Path of Exile 2** — อ่านรายการของบนหน้าจอ
ด้วย OCR แล้วโชว์ราคาจาก poe.ninja ทับไว้ข้าง ๆ ของแต่ละชิ้น

- **price core** (ดึงราคา + fuzzy match): ไม่มี dependency เลย ใช้ stdlib ล้วน
- **OCR** (อ่านหน้าจอ): จับภาพด้วย ctypes + ใช้ **Windows OCR ในตัว Windows** (ไม่ต้องลง engine แยก)
- **overlay**: tkinter + ctypes — โปร่งแสง คลิกทะลุ (ยกเว้นตัวตารางอันดับที่ลากได้) มี hotkey + หน้า Settings

> 🔒 ปลอดภัยทั้งต่อเครื่องและต่อบัญชีเกม — อ่าน [SECURITY.md](SECURITY.md)
> (อ่านหน้าจออย่างเดียว ไม่ยุ่งกับหน่วยความจำ/ไฟล์/เครือข่ายของเกม)

[![Support on YouTube](https://img.shields.io/badge/❤_Support-Join_Nokranger_on_YouTube-red?logo=youtube&logoColor=white)](https://www.youtube.com/c/NokrangerChannel/join)

ของฟรี 100% — ถ้าชอบและอยากสนับสนุนการพัฒนา **สมัครสมาชิกช่อง [Nokranger บน YouTube](https://www.youtube.com/c/NokrangerChannel/join)** ได้ (ไม่บังคับ ทุกฟีเจอร์ใช้ได้ฟรีเสมอ) 🙏

---

## ภาพตัวอย่าง (Screenshots)

ราคาโผล่ข้างของแต่ละชิ้น — กด **F6** สลับหน่วยเงินได้สด ๆ:

| divine | exalted | chaos |
|:---:|:---:|:---:|
| ![divine](docs/divine.png) | ![exalted](docs/exalt.png) | ![chaos](docs/chaos.png) |

ใช้ได้กับหลาย panel — Runeshape Combinations, ช่องเก็บของ, Currency Exchange ฯลฯ
(ขอแค่ OCR อ่านชื่อไอเทมออก + ไอเทมอยู่ในหมวดที่ดึง ก็ตีราคาได้):

| Expedition | ช่องเก็บของ | Currency Exchange |
|:---:|:---:|:---:|
| ![expedition](docs/expedition.png) | ![bag](docs/bag.png) | ![exchange](docs/exchange.png) |

หน้าตั้งค่า (กด F8) — เลือกลีก / หน่วยเงิน / ปุ่มลัด / ความทึบ / ขนาดตัวหนังสือ / ปิดโปรแกรม:

![settings](docs/setting.png)

**ใหม่ (v0.1.6) — เช็คข่าวลือ Expedition (Island Rumours):** เอาเมาส์ชี้ **Expedition Logbook**
ให้ข่าวลือโชว์ → กด **F9** → ตารางบอกว่าแต่ละข่าวลือไป **แมพไหน / มอดเด่นอะไร / เทียร์ความคุ้ม**
(สีตามเทียร์ S–F) รองรับครบทั้ง 19 ข่าวลือ:

![expedition rumours](docs/rumours.png)

---

# วิธีใช้งาน — เลือกได้ 2 แบบ

> ⚠️ **ก่อนใช้ทุกแบบ:** ตั้งเกมเป็นโหมด **Windowed** หรือ **Borderless** (ห้าม Exclusive Fullscreen)
> ไม่งั้นจับภาพหน้าจอไม่ได้ (ได้จอดำ) และ overlay จะไม่ขึ้น

### ⚡ วิธีใช้แบบเร็ว (4 ขั้นตอน)
1. ตั้งเกมเป็น **Windowed / Borderless**
2. เปิดโปรแกรม รอมุมซ้ายบนขึ้น **"พร้อม! ได้ราคา…"**
3. ในเกมเปิดหน้าต่างของ / ค่าเงิน / รางวัล
4. กด **F9** → ราคาโผล่ข้างของ (กดอีกครั้ง = ซ่อน) · **F6** สลับหน่วยเงิน · **F8** ตั้งค่า (เปลี่ยนภาษาได้ที่ปุ่ม **ไทย / English** มุมขวาบน เปลี่ยนทันที)

> 💡 ในโปรแกรมมีปุ่ม **"วิธีใช้งาน (Help)"** (กด F8 → ปุ่มซ้ายล่าง) อธิบายตามภาษาที่เลือก

## แบบที่ 1 — ไฟล์ .exe (ง่ายสุด สำหรับผู้ใช้ทั่วไป)

เหมาะกับคนที่อยากใช้เลย ไม่ต้องลงอะไร

1. โหลด **zip** จากหน้า [Releases](../../releases/latest) → แตก zip → เปิด `Path Of Everything.exe` ข้างใน
   - วิธีตรวจไฟล์ (SHA256) อยู่ในหน้า Release ของแต่ละรุ่น
2. **ดับเบิลคลิก** เปิดได้เลย — ไม่ต้องลง Python, ไม่มีหน้าต่าง cmd
   - ครั้งแรก Windows SmartScreen อาจเตือน "Unknown publisher" → กด **More info → Run anyway**
   - แอนตี้ไวรัสบางตัวอาจเตือน (false positive ของไฟล์ PyInstaller ที่ไม่ได้เซ็น) → อนุญาตได้
3. เข้าเกม เปิดหน้าต่างของ/ค่าเงิน แล้วกด **F9** ราคาจะโผล่ข้างของแต่ละชิ้น

## แบบที่ 2 — รันจาก source (สำหรับสายเทค / อยากตรวจสอบโค้ดเอง)

เหมาะกับคนที่อยากอ่าน/แก้โค้ด หรือไม่อยากเชื่อใจไฟล์ .exe ของคนอื่น

**สิ่งที่ต้องมี:** Windows 10/11 + Python 3.13

```bash
# 1. โหลดโค้ด (git clone หรือ Download ZIP จาก GitHub)
git clone <repo-url>
cd <โฟลเดอร์ที่โหลดมา>

# 2. ติดตั้ง dependency (winrt สำหรับ OCR — price core เฉย ๆ ไม่ต้องลงอะไร)
py -m pip install -r requirements.txt

# 3. เปิดโปรแกรมเต็ม (overlay)
py run.py
```

รันจาก source ได้ **เครื่องมือ terminal เพิ่ม** ที่ exe ไม่มี:

```bash
# เช็คราคาในเทอร์มินัลล้วน (ไม่ต้องเปิด overlay)
py -m poe_price "Conquerors of Wraeclast" -s "Divine Orb"
py -m poe_price "Conquerors of Wraeclast" --top 20          # โชว์ 20 อันดับแพงสุด

# จับภาพหน้าจอ -> อ่านราคา แสดงใน terminal
py -m poe_price.scan "Conquerors of Wraeclast"

# ทดสอบว่า OCR ใช้ได้
py run.py --selftest        # ต้องขึ้น "SELFTEST OK"
```

### build เป็น .exe เอง (จาก source)

อยากได้ .exe ไว้ใช้/แจกเอง — **ดับเบิลคลิก [`build.bat`](build.bat)** (หรือคำสั่งข้างล่าง)
ได้ไฟล์ `dist\Path Of Everything.exe`

```bash
py -m pip install -r requirements-build.txt
py -m PyInstaller --onefile --windowed --name "Path Of Everything" ^
  --icon "img\app.ico" --add-data "img;img" --collect-all winrt --collect-submodules poe_price run.py
```

- `--windowed` = ไม่มีหน้าต่าง cmd (log ไปที่ `%LOCALAPPDATA%\RitualPriceOverlay\log.txt`)
- `--collect-all winrt` = ฝัง Windows OCR binding (จำเป็น ไม่งั้น OCR พังในไฟล์ .exe)
- build จาก `run.py` (ไม่ใช่ `poe_price/app.py` ตรง ๆ — ไม่งั้น relative import พัง)

**โดน antivirus เตือน?** เป็น false positive ของ PyInstaller (ไฟล์ใหม่ + ไม่ได้เซ็น) ลดได้โดย
ใช้ **[`build-onedir.bat`](build-onedir.bat)** แทน — build แบบ `--onedir` แล้ว zip (`dist\Path-Of-Everything-v<รุ่น>.zip`)
โดนแฟลกน้อยกว่า `--onefile` มาก (เพราะไม่แตกไฟล์ลง temp ตอนรัน) + สร้าง SHA256 ให้ผู้ใช้ตรวจสอบด้วย.
แก้เพิ่ม: รายงาน false positive ที่ microsoft.com/wdsi/filesubmission, หรือเซ็นโค้ดฟรีผ่าน SignPath (OSS)

---

# ปุ่มลัด & การตั้งค่า

| ปุ่ม | ทำอะไร |
|------|--------|
| **F9** | แสดง/ซ่อนราคา (อ่านครั้งเดียว ค้างไว้ ไม่กะพริบ — เลื่อน/เปลี่ยนของแล้วกด F9 ใหม่) |
| **Ctrl+C** (ปุ่มของเกม) | ชี้ไอเทมแล้วกด Ctrl+C → unique / rare / magic = หน้าต่างเช็คไอเทมเด้งขึ้น · currency / เจม = ราคาขึ้นข้างเมาส์ (ดูข้างล่าง) |
| **F7** | จำรูปไอเทมในช่อง (Ritual / กระเป๋า / stash) → ราคาขึ้นในแต่ละช่อง (ดู "โหมดจำรูป" ข้างล่าง) |
| **F10** | เรียกหน้าต่างเช็คไอเทมกลับมา (ชิ้นที่เพิ่งกด Ctrl+C) |
| **F6** | สลับหน่วยเงิน: divine → exalted → chaos |
| **F8** | เปิดหน้า **ตั้งค่า** (ลีก / หน่วยเงิน / ปุ่มลัด / ความทึบ / ขนาดตัวหนังสือ / ดึงราคาใหม่) |
| **Ctrl+Alt+Q** | ออก |

> **เปิดอยู่หรือเปล่า?** ดูไอคอนข้างนาฬิกา (ดาวสีทองพื้นม่วง): เห็น = เปิดอยู่. Windows 11 ซ่อนไอคอนใหม่ไว้ใต้ลูกศร **^**
> ลากลงมาวางข้างนาฬิกาได้ จะเห็นตลอด. คลิก = ตั้งค่า · คลิกขวา = เมนู (ตั้งค่า / เปลี่ยนภาษา / ปิดโปรแกรม)

> คลิกหรือกด **Esc** ในเกม = ราคาจาก F9 หายเอง ไม่ค้างหลังปิดหน้าต่าง (ตารางข่าวลือหายเมื่อกด Esc)
>
> ราคาจาก F9/F7 **หายเองใน 30 วินาที** (กดปุ่มเดิมซ้ำ = ซ่อนทันที) — ปรับเป็น 10/20/60 วินาที หรือไม่หายเองได้ใน F8
>
> **กด F8 แล้วเกมถ่ายภาพหน้าจอ / หน้าตั้งค่าไม่ขึ้น?** F8 เป็นปุ่มถ่ายภาพของเกมด้วย — เปิดไฟล์
> **`Settings - Path Of Everything.exe`** ในโฟลเดอร์เดียวกัน (หรือเปิดโปรแกรมซ้ำ) หน้าตั้งค่าจะขึ้นมาเอง แล้วเปลี่ยนปุ่มได้ที่ ปุ่มลัด "เปิดหน้านี้"
>
> F9/F7/F6/F8/F10 เปลี่ยนได้ในหน้า Settings. สแกน **ทั้งจอ** เสมอ ไม่ต้องเลือกพื้นที่
>
> **มีหลายจอ?** โปรแกรมหาเองว่าเกมอยู่จอไหน แล้วอ่าน + โชว์ราคาที่จอนั้น
>
> **ตัวหนังสือเล็กไป?** กด F8 → "ขนาดตัวหนังสือราคา" เลือกได้ ปกติ / ใหญ่ / ใหญ่มาก / ใหญ่สุด
> (จอ 1440p / 4K ตัวหนังสือโตตามความละเอียดให้อยู่แล้ว)

## โหมดจำรูป F7 (หน้าต่างที่ไม่มีชื่อ — ตั้งแต่ v0.1.12)

หน้าต่าง Ritual / กระเป๋า / stash มีแต่ไอคอน ไม่มีชื่อให้ OCR อ่าน → เลื่อนเมาส์ออกจากไอเทม แล้วกด
**F7** โปรแกรมจะเทียบรูปในแต่ละช่องกับไอคอนของเกม แล้วขึ้นราคา **รวมทั้งกอง** ในช่องนั้น
(กดอีกครั้ง = ซ่อน). ครั้งแรกโหลดรูปไอคอนก่อน ~15 MB ครั้งเดียว

- ไอคอนหน้าตัวเลข = หน่วยเงินที่ใช้อยู่ → กด **F6** เปลี่ยนเป็น divine / exalted / chaos ได้ทันที
- ลงท้าย `+` = รูปนี้เป็นได้หลายอย่าง (Greater/Perfect, เจมหลาย level, ยูนีคหลายฐาน)
  ราคาอย่างน้อยเท่านี้ → กด Ctrl+C ดูตัวจริง
- ตารางข้าง ๆ เรียงแพงสุดก่อน · แถวท้าย **ผลรวมทั้งหมด** (ตั้งแต่ 0.3.4) รวมทุกช่องที่มีราคาในแท็บที่เปิดอยู่ ไม่ใช่แค่แถวที่โชว์
  ไม่รวมกระเป๋าและของที่ขึ้น `?` · ลงท้าย `+` = มีของที่อาจแพงกว่านี้รวมอยู่
- **ลากตารางบนเกมได้เลย** (ตั้งแต่ 0.3.7): กด F7 ให้ตารางขึ้น → ลากตาราง = ย้าย · ลากมุมขวาล่าง = ย่อ-ขยาย ปล่อยเมาส์แล้วจำไว้ให้ทันที
  ระหว่างที่ตารางโชว์ คลิกบนตัวตารางไม่ถึงเกม: ถ้าตารางบังช่องที่จะใช้ ให้ลากออกหรือกด F7 ซ่อน. นอกตารางคลิกทะลุเหมือนเดิม
- **จัดตารางละเอียด** (ตั้งแต่ 0.3.6): กด **F8** → ปุ่ม **จัดตารางอันดับ / ผลรวม** ตารางตัวอย่างขึ้นบนจอ
  ลากตาราง = ย้าย · ลากมุมขวาล่าง หรือปุ่ม − / + ของ "ขนาด" = ย่อ-ขยาย (70–200%) · − / + ของ "แถว" = 0–20 แถว
  **หดเหลือแค่ผลรวม** = โชว์แถวผลรวมอย่างเดียว · **วางตำแหน่งอัตโนมัติ** = ให้โปรแกรมเลือกที่ว่างข้างคลังให้
  กด **บันทึก** แล้วจำไว้ใช้ทุกครั้ง
- ช่องที่ไม่มั่นใจจะเว้นไว้ ไม่เดา · rare/magic ตีราคาไม่ได้
- เจม Lineage ยังจำรูปไม่ได้ (ตั้งแต่ 0.3.3) → ใช้ Ctrl+C
- **แท็บเฉพาะทาง** (ตั้งแต่ 0.3.5): Currency · ขวดยา/ชาร์ม · แก่นสาร (Essence) · เศษเสี้ยว (Fragment) และหน้า Tablet · เดลิเรียม ใช้ F7 ได้แล้ว
  รูปจาง ๆ ของช่องที่ยังไม่มีของไม่ถูกนับ · เปลี่ยนหมวดย่อยแล้วราคาหายเอง กด F7 ใหม่
- ยังไม่รองรับ quad tab · หน้า Trials ของ Fragment ยังไม่ได้ทดสอบกับภาพจริง

## โหมด Ctrl+C (แม่นกว่า F9 — ตั้งแต่ v0.1.11)

เอาเมาส์ชี้ไอเทมในเกมแล้วกด **Ctrl+C** (ฟีเจอร์ของเกมเองที่ก๊อปข้อความไอเทม) → currency / เจม ราคาขึ้น
ข้างเมาส์ทันที หายเองใน 15 วินาที (หรือกด F9 ซ่อน) · unique / rare / magic หน้าต่างเช็คไอเทมเด้งขึ้น (หัวข้อถัดไป). โปรแกรมแค่ **อ่าน** ข้อความที่เกมก๊อปให้
ไม่ได้กดปุ่มแทน — ได้ชื่อ + ฐานเป๊ะ ไม่ต้องพึ่ง OCR และ**ใช้กับเกมภาษาไทยได้**
(ตั้งแต่ v0.1.15 — ส่วน F9 อ่านได้แค่ชื่ออังกฤษ):

- **ยูนีค** ได้ราคาของ **ฐานนั้นจริง** (เช่น Runemastered ราคาต่างจากฐานปกติมาก) · บอกถ้ายังไม่ identify
- **currency / เจม** คูณจำนวนกองให้ (เช่น 20x Divine Orb)
- rare / magic ตีราคาตาม mod ไม่ได้ (ไม่มีข้อมูลใน poe.ninja)

## หน้าต่างเช็คไอเทม (ยูนีค / rare / magic — เฉพาะฉบับดัดแปลงนี้ ตั้งแต่ 0.3.0)

1. ชี้ไอเทมในเกมแล้วกด **Ctrl+C** → หน้าต่างเด้งขึ้นทันที แป้นพิมพ์ยังอยู่กับเกม
2. ดูราคาประเมิน (ยูนีค) กับม็อด: เทียร์ และ **roll %** (100% = เต็มช่วง ต้องเปิด Advanced Item Descriptions ในเกม)
3. ติ๊กม็อดที่สนใจ ตั้งต่ำสุด / สูงสุดได้ เลือก **Broad** (ต่ำกว่าได้ 10%) หรือ **Exact** (เท่าชิ้นนี้ขึ้นไป)
4. เลือกวิธีซื้อ / สกุลเงิน / ลงขายเมื่อไหร่ แล้วกด **ดูรายการขาย** → เบราว์เซอร์เปิดเว็บเทรดทางการ ใส่ตัวกรองไว้ให้แล้ว

- ม็อดแยกเป็นกลุ่ม **PREFIX** (ฟ้า) กับ **SUFFIX** (ส้ม) พร้อมจำนวน ตั้งแต่ 0.3.2 (ต้องเปิด Advanced Item Descriptions ในเกม) ·
  ป้ายที่มี **+** นำหน้า เช่น `+ T2` = อีกบรรทัดของม็อดตัวบน (hybrid) นับเป็นตัวเดียวกัน
- **Waystone** (ตั้งแต่ 0.3.5) มีกลุ่ม **ค่าของ Waystone** อยู่บนสุด: Tier, Item Rarity (IRR), Pack Size, Monster Rarity,
  Monster Effectiveness, Waystone Drop Chance, Revives · เปิดมาติ๊กแค่ Tier ให้ ค่าอื่นติ๊กเองตามที่อยากเทียบ ·
  Monster Level เว็บไม่มีตัวกรอง · เกมภาษาไทยใช้ได้เฉพาะ Tier
- คลิกในเกมหรือกด **Esc** = ซ่อน · **F10** = เรียกกลับมา ค่าที่แก้ไว้ยังอยู่ · ไม่อยากให้เด้งเอง ปิดได้ในหน้าตั้งค่า (F8)
- ราคาประเมินมาจาก poe.ninja ไม่ดู roll / corrupt ของชิ้นนี้ · ช่วงราคาคือราคากลางที่ขยับใน 7 วัน ไม่ใช่ราคาที่คนตั้งขายตอนนี้ ·
  ความน่าเชื่อถือดูจากจำนวนรายการขายและราคาที่เหวี่ยง · rare / magic ไม่มีราคากลาง
- **ไม่มีรายการขายสดในหน้าต่าง** เพราะ GGG ไม่เปิดข้อมูลตลาดให้โปรแกรมภายนอก — โปรแกรมแค่ทำลิงก์ให้ ไปดูบนเว็บ (เว็บอาจขอให้ล็อกอิน)
- อ่านม็อดได้เฉพาะ**เกมภาษาอังกฤษ** · ม็อดที่เว็บไม่มีตัวกรองจะเป็นสีเทา ติ๊กไม่ได้
- ติ๊กหลายม็อดแล้วไม่เจอของ? เอาออกทีละตัว หรือลดตัวเลข

## ราคาและลีก

**ราคา (cache):** ดึงอัตโนมัติตั้งแต่ **เปิดโปรแกรม** — รอ status มุมซ้ายบนขึ้น
**"พร้อม! ได้ราคา N รายการ"** สักครู่ (ครั้งแรกใช้เวลานิดนึง) จากนั้นอัปเดตเองทุกชั่วโมง เท่ากับรอบของ poe.ninja
→ **ปกติไม่ต้องกด refresh เอง**

ต้องกด refresh เองเฉพาะตอน: status ขึ้น **"ดึงราคาไม่ได้"** (เน็ตมีปัญหาตอนเปิด)
→ กด **F8 → "ดึงราคาใหม่ตอนนี้"** → กด F9 อ่านใหม่

**ราคากระโดดผิดปกติ (ตั้งแต่ 0.3.4):** ของแลกเปลี่ยนที่ซื้อขายกันไม่ถึง 50 ชิ้น และราคาสูงกว่าปกติเกิน 10 เท่า จะขึ้น `?`
แทนเลขที่น่าจะผิด → กด Ctrl+C ที่ของชิ้นนั้นเพื่อดูเหตุผล. ราคากลับมาปกติเมื่อไหร่ก็โชว์ต่อเอง

**ลีก: เปลี่ยนให้เองอัตโนมัติ** — ตอนเปิดโปรแกรม (และตอนกด "ดึงราคาใหม่ตอนนี้") ถ้าลีกที่ตั้งไว้
จบไปแล้ว โปรแกรมจะย้ายไปลีกปัจจุบันให้เอง **softcore ไป softcore, HC ไป HC** และบอกบนจอว่าย้ายจากไหนไปไหน
→ **ลีกใหม่มาไม่ต้องโหลดโปรแกรมใหม่**. Standard / Hardcore / ชื่อที่พิมพ์เองจะไม่ถูกเปลี่ยน.
อยากเลือกเองก็ได้ในหน้า Settings (F8) — รายชื่อในดรอปดาวน์มาจาก poe.ninja ผ่านเซิร์ฟเวอร์ราคา

**ไอเทมใหม่:** ชื่อไอเทมมากับราคาทุกรอบ — ไอเทมใหม่ในหมวดข้างล่างตีราคาได้เอง
ไม่ต้องอัปเดตโปรแกรม (ยกเว้น F7: รูปของ currency ใหม่มากับเวอร์ชันใหม่). ต้องอัปเดตเฉพาะตอน poe.ninja เพิ่ม "หมวด" ใหม่ทั้งหมวด
(เช่นลีก Conquerors เพิ่มหมวด Forgemarks & Bloodmarks — รองรับแล้วตั้งแต่ v0.1.9)

## หมวดที่เช็คราคาได้

Currency · Fragments · Uncut Gems · Lineage Support Gems · Essences · Soul Cores ·
Idols · Runes · Expedition · **Verisium** (รวม Alloy) · **Omens** · **Abyssal Bones** ·
**Breach Catalysts** · **Liquid Emotions** · **Forgemarks & Bloodmarks** (Sanguar / Iron / Hide / Gold / Bloodvial)

**ยูนีค (ตั้งแต่ v0.1.10):** Weapons · Armours · Accessories · Flasks · Charms · Jewels ·
Relics · Unique Tablets

> ของในหมวดพวกนี้ ถ้า OCR อ่านชื่อออก = เช็คราคาได้
>
> **ราคายูนีคเป็นราคาคร่าว ๆ** — คือราคาเฉลี่ยที่ poe.ninja โชว์สำหรับชื่อนั้น ไม่ได้ดู roll /
> corrupt / socket ของชิ้นที่ถืออยู่จริง. ถ้าชื่อเดียวมีหลายแบบ (เช่นฐานปกติกับ Runemastered)
> จะใช้ราคาของแบบที่ขายกันเยอะสุด. ยูนีคที่ยังไม่ identify (เห็นแค่ชื่อฐาน) ตีราคาไม่ได้
>
> **ยังไม่รองรับ:** Precursor Tablets, Atziri's Temple, เจมตัด (Gems)

---

# สำหรับนักพัฒนา

## โครงสร้าง

```
poe_price/
  models.py      โครงข้อมูล PriceEntry / PriceSnapshot
  normalizer.py  ปรับชื่อให้เป็นมาตรฐาน (API กับ OCR match กันได้)
  client.py      ขอราคาจากเซิร์ฟเวอร์ของโปรแกรม + parse JSON
  leagues.py     รายชื่อลีก + ย้ายลีกอัตโนมัติเมื่อลีกที่ตั้งไว้จบแล้ว
  matcher.py     fuzzy matching: gem -> exact -> prefix -> fuzzy (Levenshtein)
  spikes.py      จับราคาที่กระโดดผิดปกติของของที่ซื้อขายน้อย
  repository.py  cache + auto-refresh ชั่วโมงละครั้ง + ค้นราคา (get / match)
  capture.py     จับภาพหน้าจอด้วย ctypes ล้วน
  ocr/           อ่านข้อความจากภาพ (pluggable engine: base.py + windows_ocr.py)
  scan.py        รวม capture + OCR + match
  icon_match.py  จำรูป: หาตารางช่อง + เทียบไอคอน (Python ล้วน)
  icons.py       จำรูป: โหลด/เก็บรูปไอคอน + ถอดรหัสรูปด้วย winrt
  icon_urls.py   จำรูป: ชื่อไอเทม -> ลิงก์รูปของ GGG (สร้างโดย tools/update_icon_urls.py)
  icon_scan.py   จำรูป: รวม ย่อภาพ + หาตาราง + ราคา (ปุ่ม F7)
  config.py      เก็บค่าตั้งค่า (JSON ที่ %LOCALAPPDATA%\RitualPriceOverlay)
  overlay.py     หน้าต่างโปร่งแสง คลิกทะลุ วาดราคา (tkinter + ctypes)
  table_handle.py ที่จับสำหรับลากตารางอันดับบนเกม
  clipboard.py   โหมด Ctrl+C: เลขลำดับ clipboard + ตำแหน่งเมาส์ (อ่านอย่างเดียว)
  item_text.py   แยกข้อความไอเทมที่เกมก๊อปให้ (ชื่อ / ฐาน / rarity / จำนวนกอง)
  clip_price.py  ตีราคาไอเทมจาก Ctrl+C (exact + ราคายูนีคแยกตามฐาน)
  trade_link.py  เช็คไอเทม: อ่านม็อด -> ตัวกรอง -> ลิงก์เว็บเทรด (ไม่ต่อเน็ต)
  trade_stats.py เช็คไอเทม: ตารางม็อด -> id ตัวกรอง (สร้างโดย tools/update_trade_stats.py)
  trade_window.py เช็คไอเทม: หน้าต่างราคา + ติ๊กม็อด (tkinter)
  hotkeys.py     global hotkey (RegisterHotKey, ctypes)
  tray.py        ไอคอนข้างนาฬิกา (Shell_NotifyIcon, ctypes) — รูปวาดเองด้วย tools/make_icon.py
  settings.py    หน้าต่างตั้งค่า (ttk)
  app.py         ตัวโปรแกรมหลัก (overlay + hotkey + worker)
  __main__.py    CLI เช็คราคา
run.py           entry point (สำหรับ build .exe)
server/          เซิร์ฟเวอร์ราคา (Cloudflare Worker) — ดึง poe.ninja ชั่วโมงละครั้งแล้วแจกต่อ
tests/           เทสต์ offline (ไม่ยิงเน็ต/ไม่แตะหน้าจอ)
```

## ใช้เป็น library

```python
from poe_price import PriceRepository

repo = PriceRepository(league="Conquerors of Wraeclast")
repo.fetch()
entry = repo.get("Divine Orb")          # exact -> PriceEntry | None
result = repo.match("divlne orb")       # fuzzy: ทนชื่อเพี้ยน (สำหรับ OCR)
if result.matched():
    print(result.key, result.entry.divine_value, result.entry.chaos_value)
```

## รันเทสต์

```bash
py -m unittest discover -s tests -v
node --test server/worker.test.mjs        # เซิร์ฟเวอร์ราคา
```

## เซิร์ฟเวอร์ราคา

ตั้งแต่ 0.3.3 โปรแกรมไม่ต่อ poe.ninja เองแล้ว ตามที่ poe.ninja ขอ: [`server/worker.js`](server/worker.js) ดึงชั่วโมงละครั้งต่อลีก
เก็บไว้ แล้วแจกให้ทุกเครื่อง (`PRICE_SERVER` ใน [`client.py`](poe_price/client.py)). คำขอของผู้ใช้ไม่มีทางไปถึง poe.ninja

- `GET /v1/leagues.json` — ลีกที่เปิดอยู่ / จบแล้ว
- `GET /v1/prices/<ลีก>.json` — ราคาทุกหมวดในก้อนเดียว + เวลาที่ดึง

ตั้งเองได้ฟรี: สร้าง Cloudflare Worker, วาง `worker.js`, ผูก KV namespace ชื่อ `PRICES`, ตั้งตัวแปร `CONTACT` (ที่ติดต่อ เช่นหน้าเว็บของโปรแกรม), ตั้ง cron `*/5 * * * *`
แล้วเปลี่ยน `PRICE_SERVER`. คู่มือ API ของ poe.ninja: https://poe.ninja/docs/api

## API & การจับคู่ราคา

ส่วนนี้คือสิ่งที่เซิร์ฟเวอร์ขอจาก poe.ninja (ลีก: `GET https://poe.ninja/poe2/api/economy/leagues`)

`GET https://poe.ninja/poe2/api/economy/exchange/current/overview?league=<ลีก>&type=<หมวด>`

ดึง 15 หมวด (type ภายในบางตัวไม่ตรง slug): `Currency`, `Fragments`, `UncutGems`,
`LineageSupportGems`, `Essences`, `SoulCores`, `Idols`, `Runes`, `Expedition`,
`Verisium`, `Ritual`, `Abyss`, `Breach`, `Delirium`, `Forgemarks`.

ยูนีค: `GET https://poe.ninja/poe2/api/economy/stash/current/item/overview?league=<ลีก>&type=<หมวด>`
— `UniqueWeapons`, `UniqueArmours`, `UniqueAccessories`, `UniqueFlasks`, `UniqueCharms`,
`UniqueJewels`, `UniqueSanctumRelics`, `UniqueTablets` (ชื่อซ้ำเลือก non-corrupted ที่ listing
เยอะสุด; ชื่อชนกับ exchange ให้ exchange ชนะ). ราคาแปลงเป็น divine /
exalted / chaos ผ่าน `core.rates`. การจับคู่ชื่อ: gem (ปักหมุดชนิด+เลเวล) → exact →
prefix (≥10 ตัว) → fuzzy Levenshtein (>0.84) + แก้ OCR อ่านเลขเพี้ยน (1↔l/I) ใน parse_quantity

## การใช้ทรัพยากร

- **ไม่มีราคาโชว์ = ซ่อนหน้าต่าง overlay** — ไม่ให้ Windows ต้องผสมภาพทับเกมทุกเฟรม (GPU).
  ข้อความสถานะมุมซ้ายบนจึงหายเองใน 10-30 วินาที (โปรแกรมยังทำงานอยู่ กดปุ่มได้ตามปกติ)
- **ลำดับความสำคัญต่ำกว่าปกติ** — แย่ง CPU กันเมื่อไหร่ เกมได้ก่อน
- **สแกนเฉพาะตอนกดปุ่ม** ไม่มีการจับภาพ/OCR วนเบื้องหลัง
- คลังไอคอนของ F7 (~40 MB) ถูกทิ้งเมื่อไม่ได้กด F7 นาน 3 นาที

---

# เครดิต & ข้อมูลราคา (Credits)

**ผู้สร้างต้นฉบับ** — [nokranger](https://github.com/nokranger) เจ้าของ [PoE Price Check](https://github.com/nokranger/poe-price-check) ที่ฉบับนี้ทำต่อ 🙏

**ผู้ร่วมพัฒนาต้นฉบับ** — ขอบคุณที่ช่วยเขียนโค้ดให้โปรแกรมนี้ 🙏

- [Sup-Film](https://github.com/Sup-Film) — F7 เร็วขึ้นหลายเท่า, แก้ราคาผิดลีก, อ่าน clipboard เฉพาะในเกม ([#1](https://github.com/nokranger/poe-price-check/pull/1), [#2](https://github.com/nokranger/poe-price-check/pull/2), [#3](https://github.com/nokranger/poe-price-check/pull/3))
- [KEWI-hub](https://github.com/KEWI-hub) — ซ่อน overlay ตอนไม่ใช้, กันปุ่มลัดตาย, ราคาไม่ถูกปัดเป็น 0, ลดการใช้เครื่อง ([#4](https://github.com/nokranger/poe-price-check/pull/4)), Ctrl+C กับเกมภาษาไทย ([#5](https://github.com/nokranger/poe-price-check/pull/5))

ข้อมูลราคาทั้งหมดมาจาก **[poe.ninja](https://poe.ninja)** — ขอบคุณที่ทำข้อมูลเศรษฐกิจ
PoE2 ให้ชุมชนใช้ฟรี 🙏 เซิร์ฟเวอร์ของโปรแกรมดึงชั่วโมงละครั้งแล้วแจกต่อให้ผู้ใช้
โดยได้รับอนุญาตจาก poe.ninja (ม.ค. 2027) โปรแกรมนี้ไม่ได้สังกัด poe.ninja หรือ Grinding Gear Games

ตารางม็อดของหน้าต่างเช็คไอเทมสร้างจากข้อมูลของ
[Path of Building (PoE2)](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) (MIT)

# สนับสนุน (Support)

โปรแกรมนี้ฟรีและโอเพนซอร์สเต็มตัว ไม่มีล็อกฟีเจอร์ ไม่มีโฆษณา
ถ้าอยากสนับสนุนผู้สร้างต้นฉบับ → **สมัครสมาชิกช่อง [Nokranger (YouTube)](https://www.youtube.com/c/NokrangerChannel/join)** 🙏
(หรือกดได้จากในแอป: กด F8 เปิดหน้าตั้งค่า → ลิงก์ด้านล่าง)

ถ้าอยากสนับสนุนผู้พัฒนาฉบับนี้ → ดูช่องทางที่ [หน้าแนะนำ](https://path-of-everything-exile-interactive-qb6uf7gs4z.openbot.site/#support)

# License

[MIT License](LICENSE) © Nokranger (ต้นฉบับ)

โอเพนซอร์ส ใช้/แก้/แจกต่อได้อย่างอิสระ
