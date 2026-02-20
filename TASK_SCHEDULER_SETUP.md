# Windows Task Scheduler Setup Guide

**Version**: 1.0.0
**Date**: 2026-02-20
**Purpose**: Configure Digital FTE Orchestrator to run automatically on Windows startup

---

## Overview

This guide will help you configure Windows Task Scheduler to automatically start the Digital FTE Orchestrator when Windows boots up. The orchestrator will run in the background without showing a console window.

---

## Prerequisites

- ✅ Windows 10 or later
- ✅ Administrator access (for Task Scheduler)
- ✅ Digital FTE project at: `C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE`
- ✅ Python installed and in PATH
- ✅ All dependencies installed

---

## Files Created

1. **start_orchestrator.bat**
   - Batch script that starts the orchestrator
   - Logs output to dated log file
   - Located in project root

2. **start_orchestrator_hidden.vbs**
   - VBScript that launches the batch file without console window
   - Runs silently in background
   - Located in project root

---

## Setup Instructions

### Method 1: Using Task Scheduler GUI (Recommended)

**Step 1: Open Task Scheduler**
1. Press `Win + R` to open Run dialog
2. Type `taskschd.msc` and press Enter
3. Task Scheduler window opens

**Step 2: Create New Task**
1. In the right panel, click **"Create Task..."** (NOT "Create Basic Task")
2. A new window opens with multiple tabs

**Step 3: General Tab**
1. **Name**: `Digital FTE Orchestrator`
2. **Description**: `Automatically starts the Digital FTE orchestrator on system startup`
3. **Security options**:
   - Select: "Run whether user is logged on or not"
   - Check: "Run with highest privileges"
   - Check: "Hidden" (optional - hides from task list)
4. **Configure for**: Windows 10

**Step 4: Triggers Tab**
1. Click **"New..."** button
2. **Begin the task**: Select "At startup"
3. **Advanced settings**:
   - Check: "Enabled"
   - Delay task for: 30 seconds (gives Windows time to fully boot)
4. Click **"OK"**

**Step 5: Actions Tab**
1. Click **"New..."** button
2. **Action**: Start a program
3. **Program/script**: Browse and select:
   ```
   C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE\start_orchestrator_hidden.vbs
   ```
4. **Start in (optional)**: Leave blank (script handles this)
5. Click **"OK"**

**Step 6: Conditions Tab**
1. **Power**:
   - Uncheck: "Start the task only if the computer is on AC power"
   - Uncheck: "Stop if the computer switches to battery power"
   - (This ensures it runs on laptops)
2. **Network**:
   - Leave default settings

**Step 7: Settings Tab**
1. **General**:
   - Check: "Allow task to be run on demand"
   - Check: "Run task as soon as possible after a scheduled start is missed"
   - Uncheck: "Stop the task if it runs longer than" (orchestrator runs continuously)
2. **If the task is already running**:
   - Select: "Do not start a new instance"
3. Click **"OK"**

**Step 8: Save and Test**
1. Click **"OK"** to save the task
2. You may be prompted for your Windows password - enter it
3. The task now appears in the Task Scheduler Library

**Step 9: Test the Task**
1. Right-click the task: **"Digital FTE Orchestrator"**
2. Select **"Run"**
3. Check if orchestrator started:
   - Open Task Manager (Ctrl+Shift+Esc)
   - Look for `python.exe` process
   - Check log file: `~/AI_Employee_Vault/Logs/orchestrator_YYYYMMDD.log`

---

### Method 2: Using PowerShell (Advanced)

**Run as Administrator**:

```powershell
# Create scheduled task
$action = New-ScheduledTaskAction -Execute "wscript.exe" -Argument '"C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE\start_orchestrator_hidden.vbs"'

$trigger = New-ScheduledTaskTrigger -AtStartup -RandomDelay (New-TimeSpan -Seconds 30)

$principal = New-ScheduledTaskPrincipal -UserId "$env:USERNAME" -LogonType S4U -RunLevel Highest

$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -DontStopOnIdleEnd -ExecutionTimeLimit (New-TimeSpan -Days 365)

Register-ScheduledTask -TaskName "Digital FTE Orchestrator" -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Description "Automatically starts the Digital FTE orchestrator on system startup"
```

---

## Verification

### Check if Task is Running

**Method 1: Task Manager**
1. Press `Ctrl + Shift + Esc`
2. Go to "Details" tab
3. Look for `python.exe` process
4. Check command line includes `orchestrator.py`

**Method 2: Check Logs**
1. Navigate to: `~/AI_Employee_Vault/Logs/`
2. Open latest `orchestrator_YYYYMMDD.log`
3. Should see startup messages

**Method 3: Check Dashboard**
1. Open: `~/AI_Employee_Vault/Dashboard.md`
2. Check "Last Updated" timestamp
3. Should be recent (within 5 minutes)

**Method 4: Check Process List**
```bash
ps aux | grep orchestrator
```

---

## Troubleshooting

### Task Doesn't Start

**Problem**: Task shows in Task Scheduler but doesn't run

**Solutions**:
1. Check "Last Run Result" in Task Scheduler
   - 0x0 = Success
   - Other codes = Error (Google the code)
2. Verify file paths are correct
3. Run `start_orchestrator.bat` manually to test
4. Check Windows Event Viewer for errors

### Console Window Appears

**Problem**: Console window shows when task runs

**Solution**:
- Make sure you're using `start_orchestrator_hidden.vbs` (NOT the .bat file)
- Check Task Scheduler action points to the .vbs file

### Orchestrator Stops After a While

**Problem**: Orchestrator runs but stops after some time

**Solutions**:
1. Check Settings tab in Task Scheduler
2. Uncheck "Stop the task if it runs longer than"
3. Check orchestrator logs for errors
4. Verify watchers aren't exceeding max restart limits

### Python Not Found

**Problem**: Task fails with "python not found" error

**Solutions**:
1. Add Python to system PATH
2. Or use full path in start_orchestrator.bat:
   ```batch
   "C:\Users\Noman Traders\AppData\Local\Programs\Python\Python314\python.exe" scripts\orchestrator.py
   ```

### Permission Denied

**Problem**: Task fails with permission errors

**Solutions**:
1. Run Task Scheduler as Administrator
2. Check "Run with highest privileges" in General tab
3. Verify file permissions on project directory

---

## Manual Start/Stop

### Start Orchestrator Manually

**Option 1: Double-click**
- Double-click `start_orchestrator_hidden.vbs`
- Runs silently in background

**Option 2: Task Scheduler**
- Open Task Scheduler
- Right-click task → "Run"

**Option 3: Command Line**
```bash
cd "/c/Users/Noman Traders/OneDrive/Desktop/Digital FTE"
python scripts/orchestrator.py
```

### Stop Orchestrator

**Option 1: Task Manager**
1. Open Task Manager (Ctrl+Shift+Esc)
2. Find `python.exe` process running orchestrator
3. Right-click → "End Task"

**Option 2: Command Line**
```bash
ps aux | grep orchestrator | grep -v grep | awk '{print $2}' | xargs kill
```

**Option 3: Task Scheduler**
- Right-click task → "End"

---

## Maintenance

### View Logs

**Orchestrator Logs**:
```
~/AI_Employee_Vault/Logs/orchestrator_YYYYMMDD.log
```

**Watcher Restart Logs**:
```
~/AI_Employee_Vault/Logs/watcher_restarts.log
```

**Email Audit Logs**:
```
~/AI_Employee_Vault/Logs/email_audit.json
```

### Update Task

1. Open Task Scheduler
2. Find "Digital FTE Orchestrator"
3. Right-click → "Properties"
4. Modify settings as needed
5. Click "OK" to save

### Disable Task (Temporarily)

1. Open Task Scheduler
2. Right-click task → "Disable"
3. To re-enable: Right-click → "Enable"

### Delete Task

1. Open Task Scheduler
2. Right-click task → "Delete"
3. Confirm deletion

---

## Best Practices

1. **Monitor Logs Regularly**
   - Check orchestrator logs weekly
   - Look for errors or warnings
   - Verify watchers are running

2. **Check Dashboard Daily**
   - Open Dashboard.md
   - Review folder counts
   - Check watcher status

3. **Review CLAUDE_TASKS_PENDING.md**
   - Process pending tasks promptly
   - Keep Needs_Action folder clear

4. **Backup Configuration**
   - Backup `~/AI_Employee_Vault/Config/` regularly
   - Keep copy of orchestrator_config.yaml

5. **Update Dependencies**
   - Keep Python packages updated
   - Test after updates

---

## Security Considerations

1. **Credentials**
   - Never commit `.env.silver` to git
   - Use app passwords, not main passwords
   - Rotate passwords periodically

2. **Permissions**
   - Task runs with your user privileges
   - Vault folder should be user-only access
   - Session files stored outside vault

3. **Logging**
   - Logs may contain sensitive info
   - Review log retention policy
   - Clean old logs periodically

---

## Advanced Configuration

### Run on User Login (Instead of Startup)

**Trigger**: Change from "At startup" to "At log on"

**Benefit**: Only runs when you're logged in

**Use Case**: Laptop that multiple people use

### Run Multiple Instances

**Not Recommended**: Orchestrator designed for single instance

**If Needed**: Modify orchestrator to use different config files

### Custom Schedule

**Example**: Run only during business hours

**Trigger**: Use "On a schedule" instead of "At startup"

**Schedule**: Daily, 9 AM - 5 PM

---

## Uninstall

To completely remove the scheduled task:

1. Open Task Scheduler
2. Find "Digital FTE Orchestrator"
3. Right-click → "Delete"
4. Confirm deletion
5. Delete startup scripts (optional):
   - `start_orchestrator.bat`
   - `start_orchestrator_hidden.vbs`

---

## Support

**Check Logs First**:
- `~/AI_Employee_Vault/Logs/orchestrator_YYYYMMDD.log`

**Common Issues**:
- See Troubleshooting section above

**Documentation**:
- STAGE5_COMPLETION_REPORT.md (Email integration)
- STAGE6_COMPLETION_REPORT.md (Dashboard/task summaries)
- E2E_TESTING_REPORT.md (Test results)

---

## Summary

✅ **Task Scheduler configured** → Orchestrator runs automatically on startup
✅ **Hidden execution** → No console window
✅ **Automatic logging** → All output captured
✅ **Reliable startup** → Runs even if missed
✅ **Easy management** → Start/stop via Task Scheduler

**Next Steps**:
1. Test the scheduled task
2. Verify orchestrator starts on reboot
3. Monitor logs for first 24 hours
4. Set up user sessions (WhatsApp, LinkedIn, Gmail)

---

**Created By**: Claude Sonnet 4.6
**Date**: 2026-02-20
**Version**: 1.0.0
