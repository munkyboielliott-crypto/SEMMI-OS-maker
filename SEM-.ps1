# SEMMI OS Runner - SEM- Command for PowerShell
# Usage: SEM- filename.sem

param(
    [Parameter(Mandatory=$false, Position=0)]
    [string]$SemFile
)

if ([string]::IsNullOrEmpty($SemFile)) {
    Write-Host "Usage: SEM- <filename.sem>" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Example: SEM- MyOS.sem" -ForegroundColor Cyan
    exit 1
}

# Check if file exists
if (-not (Test-Path $SemFile)) {
    Write-Host "Error: File not found: $SemFile" -ForegroundColor Red
    exit 1
}

# Check if it's a .sem file
if (-not $SemFile.EndsWith('.sem')) {
    Write-Host "Error: File must have .sem extension" -ForegroundColor Red
    exit 1
}

# Get the directory where SEMMI is located
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Run the OS
Write-Host "🚀 Starting SEMMI OS: $SemFile" -ForegroundColor Green
python "$ScriptDir\semmi.py" run $SemFile
