@echo off
REM Start the Digital FTE Filesystem Watcher
echo ========================================
echo Digital FTE - Filesystem Watcher
echo ========================================
echo.
echo Starting watcher...
echo Monitoring: C:\Users\Noman Traders\DigitalFTE_Monitor
echo Vault: C:\Users\Noman Traders\AI_Employee_Vault
echo.
echo Press Ctrl+C to stop the watcher
echo ========================================
echo.

cd /d "%~dp0"
call .venv\Scripts\activate.bat
python scripts/watchers/filesystem_watcher.py

pause
