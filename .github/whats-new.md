<!--
  ═══ ไฟล์นี้คือส่วน "ของใหม่ / มีอะไรใหม่" ของ release ถัดไป ═══

  ทุกครั้งก่อนออกเวอร์ชันใหม่:
    1. แก้เนื้อหาด้านล่างให้เป็นของเวอร์ชันใหม่ (ลบของเวอร์ชันเก่าทิ้ง)
    2. commit พร้อมกับตอน bump เวอร์ชัน แล้วค่อย push tag
  เนื้อหาจะถูกแทรกในหน้า Release อัตโนมัติ (ต่อจากส่วน "วิธีใช้")

  ถ้าเวอร์ชันไหนไม่มีอะไรเด่น: ลบเนื้อหาให้เหลือแต่คอมเมนต์นี้ได้เลย
  ส่วนนี้จะหายไปจากหน้า Release เอง (คอมเมนต์นี้ไม่แสดงผลบนหน้าเว็บ)
-->

รุ่นที่เผยแพร่ก่อนหน้านี้คือ 0.3.3 คนที่ใช้รุ่นนั้นจะได้ของใหม่ทั้งหมดด้านล่างรวดเดียว · The last published version was 0.3.3, so updating from it brings everything below.

## 🆕 0.3.7

- **ลากตารางอันดับ / ผลรวมของ F7 บนเกมได้เลย**: ลากตาราง = ย้าย · ลากมุมขวาล่าง = ย่อ-ขยาย ปล่อยเมาส์แล้วจำไว้ให้ ไม่ต้องเข้าหน้าตั้งค่า
- ระหว่างที่ตารางโชว์ คลิกบนตัวตารางไม่ถึงเกม ถ้าบังช่องที่จะใช้ ให้ลากออกหรือกด F7 ซ่อน · นอกตารางคลิกทะลุเหมือนเดิม
- F7 ในแท็บ Currency เร็วขึ้นราว 20%

**English**
- **Drag the F7 price table and total right on the game**: drag the table to move it, or its bottom-right corner to resize it. The program remembers it when you let go, with no need to open the settings.
- While the table is shown, clicks on it do not reach the game. If it covers a slot you need, drag it away or press F7 to hide it. Everything outside the table still lets clicks through.
- F7 is about 20% faster in the Currency tab.

## 0.3.6

- **จัดตารางอันดับ / ผลรวมของ F7 เองได้**: กด F8 → **จัดตารางอันดับ / ผลรวม** แล้วลากไปวางตรงไหนก็ได้ ย่อ-ขยาย 70–200% เลือกโชว์ 0–20 แถว หรือหดเหลือแค่แถวผลรวม โปรแกรมจำไว้ให้
- **ชื่อโฟลเดอร์บอกเลขรุ่น** เช่น `Path Of Everything v0.3.7` · ค่าที่ตั้งไว้ใช้ต่อได้เลย แตก zip แล้วลบโฟลเดอร์รุ่นเก่าได้ (ทางลัดที่เคยทำไว้ต้องทำใหม่)

**English**
- **Arrange the F7 price table and total**: press F8, then **Arrange the price table / total**. Drag it anywhere, resize it from 70 to 200%, show 0 to 20 rows, or keep only the Total row. The program remembers it.
- **The folder name shows the version**, such as `Path Of Everything v0.3.7`. Your settings carry over, and you can delete the folder of the old version (shortcuts to it must be made again).

## 0.3.5

- F7 ใช้กับ **แท็บ stash เฉพาะทาง** ได้แล้ว: Currency, ขวดยา/ชาร์ม, แก่นสาร (Essence), เศษเสี้ยว (Fragment) กับหน้า Tablet, เดลิเรียม · รวมยอดทั้งแท็บให้ด้วย
- หน้าต่างเช็คไอเทมของ **Waystone** ค้นด้วยค่าบนตัวไอเทมได้: Tier, Item Rarity (IRR), Pack Size, Monster Rarity, Monster Effectiveness, Waystone Drop Chance, Revives
- F7 อ่านจำนวนในกองแม่นขึ้น: บางกองที่ขึ้นต้นด้วยเลข 1 เช่น 17 หรือ 171 เคยถูกนับเป็น 1 ชิ้น · ถ้าอ่านเลขไม่ครบหลัก จะไม่เดาจำนวน · เลขที่ทับรูปสีขาวอ่านออกแล้ว (Orb of Annulment 23 ชิ้นเคยนับเป็น 2)

**English**
- F7 now works in the **specialised stash tabs**: Currency, Flask (flasks and charms), Essence, Fragment with its Tablet page, and Delirium, with a total for the tab.
- The item check window can search **Waystones** by the values on the item: Tier, Item Rarity, Pack Size, Monster Rarity, Monster Effectiveness, Waystone Drop Chance and Revives.
- F7 reads stack sizes better: some stacks starting with a 1, such as 17 or 171, used to count as 1 piece. If a digit cannot be read, the program no longer guesses the number. Numbers on top of a white picture are read too (23 Orbs of Annulment used to count as 2).

## 0.3.4

- F7: ท้ายตารางอันดับมีแถว **ผลรวมทั้งหมด** รวมของทุกช่องที่มีราคาในแท็บที่เปิดอยู่ ไม่ใช่แค่ 12 แถวที่โชว์ · กด F6 เปลี่ยนหน่วยแล้วผลรวมเปลี่ยนตาม
- ของที่แทบไม่มีคนซื้อขายแล้วราคากระโดดเกิน 10 เท่าของปกติ (เช่น Lesser Ward Rune เคยขึ้น 616.8 chaos) จะขึ้น **?** แทนเลขผิด · กด Ctrl+C ที่ของชิ้นนั้นเพื่อดูเหตุผล
- ถ้าเซิร์ฟเวอร์ราคาไม่ตอบ โปรแกรมลองใหม่ให้ทันทีหนึ่งครั้ง

**English**
- F7: the ranking table now ends with a **Total** row. It adds up every priced slot in the open tab, not only the 12 rows shown, and follows the currency you pick with F6.
- An item that hardly anyone trades and whose price jumps to more than 10 times its usual one (such as Lesser Ward Rune at 616.8 chaos) now shows **?** instead of a wrong number. Press Ctrl+C on the item to see why.
- If the price server does not answer, the program tries once more right away.

**🙏 ขอบคุณ nokranger** ที่สร้าง PoE Price Check และเปิดซอร์สให้ทำต่อได้ / Thanks to nokranger for creating and open-sourcing PoE Price Check
