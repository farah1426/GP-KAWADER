@echo off
title Kawader - CV Parsing API

REM Run this file from the GP-KAWADER project root.
cd /d "%~dp0"

echo ==========================================
echo        Starting Kawader CV Parsing API
echo ==========================================
echo.

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Python virtual environment was not found.
    echo Expected: %CD%\.venv\Scripts\python.exe
    echo.
    echo Make sure this BAT file is saved in the GP-KAWADER project root.
    pause
    exit /b 1
)

if not exist "ai" (
    echo ERROR: The "ai" folder was not found.
    echo Make sure this BAT file is saved in the GP-KAWADER project root.
    pause
    exit /b 1
)

set "CV_UPLOADS_DIR=%CD%\uploads\cvs"

if not exist "%CV_UPLOADS_DIR%" (
    mkdir "%CV_UPLOADS_DIR%"
)

echo Project: %CD%
echo CV uploads: %CV_UPLOADS_DIR%
echo API address: http://127.0.0.1:8001
echo API docs: http://127.0.0.1:8001/docs
echo.
echo Keep this window open while using CV Parsing.
echo Press CTRL+C to stop the API.
echo.

".venv\Scripts\python.exe" -m uvicorn api:app --app-dir ai --host 127.0.0.1 --port 8001 --reload

echo.
echo The API process has stopped.
pause
