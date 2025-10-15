<#
install.ps1 - simple installer for Windows PowerShell

What it does:
- creates a virtual environment in .\venv if one doesn't exist
- upgrades pip in the venv
- installs packages from requirements.txt
- optionally installs transformers and CPU-only torch (user prompt)

Usage (PowerShell):
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; .\install.ps1
>
#>

param(
    [switch] $InstallModelDependencies
)

function Write-Info($msg) { Write-Host "[INFO] $msg" -ForegroundColor Cyan }
function Write-Warn($msg) { Write-Host "[WARN] $msg" -ForegroundColor Yellow }
function Write-ErrorMsg($msg) { Write-Host "[ERROR] $msg" -ForegroundColor Red }

try {
    $repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Definition
    Set-Location $repoRoot

    $venvPath = Join-Path $repoRoot 'venv'
    if (-not (Test-Path $venvPath)) {
        Write-Info "Creating virtual environment at $venvPath"
        python -m venv $venvPath
    } else {
        Write-Info "Virtual environment already exists at $venvPath"
    }

    $pythonExe = Join-Path $venvPath 'Scripts\python.exe'
    if (-not (Test-Path $pythonExe)) {
        Write-Warn "Couldn't find python.exe in venv. Trying 'python' from PATH."
        $pythonExe = 'python'
    }

    Write-Info "Upgrading pip in the virtual environment"
    & $pythonExe -m pip install --upgrade pip

    if (Test-Path 'requirements.txt') {
        Write-Info "Installing requirements from requirements.txt"
        & $pythonExe -m pip install -r requirements.txt
    } else {
        Write-Warn "requirements.txt not found; skipping pip install -r requirements.txt"
    }

    if ($InstallModelDependencies) {
        Write-Info "Installing optional model dependencies: transformers and CPU PyTorch"
        & $pythonExe -m pip install transformers
        & $pythonExe -m pip install --index-url https://download.pytorch.org/whl/cpu torch
    } else {
        Write-Info "To install model dependencies run: .\install.ps1 -InstallModelDependencies"
    }

    Write-Info "Installation complete. To activate the venv run: .\venv\Scripts\Activate.ps1"
} catch {
    Write-ErrorMsg "An error occurred: $_"
    exit 1
}
