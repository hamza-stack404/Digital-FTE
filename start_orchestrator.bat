@echo off
REM Digital FTE Orchestrator Startup Script
REM Version: 1.0.0
REM Created: 2026-02-20

echo ========================================
echo Digital FTE Orchestrator
echo Starting...
echo ========================================

REM Change to project directory
cd /d "%USERPROFILE%\OneDrive\Desktop\Digital FTE"

REM Set log file with timestamp
set LOGFILE=%USERPROFILE%\AI_Employee_Vault\Logs\orchestrator_%date:~-4,4%%date:~-10,2%%date:~-7,2%.log

REM Start orchestrator
echo Starting orchestrator at %date% %time%
echo Log file: %LOGFILE%
echo.

python scripts\orchestrator.py >> "%LOGFILE%" 2>&1

REM If orchestrator exits, log it
echo.
echo Orchestrator stopped at %date% %time%
echo Check log file for details: %LOGFILE%
pause
