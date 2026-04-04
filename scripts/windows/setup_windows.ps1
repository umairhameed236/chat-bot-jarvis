param(
    [switch]$UpgradePip = $true
)

$ErrorActionPreference = "Stop"

function Invoke-Step {
    param(
        [Parameter(Mandatory = $true)][string]$Command,
        [Parameter(Mandatory = $true)][string]$FailureMessage
    )

    Write-Host "> $Command" -ForegroundColor DarkGray
    Invoke-Expression $Command
    if ($LASTEXITCODE -ne 0) {
        throw $FailureMessage
    }
}

Write-Host "[Jarvis] Checking Python..." -ForegroundColor Cyan

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python was not found in PATH. Install Python 3.11-3.13 and re-run."
}

$pyVersionRaw = python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
if ($LASTEXITCODE -ne 0) {
    throw "Failed to read Python version from PATH."
}

$pyVersion = [version]$pyVersionRaw
if ($pyVersion.Major -ne 3 -or $pyVersion.Minor -lt 11 -or $pyVersion.Minor -gt 13) {
    throw "Detected Python $pyVersionRaw. Use Python 3.11, 3.12, or 3.13 for this project (3.14 currently breaks pydantic-core wheels)."
}

Write-Host "[Jarvis] Using Python $pyVersionRaw" -ForegroundColor Green

if (-not (Test-Path ".venv")) {
    Invoke-Step -Command "python -m venv .venv" -FailureMessage "Failed creating virtual environment (.venv)."
}

$pythonExe = ".venv\Scripts\python.exe"
if (-not (Test-Path $pythonExe)) {
    throw "Virtual environment python not found at $pythonExe"
}

if ($UpgradePip) {
    Invoke-Step -Command "& $pythonExe -m pip install --upgrade pip" -FailureMessage "Failed to upgrade pip."
}

Invoke-Step -Command "& $pythonExe -m pip install -r requirements.txt" -FailureMessage "Failed installing requirements. Fix errors above, then rerun setup."

if (-not (Test-Path ".env")) {
    Copy-Item .env.example .env
    Write-Host "[Jarvis] Created .env from template. Update credentials before using email features." -ForegroundColor Yellow
}

Write-Host "[Jarvis] Setup complete." -ForegroundColor Green
Write-Host "Run CLI: .\\scripts\\windows\\start_cli.bat"
Write-Host "Run API: .\\scripts\\windows\\start_api.bat"
