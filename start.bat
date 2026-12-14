@echo off
title Doon University AI Assistant - Backend
cd /d "%~dp0backend"

rem Pick the first virtual environment that really has Flask installed
set "PY="
for %%P in ("%~dp0venv\Scripts\python.exe" "%~dp0backend\venv\Scripts\python.exe") do (
  if not defined PY if exist "%%~P" (
    "%%~P" -c "import flask" >nul 2>&1
    if not errorlevel 1 set "PY=%%~P"
  )
)

if not defined PY (
  echo No virtual environment with Flask was found.
  echo.
  echo Fix: open a terminal in the project folder and run
  echo     python -m venv venv
  echo     venv\Scripts\python.exe -m pip install -r backend\requirements.txt
  echo.
  pause
  exit /b 1
)

echo Using Python: %PY%

rem Open the chat page only when the server is ready (the AI model takes 20-40 seconds to load)
start "" powershell -NoProfile -WindowStyle Hidden -Command "for($i=0;$i -lt 150;$i++){ try { Invoke-WebRequest -UseBasicParsing -TimeoutSec 2 http://127.0.0.1:5000/health | Out-Null; Start-Process 'http://127.0.0.1:5000/'; break } catch { Start-Sleep 2 } }"

echo.
echo Chat page:  http://127.0.0.1:5000/   ^(opens by itself when the server is ready^)
echo Phone ^(same Wi-Fi, needs HOST=0.0.0.0 in backend\.env^):
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /i "IPv4"') do for /f "tokens=* delims= " %%b in ("%%a") do echo     http://%%b:5000/
echo.
echo Loading the AI model, please wait 20-40 seconds...
echo Keep this window open. Press Ctrl+C to stop.
echo.
"%PY%" app.py

echo.
echo The backend has stopped.
pause
