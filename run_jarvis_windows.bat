@echo off
setlocal
cd /d %~dp0

powershell -ExecutionPolicy Bypass -File .\scripts\windows\setup_windows.ps1
call .\scripts\windows\start_cli.bat
