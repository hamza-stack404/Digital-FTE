@echo off
REM Start Gold Tier Orchestrator
REM This will run the Gold orchestrator in this terminal window

echo ========================================
echo Starting Gold Tier Orchestrator
echo ========================================
echo.
echo This orchestrator manages:
echo - Accounting watcher
echo - Facebook watcher (if credentials configured)
echo - Instagram watcher (if credentials configured)
echo - Business Intelligence (daily briefings)
echo - Weekly audits
echo.
echo Press Ctrl+C to stop
echo ========================================
echo.

cd /d "%~dp0"
python orchestrator_gold.py

pause
