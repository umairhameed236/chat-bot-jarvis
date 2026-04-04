@echo off
setlocal
cd /d %~dp0\..\..

if not exist .venv\Scripts\python.exe (
  echo [Jarvis] Virtual environment missing. Running setup first...
  powershell -ExecutionPolicy Bypass -File .\scripts\windows\setup_windows.ps1
)

.venv\Scripts\python.exe -m jarvis.main %*
