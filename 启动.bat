@echo off
chcp 65001 >nul
title PTA-auto-anwser Launcher
cd /d "%~dp0"
set "PORT=8977"

where python >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python not found in PATH. Please install Python 3 first.
  pause
  exit /b 1
)

start "PTA local server (close this window to stop)" /min cmd /c "python serve.py %PORT%"
timeout /t 2 /nobreak >nul

set "EDGE=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if exist "%EDGE%" (
  start "" "%EDGE%" "http://127.0.0.1:%PORT%/"
) else (
  start "" "http://127.0.0.1:%PORT%/"
)
exit /b 0
