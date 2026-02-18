@echo off
REM Start the Filesystem Watcher
echo Starting Digital FTE Filesystem Watcher...
echo.
echo Monitored Directory: C:\Users\Noman Traders\DigitalFTE_Monitor
echo Vault Directory: C:\Users\Noman Traders\AI_Employee_Vault
echo.
echo Press Ctrl+C to stop the watcher
echo.

cd /d "%~dp0"
call .venv\Scripts\activate.bat
python scripts/watchers/filesystem_watcher.py
