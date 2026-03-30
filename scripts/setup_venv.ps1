$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$venvPath = Join-Path $root "..\venv"

Write-Host "Creating venv at: $venvPath"

if (Test-Path $venvPath) {
  Write-Host "venv already exists; deleting for a clean setup..."
  Remove-Item -Recurse -Force $venvPath
}

python -m venv $venvPath

Write-Host "Upgrading pip..."
& (Join-Path $venvPath "Scripts\python.exe") -m pip install --upgrade pip

Write-Host "Done."
