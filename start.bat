@echo off
setlocal enabledelayedexpansion

echo Creating Python virtual environment...
python -m venv venv

if %ERRORLEVEL% NEQ 0 (
    echo Failed to create virtual environment. Please make sure Python is installed and in PATH.
    pause
    exit /b 1
)

echo Installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo Starting Roblox Auto Joiner...
start "" http://localhost:5000
start "" "%SystemRoot%\explorer.exe" "http://localhost:5000"
python main.py

if %ERRORLEVEL% NEQ 0 (
    echo Failed to start the application.
    pause
)

pause
