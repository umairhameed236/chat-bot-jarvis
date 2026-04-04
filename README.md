# Jarvis (Windows 11 AI + DevOps Personal Copilot)

Jarvis is a modular Python assistant designed to run locally on Windows 11 and act as a **voice-enabled chatbot agent** for:

- DevOps task assistance (incident playbooks, shell command generation, runbook drafting)
- AI engineering tasks (prompting, model selection guidance, evaluation checklists)
- Personal growth and motivation coaching
- Task management and prioritization
- Email workflow automation hooks
- Self-improvement through editable agent modules

> ⚠️ Important: This project gives you a full, extensible framework with real integrations and safe defaults. For full autonomous control over your Windows machine, email account, and infrastructure, you must add your own API keys, OAuth credentials, and explicit permission boundaries.

## Features

- **Multi-agent orchestration** with a single Jarvis controller
- **Voice output** (text-to-speech) and optional voice input (speech recognition)
- **Chat memory** stored in SQLite
- **Task management** agent with persistent tasks
- **Email agent** scaffolding (IMAP/SMTP ready, currently safe stub)
- **Self-improvement agent** to generate patch proposals you can apply manually
- **FastAPI service** for local and remote control
- **CLI mode** for immediate use

## Project layout

- `jarvis/main.py` - CLI entrypoint
- `jarvis/api.py` - FastAPI server
- `jarvis/orchestrator.py` - routes requests to specialized agents
- `jarvis/agents/` - agent modules
- `jarvis/services/` - speech, storage, and model client helpers
- `jarvis/config.py` - environment/config loading

## Quick start

### 1) Create environment

```bash
python -m venv .venv
source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2) Configure `.env`

Copy `.env.example` to `.env` and fill values:

```bash
cp .env.example .env
```

### 3) Run CLI Jarvis

```bash
python -m jarvis.main
```

### 4) Run API server

```bash
uvicorn jarvis.api:app --reload --port 8787
```


## Ready-to-run files for your laptop (Windows 11)

Use these files directly after cloning/downloading the repo:

- `run_jarvis_windows.bat` -> one-click setup + start Jarvis CLI
- `scripts/windows/setup_windows.ps1` -> creates venv, installs deps, creates `.env`
- `scripts/windows/start_cli.bat` -> starts chat assistant in terminal
- `scripts/windows/start_api.bat` -> starts FastAPI server at `http://127.0.0.1:8787`

Quickest path:

```powershell
# In PowerShell from project folder
.\run_jarvis_windows.bat
```

## Windows 11 setup notes

- Install Python 3.11+
- Optional: install `ffmpeg` for better speech stack compatibility
- For startup-on-boot, create a Task Scheduler job to run:

```powershell
python -m jarvis.main --voice
```

## Safety and permissions model

Jarvis is intentionally conservative:

- It does **not** execute arbitrary shell commands automatically.
- DevOps agent outputs suggested commands and runbooks.
- Email agent is a controlled interface; enable write actions only when ready.
- Self-editing returns patches and recommendations, so you can review before applying.

## Next upgrades you can add

- OAuth for Gmail/Outlook with token vault
- Calendar/Slack/Jira integrations
- Kubernetes and cloud account read-only diagnostics
- Local UI dashboard (Streamlit / Next.js)
- Policy engine with role-based approvals
