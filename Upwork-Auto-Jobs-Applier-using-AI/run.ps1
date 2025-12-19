# PowerShell script to run main.py with the virtual environment
# Usage: .\run.ps1

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$venvPython = Join-Path $scriptPath "venv\Scripts\python.exe"

if (Test-Path $venvPython) {
    Write-Host "Running main.py with virtual environment Python..." -ForegroundColor Green
    & $venvPython main.py
} else {
    Write-Host "Error: Virtual environment not found at $venvPython" -ForegroundColor Red
    Write-Host "Please make sure you have activated the virtual environment or installed dependencies." -ForegroundColor Yellow
    exit 1
}

