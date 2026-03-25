@echo off
REM SEMMI OS Runner - SEM- Command
REM Usage: SEM- filename.sem

setlocal enabledelayedexpansion

if "%~1"=="" (
    echo Usage: SEM- ^<filename.sem^>
    echo.
    echo Example: SEM- MyOS.sem
    exit /b 1
)

REM Check if file exists
if not exist "%~1" (
    echo Error: File not found: %~1
    exit /b 1
)

REM Check if it's a .sem file
if not "%~x1"==".sem" (
    echo Error: File must have .sem extension
    exit /b 1
)

REM Get the directory where this script is located
set SEMMI_DIR=%~dp0

REM Run the OS
python "%SEMMI_DIR%semmi.py" run "%~1"
