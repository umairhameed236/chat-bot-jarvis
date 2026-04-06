@echo off
setlocal
cd /d %~dp0\..\..

if not exist .venv\Scripts\python.exe (
  echo [ERROR] Virtual environment not found. Run setup first.
  exit /b 1
)

.venv\Scripts\python.exe -m jarvis.gui_app
endlocal
