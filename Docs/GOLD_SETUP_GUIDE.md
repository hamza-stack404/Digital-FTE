# Gold Tier Setup Guide

**Version**: 1.0
**Last Updated**: 2026-03-11
**Tier**: Gold (Production-Grade)

---

## Overview

This guide walks you through setting up Gold Tier features on top of your existing Silver Tier installation. Gold Tier adds:

- **Odoo Accounting**: Complete financial management system
- **Facebook & Instagram**: Social media monitoring and engagement
- **Google Calendar**: Time management and scheduling
- **Business Intelligence**: Weekly CEO briefings with insights
- **Advanced Automation**: Ralph Wiggum loop, circuit breakers, error recovery

**Estimated Setup Time**: 4-6 hours
**Prerequisites**: Silver Tier fully functional

---

## Pre-Installation Checklist

Before starting Gold Tier setup, verify:

- [ ] Silver Tier is complete and working
- [ ] All Silver watchers running (Gmail, WhatsApp, LinkedIn)
- [ ] Orchestrator managing watchers successfully
- [ ] MCP email sending works
- [ ] Approval workflow tested
- [ ] System uptime 95%+ over past week
- [ ] Git repository clean (all Silver committed)
- [ ] Backup created: `vault_silver_backup.tar.gz`
- [ ] Git tagged: `silver-complete`
- [ ] At least 20GB free disk space
- [ ] Port 8069 available (for Odoo)

**If any item is unchecked, stabilize Silver first before proceeding.**

---

## Installation Overview

Gold Tier installation follows these stages:

1. **Pre-Implementation** (30 min): Verify prerequisites, create backups
2. **Odoo Installation** (60-90 min): Install and configure Odoo
3. **Odoo MCP Server** (30 min): Set up Odoo integration
4. **Social Media Setup** (60 min): Configure Facebook/Instagram
5. **Calendar Integration** (30 min): Set up Google Calendar
6. **Business Intelligence** (30 min): Configure BI engine
7. **Testing & Validation** (60 min): Comprehensive testing
8. **Production Deployment** (30 min): Final deployment

**Total Time**: 4-6 hours (depending on experience)

---

## Stage 1: Pre-Implementation (30 minutes)

### 1.1 Verify Silver Tier Completion

```bash
# Check watcher processes
ps aux | grep watcher

# Check orchestrator
ps aux | grep orchestrator

# Review logs for errors
tail -100 ~/AI_Employee_Vault/Logs/orchestrator.log

# Check git status
cd ~/AI_Employee_Vault
git status
```

**Expected**: All Silver watchers running, no errors in logs, git clean.

### 1.2 Create Silver Completion Snapshot

```bash
cd ~/AI_Employee_Vault
git tag silver-complete
git push origin silver-complete

cd ~
tar -czf vault_silver_backup.tar.gz AI_Employee_Vault/
ls -lh vault_silver_backup.tar.gz
```

**Expected**: Backup file >100MB, can list contents.

### 1.3 Document Silver Final State

Create `SILVER_FINAL_STATE.md` documenting:
- All working features
- Performance metrics
- Known issues
- Configuration details
- Lessons learned

### 1.4 Verify System Requirements

```bash
# Check disk space (need 20GB+)
df -h ~

# Check port 8069 available
sudo lsof -i :8069
# Should return nothing if port free

# Check Docker installed (if using Docker for Odoo)
docker --version
docker-compose --version
```

**Expected**: 20GB+ free, port 8069 available, Docker installed.

---

## Stage 2: Odoo Installation (60-90 minutes)

### 2.1 Choose Installation Method

**Option A: Docker (Recommended for hackathon/testing)**
- Pros: Easier backup/restore, isolated, portable
- Cons: Requires Docker knowledge, slight overhead

**Option B: Native (Recommended for production)**
- Pros: Better performance, simpler networking
- Cons: Harder to backup, system dependencies

**Decision**: [Choose one and proceed with corresponding section]

### 2.2 Docker Installation (Option A)

#### Create Project Structure
```bash
mkdir -p ~/odoo_project/config
mkdir -p ~/odoo_project/addons
mkdir -p ~/odoo_backups
chmod 755 ~/odoo_project
```

#### Create Environment File
```bash
cd ~/odoo_project

# Generate strong password
openssl rand -base64 32

# Create .env file
cat > .env << 'EOF'
DB_PASSWORD=PASTE_GENERATED_PASSWORD_HERE
EOF

chmod 600 .env
```

#### Create docker-compose.yml
```bash
cat > docker-compose.yml << 'EOF'
version: '3.1'
services:
  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=${DB_PASSWORD}
      - POSTGRES_USER=odoo
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
    restart: unless-stopped

  odoo:
    image: odoo:19.0
    depends_on:
      - db
    ports:
      - "8069:8069"
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=${DB_PASSWORD}
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons
    restart: unless-stopped

volumes:
  odoo-db-data:
  odoo-web-data:
EOF
```

#### Start Odoo
```bash
docker-compose up -d

# Check status
docker-compose ps

# Check logs (wait for "HTTP service running")
docker-compose logs -f odoo
```

**Expected**: Both containers running, logs show "HTTP service (werkzeug) running on".

### 2.3 Create Odoo Database

1. Open browser to `http://localhost:8069`
2. Fill database creation form:
   - **Master Password**: Generate strong password (save in password manager)
   - **Database Name**: `ai_employee_accounting`
   - **Email**: your@email.com
   - **Password**: Strong admin password (save in password manager)
   - **Language**: English
   - **Country**: Your country
   - **Demo data**: Do NOT load
3. Click "Create Database"
4. Wait 2-3 minutes for initialization

**Expected**: Database created, can login as admin.

### 2.4 Install Accounting Modules

1. Login to Odoo as admin
2. Go to **Apps** menu
3. Search "Accounting"
4. Click **Install** on Accounting app
5. Wait for installation
6. Search "Invoicing"
7. Click **Install** on Invoicing app

**Expected**: Accounting and Invoicing menus appear in top bar.

### 2.5 Configure Chart of Accounts

1. Go to **Accounting > Configuration > Settings**
2. Under "Fiscal Periods" set fiscal year
3. Under "Chart of Accounts" choose template (e.g., US GAAP)
4. Click **Save**
5. Go to **Accounting > Configuration > Chart of Accounts**
6. Verify accounts created

**Expected**: Chart of accounts populated with standard accounts.

### 2.6 Create API User

1. Go to **Settings > Users & Companies > Users**
2. Click **Create**
3. Fill in:
   - **Name**: AI Employee API
   - **Login**: `ai_employee_api`
   - **Password**: Generate strong password (save in password manager)
4. **Access Rights**:
   - Accounting: User (not Admin)
   - Invoicing: User
   - Sales: User
5. Click **Save**

**Expected**: API user appears in user list.

### 2.7 Test API Authentication

Create test script:
```bash
cat > ~/test_odoo_api.py << 'EOF'
import xmlrpc.client

url = 'http://localhost:8069'
db = 'ai_employee_accounting'
username = 'ai_employee_api'
password = 'YOUR_API_PASSWORD'

common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
uid = common.authenticate(db, username, password, {})

print(f"Authenticated! User ID: {uid}")

models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')
partners = models.execute_kw(
    db, uid, password,
    'res.partner', 'search_read',
    [[]], {'fields': ['name'], 'limit': 5}
)
print(f"Found {len(partners)} partners")
EOF

python ~/test_odoo_api.py
```

**Expected**: "Authenticated! User ID: [number]" and partner count.

### 2.8 Set Up Backups

Create backup script:
```bash
cat > ~/AI_Employee_Vault/scripts/backup_odoo.sh << 'EOF'
#!/bin/bash

BACKUP_DIR=~/odoo_backups
DATE=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_FILE="$BACKUP_DIR/odoo_backup_$DATE.sql.gz"

# Backup database
docker exec odoo_project_db_1 pg_dump -U odoo ai_employee_accounting | gzip > "$BACKUP_FILE"

echo "Backup created: $BACKUP_FILE"

# Delete backups older than 30 days
find "$BACKUP_DIR" -name "odoo_backup_*.sql.gz" -mtime +30 -delete

echo "Old backups cleaned up"
EOF

chmod +x ~/AI_Employee_Vault/scripts/backup_odoo.sh

# Test backup
~/AI_Employee_Vault/scripts/backup_odoo.sh
```

**Expected**: Backup file created in ~/odoo_backups/.

### 2.9 Schedule Daily Backups

```bash
# Add to crontab
crontab -e

# Add this line:
0 2 * * * ~/AI_Employee_Vault/scripts/backup_odoo.sh >> ~/odoo_backups/backup.log 2>&1

# Verify
crontab -l
```

**Expected**: Cron entry exists, will run daily at 2 AM.

---

## Stage 3: Odoo MCP Server (30 minutes)

### 3.1 Create .env.gold File

```bash
cd ~/AI_Employee_Vault
cp config/.env.gold.template .env.gold
chmod 600 .env.gold

# Edit .env.gold with your actual values
nano .env.gold
```

Fill in:
- `ODOO_URL=http://localhost:8069`
- `ODOO_DB=ai_employee_accounting`
- `ODOO_USERNAME=ai_employee_api`
- `ODOO_API_KEY=[your API user password]`
- `ODOO_MASTER_PASSWORD=[your master password]`
- `DB_PASSWORD=[your DB password]`

### 3.2 Install MCP Server Dependencies

```bash
cd ~/AI_Employee_Vault/mcp_servers/odoo_mcp
pip install -r requirements.txt
```

### 3.3 Test Odoo MCP Server

```bash
python server.py
# Press Ctrl+C after seeing "Starting Odoo MCP Server..."
```

**Expected**: Server starts without errors.

### 3.4 Register MCP Server with Claude Code

Add to `~/.config/claude-code/mcp_settings.json`:
```json
{
  "mcpServers": {
    "odoo": {
      "command": "python",
      "args": ["/path/to/AI_Employee_Vault/mcp_servers/odoo_mcp/server.py"],
      "env": {
        "PYTHONPATH": "/path/to/AI_Employee_Vault"
      }
    }
  }
}
```

### 3.5 Test MCP Integration

In Claude Code, try:
```
Create an invoice for Test Client for $100 for consulting services.
```

**Expected**: Invoice created in Odoo (draft state).

---

## Stage 4: Social Media Setup (60 minutes)

### 4.1 Facebook Setup

1. Go to https://developers.facebook.com/
2. Create app (Business type)
3. Add Facebook Login product
4. Generate Page Access Token with permissions:
   - pages_show_list
   - pages_read_engagement
   - pages_manage_posts
   - pages_manage_metadata
5. Exchange for long-lived token (60 days)
6. Add to .env.gold:
   ```
   FACEBOOK_ACCESS_TOKEN=your_token_here
   FACEBOOK_PAGE_ID=your_page_id_here
   ```

### 4.2 Instagram Setup

1. Connect Instagram Business Account to Facebook Page
2. Get Instagram Account ID from Facebook Graph API Explorer
3. Add to .env.gold:
   ```
   INSTAGRAM_ACCOUNT_ID=your_account_id_here
   ```

### 4.3 Install Social Media MCP Dependencies

```bash
cd ~/AI_Employee_Vault/mcp_servers/social_mcp
pip install -r requirements.txt
```

### 4.4 Test Social Media MCP

```bash
python server.py
# Press Ctrl+C after seeing "Starting Social Media MCP Server..."
```

**Expected**: Server starts without errors.

---

## Stage 5: Calendar Integration (30 minutes)

### 5.1 Google Cloud Setup

1. Go to https://console.cloud.google.com/
2. Create new project
3. Enable Google Calendar API
4. Create OAuth 2.0 credentials (Desktop app)
5. Download credentials.json
6. Save to `~/AI_Employee_Vault/.google_credentials.json`

### 5.2 Install Browser MCP Dependencies

```bash
cd ~/AI_Employee_Vault/mcp_servers/browser_mcp
pip install -r requirements.txt
playwright install chromium
```

### 5.3 First-Time Authorization

```bash
python calendar_client.py
# Browser will open for authorization
# Grant permissions
# Token saved to .google_token.pickle
```

**Expected**: Authorization successful, token saved.

---

## Stage 6: Business Intelligence (30 minutes)

### 6.1 Install BI Dependencies

```bash
cd ~/AI_Employee_Vault/business_intelligence
pip install -r requirements.txt  # If requirements.txt exists
```

### 6.2 Customize Business Goals

Edit `~/AI_Employee_Vault/Business_Goals/Business_Goals.md` with your actual goals.

Edit `~/AI_Employee_Vault/Business_Goals/KPIs.md` with your target metrics.

### 6.3 Test Weekly Audit

```bash
python weekly_audit.py --vault-path ~/AI_Employee_Vault --days 7
```

**Expected**: Briefing generated in ~/AI_Employee_Vault/Briefings/.

---

## Stage 7: Testing & Validation (60 minutes)

### 7.1 Component Testing

Test each component individually:

**Odoo MCP**:
```
- Create test invoice
- Record test expense
- Query revenue
- Get outstanding invoices
```

**Social Media MCP**:
```
- Create post draft
- Check engagement metrics
- Optimize content
```

**Browser MCP**:
```
- Check calendar availability
- Get upcoming events
- Suggest meeting times
```

### 7.2 Integration Testing

Test workflows end-to-end:

**Invoice Workflow**:
1. Create invoice via Claude Code
2. Review in Odoo
3. Approve and post
4. Verify in financial reports

**Expense Workflow**:
1. Record expense
2. Verify categorization
3. Check approval workflow
4. Confirm in Odoo

**Social Media Workflow**:
1. Create post draft
2. Review and approve
3. Publish to platforms
4. Check engagement

### 7.3 Watcher Testing

Start watchers and verify:

```bash
# Start accounting watcher
python watchers/accounting_watcher.py ~/AI_Employee_Vault &

# Start Facebook watcher
python watchers/facebook_watcher.py &

# Start Instagram watcher
python watchers/instagram_watcher.py &

# Check processes
ps aux | grep watcher
```

**Expected**: All watchers running, no errors in logs.

---

## Stage 8: Production Deployment (30 minutes)

### 8.1 Start Gold Tier Orchestrator

```bash
python orchestrator_gold.py --vault-path ~/AI_Employee_Vault
```

**Expected**: All watchers start, orchestrator enters main loop.

### 8.2 Verify System Status

```bash
python orchestrator_gold.py --status
```

**Expected**: All components showing green (running).

### 8.3 Schedule Weekly BI Audit

Orchestrator automatically runs weekly audit. Verify schedule:
```bash
# Check orchestrator logs
tail -f ~/AI_Employee_Vault/Logs/orchestrator_gold.log
```

### 8.4 Final Verification

- [ ] All watchers running
- [ ] All MCP servers accessible
- [ ] Odoo accessible at http://localhost:8069
- [ ] Test invoice creation works
- [ ] Test expense recording works
- [ ] Test social media post creation works
- [ ] Test calendar queries work
- [ ] Weekly audit generates briefing
- [ ] All logs clean (no errors)

---

## Post-Installation

### Create Git Tag

```bash
cd ~/AI_Employee_Vault
git add .
git commit -m "Gold Tier implementation complete"
git tag gold-tier-complete
git push origin gold-tier-complete
```

### Create Final Backup

```bash
cd ~
tar -czf vault_gold_complete.tar.gz AI_Employee_Vault/
```

### Documentation

Review and familiarize yourself with:
- Skills/odoo_integration.md
- Skills/social_media.md
- Skills/calendar_integration.md
- Skills/accounting.md

---

## Troubleshooting

See `GOLD_TROUBLESHOOTING.md` for common issues and solutions.

---

**Congratulations! Gold Tier is now installed and running.**

Next steps:
1. Monitor system for 24 hours
2. Review first CEO briefing
3. Customize business goals and KPIs
4. Train on approval workflows
5. Optimize based on usage patterns

---

**Last Updated**: 2026-03-11
**Version**: 1.0
**Support**: See documentation in Skills/ folder
