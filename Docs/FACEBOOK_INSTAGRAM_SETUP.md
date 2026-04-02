# Facebook & Instagram API Setup Guide

**Purpose**: Get API credentials for social media integration
**Time Required**: 30-45 minutes
**Prerequisites**: Facebook account, Facebook Page, Instagram Business Account

---

## Step 1: Create Facebook Developer Account (5 min)

1. Go to https://developers.facebook.com/
2. Click "Get Started" in top right
3. Log in with your Facebook account
4. Complete the registration:
   - Accept terms
   - Verify email if needed
   - Choose "Developer" as account type

---

## Step 2: Create Facebook App (10 min)

1. Go to https://developers.facebook.com/apps
2. Click "Create App"
3. Select "Business" as app type
4. Fill in app details:
   - **App Name**: "Digital FTE" (or your choice)
   - **App Contact Email**: Your email
   - **Business Account**: Create new or select existing
5. Click "Create App"
6. You'll be redirected to the app dashboard

---

## Step 3: Add Facebook Login Product (5 min)

1. In your app dashboard, find "Add Products"
2. Locate "Facebook Login" and click "Set Up"
3. Choose "Web" as platform
4. Enter Site URL: `http://localhost:8069` (or your domain)
5. Save changes

---

## Step 4: Get Page Access Token (10 min)

### 4.1 Add Pages Permission

1. In app dashboard, go to "App Settings" → "Basic"
2. Scroll down and add your app to "App Domains": `localhost`
3. Go to "Tools" → "Graph API Explorer"

### 4.2 Generate Token

1. In Graph API Explorer:
   - Select your app from dropdown
   - Click "Generate Access Token"
   - Grant permissions when prompted:
     - `pages_show_list`
     - `pages_read_engagement`
     - `pages_manage_posts`
     - `pages_manage_metadata`
     - `pages_read_user_content`
2. Copy the generated token (starts with "EAAA...")
3. **IMPORTANT**: This is a short-lived token, we'll convert it to long-lived

### 4.3 Convert to Long-Lived Token

1. Go to: https://developers.facebook.com/tools/accesstoken/
2. Find your token in the list
3. Click "Extend Access Token"
4. Copy the new long-lived token (valid for 60 days)
5. Save this token - you'll add it to `.env.gold`

### 4.4 Get Page ID

1. In Graph API Explorer, enter query: `me/accounts`
2. Click "Submit"
3. Find your page in the response
4. Copy the `id` field - this is your Page ID
5. Also copy the `access_token` for that page (this is the Page Access Token)

**Use the Page Access Token (from step 4.4), not your user token!**

---

## Step 5: Connect Instagram Business Account (10 min)

### 5.1 Prerequisites

- Instagram account must be a Business or Creator account
- Instagram must be connected to your Facebook Page

### 5.2 Connect Instagram to Facebook Page

1. Go to your Facebook Page
2. Click "Settings" → "Instagram"
3. Click "Connect Account"
4. Log in to Instagram
5. Select the Instagram account to connect
6. Confirm connection

### 5.3 Get Instagram Business Account ID

1. In Graph API Explorer, enter query: `me/accounts?fields=instagram_business_account`
2. Click "Submit"
3. Find your page in the response
4. Copy the `instagram_business_account.id` value
5. This is your Instagram Business Account ID

---

## Step 6: Test Your Credentials (5 min)

### Test Facebook Access

In Graph API Explorer:
```
/{YOUR_PAGE_ID}?fields=name,fan_count,posts{message,created_time}
```

Should return your page info and recent posts.

### Test Instagram Access

In Graph API Explorer:
```
/{YOUR_INSTAGRAM_ACCOUNT_ID}?fields=username,followers_count,media_count
```

Should return your Instagram account info.

---

## Step 7: Add Credentials to .env.gold

Open `.env.gold` and update:

```bash
# Facebook Configuration
FACEBOOK_ACCESS_TOKEN=YOUR_LONG_LIVED_PAGE_ACCESS_TOKEN_HERE
FACEBOOK_PAGE_ID=YOUR_PAGE_ID_HERE

# Instagram Configuration
INSTAGRAM_ACCOUNT_ID=YOUR_INSTAGRAM_BUSINESS_ACCOUNT_ID_HERE
```

**Security Notes**:
- Never commit `.env.gold` to git (already in .gitignore)
- Keep tokens secure
- Tokens expire after 60 days - you'll need to regenerate
- Consider setting up a reminder to refresh tokens

---

## Troubleshooting

### "Invalid OAuth access token"
- Token may have expired
- Regenerate using steps 4.2-4.3

### "Instagram account not found"
- Ensure Instagram is connected to Facebook Page
- Verify it's a Business or Creator account
- Check connection in Page Settings

### "Insufficient permissions"
- Go back to Graph API Explorer
- Regenerate token with all required permissions
- Make sure you're using Page Access Token, not User Token

### "App not approved for production"
- For testing, Development Mode is fine
- For production, submit app for review
- Required for public use beyond your own accounts

---

## Next Steps

Once you have your credentials:
1. Update `.env.gold` with tokens
2. Test Social Media MCP server
3. Run first post creation test
4. Set up watchers for monitoring

---

**Created**: 2026-03-11
**Last Updated**: 2026-03-11
