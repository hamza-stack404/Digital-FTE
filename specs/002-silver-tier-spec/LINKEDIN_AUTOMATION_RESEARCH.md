# LinkedIn Automation Research

**Date**: 2026-02-20
**Purpose**: Document LinkedIn automation patterns for watcher implementation
**Tool**: Playwright (Python)
**Approach**: Web scraping (Playwright) - no official API

---

## LinkedIn Structure

### URL
- **Production**: https://www.linkedin.com/
- **Login**: https://www.linkedin.com/login
- **Messaging**: https://www.linkedin.com/messaging/
- **Notifications**: https://www.linkedin.com/notifications/
- **Session**: Persists via cookies and localStorage

### Key DOM Elements (as of 2024-2026)

#### Login Page
```python
# Username/email field
username_selector = 'input[id="username"]'
# Alternative: 'input[name="session_key"]'

# Password field
password_selector = 'input[id="password"]'
# Alternative: 'input[name="session_password"]'

# Sign in button
signin_button_selector = 'button[type="submit"]'
# Alternative: 'button[data-litms-control-urn*="login-submit"]'
```

#### 2FA Handling
```python
# 2FA code input (if enabled)
twofa_selector = 'input[id="input__phone_verification_pin"]'
# Alternative: 'input[name="pin"]'

# 2FA submit button
twofa_submit_selector = 'button[id="two-step-submit-button"]'

# "Remember this device" checkbox
remember_device_selector = 'input[id="rememberDevice"]'
```

#### Main Feed (After Login)
```python
# Main feed container (indicates successful login)
feed_selector = 'div[class*="feed-shared-update-v2"]'
# Alternative: 'main[id="main"]'

# Navigation bar
nav_selector = 'nav[class*="global-nav"]'
```

#### Messaging
```python
# Messaging icon/button
messaging_icon_selector = 'a[href*="/messaging/"]'

# Unread message count badge
unread_messages_selector = 'span[class*="notification-badge"]'

# Message list
message_list_selector = 'ul[class*="msg-conversations-container"]'

# Individual conversation
conversation_selector = 'li[class*="msg-conversation-listitem"]'

# Sender name
sender_name_selector = 'h3[class*="msg-conversation-listitem__participant-names"]'

# Last message preview
last_message_selector = 'p[class*="msg-conversation-listitem__message-snippet"]'

# Timestamp
timestamp_selector = 'time[class*="msg-conversation-listitem__time-stamp"]'
```

#### Notifications
```python
# Notifications icon
notifications_icon_selector = 'a[href*="/notifications/"]'

# Unread notifications badge
unread_notifications_selector = 'span[class*="notification-badge"]'

# Notification list
notification_list_selector = 'ul[class*="notifications-list"]'

# Individual notification
notification_item_selector = 'li[class*="notification-item"]'

# Notification text
notification_text_selector = 'span[class*="notification-text"]'

# Notification type (mention, comment, etc.)
notification_type_selector = 'span[class*="notification-type"]'
```

#### Connection Requests
```python
# My Network icon
network_icon_selector = 'a[href*="/mynetwork/"]'

# Connection requests count
connection_requests_selector = 'span[class*="notification-badge"]'

# Invitation list
invitation_list_selector = 'ul[class*="mn-invitation-list"]'

# Individual invitation
invitation_item_selector = 'li[class*="invitation-card"]'

# Inviter name
inviter_name_selector = 'span[class*="invitation-card__name"]'

# Inviter headline
inviter_headline_selector = 'p[class*="invitation-card__subtitle"]'
```

---

## Session Persistence Strategy

### Browser Context Persistence
```python
from playwright.sync_api import sync_playwright

# Save session after login
context = browser.new_context()
# ... perform login ...
await context.storage_state(path="~/linkedin_session/state.json")

# Load session
context = browser.new_context(
    storage_state="~/linkedin_session/state.json"
)
```

### Session Files
- `state.json`: Browser storage state (cookies, localStorage)
- Includes authentication tokens and session cookies

### Session Validation
```python
# Check if session is valid
try:
    await page.goto("https://www.linkedin.com/feed/", timeout=30000)
    # Check for feed or nav bar (not login page)
    await page.wait_for_selector(nav_selector, timeout=10000)
    # Session valid - logged in
except:
    # Session invalid - need to login
    pass
```

---

## Rate Limiting Considerations

### LinkedIn's Bot Detection (STRICT)
LinkedIn has **very aggressive** bot detection:
- **Rapid actions**: Detected immediately
- **Headless mode**: Often blocked
- **Unusual patterns**: Flagged quickly
- **Account restrictions**: Can lead to temporary or permanent bans

### Safe Practices (CRITICAL)
1. **Check interval**: 10-15 minutes MINIMUM (600-900 seconds)
2. **Random delays**: 3-7 seconds between actions
3. **Human-like behavior**: Scroll, pause, natural mouse movements
4. **Avoid headless**: MUST use headed browser
5. **Session reuse**: Never re-login frequently
6. **Limit actions**: Only check for new activity, don't interact heavily
7. **Respect limits**: If account restricted, STOP immediately

### Recommended Intervals
- **Development/Testing**: 15 minutes (900 seconds)
- **Production**: 10-15 minutes (600-900 seconds)
- **Conservative**: 20-30 minutes (if any issues detected)

### Warning Signs of Detection
- CAPTCHA appears
- "Unusual activity" warning
- Forced logout
- Account temporarily restricted
- Login requires additional verification

**If detected**: STOP watcher immediately, wait 24 hours, increase intervals

---

## Activity Detection Algorithm

### Approach 1: Badge Count Monitoring (Recommended)
```python
# 1. Check messaging badge for unread count
messaging_badge = await page.query_selector(
    'a[href*="/messaging/"] span[class*="notification-badge"]'
)
unread_messages = await messaging_badge.inner_text() if messaging_badge else "0"

# 2. Check notifications badge
notifications_badge = await page.query_selector(
    'a[href*="/notifications/"] span[class*="notification-badge"]'
)
unread_notifications = await notifications_badge.inner_text() if notifications_badge else "0"

# 3. Check connection requests badge
network_badge = await page.query_selector(
    'a[href*="/mynetwork/"] span[class*="notification-badge"]'
)
connection_requests = await network_badge.inner_text() if network_badge else "0"

# 4. If any badges > 0, navigate to that section and extract details
```

### Approach 2: Direct Navigation (Alternative)
```python
# Navigate directly to messaging/notifications
await page.goto("https://www.linkedin.com/messaging/")
# Extract unread conversations
# Create markdown files for each
```

---

## Content Types to Monitor

### 1. Direct Messages (Priority: HIGH)
- **Location**: https://www.linkedin.com/messaging/
- **Detection**: Unread message badge
- **Extract**: Sender name, message preview, timestamp
- **Action**: Create markdown file in Inbox/

### 2. Mentions in Posts (Priority: MEDIUM)
- **Location**: https://www.linkedin.com/notifications/
- **Detection**: Notification badge + filter by type
- **Extract**: Who mentioned you, post content, timestamp
- **Action**: Create markdown file in Inbox/

### 3. Connection Requests (Priority: LOW - Optional)
- **Location**: https://www.linkedin.com/mynetwork/
- **Detection**: Connection requests badge
- **Extract**: Name, headline, mutual connections
- **Action**: Create markdown file in Needs_Action/

---

## Error Handling Patterns

### Common Errors

#### 1. Session Expired
```python
# Detect: Login page appears when expecting feed
if await page.query_selector(username_selector):
    log_error("Session expired - login required")
    # Don't attempt auto-login - alert user
    create_alert_file("LinkedIn session expired - manual login needed")
    return
```

#### 2. CAPTCHA / Bot Detection
```python
# Detect: CAPTCHA or "unusual activity" message
if "security" in page.url or "challenge" in page.url:
    log_error("Bot detection triggered - CAPTCHA required")
    create_alert_file("LinkedIn detected automation - manual intervention needed")
    # STOP watcher immediately
    sys.exit(1)
```

#### 3. Account Restricted
```python
# Detect: Restriction message
if "restricted" in await page.content():
    log_error("Account restricted - stopping watcher")
    create_alert_file("LinkedIn account restricted - contact support")
    sys.exit(1)
```

#### 4. Network Timeout
```python
try:
    await page.goto("https://www.linkedin.com/feed/", timeout=30000)
except TimeoutError:
    log_error("Network timeout - retrying with exponential backoff")
    await asyncio.sleep(60)  # Wait 1 minute
    # Retry with longer timeout
```

---

## Anti-Bot Detection Measures (CRITICAL)

### 1. Headed Browser (REQUIRED)
```python
# MUST use headed mode (visible browser)
browser = playwright.chromium.launch(headless=False)
# LinkedIn blocks headless browsers aggressively
```

### 2. Realistic User Agent
```python
context = browser.new_context(
    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
```

### 3. Viewport and Screen Size
```python
context = browser.new_context(
    viewport={"width": 1920, "height": 1080},
    screen={"width": 1920, "height": 1080}
)
```

### 4. Random Delays (LONGER than WhatsApp)
```python
import random

async def random_delay(min_sec=3, max_sec=7):
    """Add human-like delay (longer for LinkedIn)."""
    delay = random.uniform(min_sec, max_sec)
    await asyncio.sleep(delay)
```

### 5. Human-like Scrolling
```python
# Scroll page naturally before extracting data
await page.evaluate("window.scrollBy(0, 300)")
await random_delay(2, 4)
await page.evaluate("window.scrollBy(0, 300)")
```

### 6. Limit Actions Per Session
```python
# Only check for new activity
# Don't click, don't interact, don't navigate excessively
# Just read badge counts and extract minimal data
```

### 7. Session Persistence (Avoid Re-login)
```python
# NEVER login more than once per day
# Reuse session across all watcher runs
# Only re-login if session truly expired
```

---

## Implementation Checklist

### Session Setup (linkedin_session_setup.py)
- [ ] Launch Playwright browser (headed mode - REQUIRED)
- [ ] Navigate to linkedin.com/login
- [ ] Prompt user for username/email
- [ ] Prompt user for password
- [ ] Submit login form
- [ ] Handle 2FA if prompted (SMS/email/authenticator)
- [ ] Wait for successful login (feed appears)
- [ ] Save session state to ~/linkedin_session/state.json
- [ ] Verify session persistence
- [ ] Log success

### Watcher (linkedin_watcher.py)
- [ ] Load session from ~/linkedin_session/state.json
- [ ] Navigate to linkedin.com/feed/
- [ ] Verify session valid (no login page)
- [ ] Main monitoring loop (every 10-15 minutes)
- [ ] Check messaging badge for unread count
- [ ] Check notifications badge for mentions
- [ ] (Optional) Check connection requests badge
- [ ] If activity detected, navigate and extract details
- [ ] Create markdown files in Inbox/
- [ ] Track processed items (avoid duplicates)
- [ ] Handle errors gracefully (especially bot detection)
- [ ] Log all activity
- [ ] STOP immediately if bot detection triggered

---

## Testing Strategy

### Manual Testing
1. **Session Setup**: Run setup script, login, handle 2FA, verify session saved
2. **Session Persistence**: Close browser, reopen, verify no login needed
3. **Message Detection**: Send yourself a LinkedIn DM, verify detection
4. **Mention Detection**: Have someone mention you, verify detection
5. **Bot Detection**: Monitor for any warnings or CAPTCHAs

### Edge Cases
- Session expires during monitoring
- 2FA required on login
- CAPTCHA appears
- Account temporarily restricted
- Network interruption
- Multiple unread messages simultaneously

---

## Security Considerations

### Credentials
- **Username/Password**: Prompted interactively, NEVER stored
- **Session**: Stored in ~/linkedin_session/ (encrypted by Playwright)
- **2FA**: Handled interactively, codes not stored

### Privacy
- Only extract minimal information (sender, preview, timestamp)
- Don't store full message content
- Respect LinkedIn's terms of service

### Account Safety
- Use personal account (not company account)
- Monitor for restriction warnings
- Stop immediately if issues detected
- Don't use for commercial purposes without LinkedIn approval

---

## Performance Optimization

### Resource Usage
- **Memory**: ~300-400 MB per browser instance
- **CPU**: Low (idle most of the time)
- **Network**: Minimal (only when checking for updates)

### Optimization Tips
1. Reuse browser context (don't restart each cycle)
2. Use efficient selectors (class-based preferred)
3. Minimize navigation (check badges from feed page)
4. Cache processed item IDs
5. Long check intervals (10-15 minutes)

---

## Critical Warnings

### ⚠️ LinkedIn Bot Detection is STRICT
- LinkedIn has the **most aggressive** bot detection of all platforms
- Account restrictions are **common** with automation
- **Use at your own risk**
- **Personal accounts only** (never company accounts)
- **Stop immediately** if any warnings appear

### ⚠️ Terms of Service
- LinkedIn's ToS prohibits automated scraping
- This watcher is for **personal use only**
- **Not for commercial purposes**
- **Not for data collection at scale**
- Use responsibly and ethically

### ⚠️ Recommended Approach
- Start with **20-minute intervals** (very conservative)
- Monitor for **any warnings** in first week
- If no issues, can reduce to 15 minutes
- **Never** go below 10 minutes
- Consider using LinkedIn API instead (requires approval)

---

## References

- Playwright Python Docs: https://playwright.dev/python/
- LinkedIn: https://www.linkedin.com/
- LinkedIn Developer: https://developer.linkedin.com/ (official API alternative)

---

**Status**: Research complete - ready for implementation
**Next**: TASK-S047 - Implement session setup script
**Warning**: Proceed with caution - LinkedIn bot detection is strict
