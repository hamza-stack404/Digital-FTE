@echo off
REM Create Sample Files for Testing
echo ========================================
echo Digital FTE - Create Sample Files
echo ========================================
echo.
echo Creating sample files in monitored directory...
echo.

set MONITOR_DIR=C:\Users\Noman Traders\DigitalFTE_Monitor

echo Creating sample_email.txt...
echo From: boss@company.com> "%MONITOR_DIR%\sample_email.txt"
echo Subject: URGENT: Client Meeting Tomorrow>> "%MONITOR_DIR%\sample_email.txt"
echo.>> "%MONITOR_DIR%\sample_email.txt"
echo Please prepare the presentation for tomorrow's client meeting.>> "%MONITOR_DIR%\sample_email.txt"
echo Deadline: Tomorrow 9 AM>> "%MONITOR_DIR%\sample_email.txt"

echo Creating meeting_notes.txt...
echo Meeting Notes - Weekly Standup> "%MONITOR_DIR%\meeting_notes.txt"
echo Date: 2026-02-18>> "%MONITOR_DIR%\meeting_notes.txt"
echo.>> "%MONITOR_DIR%\meeting_notes.txt"
echo Action Items:>> "%MONITOR_DIR%\meeting_notes.txt"
echo - Review project timeline>> "%MONITOR_DIR%\meeting_notes.txt"
echo - Update documentation>> "%MONITOR_DIR%\meeting_notes.txt"
echo - Schedule follow-up meeting>> "%MONITOR_DIR%\meeting_notes.txt"

echo Creating invoice_2026.txt...
echo INVOICE #2026-001> "%MONITOR_DIR%\invoice_2026.txt"
echo Date: 2026-02-18>> "%MONITOR_DIR%\invoice_2026.txt"
echo.>> "%MONITOR_DIR%\invoice_2026.txt"
echo Amount Due: $5,000>> "%MONITOR_DIR%\invoice_2026.txt"
echo Payment Terms: Net 30>> "%MONITOR_DIR%\invoice_2026.txt"
echo.>> "%MONITOR_DIR%\invoice_2026.txt"
echo Please review and approve for payment.>> "%MONITOR_DIR%\invoice_2026.txt"

echo Creating newsletter.txt...
echo Subject: Weekly Tech Digest> "%MONITOR_DIR%\newsletter.txt"
echo From: newsletter@techdigest.com>> "%MONITOR_DIR%\newsletter.txt"
echo.>> "%MONITOR_DIR%\newsletter.txt"
echo FYI - This week in technology:>> "%MONITOR_DIR%\newsletter.txt"
echo - New AI developments>> "%MONITOR_DIR%\newsletter.txt"
echo - Industry trends>> "%MONITOR_DIR%\newsletter.txt"
echo.>> "%MONITOR_DIR%\newsletter.txt"
echo No action needed - informational only.>> "%MONITOR_DIR%\newsletter.txt"

echo.
echo ========================================
echo Created 4 sample files successfully!
echo ========================================
echo.
echo Files created in: %MONITOR_DIR%
echo.
echo If the watcher is running, these files should be
echo detected and processed automatically.
echo.
pause
