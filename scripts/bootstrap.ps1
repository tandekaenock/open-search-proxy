$ErrorActionPreference = "Stop"

py -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -e .

Write-Host ""
Write-Host "Open Search is ready."
Write-Host "Activate it with: .venv\Scripts\Activate.ps1"
