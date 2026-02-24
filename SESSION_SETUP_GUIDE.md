# Digital FTE - Session Setup Guide

**Version**: 1.0.0
**Created**: 2026-02-22
**Estimated Time**: 15 minutes total
**Status**: Required for live operation

---

## Overview

This guide walks you through setting up three authentication sessions required for Digital FTE to operate in live mode (not dry-run). Each session takes approximately 5 minutes.

**What You'll Set Up:**
1. **Gmail** - For automated email sending
2. **LinkedIn** - For automated post publishing
3. **WhatsApp** - For message monitoring

**Current Status**: System is fully functional in dry-run mode. After completing these setups, all actions will execute live.

---

## Prerequisites

### 1. Check Python Environment

Open your terminal and verify Python is activated:

```bash
cd "C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE"
.venv\Scripts\activate
```

You should see `(.venv)` in your terminal prompt.

### 2. Install Playwright (if not already installed)

```bash
pip install playwright
playwright install chromium
```

**Expected output**: Downloads Chromium browser (~100MB)

**Time**: 2-3 minutes

### 3. Verify Installation

```bash
python -c "from playwright.sync_api import sync_playwright; print('Playwright OK')"
```

**Expected output**: `Playwright OK`

If you see an error, run the installation commands again.

---

## Setup 1: Gmail Configuration (5 minutes)

### Why This Is Needed
Enables Digital FTE to send emails on your behalf (with approval). Uses Gmail's App Password system for security.

### Step 1.1: Generate Gmail App Password

1. **Open your browser** and go to: https://myaccount.google.com/apppasswords

2. **Sign in** to your Google Account (if not already signed in)

3. **Two-Factor Authentication Required**:
   - If you see "App passwords aren't available for your account", you need to enable 2FA first
   - Go to: https://myaccount.google.com/security
   - Enable "2-Step Verification"
   - Return to the app passwords page

4. **Generate Password**:
   - Select app: **Mail**
   - Select device: **Windows Computer** (or Other)
   - Click **Generate**

5. **Copy the 16-character password**:
   - Format: `xxxx xxxx xxxx xxxx` (spaces included)
   - Example: `abcd efgh ijkl mnop`
   - **IMPORTANT**: Save this somewhere temporarily - you'll need it in the next step

### Step 1.2: Configure .env.silver File

1. **Copy the template file**:

```bash
copy .env.silver.template .env.silver
```

**Expected output**: `1 file(s) copied.`

2. **Open .env.silver in a text editor**:

```bash
notepad .env.silver
```

3. **Fill in your details**:

Replace these lines:
```env
SMTP_EMAIL=YOUR_EMAIL@gmail.com
SMTP_PASSWORD=YOUR_APP_PASSWORD
```

With your actual values:
```env
SMTP_EMAIL=yourname@gmail.com
SMTP_PASSWORD=abcd efgh ijkl mnop
```

**IMPORTANT**:
- Use your full Gmail address (including @gmail.com)
- Paste the app password exactly as shown (with spaces)
- Keep `SMTP_SERVER=smtp.gmail.com` and `SMTP_PORT=587` unchanged

4. **Save and close** the file (Ctrl+S, then close Notepad)

### Step 1.3: Verify Configuration

```bash
python -c "from pathlib import Path; import os; from dotenv import load_dotenv; load_dotenv('.env.silver'); print('Email:', os.getenv('SMTP_EMAIL')); print('Password:', '***' if os.getenv('SMTP_PASSWORD') else 'NOT SET')"
```

**Expected output**:
```
Email: yourname@gmail.com
Password: ***
```

If you see `Email: None` or `Password: NOT SET`, check that:
- File is named `.env.silver` (not `.env.silver.template`)
- No extra spaces around the `=` sign
- Values are on the same line as the variable name

### Step 1.4: Test Email Sending (Optional)

```bash
python scripts/email_sender.py --test
```

**Expected output**: `[SUCCESS] Test email sent (dry-run mode)`

---

## Setup 2: LinkedIn Session (5 minutes)

### Why This Is Needed
Enables Digital FTE to post content to your LinkedIn profile. Uses browser automation with your authenticated session.

### Step 2.1: Run LinkedIn Session Setup

```bash
python scripts/linkedin_session_setup.py
```

### Step 2.2: Follow On-Screen Instructions

**What You'll See**:

1. **Welcome Screen**:
   ```
   ======================================================================
   LinkedIn Session Setup
   ======================================================================

   This script will:
   1. Open a browser window
   2. Navigate to LinkedIn login page
   3. Wait for you to login (including 2FA if enabled)
   4. Save your session for automated posting
   ```

2. **Press Enter** to continue

3. **Browser Opens**: A Chromium browser window will open automatically

4. **LinkedIn Login Page**: You'll see the LinkedIn login form

### Step 2.3: Login to LinkedIn

**In the browser window that opened**:

1. **Enter your LinkedIn email and password**

2. **Complete 2FA if prompted**:
   - Enter verification code from email/SMS
   - Or approve from LinkedIn mobile app

3. **Wait for your LinkedIn feed to load**:
   - You should see your home feed with posts
   - URL should be: `https://www.linkedin.com/feed/`

4. **DO NOT close the browser** - return to the terminal

### Step 2.4: Confirm Login

**In the terminal**:

1. You'll see:
   ```
   Press Enter after you have successfully logged in...
   ```

2. **Press Enter**

3. **Script verifies login**:
   ```
   Verifying login...
   Current URL: https://www.linkedin.com/feed/
   [SUCCESS] Login verified!

   Saving session...
   [SUCCESS] Session saved to: C:\Users\Noman Traders\linkedin_session\session.json
   ```

4. **Browser closes automatically**

### Step 2.5: Verify Session Saved

```bash
ls ~/linkedin_session/
```

**Expected output**: `session.json`

**File size**: ~5-10 KB

---

## Setup 3: WhatsApp Session (5 minutes)

### Why This Is Needed
Enables Digital FTE to monitor WhatsApp messages. Uses WhatsApp Web with QR code authentication.

### Prerequisites
- **WhatsApp installed on your phone**
- **Phone connected to internet**
- **Phone nearby** (you'll need to scan a QR code)

### Step 3.1: Run WhatsApp Session Setup

```bash
python scripts/whatsapp_session_setup.py
```

### Step 3.2: Follow On-Screen Instructions

**What You'll See**:

1. **Welcome Screen**:
   ```
   ======================================================================
   WhatsApp Session Setup
   ======================================================================

   This script will:
   1. Open a browser window
   2. Navigate to WhatsApp Web
   3. Display a QR code
   4. Wait for you to scan the QR code with your phone
   5. Save your session for automated monitoring
   ```

2. **Press Enter** to continue

3. **Browser Opens**: A Chromium browser window will open automatically

4. **WhatsApp Web Loads**: You'll see a large QR code

### Step 3.3: Scan QR Code with Your Phone

**On your phone**:

1. **Open WhatsApp**

2. **Tap the menu**:
   - **Android**: Tap the three dots (⋮) in top right
   - **iPhone**: Tap Settings in bottom right

3. **Tap "Linked Devices"**

4. **Tap "Link a Device"**

5. **Point your phone camera at the QR code** in the browser window

6. **Wait for connection**:
   - Phone will vibrate/beep when successful
   - Browser will show your WhatsApp chats

### Step 3.4: Confirm Connection

**What happens automatically**:

1. **Script detects successful login**:
   ```
   [SUCCESS] QR code scanned successfully!
   WhatsApp Web is now connected.

   Waiting for WhatsApp to fully load...
   ```

2. **Session is saved**:
   ```
   Saving session...
   [SUCCESS] Session saved to: C:\Users\Noman Traders\whatsapp_session\session.json
   ```

3. **Browser closes automatically**

### Step 3.5: Verify Session Saved

```bash
ls ~/whatsapp_session/
```

**Expected output**: `session.json`

**File size**: ~5-10 KB

---

## Verification: All Sessions Ready

### Check All Session Files Exist

```bash
ls ~/linkedin_session/session.json ~/whatsapp_session/session.json .env.silver
```

**Expected output**:
```
C:\Users\Noman Traders\linkedin_session\session.json
C:\Users\Noman Traders\whatsapp_session\session.json
.env.silver
```

If all three files are listed, you're ready for live operation!

---

## Testing Live Operation

### Test 1: Generate and Post LinkedIn Content

```bash
python scripts/linkedin_poster.py
```

**What happens**:
1. Generates a LinkedIn post draft
2. Creates approval request in `~/AI_Employee_Vault/Pending_Approval/`
3. You review and move to `~/AI_Employee_Vault/Approved/`
4. Orchestrator posts to LinkedIn (LIVE - will actually post!)
5. Check your LinkedIn profile to verify

### Test 2: Start Orchestrator

```bash
python scripts/orchestrator.py
```

**What happens**:
- All three watchers start (Gmail, WhatsApp, LinkedIn)
- System monitors all channels continuously
- Logs appear in terminal showing activity
- Press Ctrl+C to stop

**Expected output**:
```
2026-02-22 10:00:00 - orchestrator - INFO - Starting orchestrator...
2026-02-22 10:00:01 - orchestrator - INFO - Starting watcher: filesystem
2026-02-22 10:00:02 - orchestrator - INFO - Starting watcher: whatsapp
2026-02-22 10:00:03 - orchestrator - INFO - Starting watcher: linkedin
2026-02-22 10:00:04 - orchestrator - INFO - All watchers started successfully
```

### Test 3: Send Test WhatsApp Message

1. **From another phone**, send yourself a WhatsApp message with keyword "urgent"
2. **Wait 30-60 seconds**
3. **Check**: `~/AI_Employee_Vault/Needs_Action/`
4. **Expected**: New file `WHATSAPP_[contact]_[timestamp].md`

---

## Troubleshooting

### Gmail Issues

#### "App passwords aren't available"
**Problem**: 2FA not enabled on Google Account

**Solution**:
1. Go to: https://myaccount.google.com/security
2. Enable "2-Step Verification"
3. Wait 5 minutes for it to activate
4. Return to app passwords page

#### "Authentication failed" when sending email
**Problem**: Wrong password or email in .env.silver

**Solution**:
1. Open `.env.silver` in Notepad
2. Verify email is correct (including @gmail.com)
3. Verify app password has no extra spaces
4. Generate a new app password if needed

#### "Connection refused" error
**Problem**: Firewall blocking SMTP port 587

**Solution**:
1. Check Windows Firewall settings
2. Allow Python through firewall
3. Try from a different network

---

### LinkedIn Issues

#### Browser doesn't open
**Problem**: Playwright not installed correctly

**Solution**:
```bash
pip uninstall playwright
pip install playwright
playwright install chromium
```

#### "Login verification failed"
**Problem**: Didn't wait for feed to load

**Solution**:
1. Run setup script again
2. After logging in, wait for full feed to load
3. Scroll down to ensure page is interactive
4. Then press Enter in terminal

#### Session expires quickly
**Problem**: LinkedIn detected automation

**Solution**:
1. Use your regular LinkedIn account (not a new/fake account)
2. Don't run automation too frequently (max 2-3 posts per day)
3. Add random delays between actions
4. Re-authenticate if session expires

---

### WhatsApp Issues

#### QR code doesn't appear
**Problem**: WhatsApp Web page didn't load

**Solution**:
1. Check internet connection
2. Try again - sometimes WhatsApp servers are slow
3. Clear browser cache and retry

#### "Failed to detect successful login"
**Problem**: Script timeout (2 minutes)

**Solution**:
1. Scan QR code faster (within 2 minutes)
2. If you did scan it, type 'y' when prompted to continue anyway
3. Check that WhatsApp Web shows your chats

#### Session expires after a few days
**Problem**: WhatsApp Web sessions expire after 14 days of inactivity

**Solution**:
1. Run the setup script again to re-authenticate
2. Keep orchestrator running daily to maintain session
3. This is normal WhatsApp behavior

#### Phone shows "WhatsApp Web is active"
**Status**: This is normal and expected

**Note**: Your phone will show "WhatsApp Web" as an active linked device. This is how the automation works.

---

## Security Notes

### What Gets Stored Where

| Item | Location | In Git? | In Cloud? |
|------|----------|---------|-----------|
| Gmail app password | `.env.silver` | ❌ No | ❌ No |
| LinkedIn session | `~/linkedin_session/` | ❌ No | ❌ No |
| WhatsApp session | `~/whatsapp_session/` | ❌ No | ❌ No |
| Audit logs | `~/AI_Employee_Vault/Logs/` | ❌ No | ⚠️ Maybe* |

*If your vault is in OneDrive/Dropbox, logs will sync. Session files will NOT sync (outside vault).

### Best Practices

1. **Never share session files** - They contain authentication tokens
2. **Use app passwords** - Never use your main Gmail password
3. **Enable 2FA** - On all accounts (Gmail, LinkedIn, WhatsApp)
4. **Review approval requests** - Don't blindly approve all actions
5. **Monitor audit logs** - Check `~/AI_Employee_Vault/Logs/` regularly
6. **Rotate credentials** - Generate new app password every 90 days

### What Can Go Wrong?

| Risk | Impact | Mitigation |
|------|--------|------------|
| Session file stolen | Unauthorized access to account | Keep files secure, enable 2FA |
| App password leaked | Unauthorized email sending | Revoke and regenerate immediately |
| Automation detected | Account temporarily restricted | Use realistic delays, don't spam |
| Session expires | Automation stops working | Re-run setup scripts |

---

## Session Maintenance

### When to Re-Run Setup

**LinkedIn**:
- Session expires after ~30 days of inactivity
- LinkedIn prompts for re-authentication
- You change your LinkedIn password

**Gmail**:
- You revoke the app password
- You change your Gmail password
- You disable 2FA

**WhatsApp**:
- Session expires after 14 days of inactivity
- You unlink the device from your phone
- You reinstall WhatsApp on your phone

### How to Check Session Status

```bash
# Check if session files exist
ls ~/linkedin_session/session.json
ls ~/whatsapp_session/session.json
cat .env.silver | grep SMTP_EMAIL

# Check session file age (Windows)
forfiles /P "%USERPROFILE%\linkedin_session" /M session.json /C "cmd /c echo @fdate @ftime"
```

### How to Revoke Sessions

**LinkedIn**:
1. Go to: https://www.linkedin.com/psettings/sessions
2. Find "Chromium" or "Chrome" session
3. Click "Sign out"
4. Delete: `~/linkedin_session/session.json`

**WhatsApp**:
1. Open WhatsApp on phone
2. Go to Settings → Linked Devices
3. Find "Windows" or "Chrome" device
4. Tap and select "Log out"
5. Delete: `~/whatsapp_session/session.json`

**Gmail**:
1. Go to: https://myaccount.google.com/apppasswords
2. Find the app password you created
3. Click "Revoke"
4. Delete `.env.silver` or generate new password

---

## Next Steps After Setup

### 1. Start Orchestrator

```bash
python scripts/orchestrator.py
```

Leave this running in a terminal window. It will:
- Monitor all three channels continuously
- Process approval requests automatically
- Execute approved actions
- Log all activity

### 2. Test Each Channel

**LinkedIn**:
```bash
python scripts/linkedin_poster.py
# Review in Pending_Approval, move to Approved
# Check your LinkedIn profile for the post
```

**Email**:
- Create an email approval request manually
- Move to Approved folder
- Check recipient's inbox

**WhatsApp**:
- Send yourself a message with "urgent" keyword
- Check Needs_Action folder for new file

### 3. Enable Automatic Startup

The orchestrator is already configured in Windows Task Scheduler to start on login. To verify:

```bash
schtasks /query /tn "Digital FTE Orchestrator"
```

**Expected output**: Shows task status as "Ready"

### 4. Monitor System

**Daily**:
- Check `~/AI_Employee_Vault/Dashboard.md` for system status
- Review `~/AI_Employee_Vault/Pending_Approval/` for actions needing approval
- Check `~/AI_Employee_Vault/Logs/` for any errors

**Weekly**:
- Review audit logs (email_audit.json, linkedin_audit.json)
- Check watcher_restarts.log for stability issues
- Verify all sessions still active

---

## Quick Reference

### File Locations

```
Project Root:
  .env.silver                          # Gmail credentials

User Home:
  ~/linkedin_session/session.json      # LinkedIn auth
  ~/whatsapp_session/session.json      # WhatsApp auth
  ~/AI_Employee_Vault/                 # Main vault
    ├── Pending_Approval/              # Actions awaiting review
    ├── Approved/                      # Actions ready to execute
    ├── Done/                          # Completed actions
    └── Logs/                          # Audit trails
```

### Common Commands

```bash
# Activate environment
cd "C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE"
.venv\Scripts\activate

# Setup sessions
python scripts/linkedin_session_setup.py
python scripts/whatsapp_session_setup.py

# Generate content
python scripts/linkedin_poster.py

# Start system
python scripts/orchestrator.py

# Check status
cat ~/AI_Employee_Vault/Dashboard.md
```

### Support

If you encounter issues not covered in this guide:

1. Check logs: `~/AI_Employee_Vault/Logs/orchestrator.log`
2. Review error messages carefully
3. Try re-running the setup script
4. Check that all prerequisites are installed

---

## Completion Checklist

Before considering setup complete, verify:

- [ ] Gmail app password generated and saved in `.env.silver`
- [ ] LinkedIn session file exists: `~/linkedin_session/session.json`
- [ ] WhatsApp session file exists: `~/whatsapp_session/session.json`
- [ ] Test LinkedIn post created and posted successfully
- [ ] Orchestrator starts without errors
- [ ] All three watchers show as "running" in logs
- [ ] Test WhatsApp message detected and filed correctly
- [ ] Dashboard.md shows current statistics
- [ ] No errors in `orchestrator.log`

**If all items checked**: Your Digital FTE is ready for live operation! 🎉

---

**Document Version**: 1.0.0
**Last Updated**: 2026-02-22
**Estimated Setup Time**: 15 minutes
**Difficulty**: Beginner-friendly
