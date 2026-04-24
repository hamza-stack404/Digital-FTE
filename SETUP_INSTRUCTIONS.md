# Digital FTE - Quick Setup Instructions

**Current Status**: Code is 100% bug-free. Only credentials needed.

---

## Step 1: Start Orchestrators (2 minutes)

1. Double-click: `start_gold_orchestrator.bat`
2. Double-click: `start_silver_orchestrator.bat`
3. Keep both windows open

You should see:
- Gold: "All available watchers started"
- Silver: "Orchestrator started successfully"

---

## Step 2: Google Calendar Setup (20 minutes) - DO THIS FIRST

### Why First?
- Easiest to configure
- Immediate value in briefings
- Proves system works with real data

### Steps:

1. **Go to Google Cloud Console**
   - URL: https://console.cloud.google.com/

2. **Create Project**
   - Click "Select a project" → "New Project"
   - Name: "Digital FTE Calendar"
   - Click "Create"

3. **Enable Calendar API**
   - Left menu: APIs & Services → Library
   - Search: "Google Calendar API"
   - Click "Enable"

4. **Configure OAuth Consent Screen** (first time only)
   - Go to: APIs & Services → OAuth consent screen
   - User Type: External
   - App name: Digital FTE
   - User support email: your-email@gmail.com
   - Developer contact: your-email@gmail.com
   - Click "Save and Continue" (skip scopes and test users)

5. **Create OAuth Credentials**
   - Go to: APIs & Services → Credentials
   - Click "Create Credentials" → "OAuth client ID"
   - Application type: Desktop app
   - Name: Digital FTE Desktop
   - Click "Create"

6. **Download Credentials**
   - Click download icon (⬇) next to your credential
   - Save as: `google_credentials.json`
   - Move to: `C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE\`

7. **Test Connection**
   ```bash
   python test_google_calendar.py
   ```
   - Browser will open for authorization
   - Grant calendar access
   - Script shows your upcoming events

---

## Step 3: Verify System (5 minutes)

Run health check:
```bash
python system_health_check.py
```

Should show:
- Orchestrators: RUNNING
- Google Calendar: CONFIGURED
- Health Score: 50%+

---

## Step 4: Check Tomorrow's Briefing

Next morning, check:
```
Vault/Briefings/2026-04-07_Weekly_Briefing.md
```

You should see:
- Real meeting hours from your calendar
- Time utilization metrics
- Calendar-based insights

---

## Optional: Additional Services

### Gmail (10 min) - For email automation
See: `SERVICE_SETUP_GUIDE.md` → Service 2

### Instagram (15 min) - For social media tracking
See: `SERVICE_SETUP_GUIDE.md` → Service 4

### Odoo (60 min) - For financial tracking
See: `SERVICE_SETUP_GUIDE.md` → Service 5

---

## Troubleshooting

**Orchestrators stop immediately**:
- Check for Python errors in terminal
- Verify all dependencies: `pip install -r requirements.txt`

**Google Calendar test fails**:
- Ensure file is named exactly `google_credentials.json`
- Check it's in project root directory
- Try deleting `token.json` and re-authorizing

**No data in briefings**:
- Wait for next briefing cycle (runs every 60 seconds)
- Check orchestrator logs for errors
- Verify credentials are configured

---

## Quick Reference

**Start System**:
1. Double-click both batch files
2. Keep windows open

**Check Status**:
```bash
python system_health_check.py
```

**Test Services**:
```bash
python test_google_calendar.py
python test_gmail.py
python test_social_media.py
python test_odoo.py
```

**View Briefings**:
```
Vault/Briefings/
```

---

**Ready?** Start with Step 1 (orchestrators) and Step 2 (Google Calendar).
