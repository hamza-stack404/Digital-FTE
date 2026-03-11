# Gold Tier Quick Start Guide

**Feature**: Gold Tier - Autonomous Business Partner
**Date**: 2026-03-11
**Prerequisites**: Bronze Tier and Silver Tier fully operational

## Overview

This guide walks you through setting up and using Gold Tier features: Odoo accounting, Facebook/Instagram social media management, Google Calendar integration, weekly CEO briefings, and autonomous task completion.

**Estimated Setup Time**: 2-3 hours
**Skill Level**: Intermediate (Docker, API configuration)

---

## Prerequisites Checklist

Before starting Gold Tier setup, ensure you have:

- ✅ Bronze Tier operational (vault structure, filesystem watcher)
- ✅ Silver Tier operational (email automation, orchestrator)
- ✅ Docker Desktop installed (for Odoo)
- ✅ Facebook Page with admin access
- ✅ Instagram Business Account linked to Facebook Page
- ✅ Google Calendar account (personal and/or business)
- ✅ Python 3.10+ with virtual environment
- ✅ 10GB free disk space (for Odoo)

---

## Phase 1: Odoo Setup (45 minutes)

### Step 1.1: Install Docker Desktop

**Windows**:
```bash
# Download from https://www.docker.com/products/docker-desktop
# Install and restart computer
# Verify installation
docker --version
docker-compose --version
```

### Step 1.2: Create Odoo Project Directory

```bash
mkdir -p ~/odoo_project
cd ~/odoo_project
```

### Step 1.3: Create docker-compose.yml

Create `~/odoo_project/docker-compose.yml`:

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:13
    environment:
      POSTGRES_DB: ai_employee_accounting
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
    restart: unless-stopped

  odoo:
    image: odoo:19.0
    depends_on:
      - postgres
    ports:
      - "127.0.0.1:8069:8069"
    environment:
      HOST: postgres
      USER: odoo
      PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons
    restart: unless-stopped

volumes:
  odoo-db-data:
  odoo-web-data:
```

### Step 1.4: Create .env File

Create `~/odoo_project/.env`:

```bash
POSTGRES_PASSWORD=your_secure_password_here
```

**Security Note**: Use a strong password (16+ characters, mixed case, numbers, symbols)

### Step 1.5: Start Odoo

```bash
cd ~/odoo_project
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f odoo
```

### Step 1.6: Initial Odoo Configuration

1. Open browser: http://localhost:8069
2. Create database: `ai_employee_accounting`
3. Set admin password (save in password manager)
4. Select country and language
5. Install modules:
   - Accounting
   - Invoicing
   - Expenses
   - Contacts

**Expected Result**: Odoo dashboard accessible at http://localhost:8069

---

## Phase 2: Facebook/Instagram API Setup (30 minutes)

### Step 2.1: Create Facebook App

1. Go to https://developers.facebook.com/apps
2. Click "Create App"
3. Select "Business" type
4. App name: "Digital FTE Social Manager"
5. Add products: "Facebook Login", "Instagram Basic Display"

### Step 2.2: Get Access Tokens

**Facebook Page Access Token**:
1. In Facebook App dashboard → Tools → Graph API Explorer
2. Select your Facebook Page
3. Add permissions: `pages_manage_posts`, `pages_read_engagement`
4. Generate token
5. Click "Access Token Debugger" → Extend token (60 days)
6. Copy long-lived token

**Instagram Account ID**:
1. Graph API Explorer: `GET /me/accounts`
2. Find your page ID
3. `GET /{page-id}?fields=instagram_business_account`
4. Copy Instagram account ID

### Step 2.3: Store Credentials

Add to `~/AI_Employee_Vault/Config/.env`:

```bash
FACEBOOK_ACCESS_TOKEN=your_facebook_token_here
FACEBOOK_PAGE_ID=your_page_id_here
INSTAGRAM_ACCOUNT_ID=your_instagram_account_id_here
```

**Expected Result**: Tokens stored securely, ready for MCP server

---

## Phase 3: Google Calendar API Setup (20 minutes)

### Step 3.1: Create Google Cloud Project

1. Go to https://console.cloud.google.com
2. Create new project: "Digital FTE Calendar"
3. Enable Google Calendar API
4. Create OAuth 2.0 credentials (Desktop app)
5. Download credentials JSON

### Step 3.2: Store Credentials

```bash
# Copy downloaded credentials
cp ~/Downloads/credentials.json ~/AI_Employee_Vault/Config/google_calendar_credentials.json
```

### Step 3.3: First-Time Authorization

```bash
# Will be done automatically on first MCP server start
# Browser will open for OAuth consent
# Grant calendar read permissions
```

**Expected Result**: OAuth token stored, calendar access granted

---

## Phase 4: MCP Servers Setup (30 minutes)

### Step 4.1: Install MCP Dependencies

```bash
cd ~/AI_Employee_Vault
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

pip install facebook-sdk==3.1.0
pip install google-api-python-client==2.108.0
pip install google-auth-oauthlib==1.2.0
pip install xmlrpc  # for Odoo
```

### Step 4.2: Create MCP Server Directory Structure

```bash
mkdir -p ~/AI_Employee_Vault/mcp_servers/{odoo_mcp,social_mcp,browser_mcp}
```

### Step 4.3: Configure MCP in Claude Code

Add to Claude Code MCP configuration:

```json
{
  "mcpServers": {
    "odoo": {
      "command": "python",
      "args": ["~/AI_Employee_Vault/mcp_servers/odoo_mcp/server.py"],
      "env": {
        "ODOO_URL": "http://localhost:8069",
        "ODOO_DB": "ai_employee_accounting",
        "ODOO_USERNAME": "admin",
        "ODOO_PASSWORD": "${ODOO_PASSWORD}"
      }
    },
    "social": {
      "command": "python",
      "args": ["~/AI_Employee_Vault/mcp_servers/social_mcp/server.py"],
      "env": {
        "FACEBOOK_ACCESS_TOKEN": "${FACEBOOK_ACCESS_TOKEN}",
        "FACEBOOK_PAGE_ID": "${FACEBOOK_PAGE_ID}",
        "INSTAGRAM_ACCOUNT_ID": "${INSTAGRAM_ACCOUNT_ID}"
      }
    },
    "browser": {
      "command": "python",
      "args": ["~/AI_Employee_Vault/mcp_servers/browser_mcp/server.py"],
      "env": {
        "GOOGLE_CALENDAR_CREDENTIALS": "~/AI_Employee_Vault/Config/google_calendar_credentials.json"
      }
    }
  }
}
```

**Expected Result**: MCP servers configured, ready to start

---

## Phase 5: Vault Structure Setup (15 minutes)

### Step 5.1: Create Gold Tier Folders

```bash
cd ~/AI_Employee_Vault

# Accounting folders
mkdir -p Accounting/{Invoices,Expenses/{Pending,Approved},Revenue,Reports}

# Business intelligence
mkdir -p Briefings

# Social media
mkdir -p Social_Media/{Drafts,Approved,Scheduled,Posted,Analytics}

# Business goals
mkdir -p Business_Goals

# Odoo sync staging
mkdir -p Odoo_Sync

# Autonomous tasks
mkdir -p Active_Tasks
```

### Step 5.2: Create Initial Configuration Files

**Expense Categories** (`Accounting/Config/expense_categories.json`):

```json
{
  "categories": [
    "Office Supplies",
    "Technology",
    "Meals & Entertainment",
    "Travel",
    "Professional Services",
    "Marketing",
    "Utilities",
    "Rent",
    "Insurance",
    "Miscellaneous"
  ],
  "vendor_patterns": {
    "amazon": "Office Supplies",
    "aws": "Technology",
    "starbucks": "Meals & Entertainment"
  }
}
```

**Business Goals** (`Business_Goals/Business_Goals.md`):

```markdown
# Business Goals 2026

## Q1 Goals
- [ ] Increase revenue by 20%
- [ ] Reduce operational costs by 15%
- [ ] Improve social media engagement by 25%

## KPIs
- Monthly Recurring Revenue (MRR)
- Customer Acquisition Cost (CAC)
- Social Media Engagement Rate
```

**Expected Result**: Vault structure ready for Gold Tier operations

---

## Phase 6: Test Gold Tier Features (30 minutes)

### Test 1: Odoo Connection

Ask Claude:
```
Please test the Odoo MCP connection and create a draft invoice for "Test Client" with one line item: "Consulting Services, 10 hours at $150/hour"
```

**Expected**: Draft invoice created in Odoo, visible at http://localhost:8069

### Test 2: Expense Categorization

Create test expense file in `Accounting/Expenses/Pending/`:

```markdown
---
expense_id: TEST-001
amount: 89.99
date: 2026-03-11
vendor: Amazon
description: Office supplies - printer paper
approval_status: pending
---

# Expense: Office Supplies

Please review and approve this expense.
```

Ask Claude:
```
Please categorize and process the expense in Accounting/Expenses/Pending/
```

**Expected**: Expense auto-categorized as "Office Supplies", moved to Approved

### Test 3: Social Media Draft

Ask Claude:
```
Create a social media post draft for Facebook and Instagram: "Excited to announce our new service! #business #growth"
```

**Expected**: Draft created in `Social_Media/Drafts/`, ready for approval

### Test 4: Calendar Availability

Ask Claude:
```
Check my calendar availability for tomorrow between 2pm and 5pm
```

**Expected**: Free/busy periods returned from Google Calendar

### Test 5: Weekly Briefing (Dry Run)

Ask Claude:
```
Generate a test weekly briefing based on current data
```

**Expected**: Briefing markdown created in `Briefings/` with financial summary

---

## Daily Usage Workflow

### Morning Routine (5 minutes)

1. **Start Orchestrator**:
```bash
cd ~/AI_Employee_Vault
python scripts/orchestrator.py
```

2. **Check Dashboard**:
   - Open Obsidian
   - Review `Dashboard.md` for overnight activity
   - Check `Needs_Action/` for items requiring attention

3. **Process Inbox**:
   - Ask Claude: "Process all items in Inbox/"

### Expense Approval (2 minutes)

1. Review expenses in `Accounting/Expenses/Pending/`
2. Move approved expenses to `Accounting/Expenses/Approved/`
3. Orchestrator automatically posts to Odoo

### Invoice Creation (5 minutes)

1. Ask Claude: "Create invoice for [Client] for [services]"
2. Review draft in Odoo: http://localhost:8069
3. Approve in vault: move to `Accounting/Invoices/Approved/`
4. Claude sends invoice to client

### Social Media Posting (3 minutes)

1. Ask Claude: "Create post about [topic] for Facebook and Instagram"
2. Review draft in `Social_Media/Drafts/`
3. Move to `Social_Media/Approved/`
4. Claude publishes to platforms

### Weekly Review (15 minutes, Sundays)

1. Weekly briefing auto-generated Sunday evening
2. Review in `Briefings/YYYY-MM-DD_Weekly_Briefing.md`
3. Act on recommendations
4. Update business goals if needed

---

## Troubleshooting

### Odoo Not Starting

```bash
# Check Docker status
docker-compose ps

# View logs
docker-compose logs odoo

# Restart
docker-compose restart

# Full reset (WARNING: deletes data)
docker-compose down -v
docker-compose up -d
```

### Facebook API Errors

**Token Expired**:
- Regenerate long-lived token (60 days)
- Update `.env` file
- Restart social MCP server

**Rate Limit**:
- Wait 1 hour for reset
- Reduce posting frequency

### Google Calendar Not Connecting

**OAuth Error**:
- Delete `Config/google_calendar_token.json`
- Restart browser MCP server
- Re-authorize in browser

### MCP Server Not Responding

```bash
# Check MCP server logs
tail -f ~/AI_Employee_Vault/Logs/odoo_mcp_*.log
tail -f ~/AI_Employee_Vault/Logs/social_mcp_*.log
tail -f ~/AI_Employee_Vault/Logs/browser_mcp_*.log

# Restart orchestrator
pkill -f orchestrator.py
python scripts/orchestrator.py
```

---

## Backup Strategy

### Daily Automated Backup

Create `~/odoo_project/backup.sh`:

```bash
#!/bin/bash
DATE=$(date +%Y%m%d)
BACKUP_DIR=~/odoo_backups

mkdir -p $BACKUP_DIR

# Backup PostgreSQL
docker exec odoo-postgres pg_dump -U odoo ai_employee_accounting > $BACKUP_DIR/odoo_backup_$DATE.sql

# Compress
gzip $BACKUP_DIR/odoo_backup_$DATE.sql

# Delete backups older than 30 days
find $BACKUP_DIR -name "odoo_backup_*.sql.gz" -mtime +30 -delete

echo "Backup completed: $BACKUP_DIR/odoo_backup_$DATE.sql.gz"
```

**Schedule with cron** (Linux/Mac) or Task Scheduler (Windows):
```bash
# Run daily at 2am
0 2 * * * ~/odoo_project/backup.sh
```

### Manual Backup

```bash
# Backup Odoo
cd ~/odoo_project
docker-compose exec postgres pg_dump -U odoo ai_employee_accounting > backup_manual.sql

# Backup vault
cd ~
tar -czf AI_Employee_Vault_backup_$(date +%Y%m%d).tar.gz AI_Employee_Vault/
```

---

## Performance Optimization

### Odoo Performance

- Allocate 2GB RAM minimum to Docker
- Enable PostgreSQL query optimization
- Regular database vacuum (monthly)

### MCP Server Performance

- Cache calendar data (15 minutes)
- Batch social media API calls
- Use connection pooling for Odoo

### Vault Performance

- Keep Inbox/ folder clean (process daily)
- Archive old briefings (>90 days) to `Briefings/Archive/`
- Compress old logs (>30 days)

---

## Security Best Practices

1. **Never commit `.env` files to git**
2. **Use strong passwords** (16+ characters)
3. **Rotate API tokens** every 60 days
4. **Keep Docker images updated** (monthly)
5. **Review audit logs** weekly
6. **Backup encryption keys** securely
7. **Limit Odoo to localhost** (no external access)

---

## Next Steps

After Gold Tier is operational:

1. **Customize expense categories** for your business
2. **Set up business goals and KPIs**
3. **Configure weekly briefing preferences**
4. **Train expense categorization** with corrections
5. **Optimize social media posting schedule**
6. **Review and refine approval workflows**

---

## Getting Help

- **Documentation**: See `specs/001-gold-tier-spec/`
- **Logs**: Check `~/AI_Employee_Vault/Logs/`
- **Odoo Docs**: https://www.odoo.com/documentation/19.0/
- **Facebook API**: https://developers.facebook.com/docs/graph-api/
- **Google Calendar API**: https://developers.google.com/calendar/api

---

## Success Checklist

After completing setup, verify:

- ✅ Odoo accessible at http://localhost:8069
- ✅ Can create draft invoices via Claude
- ✅ Expenses auto-categorize correctly
- ✅ Social media posts reach Drafts folder
- ✅ Calendar availability checks work
- ✅ MCP servers respond to health checks
- ✅ Daily backups running
- ✅ Orchestrator managing workflows
- ✅ Dashboard updates in real-time

**Congratulations! Gold Tier is operational.** 🎉
