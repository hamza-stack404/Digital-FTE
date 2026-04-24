# Service Setup Guide - Complete Reference

**Date**: April 6, 2026
**Purpose**: Step-by-step guide to configure all Digital FTE services
**Status**: Both orchestrators running, awaiting service credentials

---

## Quick Reference

| Service | Priority | Time | Test Script | Status |
|---------|----------|------|-------------|--------|
| Google Calendar | HIGH | 20 min | test_google_calendar.py | ⏳ Pending |
| Gmail SMTP | HIGH | 10 min | test_gmail.py | ⏳ Pending |
| Facebook API | MEDIUM | 15 min | test_social_media.py | ⏳ Pending |
| Instagram API | MEDIUM | 15 min | test_social_media.py | ⏳ Pending |
| Odoo ERP | LOW | 60 min | test_odoo.py | ⏳ Pending |

**Total Time**: 2 hours for all services

---

## Service 1: Google Calendar (RECOMMENDED FIRST)

### Why First?
- Easiest to set up
- Immediate value (meeting data in briefings)
- No ongoing maintenance
- Proves system works with real data

### Setup Steps

**1. Go to Google Cloud Console**
```
URL: https://console.cloud.google.com/
```

**2. Create Project**
- Click "Select a project" dropdown
- Click "New Project"
- Name: "Digital FTE Calendar"
- Click "Create"
- Wait for project creation (30 seconds)

**3. Enable Calendar API**
- Left menu: APIs & Services → Library
- Search: "Google Calendar API"
- Click on it
- Click "Enable"
- Wait for activation (10 seconds)

**4. Configure OAuth Consent Screen** (if first time)
- Go to: APIs & Services → OAuth consent screen
- User Type: External
- Click "Create"
- Fill in:
  * App name: Digital FTE
  * User support email: your-email@gmail.com
  * Developer contact: your-email@gmail.com
- Click "Save and Continue"
- Scopes: Skip (click "Save and Continue")
- Test users: Skip (click "Save and Continue")
- Click "Back to Dashboard"

**5. Create OAuth Credentials**
- Go to: APIs & Services → Credentials
- Click "Create Credentials" → "OAuth client ID"
- Application type: Desktop app
- Name: Digital FTE Desktop
- Click "Create"
- Click "OK" on the popup

**6. Download Credentials**
- Find your credential in the list
- Click the download icon (⬇) on the right
- Save the JSON file
- Rename to: `google_credentials.json`

**7. Place File**
```
Location: C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE\google_credentials.json
```

**8. Test Connection**
```bash
python test_google_calendar.py
```

**Expected Result**:
- Browser opens for authorization
- You grant calendar access
- Script shows your upcoming events
- Token saved for future use

---

## Service 2: Gmail SMTP

### Why Important?
- Enables Silver Tier email automation
- Required for approval notifications
- Simple to set up

### Setup Steps

**1. Enable 2-Step Verification** (if not already)
```
URL: https://myaccount.google.com/security
```
- Find "2-Step Verification"
- Click "Get Started"
- Follow prompts to enable

**2. Generate App Password**
```
URL: https://myaccount.google.com/apppasswords
```
- Select app: "Mail"
- Select device: "Windows Computer"
- Click "Generate"
- Copy the 16-character password (format: xxxx xxxx xxxx xxxx)
- **IMPORTANT**: Save this password - you can't see it again

**3. Create .env.silver File**
```bash
# Copy template
cp .env.silver.template .env.silver
```

**4. Edit .env.silver**
```
GMAIL_USER=your-email@gmail.com
GMAIL_APP_PASSWORD=xxxx-xxxx-xxxx-xxxx
```

**5. Test Connection**
```bash
python test_gmail.py
```

**Expected Result**:
- Connection successful
- Authentication passes
- Option to send test email

---

## Service 3: Facebook API

### Why Useful?
- Track post engagement
- Monitor follower growth
- Analyze content performance

### Setup Steps

**1. Go to Facebook Developers**
```
URL: https://developers.facebook.com/
```

**2. Create App** (if you don't have one)
- Click "My Apps" → "Create App"
- Use case: "Other"
- App type: "Business"
- App name: "Digital FTE"
- Click "Create App"

**3. Get Access Token**
- Go to: Tools → Graph API Explorer
- Select your app
- Add permissions:
  * pages_read_engagement
  * pages_manage_posts
  * pages_read_user_content
- Click "Generate Access Token"
- Grant permissions
- Copy the token

**4. Get Long-Lived Token** (optional but recommended)
```
URL: https://developers.facebook.com/tools/debug/accesstoken/
```
- Paste your token
- Click "Extend Access Token"
- Copy the new long-lived token

**5. Add to .env.gold**
```
FACEBOOK_ACCESS_TOKEN=your-long-token-here
```

**6. Test Connection**
```bash
python test_social_media.py
```

---

## Service 4: Instagram API

### Why Useful?
- Track Instagram engagement
- Monitor story views
- Analyze post performance

### Setup Steps

**1. Connect Instagram to Facebook**
- Your Instagram must be a Business or Creator account
- Connect it to your Facebook Page

**2. Use Same Facebook App**
- Go to: https://developers.facebook.com/
- Select your app
- Add Instagram Basic Display or Instagram Graph API

**3. Get Access Token**
- Similar process to Facebook
- Use Graph API Explorer
- Select Instagram account
- Generate token with permissions:
  * instagram_basic
  * instagram_manage_insights

**4. Add to .env.gold**
```
INSTAGRAM_ACCESS_TOKEN=your-token-here
```

**5. Test Connection**
```bash
python test_social_media.py
```

---

## Service 5: Odoo ERP

### Why Useful?
- Track revenue and expenses
- Monitor invoices
- Calculate profit margins
- Financial reporting

### Setup Steps

**1. Install Odoo** (if not already)

**Option A: Docker** (Easiest)
```bash
docker run -d -e POSTGRES_USER=odoo -e POSTGRES_PASSWORD=odoo -e POSTGRES_DB=postgres --name db postgres:13
docker run -p 8069:8069 --name odoo --link db:db -t odoo
```

**Option B: Local Install**
- Download from: https://www.odoo.com/page/download
- Follow installation wizard
- Default port: 8069

**2. Create Database**
- Go to: http://localhost:8069
- Create new database
- Database name: "digitalfte"
- Email: your-email@example.com
- Password: (choose strong password)
- Demo data: Optional

**3. Install Accounting Module**
- Go to: Apps
- Search: "Accounting"
- Click "Install"
- Wait for installation

**4. Verify Credentials in .env.gold**
```
ODOO_URL=http://localhost:8069
ODOO_DB=digitalfte
ODOO_USERNAME=your-email@example.com
ODOO_PASSWORD=your-password
```

**5. Test Connection**
```bash
python test_odoo.py
```

---

## Testing & Validation

### Test Individual Services
```bash
# Test each service separately
python test_google_calendar.py
python test_gmail.py
python test_social_media.py
python test_odoo.py
```

### Test All Services
```bash
# Run comprehensive test
python test_all_services.py
```

### Check System Health
```bash
# Complete system validation
python system_health_check.py
```

---

## Troubleshooting

### Google Calendar Issues

**Problem**: "Credentials file not found"
- **Solution**: Ensure file is named exactly `google_credentials.json`
- **Location**: Project root directory

**Problem**: "Access denied" during OAuth
- **Solution**: Add your email as test user in OAuth consent screen

**Problem**: "API not enabled"
- **Solution**: Go to APIs & Services → Library → Enable Calendar API

### Gmail Issues

**Problem**: "Authentication failed"
- **Solution**: Use app password, not regular password
- **Solution**: Ensure 2-Step Verification is enabled

**Problem**: "Connection refused"
- **Solution**: Check firewall settings
- **Solution**: Verify smtp.gmail.com:587 is accessible

### Facebook/Instagram Issues

**Problem**: "Invalid token"
- **Solution**: Generate new token
- **Solution**: Ensure all required permissions granted

**Problem**: "Token expired"
- **Solution**: Use long-lived token (60 days)
- **Solution**: Implement token refresh (advanced)

### Odoo Issues

**Problem**: "Connection refused"
- **Solution**: Start Odoo server
- **Solution**: Verify URL is correct (http://localhost:8069)

**Problem**: "Authentication failed"
- **Solution**: Check username/password
- **Solution**: Verify database name is correct

**Problem**: "Database not found"
- **Solution**: Create database through Odoo web interface

---

## What Happens After Setup

### Immediate Effects

**Google Calendar Connected**:
- Next briefing shows real meeting hours
- Time utilization calculated
- Calendar metrics appear

**Gmail Connected**:
- Email actions can be executed
- Approval notifications sent
- Automated responses work

**Social Media Connected**:
- Post engagement tracked
- Follower growth monitored
- Content performance analyzed

**Odoo Connected**:
- Revenue/expenses tracked
- Invoice status monitored
- Profit margins calculated

### Daily Operation

**Morning** (Automatic):
- Gold orchestrator generates briefing
- All connected services queried
- Metrics calculated and reported

**Throughout Day** (Automatic):
- Watchers monitor for changes
- Action items created as needed
- Approval workflow processes items

**Evening** (Manual):
- Review daily briefing
- Approve/reject pending actions
- Check logs for issues

---

## Maintenance

### Weekly Tasks
- Review briefings for trends
- Check logs for errors
- Verify all services connected
- Update tokens if needed

### Monthly Tasks
- Review system health
- Update credentials if expired
- Check for software updates
- Backup vault data

### As Needed
- Refresh OAuth tokens
- Update API permissions
- Adjust check intervals
- Add new services

---

## Support Resources

### Test Scripts
- `test_google_calendar.py` - Calendar connection test
- `test_gmail.py` - Gmail SMTP test
- `test_social_media.py` - Facebook/Instagram test
- `test_odoo.py` - Odoo ERP test
- `test_all_services.py` - All services test
- `system_health_check.py` - Complete health check

### Documentation
- `QUICK_START_GUIDE.md` - Getting started
- `SYSTEM_TEST_REPORT_2026-04-04.md` - Gold Tier details
- `SILVER_TIER_ANALYSIS.md` - Silver Tier details
- `BUG_ANALYSIS_REPORT_2026-04-06.md` - Bug fixes

### Startup Scripts
- `start_gold_orchestrator.bat` - Launch Gold Tier
- `start_silver_orchestrator.bat` - Launch Silver Tier

---

## Quick Start Checklist

- [ ] Both orchestrators running
- [ ] Google Calendar configured
- [ ] Gmail SMTP configured
- [ ] Facebook API configured (optional)
- [ ] Instagram API configured (optional)
- [ ] Odoo ERP configured (optional)
- [ ] All tests passing
- [ ] System health check: 80%+
- [ ] First briefing with real data generated

---

**Setup Guide Version**: 1.0
**Last Updated**: April 6, 2026
**Status**: Ready for use
