@echo off
chcp 65001 >nul
REM ===== Build แบบ onedir + zip (โดน antivirus เตือนน้อยกว่า --onefile มาก) =====
REM ได้ผลลัพธ์เป็น dist\Path-Of-Everything-v<รุ่น>.zip -> แจก zip นี้ (เลขรุ่นมาจาก poe_price\__init__.py)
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

REM โฟลเดอร์ใน zip บอกเลขรุ่น + แนบเอกสาร
set "VERSION="
for /f "delims=" %%V in ('py -c "import poe_price; print(poe_price.__version__)"') do set "VERSION=%%V"
if not defined VERSION (echo อ่านเลขรุ่นไม่ได้ & pause & exit /b 1)
set "PKG=Path Of Everything v%VERSION%"
set "ZIP=Path-Of-Everything-v%VERSION%.zip"
if exist "dist\%PKG%" rmdir /S /Q "dist\%PKG%"
move "dist\Path Of Everything" "dist\%PKG%" >nul
for %%F in (LICENSE README.md README.en.md SECURITY.md THIRD-PARTY-LICENSES.txt) do copy /Y "%%F" "dist\%PKG%" >nul

echo [3/3] zip โฟลเดอร์ + สร้าง SHA256 ...
powershell -NoProfile -Command "Compress-Archive -Path 'dist\%PKG%' -DestinationPath 'dist\%ZIP%' -Force"
powershell -NoProfile -Command "(Get-FileHash 'dist\%ZIP%' -Algorithm SHA256).Hash" > "dist\%ZIP%.sha256.txt"

echo.
echo เสร็จแล้ว!
echo   ไฟล์แจก : dist\%ZIP%   (แตกแล้วเปิด exe ข้างใน)
echo   SHA256  : dist\%ZIP%.sha256.txt
echo (onedir โดน antivirus เตือนน้อยกว่า onefile)
pause
