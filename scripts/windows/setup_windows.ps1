param(
    [switch]$UpgradePip = $true
)

$ErrorActionPreference = "Stop"

Write-Host "[Jarvis] Setting up Python environment..." -ForegroundColor Cyan

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python was not found in PATH. Install Python 3.11+ and re-run."
}

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}

$pythonExe = ".venv\Scripts\python.exe"

if ($UpgradePip) {
    & $pythonExe -m pip install --upgrade pip
}

& $pythonExe -m pip install -r requirements.txt

if (-not (Test-Path ".env")) {
    Copy-Item .env.example .env
    Write-Host "[Jarvis] Created .env from template. Update credentials before using email features." -ForegroundColor Yellow
}

Write-Host "[Jarvis] Setup complete." -ForegroundColor Green
Write-Host "Run CLI: .\\scripts\\windows\\start_cli.bat"
Write-Host "Run API: .\\scripts\\windows\\start_api.bat"
