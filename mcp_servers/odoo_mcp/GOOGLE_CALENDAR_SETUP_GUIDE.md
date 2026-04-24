# Google Calendar Setup Guide

## Quick Setup (15-20 minutes)

### Step 1: Create Google Cloud Project (5 min)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a project" → "New Project"
3. Name: "Digital FTE Calendar"
4. Click "Create"

### Step 2: Enable Calendar API (2 min)

1. In the project, go to "APIs & Services" → "Library"
2. Search for "Google Calendar API"
3. Click on it and click "Enable"

### Step 3: Create OAuth Credentials (5 min)

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth client ID"
3. If prompted, configure OAuth consent screen:
   - User Type: External
   - App name: "Digital FTE"
   - User support email: Your email
   - Developer contact: Your email
   - Click "Save and Continue" through all steps
4. Back to "Create OAuth client ID":
   - Application type: "Desktop app"
   - Name: "Digital FTE Calendar Client"
   - Click "Create"
5. Click "Download JSON" on the popup
6. Save the file as `google_credentials.json`

### Step 4: Install Credentials (1 min)

1. Move the downloaded `google_credentials.json` to your project root:
   ```
   C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE\google_credentials.json
   ```

### Step 5: Test Connection (2 min)

Run the test script:
```bash
python test_calendar_setup.py
```

This will:
- Check if credentials file exists
- Open a browser for OAuth authorization
- Save the token for future use
- Test fetching calendar events

### Step 6: Authorize the App

When the browser opens:
1. Select your Google account
2. Click "Continue" on the warning (it's your own app)
3. Click "Allow" to grant calendar access
4. You should see "The authentication flow has completed"
5. Close the browser tab

### Step 7: Verify Success

The test script should show:
```
[SUCCESS] Google Calendar is fully configured!
```

## Troubleshooting

**"Credentials file not found"**
- Make sure `google_credentials.json` is in the project root
- Check the filename is exactly `google_credentials.json`

**"Access blocked: This app's request is invalid"**
- Make sure you enabled Google Calendar API
- Wait a few minutes for API to activate

**"OAuth consent screen not configured"**
- Go back to OAuth consent screen setup
- Add your email as a test user

**"No events found"**
- This is normal if your calendar is empty
- The connection still works!

## What Happens Next

Once configured:
1. Calendar data will appear in weekly briefings
2. Business Intelligence will show meeting hours
3. Availability checking will work
4. The system will auto-refresh the token

## Security Notes

- `google_credentials.json` - OAuth client config (safe to keep)
- `.google_token.pickle` - Your access token (DO NOT COMMIT)
- Both are in .gitignore already

