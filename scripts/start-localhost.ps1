$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
Write-Host "Starting AgriSense AI on http://127.0.0.1:3000"
python scripts\dev-localhost.py
