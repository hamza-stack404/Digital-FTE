# WhatsApp Web Automation Research

**Date**: 2026-02-20
**Purpose**: Document WhatsApp Web automation patterns for watcher implementation
**Tool**: Playwright (Python)

---

## WhatsApp Web Structure

### URL
- **Production**: https://web.whatsapp.com/
- **Session**: Persists via browser storage (localStorage, cookies)

### Key DOM Elements (as of 2024-2026)

#### QR Code (Initial Login)
```python
# QR code container
qr_code_selector = 'canvas[aria-label="Scan this QR code to link a device!"]'
# Alternative: 'div[data-ref]' (QR container)

# Wait for QR code to appear
await page.wait_for_selector(qr_code_selector, timeout=30000)
```

#### Main Chat Interface (After Login)
```python
# Main chat pane (indicates successful login)
main_selector = 'div[id="pane-side"]'  # Chat list pane
# Alternative: 'div[data-testid="chat-list"]'

# Wait for successful login
await page.wait_for_selector(main_selector, timeout=60000)
```

#### Chat List
```python
# Individual chat items
chat_selector = 'div[data-testid="cell-frame-container"]'
# Each chat has: contact name, last message, timestamp, unread badge

# Unread chats (have notification badge)
unread_selector = 'span[data-testid="icon-unread-count"]'
```

#### Message Detection
```python
# Last message in chat list
last_message_selector = 'span[data-testid="last-msg-text"]'

# Unread count badge
unread_count_selector = 'span[aria-label*="unread message"]'

# Message timestamp
timestamp_selector = 'span[data-testid="msg-time"]'
```

#### Contact Information
```python
# Contact name in chat list
contact_name_selector = 'span[data-testid="cell-frame-title"]'

# Phone number (when available)
phone_selector = 'span[data-testid="phone"]'
```

---

## Session Persistence Strategy

### Browser Context Persistence
```python
from playwright.sync_api import sync_playwright

# Save session
context = browser.new_context(
    storage_state="~/whatsapp_session/state.json"
)

# Load session
context = browser.new_context(
    storage_state="~/whatsapp_session/state.json"
)
```

### Session Files
- `state.json`: Browser storage state (cookies, localStorage)
- `user_data/`: Browser profile data (optional, larger)

### Session Validation
```python
# Check if session is valid
try:
    await page.goto("https://web.whatsapp.com/", timeout=30000)
    await page.wait_for_selector(main_selector, timeout=10000)
    # Session valid - logged in
except:
    # Session invalid - need QR scan
    pass
```

---

## Rate Limiting Considerations

### WhatsApp's Bot Detection
- **Aggressive polling**: Detected and may trigger account restrictions
- **Rapid actions**: Multiple clicks/scrolls in quick succession
- **Headless mode**: May be detected (use headed mode or stealth)

### Safe Practices
1. **Check interval**: 30 seconds minimum (configurable)
2. **Random delays**: 2-5 seconds between actions
3. **Human-like behavior**: Scroll, pause, natural timing
4. **Avoid headless**: Use headed browser or stealth plugin
5. **Session reuse**: Don't re-login frequently

### Recommended Intervals
- **Development/Testing**: 60 seconds
- **Production**: 30 seconds
- **Conservative**: 120 seconds (if account restrictions occur)

---

## Message Detection Algorithm

### Approach 1: Unread Count Monitoring (Recommended)
```python
# 1. Get all chats with unread badges
unread_chats = await page.query_selector_all(
    'div[data-testid="cell-frame-container"]:has(span[data-testid="icon-unread-count"])'
)

# 2. For each unread chat:
for chat in unread_chats:
    # Extract contact name
    name = await chat.query_selector('span[data-testid="cell-frame-title"]')

    # Extract last message
    message = await chat.query_selector('span[data-testid="last-msg-text"]')

    # Extract timestamp
    time = await chat.query_selector('span[data-testid="msg-time"]')

    # Extract unread count
    count = await chat.query_selector('span[data-testid="icon-unread-count"]')
```

### Approach 2: State Tracking (Alternative)
```python
# Track processed messages in state file
processed_messages = load_state()

# Compare current messages with processed
current_messages = get_all_messages()
new_messages = [m for m in current_messages if m.id not in processed_messages]

# Process new messages
for msg in new_messages:
    process_message(msg)
    processed_messages.add(msg.id)

save_state(processed_messages)
```

---

## Keyword Filtering

### Filter Keywords (from orchestrator_config.yaml)
- urgent
- asap
- invoice
- payment
- help
- quote

### Implementation
```python
keywords = ["urgent", "asap", "invoice", "payment", "help", "quote"]

def should_process_message(message_text):
    """Check if message contains any filter keywords."""
    message_lower = message_text.lower()
    return any(keyword in message_lower for keyword in keywords)

# Only process messages with keywords
if should_process_message(last_message):
    create_markdown_file(chat_data)
```

---

## Error Handling Patterns

### Common Errors

#### 1. Session Expired
```python
# Detect: QR code appears when expecting main interface
if await page.query_selector(qr_code_selector):
    log_error("Session expired - QR code required")
    # Don't attempt auto-login - alert user
    create_alert_file("WhatsApp session expired - manual QR scan needed")
    return
```

#### 2. Network Timeout
```python
try:
    await page.goto("https://web.whatsapp.com/", timeout=30000)
except TimeoutError:
    log_error("Network timeout - retrying with exponential backoff")
    await asyncio.sleep(30)  # Wait 30s
    # Retry with longer timeout
```

#### 3. Element Not Found
```python
try:
    element = await page.wait_for_selector(selector, timeout=5000)
except TimeoutError:
    log_warning(f"Element not found: {selector}")
    # Continue with next check cycle
    return
```

#### 4. WhatsApp Web Update (UI Change)
```python
# Fallback selectors
selectors = [
    'div[data-testid="chat-list"]',  # Primary
    'div[id="pane-side"]',            # Fallback 1
    'div[class*="chat-list"]'         # Fallback 2 (class-based)
]

for selector in selectors:
    try:
        element = await page.wait_for_selector(selector, timeout=2000)
        break
    except:
        continue
else:
    log_error("All selectors failed - WhatsApp UI may have changed")
```

---

## Anti-Bot Detection Measures

### 1. User Agent
```python
# Use realistic user agent
context = browser.new_context(
    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
)
```

### 2. Viewport Size
```python
# Use common desktop resolution
context = browser.new_context(
    viewport={"width": 1920, "height": 1080}
)
```

### 3. Random Delays
```python
import random

async def random_delay(min_sec=2, max_sec=5):
    """Add human-like delay."""
    delay = random.uniform(min_sec, max_sec)
    await asyncio.sleep(delay)

# Use between actions
await random_delay()
```

### 4. Stealth Mode (Optional)
```python
# playwright-stealth plugin (if needed)
# pip install playwright-stealth
from playwright_stealth import stealth_sync

stealth_sync(page)
```

### 5. Headed Browser (Recommended)
```python
# Use headed mode (visible browser)
browser = playwright.chromium.launch(headless=False)
# More reliable, less likely to be detected
```

---

## Implementation Checklist

### Session Setup (whatsapp_session_setup.py)
- [ ] Launch Playwright browser (headed mode)
- [ ] Navigate to web.whatsapp.com
- [ ] Wait for QR code to appear
- [ ] Display instructions to user
- [ ] Wait for successful login (main interface appears)
- [ ] Save session state to ~/whatsapp_session/state.json
- [ ] Verify session persistence (close and reopen)
- [ ] Log success

### Watcher (whatsapp_watcher.py)
- [ ] Load session from ~/whatsapp_session/state.json
- [ ] Navigate to web.whatsapp.com
- [ ] Verify session valid (no QR code)
- [ ] Main monitoring loop (every 30 seconds)
- [ ] Detect unread chats
- [ ] Extract: contact name, message, timestamp
- [ ] Filter by keywords
- [ ] Create markdown files in Inbox/
- [ ] Track processed messages (avoid duplicates)
- [ ] Handle errors gracefully
- [ ] Log all activity

---

## Testing Strategy

### Manual Testing
1. **Session Setup**: Run setup script, scan QR, verify session saved
2. **Session Persistence**: Close browser, reopen, verify no QR needed
3. **Message Detection**: Send test message with keyword, verify detection
4. **Keyword Filtering**: Send message without keyword, verify ignored
5. **Multiple Messages**: Send multiple messages, verify all detected
6. **Error Handling**: Disconnect network, verify graceful handling

### Edge Cases
- Session expires during monitoring
- WhatsApp Web updates UI
- Network interruption
- Multiple unread chats simultaneously
- Group messages vs individual messages
- Messages with media (images, videos)

---

## Security Considerations

### Session Storage
- Store session outside vault (~/whatsapp_session/)
- Never commit session files to git
- Set restrictive permissions (user-only)
- Encrypt session files (optional, future enhancement)

### Credentials
- No passwords stored (session-based authentication)
- QR code scan requires physical phone access
- Session can be revoked from phone

### Privacy
- Only process messages with keywords (minimize data collection)
- Log minimal information (no full message content in logs)
- Respect user privacy settings

---

## Performance Optimization

### Resource Usage
- **Memory**: ~200-300 MB per browser instance
- **CPU**: Low (idle most of the time)
- **Network**: Minimal (only when checking for updates)

### Optimization Tips
1. Reuse browser context (don't restart browser each cycle)
2. Use efficient selectors (data-testid preferred)
3. Minimize DOM queries
4. Cache processed message IDs
5. Close browser when not in use (optional)

---

## References

- Playwright Python Docs: https://playwright.dev/python/
- WhatsApp Web: https://web.whatsapp.com/
- Playwright Stealth: https://github.com/AtuboDad/playwright_stealth

---

**Status**: Research complete - ready for implementation
**Next**: TASK-S027 - Implement session setup script
