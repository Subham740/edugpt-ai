@echo off
setlocal
cd /d "%~dp0"
echo Starting AgriSense AI on http://127.0.0.1:3000
echo.
where python >nul 2>nul
if %errorlevel% neq 0 (
  echo Python was not found on PATH.
  echo Install Python 3, then run this file again.
  pause
  exit /b 1
)

start "" "http://127.0.0.1:3000"
python scripts\dev-localhost.py
echo.
echo AgriSense AI stopped. If Python is missing, install Python 3 and try again.
pause
