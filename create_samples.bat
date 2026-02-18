@echo off
REM Create sample test files for the watcher
echo Creating sample test files...
echo.

cd /d "%~dp0"
call .venv\Scripts\activate.bat
python scripts/watchers/create_samples.py

echo.
echo Sample files created. The watcher should detect them if it's running.
echo Check the Inbox folder in Obsidian to see the processed files.
echo.
echo Press any key to exit...
pause >nul
