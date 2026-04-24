# Digital FTE - Quick Start Guide

**Date**: April 4, 2026
**System Status**: Ready for activation
**Completion**: 65% functional, ready for service connections

---

## What's Ready Right Now

### ✅ Fully Operational
- Bronze Tier (filesystem monitoring)
- Vault infrastructure
- Approval workflow
- Business Intelligence engine
- All code modules (19 Python files)
- Both orchestrators (Silver & Gold)

### ⏳ Needs Credentials
- Google Calendar (for Gold Tier)
- Gmail (for Silver Tier email sending)
- Facebook/Instagram (for Gold Tier social media)
- Odoo (for Gold Tier accounting)

---

## Quick Start: Run Both Tiers (5 minutes)

### Option 1: Run Without Service Connections (Test Mode)

**Step 1**: Open first terminal
```bash
# Double-click: start_gold_orchestrator.bat
# Or run manually:
cd "C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE"
python orchestrator_gold.py
```

**Step 2**: Open second terminal
```bash
# Double-click: start_silver_orchestrator.bat
# Or run manually:
cd "C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE"
python scripts\orchestrator.py
```

**What You'll See**:
- Gold: Starts accounting watcher, generates briefings (with zero data)
- Silver: Starts filesystem watcher, monitors approval workflow
- Both: Run continuously, check every 60 seconds

**To Stop**: Press Ctrl+C in each terminal

---

## Quick Start: With Service Connections (50 minutes)

### Step 1: Google Calendar Setup (15-20 min)

1. Go to https://console.cloud.google.com/
2. Create project: "Digital FTE Calendar"
3. Enable "Google Calendar API"
4. Create OAuth credentials (Desktop app)
5. Download as `google_credentials.json`
6. Place in: `C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE\`

**Test Connection**:
```bash
python setup_google_calendar.py
```

### Step 2: Gmail Setup (10 min)

1. Go to https://myaccount.google.com/apppasswords
2. Generate app password for "Mail" + "Windows Computer"
3. Copy the 16-character password
4. Copy `.env.silver.template` to `.env.silver`
5. Edit `.env.silver`:
   ```
   GMAIL_USER=your-email@gmail.com
   GMAIL_APP_PASSWORD=xxxx-xxxx-xxxx-xxxx
   ```

### Step 3: Start Both Orchestrators (5 min)

Run both startup scripts (see Option 1 above)

**What You'll See**:
- Gold: Real calendar data in tomorrow's briefing
- Silver: Can send emails when approved
- Both: Fully operational with real data

---

## What Each Tier Does

### Silver Tier (Communication & Approval)

**Purpose**: Manage outbound communication with human oversight

**Watchers**:
- Filesystem: Monitors `~/DigitalFTE_Monitor` for file changes
- WhatsApp: Monitors messages (disabled - needs session setup)
- LinkedIn: Monitors messages (disabled - needs session setup)

**Actions**:
- Email sending via Gmail SMTP
- LinkedIn posting via browser automation
- All actions require approval before execution

**Workflow**:
```
Event Detected → Needs_Action/ → Human Reviews →
Pending_Approval/ → Approved/ → Execute → Done/
```

**Check Interval**: 60 seconds

### Gold Tier (Data & Intelligence)

**Purpose**: Autonomous data collection and business intelligence

**Watchers**:
- Accounting: Monitors Odoo for financial transactions
- Facebook: Tracks posts, engagement, metrics
- Instagram: Tracks posts, engagement, metrics

**Actions**:
- Daily business briefings (auto-generated)
- Weekly audits
- KPI tracking
- Health scoring

**Output**: `Vault/Briefings/YYYY-MM-DD_Weekly_Briefing.md`

**Check Interval**: 60 seconds

---

## Current System Status

### What's Working
✓ Gold orchestrator code (runs successfully)
✓ Silver orchestrator code (runs successfully)
✓ Accounting watcher (starts, waits for Odoo)
✓ Filesystem watcher (monitors directory)
✓ Business Intelligence (generates briefings)
✓ Approval workflow (tested successfully today)
✓ Email sender module (needs credentials)
✓ LinkedIn poster module (needs session)

### What's Not Connected
✗ Google Calendar (needs OAuth credentials)
✗ Gmail (needs app password)
✗ Facebook (needs API token)
✗ Instagram (needs API token)
✗ Odoo (needs server running)
✗ WhatsApp (disabled - bot detection issues)
✗ LinkedIn watcher (disabled - needs session)

---

## Files Created Today

### Reports
- `SYSTEM_TEST_REPORT_2026-04-04.md` - Complete Gold Tier analysis
- `SILVER_TIER_ANALYSIS.md` - Complete Silver Tier analysis

### Configuration
- `.env.silver.template` - Gmail credentials template
- `setup_google_calendar.py` - Calendar setup script

### Startup Scripts
- `start_silver_orchestrator.bat` - Launch Silver Tier
- `start_gold_orchestrator.bat` - Launch Gold Tier

### This Guide
- `QUICK_START_GUIDE.md` - You are here

---

## Typical Usage Patterns

### Daily Operation (Autonomous)

**Morning**:
- Gold orchestrator generates daily briefing
- Review briefing in `Vault/Briefings/`
- Check health score and recommendations

**Throughout Day**:
- Silver monitors for new messages/files
- Creates action items in `Needs_Action/`
- You review and approve/reject

**Evening**:
- Review completed actions in `Done/`
- Check logs for any issues
- Plan next day based on briefing

### Weekly Operation

**Sunday 20:00**:
- Automated weekly review runs
- Comprehensive analysis generated

**Monday/Thursday 08:00**:
- Automated LinkedIn content generation
- Draft posts created in `Pending_Approval/`
- You review and approve for posting

---

## Monitoring & Logs

### Log Locations

**Silver Tier**:
- Main log: `~/AI_Employee_Vault/Logs/orchestrator.log`
- Email audit: `~/AI_Employee_Vault/Logs/email_audit.json`
- LinkedIn audit: `~/AI_Employee_Vault/Logs/linkedin_audit.json`
- Watcher restarts: `~/AI_Employee_Vault/Logs/watcher_restarts.log`

**Gold Tier**:
- Main log: `~/AI_Employee_Vault/Logs/orchestrator_gold.log`
- Accounting: `Logs/accounting_watcher.log`
- Weekly audit: `~/AI_Employee_Vault/Logs/weekly_audit.log`

### Check System Health

**View recent activity**:
```bash
tail -50 ~/AI_Employee_Vault/Logs/orchestrator_gold.log
```

**Check for errors**:
```bash
grep ERROR ~/AI_Employee_Vault/Logs/orchestrator_gold.log
```

**View latest briefing**:
```bash
cat Vault/Briefings/$(ls -t Vault/Briefings/ | head -1)
```

---

## Troubleshooting

### Orchestrator Won't Start

**Check**:
1. Python installed: `python --version` (should be 3.14.2)
2. Dependencies installed: `pip install -r requirements.txt`
3. Vault exists: `ls ~/AI_Employee_Vault`
4. Config exists: `ls ~/AI_Employee_Vault/Config/orchestrator_config.yaml`

**Fix**: Run from project directory

### No Data in Briefings

**Cause**: Services not connected

**Fix**: Add credentials for at least one service:
- Google Calendar (easiest)
- Facebook/Instagram
- Odoo

### Email Sending Fails

**Check**:
1. `.env.silver` file exists
2. Gmail credentials correct
3. App password (not regular password)
4. 2-Step Verification enabled on Google account

### Watcher Keeps Restarting

**Check logs**: `~/AI_Employee_Vault/Logs/watcher_restarts.log`

**Common causes**:
- Missing credentials
- Service unavailable
- Network issues

**Fix**: Check specific watcher logs for details

---

## Next Steps

### Immediate (Today)
1. ✓ Silver orchestrator ready to start
2. ✓ Gold orchestrator ready to start
3. ⏳ Add Google Calendar credentials
4. ⏳ Add Gmail credentials

### Short Term (This Week)
1. Connect Facebook/Instagram APIs
2. Set up Odoo server
3. Enable WhatsApp watcher (if needed)
4. Enable LinkedIn watcher (if needed)
5. Configure auto-start on boot

### Medium Term (Next 2 Weeks)
1. Test all workflows end-to-end
2. Tune check intervals
3. Customize briefing templates
4. Add custom business rules

### Long Term (Next Month)
1. Plan Platinum Tier (cloud deployment)
2. Add monitoring/alerting
3. Implement backup strategy
4. Scale to multiple users

---

## Support & Documentation

### Key Documents
- `README.md` - Project overview
- `CLAUDE.md` - Development guidelines
- `SYSTEM_TEST_REPORT_2026-04-04.md` - Gold Tier details
- `SILVER_TIER_ANALYSIS.md` - Silver Tier details
- `Docs/GOOGLE_CALENDAR_SETUP.md` - Calendar setup guide
- `Docs/FACEBOOK_INSTAGRAM_SETUP.md` - Social media setup

### Configuration Files
- `.env.gold` - Gold Tier credentials
- `.env.silver` - Silver Tier credentials (create from template)
- `~/AI_Employee_Vault/Config/orchestrator_config.yaml` - Silver config
- `Config/expense_categories.json` - Accounting categories
- `Config/work_zones.yaml` - Time zone settings

### Getting Help
- Check logs first (see Monitoring section)
- Review relevant documentation
- Check git history for recent changes
- Test components individually

---

## Summary

Your Digital FTE system is **65% functional** and ready for activation:

**Ready to Use**:
- Both orchestrators (just need to start them)
- Approval workflow (tested successfully)
- Business Intelligence (generates briefings)
- All infrastructure (vault, logs, folders)

**Needs Setup** (15-60 min each):
- Google Calendar (for meeting data)
- Gmail (for email sending)
- Facebook/Instagram (for social metrics)
- Odoo (for financial data)

**Time to Full Operation**:
- Test mode (no credentials): 5 minutes
- With Google Calendar: 25 minutes
- With all services: 1-2 hours
- Production setup (auto-start): 3-4 hours

**Recommended First Steps**:
1. Start both orchestrators (test mode)
2. Watch them run for 5-10 minutes
3. Add Google Calendar credentials
4. See real data in tomorrow's briefing
5. Add other services as needed

---

**You're closer than you think!** The hard work is done—now it's just configuration and activation.

---

*Guide Created: April 4, 2026, 22:35 UTC*
*System Status: Ready for launch*
