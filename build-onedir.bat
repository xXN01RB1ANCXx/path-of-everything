@echo off
REM ===== Build แบบ onedir + zip (โดน antivirus เตือนน้อยกว่า --onefile มาก) =====
REM ได้ผลลัพธ์เป็น dist\Path Of Everything - Overlay for Path of Exile 2.zip -> แจก zip นี้
REM ผู้ใช้แตก zip แล้วเปิด "Path Of Everything.exe" ข้างในโฟลเดอร์

echo [1/3] ตรวจ/ติดตั้ง PyInstaller ...
py -m pip install --quiet -r requirements-build.txt

echo [2/3] กำลัง build (onedir) ...
py -m PyInstaller --noconfirm --onedir --windowed --name "Path Of Everything" ^
  --icon "img\app.ico" ^
  --add-data "img;img" ^
  --collect-all winrt ^
  --collect-submodules poe_price ^
  run.py

REM ไฟล์ Settings = โปรแกรมเดียวกัน ต่างแค่ชื่อ (app.py ดูจากชื่อไฟล์แล้วเปิดหน้าตั้งค่าให้)
copy /Y "dist\Path Of Everything\Path Of Everything.exe" "dist\Path Of Everything\Settings - Path Of Everything.exe" >nul

REM โฟลเดอร์ใน zip ชื่อเดียวกับ zip + แนบเอกสาร
set "PKG=Path Of Everything - Overlay for Path of Exile 2"
if exist "dist\%PKG%" rmdir /S /Q "dist\%PKG%"
move "dist\Path Of Everything" "dist\%PKG%" >nul
for %%F in (LICENSE README.md README.en.md SECURITY.md THIRD-PARTY-LICENSES.txt) do copy /Y "%%F" "dist\%PKG%" >nul

echo [3/3] zip โฟลเดอร์ + สร้าง SHA256 ...
powershell -NoProfile -Command "Compress-Archive -Path 'dist\%PKG%' -DestinationPath 'dist\%PKG%.zip' -Force"
powershell -NoProfile -Command "(Get-FileHash 'dist\%PKG%.zip' -Algorithm SHA256).Hash" > "dist\%PKG%.zip.sha256.txt"

echo.
echo เสร็จแล้ว!
echo   ไฟล์แจก : dist\%PKG%.zip   (แตกแล้วเปิด exe ข้างใน)
echo   SHA256  : dist\%PKG%.zip.sha256.txt
echo (onedir โดน antivirus เตือนน้อยกว่า onefile)
pause
