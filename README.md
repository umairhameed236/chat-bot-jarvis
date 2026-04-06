# Jarvis (Windows 11 Local Assistant)

A local-first Jarvis assistant for:
- DevOps support
- AI engineering guidance
- Task management
- Motivation coaching
- Voice interaction

---

## 1) What you get

- **CLI assistant** (`python -m jarvis.main`)
- **Desktop GUI app** (`python -m jarvis.gui_app`)
- **Local web chat page** (`http://127.0.0.1:8787/`)
- **API docs** (`http://127.0.0.1:8787/docs`)
- **SQLite memory + tasks**
- **Jarvis voice profile** (SAPI via `pyttsx3`, configurable)
- **Startup daily briefing** (weather + recent tasks + motivation + health tip)
- **System control commands** (Windows): open YouTube in Chrome, open Word/start writing drafts
- **Real-time date/time/location agent**
- **Taste learning profile** (tracks recurring interests and shows in startup briefing)

---

## 2) Requirements

- Windows 11
- Python **3.11 / 3.12 / 3.13** (avoid 3.14 for now)
- Internet (first-time package install)

---

## 3) Fastest install (Windows)

From project root in PowerShell:

```powershell
.\run_jarvis_windows.bat
```

This will:
1. Create `.venv`
2. Install `requirements.txt`
3. Create `.env` from `.env.example` if missing
4. Start CLI mode

If setup fails, it now stops and shows the real error.

---

## 4) Manual run commands

### Setup only

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\windows\setup_windows.ps1
```

### Start CLI

```powershell
.\scripts\windows\start_cli.bat
```

### Start Desktop GUI

```powershell
.\scripts\windows\start_gui.bat
```

### Start API (web UI + docs)

```powershell
.\scripts\windows\start_api.bat
```

Open:
- Chat page: `http://127.0.0.1:8787/`
- Swagger docs: `http://127.0.0.1:8787/docs`

### Build Windows EXE (GUI)

```powershell
.\scripts\windows\build_gui_exe.bat
```

After build:
- EXE path: `dist\JarvisDesktop.exe`

---

## 5) Voice setup (Jarvis voice)

Jarvis uses `pyttsx3` and tries to pick a deeper English voice profile by default.

In `.env`:

```env
JARVIS_VOICE_ENABLED=true
JARVIS_VOICE_PROFILE=jarvis
```

Run with mic input enabled:

```powershell
.venv\Scripts\python.exe -m jarvis.main --voice
```

If mic input is noisy, move closer to mic and reduce background noise.

---

## 6) .env configuration

Example values:

```env
JARVIS_NAME=Jarvis
JARVIS_MODEL_PROVIDER=openai
JARVIS_MODEL_NAME=gpt-4o-mini
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=
JARVIS_VOICE_ENABLED=false
JARVIS_VOICE_PROFILE=jarvis
JARVIS_DB_PATH=jarvis.db
JARVIS_STARTUP_MUSIC_ENABLED=true
```

---

## 7) Quick usage examples

In CLI/web:

- `task add Review kubernetes alerts`
- `task list`
- `Need help with kubernetes incident response`
- `Give me an AI eval checklist for my RAG app`
- `Motivate me to finish my deployment tasks`
- `open youtube in chrome`
- `open youtube and play linkin park rock`
- `open word and start writing Weekly sprint summary`
- `open notepad`
- `open tasks`
- `what is current time and location`

---

## 8) Troubleshooting

### Error about `pydantic-core` / Rust / Cargo
Use Python **3.12** (recommended). Python 3.14 may try unsupported source builds.

### `ModuleNotFoundError: rich`
Dependency install likely failed; rerun setup script and fix first error shown.

### Voice not speaking
- Keep `JARVIS_VOICE_ENABLED=true`
- Ensure Windows audio output device is working
- Try CLI text mode first to confirm core functionality

---

## 9) Safety notes

- DevOps outputs are suggestions, not auto-executed commands
- Email agent is scaffolding (safe default)
- Review all automation before production use


## 10) OpenAI notes

- Do not duplicate `JARVIS_MODEL_NAME` in `.env` (last value wins).
- If using OpenAI, set `JARVIS_MODEL_PROVIDER=openai` and `OPENAI_API_KEY`.
