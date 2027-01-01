<!--
  ═══ ไฟล์นี้คือส่วน "ของใหม่ / มีอะไรใหม่" ของ release ถัดไป ═══

  ทุกครั้งก่อนออกเวอร์ชันใหม่:
    1. แก้เนื้อหาด้านล่างให้เป็นของเวอร์ชันใหม่ (ลบของเวอร์ชันเก่าทิ้ง)
    2. commit พร้อมกับตอน bump เวอร์ชัน แล้วค่อย push tag
  เนื้อหาจะถูกแทรกในหน้า Release อัตโนมัติ (ต่อจากส่วน "วิธีใช้")

  ถ้าเวอร์ชันไหนไม่มีอะไรเด่น: ลบเนื้อหาให้เหลือแต่คอมเมนต์นี้ได้เลย
  ส่วนนี้จะหายไปจากหน้า Release เอง (คอมเมนต์นี้ไม่แสดงผลบนหน้าเว็บ)
-->

## 🆕 0.3.3

- ราคามาจากเซิร์ฟเวอร์ของโปรแกรม ที่ดึงจาก **poe.ninja** ชั่วโมงละครั้งแล้วแจกต่อ (ตามที่ poe.ninja ขอ) เครื่องของคุณไม่ต้องต่อ poe.ninja เองแล้ว
- ราคาอัปเดตเองทุกชั่วโมง เท่ากับรอบของ poe.ninja จึงไม่มีช่องเลือกเวลารีเฟรชแล้ว
- F7 ใช้รูปไอเทมจากเซิร์ฟเวอร์รูปของ GGG · ครั้งแรกจะโหลดรูปใหม่หนึ่งครั้ง · เจม Lineage ยังจำรูปไม่ได้ ใช้ Ctrl+C แทน

**English**
- Prices now come from this program's own server, which fetches them from **poe.ninja** once an hour (as poe.ninja asked). Your computer no longer contacts poe.ninja.
- Prices update by themselves every hour, as often as poe.ninja does, so the refresh interval setting is gone.
- F7 uses item pictures from GGG's image server. It downloads them once. Lineage gems are not recognised, use Ctrl+C for those.

## 0.3.2

- หน้าต่างเช็คไอเทมแยกกลุ่ม **PREFIX** (ฟ้า) กับ **SUFFIX** (ส้ม) พร้อมจำนวน · ม็อด hybrid หลายบรรทัดนับเป็นตัวเดียว (ป้ายมี + นำหน้า)
- ชี้ไอคอนข้างนาฬิกาแล้วเห็นชื่อและเลขเวอร์ชัน

**English**
- The item check window splits mods into **PREFIX** (blue) and **SUFFIX** (orange) with a count. A hybrid mod with several lines counts once (its extra lines have a + in front).
- Pointing at the icon next to the clock shows the program name and version.

## 0.3.0

- **หน้าต่างเช็คไอเทม**: ชี้ unique / rare / magic ในเกมแล้วกด **Ctrl+C** หน้าต่างเด้งขึ้นทันที แป้นพิมพ์ยังอยู่กับเกม
- ยูนีค: ราคาประเมินจาก poe.ninja, ราคากลางที่ขยับใน 7 วัน และความน่าเชื่อถือจากจำนวนรายการขาย
- ม็อด: เทียร์, roll กี่ % ของช่วง, ตั้งต่ำสุด / สูงสุดได้, Broad / Exact
- เลือกวิธีซื้อ สกุลเงิน และลงขายเมื่อไหร่ แล้วกด **ดูรายการขาย** = เว็บเทรดทางการเปิดในเบราว์เซอร์พร้อมตัวกรอง (โปรแกรมไม่ต่อเว็บเทรดเอง)
- คลิกในเกมหรือกด Esc = ซ่อน · F10 = เรียกกลับมา · ปิดการเด้งเองได้ในหน้าตั้งค่า (F8)

**English**
- **Item check window**: point at a unique, rare or magic item and press **Ctrl+C**. The window opens at once and the game keeps the keyboard.
- Uniques: estimated price from poe.ninja, its 7-day movement, and how reliable it is based on the number of listings.
- Mods: tier, roll quality in %, min and max, Broad / Exact.
- Choose how to buy, the currency and the listing age, then **See listings** opens the official trade site in your browser with the filters set (the program does not contact the trade site itself).
- Click in the game or press Esc to hide it, F10 brings it back. Opening by itself can be turned off in the settings (F8).

## 0.2.2

- **ไทย / English**: มีปุ่มเปลี่ยนภาษาที่มุมขวาบนของหน้าตั้งค่า (F8) และในเมนูคลิกขวาที่ไอคอนข้างนาฬิกา เปลี่ยนทันทีและจำไว้ให้
- F7 จำของในตารางได้ครบขึ้น: แก้กรณีรูปเหลื่อมจากช่องเล็กน้อยแล้วขึ้น ? หรือไม่มีราคา
- F7 ไม่ใส่ราคาผิดบนหมวก/รองเท้าในกระเป๋า และป้ายไม่ทับกล่องข้อมูลของเกมเมื่อชี้ของที่จำไม่ได้
- ป้ายราคา F9 โชว์ราคารวมทั้งกองอย่างเดียว ไม่มี "3x" นำหน้าแล้ว และของที่ไม่รู้ว่าจะได้ยูนีคชิ้นไหน (เช่น Unique Belt) ขึ้น ?
- ราคาจาก F9 หายเองเมื่อคลิกหรือกด Esc ในเกม ไม่ลอยค้างบนแมพหลังเลือกรางวัล Runeshape
- เปิดหน้าตั้งค่า เปลี่ยนภาษา หรือเปิดหน้าค้นตลาด ไม่มีจอขาวแวบแล้ว
- คู่มือภาษาอังกฤษ (README.en.md)
- เลขรุ่นไม่มีคำว่า ritual ต่อท้ายแล้ว และไฟล์ zip ใช้ชื่อเต็มของโปรแกรม
- ค่าที่ตั้งไว้จากรุ่นก่อนใช้ต่อได้เลย: ปิดรุ่นเก่า (Ctrl+Alt+Q) แล้วเปิดรุ่นใหม่

**English**
- **Thai / English** buttons at the top right of the settings (F8), and in the right-click menu of the icon next to the clock. The change is immediate and is remembered.
- F7 recognises more items: pictures that sit slightly off their slot are no longer missed.
- F7 no longer puts a wrong price on some armour in the bag, and its labels move away when you point at an item it did not recognise.
- F9 labels show only the total for the stack (no "3x" in front), and a reward that could be any unique (such as Unique Belt) shows ?
- F9 prices hide when you click or press Esc in the game, so they no longer float over the map after you choose a Runeshape reward.
- No white flash when the settings or market search window opens.
- English guide (README.en.md)
- The version number no longer ends with "ritual", and the zip uses the full program name.
- Your settings carry over: quit the old version (Ctrl+Alt+Q), then open the new one.

**🙏 ขอบคุณ nokranger** ที่สร้าง PoE Price Check และเปิดซอร์สให้ทำต่อได้ / Thanks to nokranger for creating and open-sourcing PoE Price Check
