@echo off
REM Test the Filesystem Watcher
echo Testing Digital FTE Filesystem Watcher...
echo.
echo This script will:
echo 1. Create a test file in the monitored directory
echo 2. Wait for the watcher to process it
echo 3. Verify a markdown file appears in the Inbox
echo.

cd /d "%~dp0"
call .venv\Scripts\activate.bat
python scripts/watchers/test_watcher.py

echo.
echo Test complete. Press any key to exit...
pause >nul
