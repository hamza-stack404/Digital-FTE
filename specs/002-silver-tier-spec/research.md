# Research: Silver Tier Technology Decisions

**Feature**: Silver Tier - Functional Assistant
**Date**: 2026-02-19
**Status**: Phase 0 Complete

## Overview

This document captures technology decisions, implementation patterns, and risk mitigation strategies for Silver Tier. All decisions build on Bronze Tier foundation and prioritize reliability, security, and maintainability.

## 1. WhatsApp Web Automation

### Decision: Playwright for Browser Automation

**Chosen Approach**: Playwright with Chromium browser
**Rationale**:
- Modern async API (better than Selenium for long-running processes)
- Built-in session persistence via browser contexts
- Headless mode for background operation
- Active maintenance and Python support
- Better anti-detection than older tools

**Alternatives Considered**:
- **Selenium**: Older, more verbose API, less reliable session handling
- **WhatsApp Business API**: Requires business verification, not available for personal accounts
- **Unofficial WhatsApp libraries**: High risk of account ban, unmaintained

**Implementation Pattern**:
```python
from playwright.async_api import async_playwright

async def initialize_whatsapp_session(session_dir):
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=session_dir,
            headless=False  # First run: show QR code
        )
        page = await browser.new_page()
        await page.goto('https://web.whatsapp.com')
        # Wait for QR scan and session establishment
        await page.wait_for_selector('[data-testid="chat-list"]', timeout=120000)
        return browser
```

**Session Persistence Strategy**:
- Store browser context in `~/whatsapp_session/` (outside vault)
- Session survives script restarts (no re-authentication needed)
- Session expires after ~2 weeks of inactivity (WhatsApp policy)
- On expiry: Alert human, require manual QR scan

**Anti-Bot Detection Avoidance**:
- Use persistent browser context (looks like normal browser)
- Add random delays (2-5 seconds) between actions
- Limit check frequency to 30-second intervals
- Don't run during typical "bot hours" (3-5 AM)
- Monitor for CAPTCHA or session warnings

**Rate Limiting**:
- Check for new messages every 30 seconds (configurable)
- Max 2 messages processed per minute
- Exponential backoff on network errors (30s, 60s, 120s)

**Risk Mitigation**:
- **Risk**: WhatsApp detects automation and bans account
  - **Mitigation**: Conservative rate limits, human-like delays, stop immediately on detection
- **Risk**: Session expires during operation
  - **Mitigation**: Detect expiry, log error, alert human, don't attempt auto-login
- **Risk**: WhatsApp Web UI changes break scraping
  - **Mitigation**: Use data-testid selectors (more stable), version lock Playwright, document UI structure

## 2. LinkedIn Integration

### Decision: Playwright Web Scraping (Option A)

**Chosen Approach**: Playwright automation of LinkedIn web interface
**Rationale**:
- No API approval required (LinkedIn API requires company page)
- Faster implementation for hackathon/prototype
- Sufficient for personal account monitoring
- Can be replaced with API in production if needed

**Alternatives Considered**:
- **LinkedIn API**: Requires company page, lengthy approval process, limited to company content
- **Third-party APIs**: Unreliable, often violate LinkedIn ToS, security risk

**Implementation Pattern**:
```python
async def initialize_linkedin_session(session_dir):
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=session_dir,
            headless=True
        )
        page = await browser.new_page()
        await page.goto('https://www.linkedin.com/feed/')
        # Check if logged in
        if await page.locator('[data-testid="login-form"]').count() > 0:
            # Not logged in - alert human
            raise SessionExpiredError("LinkedIn session expired")
        return browser
```

**Rate Limiting Strategy**:
- Check for new activity every 10-15 minutes (configurable)
- Random jitter: ±2 minutes to avoid pattern detection
- Max 100 requests per day (LinkedIn free tier limit)
- Stop immediately if CAPTCHA detected

**Anti-Bot Measures**:
- Random delays between actions (2-5 seconds)
- Vary check intervals (10-15 min range)
- Use realistic user agent strings
- Don't run 24/7 (pause during sleep hours: 1-6 AM)
- Monitor for account warnings

**Content Extraction**:
- Parse notifications for mentions and DMs
- Extract sender name, profile URL, message text
- Capture post context for mentions
- Store raw HTML for debugging

**Risk Mitigation**:
- **Risk**: LinkedIn detects bot and locks account
  - **Mitigation**: Conservative rate limits, stop on CAPTCHA, human-like behavior
- **Risk**: 2FA blocks automated login
  - **Mitigation**: Use persistent session (stay logged in), alert human if session expires
- **Risk**: UI changes break scraping
  - **Mitigation**: Use semantic selectors, version lock, graceful degradation

## 3. Multi-Process Orchestration

### Decision: Python Multiprocessing with Health Monitoring

**Chosen Approach**: Python `multiprocessing.Process` for watcher management
**Rationale**:
- Native Python solution (no external dependencies)
- True process isolation (GIL not an issue)
- Simple process lifecycle management
- Cross-platform (Windows, Linux, Mac)

**Alternatives Considered**:
- **PM2**: Node.js dependency, overkill for 3 processes
- **Supervisor**: Linux-only, complex configuration
- **Threading**: Shared memory issues, GIL contention

**Orchestrator Architecture**:
```python
import multiprocessing as mp
from dataclasses import dataclass
from datetime import datetime

@dataclass
class WatcherProcess:
    name: str
    process: mp.Process
    pid: int
    status: str  # running, crashed, stopped
    last_check: datetime
    restart_count: int

class Orchestrator:
    def __init__(self, config):
        self.watchers = {}
        self.config = config

    def start_watcher(self, name, target_func):
        process = mp.Process(target=target_func, name=name)
        process.start()
        self.watchers[name] = WatcherProcess(
            name=name,
            process=process,
            pid=process.pid,
            status='running',
            last_check=datetime.now(),
            restart_count=0
        )

    def monitor_health(self):
        for name, watcher in self.watchers.items():
            if not watcher.process.is_alive():
                self.handle_crash(name)

    def handle_crash(self, name):
        watcher = self.watchers[name]
        watcher.restart_count += 1

        if watcher.restart_count >= 3:
            # Stop restart attempts, alert human
            watcher.status = 'stopped'
            self.alert_human(f"Watcher {name} crashed 3 times")
        else:
            # Restart with exponential backoff
            time.sleep(30 * watcher.restart_count)
            self.start_watcher(name, watcher.process._target)
```

**Health Monitoring Strategy**:
- Check watcher process status every 60 seconds
- Detect crashes via `process.is_alive()`
- Log all health checks to `Logs/orchestrator.log`
- Update Dashboard.md with watcher status

**Restart Strategy**:
- Wait 30 seconds before first restart (allow graceful shutdown)
- Exponential backoff: 30s, 60s, 120s for subsequent restarts
- After 3 consecutive crashes: Stop restart attempts, alert human
- Reset restart counter after 1 hour of stable operation

**Inter-Process Communication**:
- **Chosen**: File-based (watchers write to vault, orchestrator reads)
- **Rationale**: Simple, observable, no shared memory issues
- **Alternative**: Queues/Pipes (rejected: adds complexity, not needed)

**Resource Monitoring**:
- Use `psutil` to monitor CPU and memory per process
- Alert if any watcher exceeds 500MB memory
- Alert if CPU usage > 50% for > 5 minutes
- Log resource usage every 10 minutes

## 4. MCP Server Integration

### Decision: @modelcontextprotocol/server-gmail

**Chosen Approach**: Official Gmail MCP server from Model Context Protocol
**Rationale**:
- Official implementation (maintained by MCP team)
- OAuth 2.0 security (no password storage)
- Supports send, draft, search, get operations
- Active development and documentation

**Setup Process**:
1. Install MCP server: `npm install -g @modelcontextprotocol/server-gmail`
2. Create Google Cloud project and enable Gmail API
3. Configure OAuth consent screen (internal use)
4. Download credentials.json
5. Run first-time authentication flow
6. Save token.json for automatic refresh

**Configuration**:
```json
// ~/.config/claude-code/mcp_settings.json
{
  "mcpServers": {
    "gmail": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-gmail"],
      "env": {
        "GMAIL_CREDENTIALS_PATH": "/path/to/credentials.json",
        "GMAIL_TOKEN_PATH": "/path/to/token.json"
      }
    }
  }
}
```

**Email Sending Pattern**:
```python
# In Agent Skill: email_composer.md
# Claude generates email draft, creates approval request
# After approval, orchestrator calls MCP:

import subprocess
import json

def send_email_via_mcp(to, subject, body):
    mcp_request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": "send_email",
            "arguments": {
                "to": to,
                "subject": subject,
                "body": body
            }
        },
        "id": 1
    }

    # Log before execution
    log_mcp_action("send_email", mcp_request)

    # Execute via MCP
    result = subprocess.run(
        ["npx", "-y", "@modelcontextprotocol/server-gmail"],
        input=json.dumps(mcp_request),
        capture_output=True,
        text=True
    )

    # Log result
    log_mcp_action("send_email_result", result.stdout)

    return json.loads(result.stdout)
```

**Rate Limiting**:
- Max 50 emails per hour (configurable)
- Counter resets every hour
- Block sends if limit exceeded
- Alert human when approaching limit (45/50)

**Dry-Run Mode**:
- Environment variable: `DRY_RUN=true`
- Logs email content without sending
- Returns mock success response
- Use for testing approval workflow

**Error Handling**:
- Token expired: Attempt automatic refresh, alert if fails
- Network error: Retry with exponential backoff (3 attempts)
- Invalid recipient: Log error, move approval back to Pending_Approval with ERROR prefix
- Rate limit exceeded: Queue for next hour, alert human

## 5. Approval Workflow Design

### Decision: File-Based Approval with Folder Movement

**Chosen Approach**: Human approves by moving files between folders
**Rationale**:
- No CLI interaction required (user-friendly)
- Observable in Obsidian (visual workflow)
- Simple to implement (no database, no UI)
- Audit trail built-in (file history)

**Approval File Format**:
```yaml
---
type: email_send
action: send_email
created: 2026-02-19T10:30:00Z
expires: 2026-02-20T10:30:00Z
priority: medium
risk_level: low
estimated_cost: $0.00
approval_id: APPR_20260219_103000_EMAIL
---

# Approval Request: Send Email to john@example.com

## Action Details
- **Type**: Send Email
- **Recipient**: john@example.com (NEW RECIPIENT)
- **Subject**: Re: Invoice Request
- **Body Preview**: Hi John, Attached is the invoice you requested...

## Context
- **Trigger**: WhatsApp message from John requesting invoice
- **Original Message**: "Can you send me the invoice for last month?"
- **Sender**: John Doe (+1234567890)

## Impact
- **External Action**: Yes (sends email to external recipient)
- **Reversible**: No (email cannot be unsent)
- **Risk Level**: Low (known contact, routine business communication)

## To Approve
Move this file to `/Approved` folder

## To Reject
Move this file to `/Rejected` folder

## To Modify
Edit the email body above, then move to `/Approved`
```

**Expiry Handling**:
- Orchestrator checks expiry timestamps every 60 seconds
- Expired approvals moved to `/Rejected/Expired/`
- Expiry time: 24 hours (configurable per action type)
- Alert human to pending approvals via Dashboard

**Execution Pipeline**:
1. Orchestrator polls `/Approved` every 30 seconds
2. Detects new approval file
3. Validates approval (not expired, valid format)
4. Routes to appropriate MCP server based on action type
5. Executes action
6. Logs result to `Logs/mcp_actions.json`
7. Moves approval file to `/Done` (success) or `/Rejected/Failed` (error)

**Audit Trail**:
- All approval files preserved (never deleted)
- Approval decisions logged with timestamp, user, outcome
- Monthly audit report generated automatically
- Approval patterns analyzed for future automation

## 6. Windows Task Scheduler Integration

### Decision: Task Scheduler XML Templates

**Chosen Approach**: Pre-configured XML task definitions
**Rationale**:
- Native Windows solution (no third-party tools)
- GUI for management (user-friendly)
- Reliable scheduling (OS-level)
- Supports complex triggers (login, time, event)

**Task Types**:
1. **Orchestrator Autostart**: Run on user login
2. **LinkedIn Content Generation**: Monday/Thursday 8:00 AM
3. **Daily Dashboard Summary**: Every day 6:00 AM
4. **Weekly Review**: Sunday 8:00 PM

**XML Template Example**:
```xml
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>2026-02-19T08:00:00</StartBoundary>
      <Enabled>true</Enabled>
      <ScheduleByWeek>
        <DaysOfWeek>
          <Monday />
          <Thursday />
        </DaysOfWeek>
        <WeeksInterval>1</WeeksInterval>
      </ScheduleByWeek>
    </CalendarTrigger>
  </Triggers>
  <Actions>
    <Exec>
      <Command>claude-code</Command>
      <Arguments>--prompt "Generate LinkedIn posts using Skills/linkedin_content_generator.md"</Arguments>
      <WorkingDirectory>C:\Users\...\AI_Employee_Vault</WorkingDirectory>
    </Exec>
  </Actions>
</Task>
```

**Import Process**:
```bash
# Import task via PowerShell
schtasks /create /tn "DigitalFTE_LinkedInContent" /xml "Config/scheduled_tasks/linkedin_content.xml"

# Verify task created
schtasks /query /tn "DigitalFTE_LinkedInContent"
```

**Error Handling**:
- All scheduled tasks log to `/scheduled/task_execution.log`
- Errors logged to `/scheduled/task_errors.log`
- Task Scheduler sends email on failure (optional)
- Dashboard shows last execution time and status

## 7. Session Management

### Decision: Persistent Browser Contexts Outside Vault

**Chosen Approach**: Store sessions in user home directory, exclude from vault
**Rationale**:
- Prevents cloud sync (security risk)
- Survives vault resets
- Standard location for app data
- Easy to backup separately

**Session Storage Locations**:
- WhatsApp: `~/whatsapp_session/`
- LinkedIn: `~/linkedin_session/`
- Permissions: 700 (user-only access)

**Session Lifecycle**:
1. **Initialization**: Run setup script, authenticate manually
2. **Persistence**: Browser context saved automatically
3. **Reuse**: Subsequent runs load existing session
4. **Expiry**: Detect expiry, alert human, require re-authentication
5. **Backup**: Weekly backup to encrypted archive

**Token Refresh Strategy**:
- LinkedIn OAuth tokens refresh automatically (MCP handles)
- WhatsApp sessions don't expire if used regularly
- Check session validity before each operation
- Log session refresh events

## 8. Security Best Practices

### Credential Isolation

**Strategy**: Separate credentials per service, never in code/logs
**Implementation**:
- `.env.silver` for Silver Tier credentials (gitignored)
- MCP servers have own credential stores
- Credentials loaded at runtime only
- No credentials in log files (sanitize before logging)

**Encryption**:
- Session directories: OS-level encryption (BitLocker on Windows)
- Token files: Encrypted with user password (future enhancement)
- Approval files: Plain text (no sensitive data)

**Access Control**:
- File permissions: 700 for session directories
- MCP servers run as user (not root/admin)
- Orchestrator runs as user (not elevated)

## Summary of Key Decisions

| Area | Decision | Rationale |
|------|----------|-----------|
| WhatsApp | Playwright automation | Modern API, session persistence, active maintenance |
| LinkedIn | Playwright web scraping | No API approval needed, faster implementation |
| Orchestration | Python multiprocessing | Native solution, process isolation, cross-platform |
| MCP Server | @modelcontextprotocol/server-gmail | Official implementation, OAuth security |
| Approval | File-based folder movement | User-friendly, observable, simple |
| Scheduling | Windows Task Scheduler | Native, reliable, GUI management |
| Sessions | Persistent browser contexts | Survives restarts, prevents cloud sync |
| Security | Credential isolation + encryption | Defense in depth, minimize attack surface |

## Next Steps

1. Proceed to Phase 1: Create data-model.md with entity definitions
2. Create contracts/ with file format schemas
3. Create quickstart.md with 9-stage implementation guide
4. Run `/sp.tasks` to generate detailed task list
