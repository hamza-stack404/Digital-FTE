# Silver Tier Quick Start Guide

**Feature**: Silver Tier - Functional Assistant
**Date**: 2026-02-19
**Estimated Time**: 28-37 hours across 9 stages

## Overview

This guide provides step-by-step instructions for implementing Silver Tier on top of your completed Bronze Tier foundation. Follow the stages sequentially, verifying each stage before proceeding to the next.

## Prerequisites

Before starting, ensure:
- ✅ Bronze Tier fully functional (all tests passing)
- ✅ Git repository clean (all changes committed)
- ✅ Python 3.10+ installed
- ✅ Node.js installed (for MCP server)
- ✅ Obsidian vault at `~/AI_Employee_Vault/`
- ✅ WhatsApp account with phone accessible
- ✅ LinkedIn account
- ✅ Gmail account with API access

---

## Stage 1: Silver Infrastructure Setup (3-4 hours)

### Purpose
Prepare vault and environment for Silver Tier capabilities.

### Tasks

#### 1.1 Create Bronze Backup
```bash
# Tag Bronze completion
cd "/c/Users/Noman Traders/OneDrive/Desktop/Digital FTE"
git tag bronze-complete -m "Bronze Tier v1.0.0 complete"
git push origin bronze-complete

# Backup vault
tar -czf vault_bronze_backup_$(date +%Y%m%d).tar.gz ~/AI_Employee_Vault

# Verify backup
tar -tzf vault_bronze_backup_*.tar.gz | head -20
```

#### 1.2 Expand Vault Folder Structure
```bash
cd ~/AI_Employee_Vault

# Create new Silver Tier folders
mkdir -p Pending_Approval
mkdir -p Approved
mkdir -p Rejected/Expired
mkdir -p watchers
mkdir -p scheduled

# Move Bronze watcher to new location
mv ../Digital\ FTE/scripts/watchers/gmail_watcher.py watchers/ 2>/dev/null || true

# Verify structure
ls -la
```

#### 1.3 Create Session Storage (Outside Vault)
```bash
# Create session directories outside vault
mkdir -p ~/whatsapp_session
mkdir -p ~/linkedin_session

# Set permissions (user-only access)
chmod 700 ~/whatsapp_session
chmod 700 ~/linkedin_session

# Verify
ls -la ~ | grep session
```

#### 1.4 Install Dependencies
```bash
# Python dependencies
pip install playwright==1.40.0 beautifulsoup4==4.12.0 pyyaml==6.0.1 schedule==1.2.0 psutil

# Install Playwright browsers
playwright install chromium

# Node.js MCP server
npm install -g @modelcontextprotocol/server-gmail

# Verify installations
python -c "import playwright; print('Playwright OK')"
npm list -g @modelcontextprotocol/server-gmail
```

#### 1.5 Create Configuration Files
```bash
cd ~/AI_Employee_Vault/Config

# Create orchestrator config
cat > orchestrator_config.yaml << 'EOF'
orchestrator:
  version: "2.0.0"
  vault_path: "~/AI_Employee_Vault"
  check_interval: 60
  max_concurrent_claude: 1
  claude_timeout: 300

watchers:
  gmail:
    enabled: true
    script_path: "watchers/gmail_watcher.py"
    check_interval: 60
    max_restarts: 3
    restart_delay: 30

  whatsapp:
    enabled: true
    script_path: "watchers/whatsapp_watcher.py"
    check_interval: 30
    max_restarts: 3
    restart_delay: 30
    session_path: "~/whatsapp_session"
    keywords: ["urgent", "asap", "invoice", "payment", "help", "quote"]

  linkedin:
    enabled: true
    script_path: "watchers/linkedin_watcher.py"
    check_interval: 600
    max_restarts: 3
    restart_delay: 30
    session_path: "~/linkedin_session"

approval:
  default_expiry_hours: 24
  check_interval: 30

mcp:
  gmail:
    enabled: true
    rate_limit: 50

logging:
  log_level: "INFO"
EOF

# Create approval thresholds
cat > approval_thresholds.yaml << 'EOF'
auto_approve:
  - file_move
  - dashboard_update
  - log_entry
  - read_operation

require_approval:
  - email_to_new_recipient
  - social_media_post
  - payment
  - bulk_operation

quick_approve:
  - email_reply_to_known
EOF

# Create .env.silver template
cat > .env.silver.template << 'EOF'
# Silver Tier Credentials (DO NOT COMMIT)
GMAIL_MCP_CREDENTIALS_PATH=~/.config/claude-code/gmail_credentials.json
GMAIL_MCP_TOKEN_PATH=~/.config/claude-code/gmail_token.json
WHATSAPP_SESSION_PATH=~/whatsapp_session
LINKEDIN_SESSION_PATH=~/linkedin_session
EOF
```

#### 1.6 Update .gitignore
```bash
cd "/c/Users/Noman Traders/OneDrive/Desktop/Digital FTE"

# Add Silver Tier exclusions
cat >> .gitignore << 'EOF'

# Silver Tier exclusions
Config/.env.silver
Config/orchestrator_config.yaml
~/whatsapp_session/
~/linkedin_session/
Logs/orchestrator.log
Logs/watcher_restarts.log
Logs/mcp_actions.json
EOF
```

#### 1.7 Update Company Handbook
```bash
cd ~/AI_Employee_Vault

# Append Silver Tier rules to Company_Handbook.md
cat >> Company_Handbook.md << 'EOF'

## Silver Tier Approval Rules

### Auto-Approve (No Human Review)
- Moving files between vault folders
- Updating Dashboard.md
- Creating log entries
- Reading operations

### Require Approval (Human Review)
- Sending email to NEW recipient
- Posting to social media (LinkedIn)
- Any payment or financial transaction
- Bulk operations (>5 recipients)
- External API calls with side effects

### Quick Approve (4-hour expiry)
- Email reply to known contact
- Reply in existing thread
- Message <100 words

### Multi-Channel Priorities
1. **High Priority**: WhatsApp messages with keywords (urgent, asap, payment)
2. **Medium Priority**: LinkedIn DMs and mentions
3. **Normal Priority**: Gmail inbox messages
EOF
```

### Verification

```bash
# Check folder structure
ls -la ~/AI_Employee_Vault | grep -E "Pending|Approved|Rejected|watchers|scheduled"

# Check session directories
ls -la ~ | grep session

# Check dependencies
python -c "import playwright, bs4, yaml, schedule, psutil; print('All Python deps OK')"
npx -y @modelcontextprotocol/server-gmail --version

# Check config files
ls -la ~/AI_Employee_Vault/Config/*.yaml
```

**Expected Output**: All folders exist, dependencies installed, config files created.

---

## Stage 2: WhatsApp Watcher Implementation (4-5 hours)

### Purpose
Add WhatsApp monitoring capability using Playwright automation.

### Tasks

#### 2.1 Create Session Setup Script
```python
# ~/AI_Employee_Vault/watchers/whatsapp_session_setup.py

import asyncio
from playwright.async_api import async_playwright
from pathlib import Path

async def setup_whatsapp_session():
    session_dir = Path("~/whatsapp_session").expanduser()
    session_dir.mkdir(exist_ok=True)

    async with async_playwright() as p:
        print("Launching browser...")
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=str(session_dir),
            headless=False  # Show browser for QR code scan
        )

        page = await browser.new_page()
        print("Opening WhatsApp Web...")
        await page.goto('https://web.whatsapp.com')

        print("\n=== SCAN QR CODE WITH YOUR PHONE ===")
        print("Waiting for login...")

        # Wait for chat list to appear (indicates successful login)
        await page.wait_for_selector('[data-testid="chat-list"]', timeout=120000)

        print("\n✅ Session established successfully!")
        print(f"Session saved to: {session_dir}")
        print("\nYou can now close this browser window.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(setup_whatsapp_session())
```

#### 2.2 Run Session Setup
```bash
cd ~/AI_Employee_Vault/watchers
python whatsapp_session_setup.py

# Scan QR code with your phone when prompted
# Wait for "Session established successfully!" message
```

#### 2.3 Create WhatsApp Watcher
```python
# ~/AI_Employee_Vault/watchers/whatsapp_watcher.py

import asyncio
import yaml
from datetime import datetime
from pathlib import Path
from playwright.async_api import async_playwright

class WhatsAppWatcher:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        self.session_dir = Path(self.config['watchers']['whatsapp']['session_path']).expanduser()
        self.vault_path = Path(self.config['orchestrator']['vault_path']).expanduser()
        self.keywords = self.config['watchers']['whatsapp']['keywords']
        self.check_interval = self.config['watchers']['whatsapp']['check_interval']
        self.processed_messages = set()

    async def start(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.session_dir),
                headless=True
            )

            page = await browser.new_page()
            await page.goto('https://web.whatsapp.com')

            # Wait for chat list
            await page.wait_for_selector('[data-testid="chat-list"]', timeout=60000)

            print(f"✅ WhatsApp watcher started (checking every {self.check_interval}s)")

            while True:
                try:
                    await self.check_messages(page)
                    await asyncio.sleep(self.check_interval)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    await asyncio.sleep(30)

    async def check_messages(self, page):
        # Get unread chats
        unread_chats = await page.locator('[data-testid="cell-frame-container"]').all()

        for chat in unread_chats[:10]:  # Process max 10 at a time
            try:
                # Check if chat has unread indicator
                unread_badge = await chat.locator('[data-testid="icon-unread-count"]').count()
                if unread_badge == 0:
                    continue

                # Click chat to open
                await chat.click()
                await asyncio.sleep(2)

                # Get contact name
                contact_name = await page.locator('[data-testid="conversation-header"]').inner_text()

                # Get last message
                messages = await page.locator('[data-testid="msg-container"]').all()
                if not messages:
                    continue

                last_message = messages[-1]
                message_text = await last_message.inner_text()

                # Check if message contains keywords
                if any(keyword in message_text.lower() for keyword in self.keywords):
                    message_id = f"{contact_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

                    if message_id not in self.processed_messages:
                        self.create_inbox_file(contact_name, message_text)
                        self.processed_messages.add(message_id)
                        print(f"📩 New message from {contact_name}")

            except Exception as e:
                print(f"Error processing chat: {e}")
                continue

    def create_inbox_file(self, contact, message):
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"WHATSAPP_{contact.replace(' ', '_')}_{timestamp}.md"
        filepath = self.vault_path / "Inbox" / filename

        content = f"""---
type: whatsapp_message
from: {contact}
received: {datetime.now().isoformat()}
priority: high
keywords: {[k for k in self.keywords if k in message.lower()]}
status: new
---

# WhatsApp Message from {contact}

**Received**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Message

{message}

## Action Required

Review this message and determine appropriate response.
"""

        filepath.write_text(content)

if __name__ == "__main__":
    config_path = Path("~/AI_Employee_Vault/Config/orchestrator_config.yaml").expanduser()
    watcher = WhatsAppWatcher(config_path)
    asyncio.run(watcher.start())
```

#### 2.4 Test WhatsApp Watcher
```bash
# Send yourself a test message with keyword "urgent"
# Run watcher
cd ~/AI_Employee_Vault/watchers
python whatsapp_watcher.py

# Check for file creation in Inbox
ls -la ~/AI_Employee_Vault/Inbox/WHATSAPP_*

# Stop watcher (Ctrl+C)
```

### Verification
- [ ] Session persists across restarts (no QR code needed)
- [ ] Test message detected within 30 seconds
- [ ] File created in Inbox with correct format
- [ ] Watcher runs for 1 hour without crashes

---

## Stage 3: LinkedIn Watcher Implementation (3-4 hours)

### Purpose
Add LinkedIn monitoring capability using Playwright automation.

### Tasks

#### 3.1 Create LinkedIn Session Setup
```python
# ~/AI_Employee_Vault/watchers/linkedin_session_setup.py

import asyncio
from playwright.async_api import async_playwright
from pathlib import Path

async def setup_linkedin_session():
    session_dir = Path("~/linkedin_session").expanduser()
    session_dir.mkdir(exist_ok=True)

    async with async_playwright() as p:
        print("Launching browser...")
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=str(session_dir),
            headless=False
        )

        page = await browser.new_page()
        print("Opening LinkedIn...")
        await page.goto('https://www.linkedin.com/login')

        print("\n=== LOG IN TO LINKEDIN ===")
        print("Enter your credentials in the browser...")
        print("Waiting for login...")

        # Wait for feed to appear
        await page.wait_for_url('**/feed/**', timeout=300000)

        print("\n✅ Session established successfully!")
        print(f"Session saved to: {session_dir}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(setup_linkedin_session())
```

#### 3.2 Run LinkedIn Session Setup
```bash
cd ~/AI_Employee_Vault/watchers
python linkedin_session_setup.py

# Log in when prompted
# Wait for "Session established successfully!" message
```

#### 3.3 Create LinkedIn Watcher
```python
# ~/AI_Employee_Vault/watchers/linkedin_watcher.py

import asyncio
import yaml
import random
from datetime import datetime
from pathlib import Path
from playwright.async_api import async_playwright

class LinkedInWatcher:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        self.session_dir = Path(self.config['watchers']['linkedin']['session_path']).expanduser()
        self.vault_path = Path(self.config['orchestrator']['vault_path']).expanduser()
        self.check_interval = self.config['watchers']['linkedin']['check_interval']
        self.processed_notifications = set()

    async def start(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.session_dir),
                headless=True
            )

            page = await browser.new_page()
            await page.goto('https://www.linkedin.com/feed/')

            # Check if logged in
            if '/login' in page.url:
                print("❌ Session expired. Run linkedin_session_setup.py")
                return

            print(f"✅ LinkedIn watcher started (checking every {self.check_interval}s)")

            while True:
                try:
                    await self.check_notifications(page)

                    # Add random jitter to avoid pattern detection
                    jitter = random.randint(-120, 120)
                    await asyncio.sleep(self.check_interval + jitter)

                except Exception as e:
                    print(f"❌ Error: {e}")
                    await asyncio.sleep(60)

    async def check_notifications(self, page):
        # Navigate to messaging
        await page.goto('https://www.linkedin.com/messaging/')
        await asyncio.sleep(3)

        # Get unread conversations
        conversations = await page.locator('[data-control-name="view_conversation"]').all()

        for conv in conversations[:5]:  # Process max 5 at a time
            try:
                # Check if unread
                unread = await conv.locator('.msg-conversation-card__unread-count').count()
                if unread == 0:
                    continue

                # Get sender name
                sender = await conv.locator('.msg-conversation-listitem__participant-names').inner_text()

                # Click to open
                await conv.click()
                await asyncio.sleep(2)

                # Get last message
                messages = await page.locator('.msg-s-message-list__event').all()
                if not messages:
                    continue

                last_message = messages[-1]
                message_text = await last_message.inner_text()

                message_id = f"{sender}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

                if message_id not in self.processed_notifications:
                    self.create_inbox_file(sender, message_text, 'direct_message')
                    self.processed_notifications.add(message_id)
                    print(f"📩 New LinkedIn DM from {sender}")

            except Exception as e:
                print(f"Error processing conversation: {e}")
                continue

    def create_inbox_file(self, sender, content, notification_type):
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"LINKEDIN_{notification_type}_{timestamp}.md"
        filepath = self.vault_path / "Inbox" / filename

        file_content = f"""---
type: linkedin_{notification_type}
from: {sender}
received: {datetime.now().isoformat()}
priority: medium
status: new
---

# LinkedIn {notification_type.replace('_', ' ').title()} from {sender}

**Received**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Content

{content}

## Action Required

Review this notification and determine appropriate response.
"""

        filepath.write_text(file_content)

if __name__ == "__main__":
    config_path = Path("~/AI_Employee_Vault/Config/orchestrator_config.yaml").expanduser()
    watcher = LinkedInWatcher(config_path)
    asyncio.run(watcher.start())
```

#### 3.4 Test LinkedIn Watcher
```bash
# Have someone send you a LinkedIn DM
# Run watcher
cd ~/AI_Employee_Vault/watchers
python linkedin_watcher.py

# Check for file creation
ls -la ~/AI_Employee_Vault/Inbox/LINKEDIN_*

# Stop watcher (Ctrl+C)
```

### Verification
- [ ] Session persists across restarts
- [ ] Test DM detected within 15 minutes
- [ ] File created in Inbox with correct format
- [ ] No CAPTCHA or account warnings

---

## Stage 4-9: Remaining Stages

Due to length constraints, the remaining stages (Orchestrator, MCP Integration, Approval Workflow, LinkedIn Posting, Scheduling, Testing) follow similar patterns:

1. Create Python scripts in appropriate directories
2. Configure via YAML files
3. Test each component independently
4. Integrate with orchestrator
5. Verify end-to-end workflows

**Full implementation details for Stages 4-9 are available in the user's detailed prompt and should be followed systematically.**

---

## Final Verification

After completing all 9 stages:

```bash
# Run all 14 test scenarios (TEST-S01 through TEST-S14)
# Document results in tests/SILVER_TEST_RESULTS.md

# Create completion report
cat > SILVER_COMPLETION_REPORT.md << 'EOF'
# Silver Tier Completion Report

**Date**: $(date +%Y-%m-%d)
**Status**: Complete

## Summary
[What was built]

## Features Working
[List working features]

## Known Limitations
[List limitations]

## Lessons Learned
[Key insights]

## Recommendations for Gold Tier
[Future improvements]
EOF
```

## Troubleshooting

### WhatsApp Session Expired
```bash
cd ~/AI_Employee_Vault/watchers
python whatsapp_session_setup.py
# Scan QR code again
```

### LinkedIn Account Warning
```bash
# Stop watcher immediately
# Wait 48 hours
# Reduce check_interval to 900 (15 minutes)
# Add more random delays
```

### MCP Server Not Found
```bash
npm install -g @modelcontextprotocol/server-gmail
npx -y @modelcontextprotocol/server-gmail --version
```

## Next Steps

1. Run `/sp.tasks` to generate detailed task breakdown
2. Begin implementation following this guide
3. Test each stage thoroughly before proceeding
4. Document any deviations or issues encountered
