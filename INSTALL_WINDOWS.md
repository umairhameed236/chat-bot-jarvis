# Jarvis Installation Guide (Windows 11)

This guide gives exact steps to install and run Jarvis on your laptop.

## 1) Prerequisites

1. Install **Python 3.11, 3.12, or 3.13** from python.org (avoid Python 3.14 for now).
2. During install, enable **Add python.exe to PATH**.
3. Open **PowerShell** and verify:

```powershell
python --version
```

If it shows Python 3.14, install 3.12 and use that interpreter.

## 2) Download project

- Option A: clone with Git:

```powershell
git clone <your-repo-url>
cd chat-bot-jarvis
```

- Option B: download ZIP, extract, and open folder in PowerShell.

## 3) One-command setup + run (recommended)

From project root:

```powershell
.\run_jarvis_windows.bat
```

This does:
- create `.venv`
- install packages from `requirements.txt`
- create `.env` from `.env.example` (if missing)
- start the Jarvis CLI chat

## 4) Manual commands (if you want control)

```powershell
# setup only
powershell -ExecutionPolicy Bypass -File .\scripts\windows\setup_windows.ps1

# start CLI chat
.\scripts\windows\start_cli.bat

# start API server
.\scripts\windows\start_api.bat
```

API will run at: `http://127.0.0.1:8787`

## 5) Configure environment

Edit `.env` and set values you need:

- `JARVIS_NAME`
- `JARVIS_MODEL_PROVIDER`
- `JARVIS_MODEL_NAME`
- `JARVIS_VOICE_ENABLED`
- email settings (only if you plan to use email flow)

## 6) Basic usage examples

In CLI:

- `task add Review kubernetes logs`
- `task list`
- `Need help with kubernetes incident in prod`
- `Give me ai prompt strategy for RAG evaluation`
- `I need motivation to complete deployment today`

## 7) Common issues and fixes

### Python not found
- Reinstall Python and enable PATH option.
- Restart terminal and try `python --version` again.

### PowerShell execution policy error
Run script with bypass:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\windows\setup_windows.ps1
```

### Dependency install fails
- Ensure internet connection.
- Retry:

```powershell
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Voice features not working
- Voice is optional; Jarvis still works via text.
- Check microphone permissions in Windows Settings.

## 8) Optional: auto-start Jarvis on login

Use **Task Scheduler** and set action to:

```text
Program/script: C:\path\to\chat-bot-jarvis\scripts\windows\start_cli.bat
```
