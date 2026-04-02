# Google Calendar API Setup Guide

**Purpose**: Get OAuth credentials for Calendar integration
**Time Required**: 15-20 minutes
**Prerequisites**: Google account

---

## Step 1: Create Google Cloud Project (5 min)

1. Go to https://console.cloud.google.com/
2. Click "Select a project" dropdown at top
3. Click "New Project"
4. Fill in project details:
   - **Project Name**: "Digital FTE" (or your choice)
   - **Organization**: Leave as default
   - **Location**: Leave as default
5. Click "Create"
6. Wait for project creation (takes ~30 seconds)
7. Select your new project from the dropdown

---

## Step 2: Enable Calendar API (3 min)

1. In the left sidebar, go to "APIs & Services" → "Library"
2. Search for "Google Calendar API"
3. Click on "Google Calendar API"
4. Click "Enable"
5. Wait for API to be enabled

---

## Step 3: Configure OAuth Consent Screen (5 min)

1. Go to "APIs & Services" → "OAuth consent screen"
2. Select "External" user type
3. Click "Create"
4. Fill in required fields:
   - **App name**: "Digital FTE"
   - **User support email**: Your email
   - **Developer contact email**: Your email
5. Click "Save and Continue"
6. On "Scopes" page, click "Add or Remove Scopes"
7. Search for and add:
   - `https://www.googleapis.com/auth/calendar.readonly`
   - `https://www.googleapis.com/auth/calendar.events.readonly`
8. Click "Update" then "Save and Continue"
9. On "Test users" page, click "Add Users"
10. Add your Google email address
11. Click "Save and Continue"
12. Review and click "Back to Dashboard"

---

## Step 4: Create OAuth 2.0 Credentials (5 min)

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth client ID"
3. Select "Desktop app" as application type
4. Name it "Digital FTE Desktop Client"
5. Click "Create"
6. A dialog will show your Client ID and Client Secret
7. Click "Download JSON"
8. Save the file as `.google_credentials.json` in your project root:
   ```
   C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE\.google_credentials.json
   ```

---

## Step 5: Update .env.gold (2 min)

The credentials file path is already configured in `.env.gold`:

```bash
# Google Calendar Configuration
GOOGLE_CREDENTIALS_PATH=.google_credentials.json
```

No changes needed if you saved the file in the project root.

---

## Step 6: First-Time Authentication (Will happen automatically)

When you first run the Calendar MCP server:

1. A browser window will open automatically
2. Log in with your Google account
3. You'll see a warning "Google hasn't verified this app"
4. Click "Advanced" → "Go to Digital FTE (unsafe)"
5. Click "Allow" to grant calendar access
6. The browser will show "Authentication successful"
7. A `.google_token.pickle` file will be created automatically
8. Future runs will use this token (no browser needed)

**Note**: The token is stored locally and never leaves your machine.

---

## Step 7: Test Calendar Access

After first authentication, test with:

```bash
cd "C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE"
python -c "
from mcp_servers.browser_mcp.calendar_client import CalendarClient
import os
os.chdir('C:/Users/Noman Traders/OneDrive/Desktop/Digital FTE')
client = CalendarClient()
events = client.get_upcoming_events(max_results=5)
print(f'Found {len(events)} upcoming events')
for event in events:
    print(f'  - {event[\"summary\"]}')
"
```

Should print your upcoming calendar events.

---

## Troubleshooting

### "credentials.json not found"
- Ensure file is named exactly `.google_credentials.json`
- Check it's in the project root directory
- Verify path in `.env.gold` is correct

### "Access blocked: This app's request is invalid"
- Make sure you added your email as a test user
- Verify Calendar API is enabled
- Check OAuth consent screen is configured

### "Token has been expired or revoked"
- Delete `.google_token.pickle`
- Run authentication again
- Browser will open for re-authentication

### "insufficient_scope"
- Delete `.google_token.pickle`
- Re-authenticate to get new token with correct scopes
- Ensure you added both calendar scopes in Step 3

---

## Security Notes

- `.google_credentials.json` contains your OAuth client secret
- `.google_token.pickle` contains your access token
- Both files are in `.gitignore` (never committed)
- Tokens are stored locally only
- You can revoke access anytime at: https://myaccount.google.com/permissions

---

## Publishing Your App (Optional - For Production)

If you want to remove the "unverified app" warning:

1. Go to OAuth consent screen
2. Click "Publish App"
3. Submit for verification (requires Google review)
4. Verification takes 1-2 weeks
5. Not required for personal use

---

## Next Steps

Once credentials are set up:
1. Test Calendar MCP server
2. Check availability queries
3. Test meeting time suggestions
4. Integrate with Business Intelligence

---

**Created**: 2026-03-11
**Last Updated**: 2026-03-11
