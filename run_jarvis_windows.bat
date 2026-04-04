@echo off
setlocal
cd /d %~dp0

powershell -ExecutionPolicy Bypass -File .\scripts\windows\setup_windows.ps1
if errorlevel 1 (
  echo [Jarvis] Setup failed. Please fix the errors above and rerun.
  exit /b 1
)

call .\scripts\windows\start_cli.bat
