@echo off
setlocal
cd /d "%~dp0"
echo AgriSense AI localhost starter
echo.
echo This window must stay open while you use the app.
echo URL: http://127.0.0.1:3000
echo.

where python >nul 2>nul
if %errorlevel% neq 0 (
  echo Python was not found on PATH.
  echo Install Python 3 from https://www.python.org/downloads/ and tick "Add python.exe to PATH".
  pause
  exit /b 1
)

powershell -NoProfile -Command "try { $r = Invoke-WebRequest -UseBasicParsing http://127.0.0.1:3000/api/health -TimeoutSec 1; exit 0 } catch { exit 1 }"
if %errorlevel% equ 0 (
  echo AgriSense AI is already running. Opening browser...
  start "" "http://127.0.0.1:3000"
  pause
  exit /b 0
)

start "" "http://127.0.0.1:3000"
python scripts\dev-localhost.py

echo.
echo Server stopped.
pause
