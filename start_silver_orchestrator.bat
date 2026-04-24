@echo off
REM Start Silver Tier Orchestrator
REM This will run the Silver orchestrator in this terminal window

echo ========================================
echo Starting Silver Tier Orchestrator
echo ========================================
echo.
echo This orchestrator manages:
echo - Filesystem watcher
echo - WhatsApp watcher (if enabled)
echo - LinkedIn watcher (if enabled)
echo - Email sending
echo - LinkedIn posting
echo - Approval workflow
echo.
echo Press Ctrl+C to stop
echo ========================================
echo.

cd /d "%~dp0"
python scripts\orchestrator.py

pause
