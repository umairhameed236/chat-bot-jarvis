@echo off
setlocal
cd /d %~dp0\..\..

if not exist .venv\Scripts\python.exe (
  echo [ERROR] Virtual environment not found. Run setup first.
  exit /b 1
)

.venv\Scripts\python.exe -m pip install pyinstaller
if errorlevel 1 (
  echo [ERROR] Failed to install pyinstaller.
  exit /b 1
)

.venv\Scripts\python.exe -m PyInstaller --noconfirm --onefile --name JarvisDesktop jarvis\gui_app.py
if errorlevel 1 (
  echo [ERROR] EXE build failed.
  exit /b 1
)

echo.
echo Build complete: dist\JarvisDesktop.exe
endlocal
