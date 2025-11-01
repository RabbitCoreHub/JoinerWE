@echo off
echo Cleaning up the project...

:: Remove Python cache files
rmdir /s /q __pycache__ 2>nul

:: Remove virtual environment
rmdir /s /q venv 2>nul

:: Remove log files
del *.log 2>nul

echo Project has been cleaned up.
pause
