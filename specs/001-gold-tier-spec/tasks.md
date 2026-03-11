# Gold Tier Implementation Tasks

**Feature**: Gold Tier - Autonomous Business Partner
**Branch**: 001-gold-tier-spec
**Date**: 2026-03-11
**Total Tasks**: ~270 tasks (TASK-G001 through TASK-G270)

## Overview

This task list provides granular, actionable tasks for implementing Gold Tier functionality. Tasks continue from Silver Tier (which ended at TASK-S200) and start at TASK-G001.

Each task follows this format:
- **Task ID**: TASK-G### (sequential)
- **Stage**: Implementation stage
- **Dependencies**: Prerequisites
- **Estimated Time**: Minutes to complete
- **Deliverable**: Specific output
- **Acceptance Criteria**: Testable conditions
- **Commands/Steps**: Actual commands
- **Verification**: How to test
- **Risk Level**: LOW/MEDIUM/HIGH
- **Notes**: Important context

## Task Numbering Convention

- Format: TASK-G### (G = Gold)
- Range: G001 to G270 (approximately)
- Sequential execution recommended within stages
- Some tasks can be parallelized (noted in dependencies)

---

## Pre-Implementation Tasks (G001-G010)

### TASK-G001: Verify Silver Tier completion

**Stage**: Pre-Implementation
**Dependencies**: Silver complete
**Estimated Time**: 20 minutes
**Deliverable**: Verification checklist completed

**Acceptance Criteria**:
- [ ] All Silver watchers running (Gmail, WhatsApp, LinkedIn)
- [ ] Orchestrator managing watchers successfully
- [ ] MCP email sending works
- [ ] Approval workflow tested and functional
- [ ] LinkedIn content generation working
- [ ] Scheduled tasks running for 1+ week
- [ ] System uptime 95%+ over past week
- [ ] Git repository clean, no uncommitted changes

**Commands/Steps**:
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

**Verification**: All Silver components operational
**Risk Level**: LOW
**Notes**: Do not proceed to Gold if any Silver components broken

---

### TASK-G002: Create Silver completion snapshot

**Stage**: Pre-Implementation
**Dependencies**: TASK-G001
**Estimated Time**: 15 minutes
**Deliverable**: Git tag and backup file

**Acceptance Criteria**:
- [ ] Git tag "silver-complete" created
- [ ] Backup file vault_silver_backup.tar.gz exists
- [ ] Backup file size reasonable (>100MB)
- [ ] Can list backup contents

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault
git tag silver-complete
git push origin silver-complete
cd ~
tar -czf vault_silver_backup.tar.gz AI_Employee_Vault/
ls -lh vault_silver_backup.tar.gz
tar -tzf vault_silver_backup.tar.gz | head -20
```

**Verification**: Backup file created and valid
**Risk Level**: LOW
**Notes**: Store backup in safe location, consider cloud backup

---

### TASK-G003: Document Silver final state

**Stage**: Pre-Implementation
**Dependencies**: TASK-G002
**Estimated Time**: 30 minutes
**Deliverable**: SILVER_FINAL_STATE.md

**Acceptance Criteria**:
- [ ] All working features listed
- [ ] Performance metrics documented
- [ ] Known issues noted
- [ ] Configuration documented
- [ ] Lessons learned captured

**Verification**: Document is comprehensive and accurate
**Risk Level**: LOW
**Notes**: This is baseline for measuring Gold improvements

---

### TASK-G004: Review Gold specifications

**Stage**: Pre-Implementation
**Dependencies**: TASK-G003
**Estimated Time**: 45 minutes
**Deliverable**: Understanding confirmation

**Acceptance Criteria**:
- [ ] Read GOLD_CONSTITUTION.md completely
- [ ] Read specs/001-gold-tier-spec/spec.md completely
- [ ] Read specs/001-gold-tier-spec/plan.md completely
- [ ] Understand Odoo integration requirements
- [ ] Understand social media expansion
- [ ] Understand CEO briefing requirements
- [ ] Understand Ralph Wiggum loop concept
- [ ] Questions documented

**Verification**: Can explain Gold architecture to someone else
**Risk Level**: LOW
**Notes**: Critical to understand before starting

---

### TASK-G005: Choose Odoo installation method

**Stage**: Pre-Implementation
**Dependencies**: TASK-G004
**Estimated Time**: 15 minutes
**Deliverable**: Decision documented

**Decision**: Docker vs Native installation

**Docker Pros**:
- Easier backup/restore
- Isolated from system
- Portable
- Easier to upgrade

**Docker Cons**:
- Requires Docker knowledge
- Slight performance overhead
- Docker disk space

**Native Pros**:
- Better performance
- Simpler networking
- Direct database access

**Native Cons**:
- Harder to backup
- System dependencies
- Harder to upgrade

**Recommendation**: Docker (per plan.md research decision)
**Verification**: Decision made and documented
**Risk Level**: LOW
**Notes**: Can change later if needed

---

### TASK-G006: Choose social media implementation approaches

**Stage**: Pre-Implementation
**Dependencies**: TASK-G004
**Estimated Time**: 20 minutes
**Deliverable**: Decisions documented

**Decisions**:
- Facebook: Graph API (free tier)
- Instagram: Graph API (free tier)
- Twitter: Deferred to future tier (API costs)

**Acceptance Criteria**:
- [ ] Each platform approach chosen
- [ ] API access requirements understood
- [ ] Rate limits noted
- [ ] Implementation complexity assessed

**Verification**: Can explain chosen approaches
**Risk Level**: MEDIUM
**Notes**: Per plan.md: Facebook + Instagram only (free APIs)

---

### TASK-G007: Verify disk space for Odoo

**Stage**: Pre-Implementation
**Dependencies**: TASK-G005
**Estimated Time**: 5 minutes
**Deliverable**: Disk space confirmed

**Acceptance Criteria**:
- [ ] At least 20GB free disk space
- [ ] Preferably 30GB+ for growth

**Commands/Steps**:
```bash
df -h ~
df -h /var/lib/docker  # if using Docker
```

**Verification**: Sufficient disk space available
**Risk Level**: LOW
**Notes**: Odoo database will grow over time

---

### TASK-G008: Verify port 8069 available

**Stage**: Pre-Implementation
**Dependencies**: TASK-G005
**Estimated Time**: 5 minutes
**Deliverable**: Port availability confirmed

**Acceptance Criteria**:
- [ ] Port 8069 not in use
- [ ] No conflicts with existing services

**Commands/Steps**:
```bash
# Windows
netstat -ano | findstr :8069
# Should return nothing if port free
```

**Verification**: Port 8069 available
**Risk Level**: LOW
**Notes**: Can change Odoo port if needed

---

### TASK-G009: Install Docker and Docker Compose

**Stage**: Pre-Implementation
**Dependencies**: TASK-G005, TASK-G007
**Estimated Time**: 20 minutes
**Deliverable**: Docker installed and working

**Acceptance Criteria**:
- [ ] Docker Desktop installed (Windows)
- [ ] Docker daemon running
- [ ] Can run hello-world container
- [ ] docker-compose available

**Commands/Steps**:
```bash
# Download Docker Desktop from https://www.docker.com/products/docker-desktop
# Install and restart computer

# Verify installation
docker --version
docker-compose --version

# Test
docker run hello-world
```

**Verification**: Docker and Docker Compose working
**Risk Level**: LOW
**Notes**: May need to enable WSL2 on Windows

---

### TASK-G010: Review and update .gitignore for Gold

**Stage**: Pre-Implementation
**Dependencies**: TASK-G004
**Estimated Time**: 10 minutes
**Deliverable**: .gitignore updated

**Acceptance Criteria**:
- [ ] .env.gold excluded
- [ ] .env.silver excluded
- [ ] Odoo data directories excluded
- [ ] PostgreSQL data excluded
- [ ] Facebook/Instagram sessions excluded
- [ ] Odoo backups excluded

**Commands/Steps**:
Add to .gitignore:
```
# Gold Tier exclusions
.env.gold
.env.silver
odoo_project/
odoo_backups/
facebook_session/
instagram_session/
Odoo_Sync/*.private
Accounting/**/*.private
```

**Verification**: Sensitive files not tracked by git
**Risk Level**: HIGH (security)
**Notes**: Critical for security

---

## Stage 1: Odoo Installation (G011-G040)

### TASK-G011: Create Odoo project directory structure

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G009
**Estimated Time**: 5 minutes
**Deliverable**: Directory structure created

**Acceptance Criteria**:
- [ ] ~/odoo_project/ exists
- [ ] ~/odoo_project/config/ exists
- [ ] ~/odoo_project/addons/ exists
- [ ] ~/odoo_backups/ exists
- [ ] Proper permissions set

**Commands/Steps**:
```bash
mkdir -p ~/odoo_project/config
mkdir -p ~/odoo_project/addons
mkdir -p ~/odoo_backups
chmod 755 ~/odoo_project
```

**Verification**: All directories exist
**Risk Level**: LOW

---

### TASK-G012: Create .env file for Odoo credentials

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G011
**Estimated Time**: 10 minutes
**Deliverable**: .env.gold file with credentials

**Acceptance Criteria**:
- [ ] .env.gold file created in ~/AI_Employee_Vault/
- [ ] Strong passwords generated
- [ ] All required variables present
- [ ] File permissions 600 (owner read/write only)
- [ ] NOT committed to git

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault
touch .env.gold
chmod 600 .env.gold

# Generate strong passwords (use PowerShell on Windows)
# Add to .env.gold:
# ODOO_URL=http://localhost:8069
# ODOO_DB=ai_employee_accounting
# ODOO_USERNAME=ai_employee_api
# ODOO_API_KEY=[generated_key]
# ODOO_MASTER_PASSWORD=[generated_password]
# DB_PASSWORD=[generated_password]
```

**Verification**: File exists with correct permissions
**Risk Level**: HIGH (security)
**Notes**: Store passwords in password manager too

---

### TASK-G013: Create docker-compose.yml

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G012
**Estimated Time**: 15 minutes
**Deliverable**: docker-compose.yml file

**Acceptance Criteria**:
- [ ] File created in ~/odoo_project/
- [ ] PostgreSQL service configured
- [ ] Odoo service configured
- [ ] Volumes defined for persistence
- [ ] Port mapping correct (127.0.0.1:8069:8069)
- [ ] Environment variables reference .env

**Commands/Steps**:
Create ~/odoo_project/docker-compose.yml with content from plan.md (lines 56-88 of quickstart.md)

**Verification**: File valid YAML syntax
**Risk Level**: MEDIUM

---

### TASK-G014: Create .env file for docker-compose

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G012, TASK-G013
**Estimated Time**: 5 minutes
**Deliverable**: .env file in odoo_project

**Acceptance Criteria**:
- [ ] File created in ~/odoo_project/
- [ ] Contains POSTGRES_PASSWORD from .env.gold
- [ ] File permissions 600

**Commands/Steps**:
```bash
cd ~/odoo_project
echo "POSTGRES_PASSWORD=[paste_from_.env.gold]" > .env
chmod 600 .env
```

**Verification**: File exists with password
**Risk Level**: HIGH (security)

---

### TASK-G015: Start Odoo containers

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G013, TASK-G014
**Estimated Time**: 10 minutes
**Deliverable**: Odoo containers running

**Acceptance Criteria**:
- [ ] docker-compose up completes without errors
- [ ] Both containers running (postgres and odoo)
- [ ] No error messages in logs
- [ ] Port 8069 accessible

**Commands/Steps**:
```bash
cd ~/odoo_project
docker-compose up -d

# Check status
docker-compose ps

# Check logs
docker-compose logs -f odoo
# Wait for "odoo.service.server: HTTP service (werkzeug) running on"
```

**Verification**: Containers running, logs show success
**Risk Level**: MEDIUM
**Notes**: First start takes 2-3 minutes to initialize

---

### TASK-G016: Access Odoo web interface

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G015
**Estimated Time**: 5 minutes
**Deliverable**: Odoo web UI accessible

**Acceptance Criteria**:
- [ ] Can access http://localhost:8069
- [ ] Odoo setup page loads
- [ ] No connection errors

**Commands/Steps**:
Open browser to http://localhost:8069
Should see Odoo database creation page

**Verification**: Odoo web interface loads
**Risk Level**: LOW

---

### TASK-G017: Create Odoo database

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G016
**Estimated Time**: 10 minutes
**Deliverable**: Odoo database created and initialized

**Acceptance Criteria**:
- [ ] Database name: ai_employee_accounting
- [ ] Master password set (from .env.gold)
- [ ] Admin email configured
- [ ] Company name set
- [ ] Country selected
- [ ] Database creation successful

**Commands/Steps**:
Via web UI:
1. Navigate to http://localhost:8069
2. Fill form:
   - Master Password: [from .env.gold ODOO_MASTER_PASSWORD]
   - Database Name: ai_employee_accounting
   - Email: your@email.com
   - Password: [strong admin password]
   - Language: English
   - Country: [your country]
   - Demo data: Do NOT load
3. Click "Create Database"
4. Wait 2-3 minutes for initialization

**Verification**: Database created, can login as admin
**Risk Level**: MEDIUM
**Notes**: Save admin password in password manager

---

### TASK-G018: Install Accounting module

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G017
**Estimated Time**: 5 minutes
**Deliverable**: Accounting module installed

**Acceptance Criteria**:
- [ ] Accounting module appears in Apps
- [ ] Module installs successfully
- [ ] Accounting menu appears

**Commands/Steps**:
1. Login to Odoo as admin
2. Go to Apps menu
3. Search "Accounting"
4. Click "Install" on Accounting app
5. Wait for installation

**Verification**: Accounting menu visible in top bar
**Risk Level**: LOW

---

### TASK-G019: Install Invoicing module

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G018
**Estimated Time**: 5 minutes
**Deliverable**: Invoicing module installed

**Acceptance Criteria**:
- [ ] Invoicing module installed
- [ ] Can access Invoicing menu

**Commands/Steps**:
1. Go to Apps
2. Search "Invoicing"
3. Install Invoicing

**Verification**: Invoicing menu available
**Risk Level**: LOW

---

### TASK-G020: Configure Chart of Accounts

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G018
**Estimated Time**: 15 minutes
**Deliverable**: Chart of accounts configured

**Acceptance Criteria**:
- [ ] Chart template selected (appropriate for country)
- [ ] Fiscal year configured
- [ ] Base accounts created

**Commands/Steps**:
1. Go to Accounting > Configuration > Settings
2. Under "Fiscal Periods" set fiscal year
3. Under "Chart of Accounts" choose template
4. Click "Save"
5. Go to Accounting > Configuration > Chart of Accounts
6. Verify accounts created

**Verification**: Chart of accounts populated
**Risk Level**: LOW

---

### TASK-G021: Set up company information

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G017
**Estimated Time**: 10 minutes
**Deliverable**: Company profile complete

**Acceptance Criteria**:
- [ ] Company name set
- [ ] Address complete
- [ ] Tax ID/VAT number (if applicable)
- [ ] Logo uploaded (optional)
- [ ] Currency configured

**Commands/Steps**:
1. Go to Settings > General Settings
2. Under Companies, click company name
3. Fill in all details
4. Save

**Verification**: Company information complete
**Risk Level**: LOW

---

### TASK-G022: Create product/service items

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G018
**Estimated Time**: 15 minutes
**Deliverable**: Service items created

**Acceptance Criteria**:
- [ ] At least one service product created
- [ ] Income account assigned
- [ ] Price configured
- [ ] Can be used in invoices

**Commands/Steps**:
1. Go to Accounting > Customers > Products
2. Click "Create"
3. Fill in:
   - Name: "Consulting Services" (or your service)
   - Product Type: Service
   - Sales Price: [your rate]
   - Income Account: [appropriate revenue account]
4. Save
5. Repeat for other service types

**Verification**: Products appear in invoice line items
**Risk Level**: LOW

---

### TASK-G023: Set up expense categories

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G020
**Estimated Time**: 15 minutes
**Deliverable**: Expense categories configured

**Acceptance Criteria**:
- [ ] Common expense accounts created/verified
- [ ] Categories: Software, Office, Travel, etc.
- [ ] Each linked to appropriate GL account

**Commands/Steps**:
1. Go to Accounting > Configuration > Chart of Accounts
2. Verify/create expense accounts:
   - Software Subscriptions
   - Office Supplies
   - Travel & Entertainment
   - Professional Services
   - Utilities
3. Note account codes for each

**Verification**: Expense accounts available
**Risk Level**: LOW

---

### TASK-G024: Create API user

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G018
**Estimated Time**: 10 minutes
**Deliverable**: API user account created

**Acceptance Criteria**:
- [ ] User created: ai_employee_api
- [ ] Password set (from .env.gold ODOO_API_KEY)
- [ ] Minimum required permissions granted
- [ ] Can authenticate

**Commands/Steps**:
1. Go to Settings > Users & Companies > Users
2. Click "Create"
3. Fill in:
   - Name: AI Employee API
   - Login: ai_employee_api
   - Password: [from .env.gold ODOO_API_KEY]
4. Access Rights:
   - Accounting: User (not Admin)
   - Invoicing: User
5. Save

**Verification**: User appears in user list
**Risk Level**: MEDIUM (security)

---

### TASK-G025: Test API authentication via XML-RPC

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G024
**Estimated Time**: 15 minutes
**Deliverable**: API authentication working

**Acceptance Criteria**:
- [ ] Can authenticate via XML-RPC
- [ ] Receive valid user ID
- [ ] Can query basic data

**Commands/Steps**:
Create test script test_odoo_api.py:
```python
import xmlrpc.client
import os

url = 'http://localhost:8069'
db = 'ai_employee_accounting'
username = 'ai_employee_api'
password = '[from .env.gold]'

common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
uid = common.authenticate(db, username, password, {})

print(f"Authenticated! User ID: {uid}")

# Test query
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')
partners = models.execute_kw(
    db, uid, password,
    'res.partner', 'search_read',
    [[]], {'fields': ['name'], 'limit': 5}
)
print(f"Found {len(partners)} partners")
```

Run: python test_odoo_api.py

**Verification**: Script authenticates successfully
**Risk Level**: MEDIUM

---

### TASK-G026: Create Odoo backup script

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G017
**Estimated Time**: 20 minutes
**Deliverable**: Automated backup script

**Acceptance Criteria**:
- [ ] Script created: scripts/backup_odoo.sh
- [ ] Backs up PostgreSQL database
- [ ] Compresses backup
- [ ] Adds timestamp to filename
- [ ] Deletes backups older than 30 days
- [ ] Executable permissions set

**Commands/Steps**:
Create ~/AI_Employee_Vault/scripts/backup_odoo.sh with content from plan.md

**Verification**: Script runs and creates backup
**Risk Level**: MEDIUM

---

### TASK-G027: Test Odoo backup script

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G026
**Estimated Time**: 10 minutes
**Deliverable**: Verified backup

**Acceptance Criteria**:
- [ ] Script executes without errors
- [ ] Backup file created in ~/odoo_backups/
- [ ] File size reasonable (>1MB for populated DB)
- [ ] Can decompress backup

**Commands/Steps**:
```bash
~/AI_Employee_Vault/scripts/backup_odoo.sh

# Verify
ls -lh ~/odoo_backups/

# Test decompression
gunzip -t ~/odoo_backups/odoo_backup_*.sql.gz
echo "Status: $?"  # Should be 0
```

**Verification**: Backup created successfully
**Risk Level**: LOW

---

### TASK-G028: Schedule daily Odoo backups

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G027
**Estimated Time**: 10 minutes
**Deliverable**: Task Scheduler entry (Windows)

**Acceptance Criteria**:
- [ ] Backup scheduled for 2:00 AM daily
- [ ] Task Scheduler entry verified
- [ ] Test run successful

**Commands/Steps**:
For Windows: Create Task Scheduler entry
- Open Task Scheduler
- Create Basic Task
- Name: "Odoo Daily Backup"
- Trigger: Daily at 2:00 AM
- Action: Start a program
- Program: bash.exe
- Arguments: ~/AI_Employee_Vault/scripts/backup_odoo.sh

**Verification**: Task Scheduler entry exists
**Risk Level**: LOW

---

### TASK-G029: Test Odoo backup restore procedure

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G027
**Estimated Time**: 20 minutes
**Deliverable**: Verified restore process

**Acceptance Criteria**:
- [ ] Can restore from backup
- [ ] Data intact after restore
- [ ] Process documented

**Commands/Steps**:
```bash
# Create test data in Odoo first
# Then backup
~/AI_Employee_Vault/scripts/backup_odoo.sh

# Restore test (in separate test DB)
BACKUP_FILE=$(ls -t ~/odoo_backups/odoo_backup_*.sql.gz | head -1)
gunzip -c "$BACKUP_FILE" | docker exec -i odoo_project_postgres_1 psql -U odoo -d ai_employee_accounting_test

# Verify data present
```

**Verification**: Restore works
**Risk Level**: MEDIUM

---

### TASK-G030: Configure Odoo to restart on boot

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G015
**Estimated Time**: 10 minutes
**Deliverable**: Odoo auto-starts on system boot

**Acceptance Criteria**:
- [ ] Docker containers set to restart: unless-stopped
- [ ] Containers start after reboot
- [ ] Verified by test reboot

**Commands/Steps**:
Already configured in docker-compose.yml with:
```yaml
restart: unless-stopped
```

Test:
```bash
# Reboot system
# After reboot, check:
docker ps
# Should see odoo containers running
```

**Verification**: Containers running after reboot
**Risk Level**: LOW

---

### TASK-G031: Create test invoice via Odoo UI

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G022
**Estimated Time**: 10 minutes
**Deliverable**: Test invoice created

**Acceptance Criteria**:
- [ ] Invoice created successfully
- [ ] Can view invoice PDF
- [ ] Invoice number assigned
- [ ] Can confirm/post invoice

**Commands/Steps**:
1. Go to Accounting > Customers > Invoices
2. Click "Create"
3. Fill in:
   - Customer: Create test customer "Test Client"
   - Invoice Lines: Add service product
   - Amount: $100.00
4. Save
5. Click "Confirm"
6. Click "Print" to view PDF

**Verification**: Invoice PDF generates
**Risk Level**: LOW

---

### TASK-G032: Create test expense via Odoo UI

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G023
**Estimated Time**: 10 minutes
**Deliverable**: Test expense recorded

**Acceptance Criteria**:
- [ ] Expense entry created
- [ ] Categorized correctly
- [ ] Amount recorded

**Commands/Steps**:
1. Go to Accounting > Vendors > Bills
2. Click "Create"
3. Fill in:
   - Vendor: Create "Test Vendor"
   - Bill Date: Today
   - Invoice Lines: Software Subscription, $50
4. Save and Post

**Verification**: Expense appears in accounting
**Risk Level**: LOW

---

### TASK-G033: Verify Odoo reports working

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G031, TASK-G032
**Estimated Time**: 15 minutes
**Deliverable**: Reports generate successfully

**Acceptance Criteria**:
- [ ] Profit & Loss report generates
- [ ] Balance Sheet generates
- [ ] Reports show test data

**Commands/Steps**:
1. Go to Accounting > Reporting > Profit and Loss
2. Verify test invoice revenue appears
3. Verify test expense appears
4. Go to Balance Sheet
5. Verify balances

**Verification**: Reports show correct data
**Risk Level**: LOW

---

### TASK-G034: Document Odoo configuration

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G033
**Estimated Time**: 20 minutes
**Deliverable**: Odoo configuration documented

**Acceptance Criteria**:
- [ ] Document created: Config/odoo_setup.md
- [ ] Database name documented
- [ ] Installed modules listed
- [ ] Chart of accounts documented
- [ ] API user details documented
- [ ] Backup procedure documented

**Verification**: Documentation complete
**Risk Level**: LOW

---

### TASK-G035: Create /Accounting folder structure in vault

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G010
**Estimated Time**: 5 minutes
**Deliverable**: Accounting folders created

**Acceptance Criteria**:
- [ ] /Accounting/ exists
- [ ] /Accounting/Invoices/ exists
- [ ] /Accounting/Expenses/ exists
- [ ] /Accounting/Revenue/ exists
- [ ] /Accounting/Reports/ exists

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault
mkdir -p Accounting/Invoices
mkdir -p Accounting/Expenses
mkdir -p Accounting/Revenue
mkdir -p Accounting/Reports
```

**Verification**: All folders exist
**Risk Level**: LOW

---

### TASK-G036: Create /Odoo_Sync folder

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G035
**Estimated Time**: 5 minutes
**Deliverable**: Odoo sync staging area

**Acceptance Criteria**:
- [ ] /Odoo_Sync/ folder exists
- [ ] README explaining purpose exists

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault
mkdir -p Odoo_Sync

cat > Odoo_Sync/README.md << 'EOF'
# Odoo Sync Folder

This folder is a staging area for items pending sync with Odoo.

- Invoice drafts go here before posting to Odoo
- Expense items pending categorization
- Files moved to /Done after Odoo sync complete
EOF
```

**Verification**: Folder and README exist
**Risk Level**: LOW

---

### TASK-G037: Create /Briefings folder

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G035
**Estimated Time**: 5 minutes
**Deliverable**: Briefings folder created

**Acceptance Criteria**:
- [ ] /Briefings/ folder exists
- [ ] README explaining purpose exists

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault
mkdir -p Briefings

cat > Briefings/README.md << 'EOF'
# CEO Briefings

Weekly business intelligence reports generated every Sunday evening.

Format: YYYY-MM-DD_Weekly_Briefing.md
EOF
```

**Verification**: Folder and README exist
**Risk Level**: LOW

---

### TASK-G038: Create /Business_Goals folder and files

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G035
**Estimated Time**: 15 minutes
**Deliverable**: Business goals documented

**Acceptance Criteria**:
- [ ] /Business_Goals/ folder exists
- [ ] Business_Goals.md created with template
- [ ] KPIs.md created with sample KPIs

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault
mkdir -p Business_Goals

# Create templates (user will customize)
# Use content from quickstart.md lines 311-325
```

**Verification**: Folder and template files exist
**Risk Level**: LOW

---

### TASK-G039: Update Company_Handbook.md with Odoo policies

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G033
**Estimated Time**: 20 minutes
**Deliverable**: Updated handbook

**Acceptance Criteria**:
- [ ] Accounting approval thresholds added
- [ ] Invoice workflow documented
- [ ] Expense categorization rules added
- [ ] Financial data handling policies added

**Commands/Steps**:
Add section to Company_Handbook.md with content from user's command args

**Verification**: Handbook updated
**Risk Level**: LOW

---

### TASK-G040: Create STAGE1_COMPLETION_REPORT.md

**Stage**: Stage 1 - Odoo Installation
**Dependencies**: TASK-G039
**Estimated Time**: 30 minutes
**Deliverable**: Stage 1 completion report

**Acceptance Criteria**:
- [ ] Report documents what was built
- [ ] What works listed
- [ ] Any issues noted
- [ ] Time spent documented
- [ ] Readiness for Stage 2 assessed

**Verification**: Complete and accurate report
**Risk Level**: LOW

---

## Stage 2: Odoo MCP Server Development (G041-G070)

### TASK-G041: Create MCP server directory structure

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G040
**Estimated Time**: 5 minutes
**Deliverable**: MCP server directory structure

**Acceptance Criteria**:
- [ ] ~/AI_Employee_Vault/mcp_servers/odoo_mcp/ exists
- [ ] server.py file created
- [ ] odoo_client.py file created
- [ ] config.py file created
- [ ] requirements.txt file created
- [ ] README.md file created

**Commands/Steps**:
```bash
mkdir -p ~/AI_Employee_Vault/mcp_servers/odoo_mcp
cd ~/AI_Employee_Vault/mcp_servers/odoo_mcp
touch server.py odoo_client.py config.py requirements.txt README.md
```

**Verification**: All files exist
**Risk Level**: LOW

---

### TASK-G042: Install Python MCP SDK

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G041
**Estimated Time**: 10 minutes
**Deliverable**: MCP SDK installed

**Acceptance Criteria**:
- [ ] mcp package installed
- [ ] python-dotenv installed
- [ ] Can import mcp in Python

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault/mcp_servers/odoo_mcp

# Create requirements.txt
cat > requirements.txt << 'EOF'
mcp>=0.9.0
python-dotenv>=1.0.0
EOF

# Install
pip install -r requirements.txt
```

**Verification**: pip list shows mcp and python-dotenv
**Risk Level**: LOW

---

### TASK-G043: Create odoo_client.py base structure

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G042
**Estimated Time**: 20 minutes
**Deliverable**: OdooClient class skeleton

**Acceptance Criteria**:
- [ ] OdooClient class defined
- [ ] __init__ method with environment variables
- [ ] authenticate method defined
- [ ] _execute helper method defined
- [ ] Imports correct

**Commands/Steps**:
Create odoo_client.py with initial structure (lines 709-750 from plan.md)

**Verification**: File imports without errors
**Risk Level**: LOW

---

### TASK-G044: Implement Odoo authentication method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G043
**Estimated Time**: 15 minutes
**Deliverable**: Working authentication

**Acceptance Criteria**:
- [ ] authenticate() method complete
- [ ] Returns user ID on success
- [ ] Raises exception on failure
- [ ] Stores uid for subsequent calls

**Commands/Steps**:
Implement authenticate method as shown in plan.md lines 733-740

**Verification**: Test script authenticates successfully
**Risk Level**: MEDIUM

---

### TASK-G045: Implement partner management methods

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G044
**Estimated Time**: 20 minutes
**Deliverable**: Partner CRUD methods

**Acceptance Criteria**:
- [ ] get_or_create_partner() implemented
- [ ] Searches for existing partner
- [ ] Creates new if not found
- [ ] Returns partner ID

**Commands/Steps**:
Implement methods from plan.md lines 751-769

**Verification**: Can create and retrieve partners
**Risk Level**: LOW

---

### TASK-G046: Implement create_invoice method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G045
**Estimated Time**: 25 minutes
**Deliverable**: Invoice creation working

**Acceptance Criteria**:
- [ ] create_invoice() method complete
- [ ] Accepts partner_id, line_items, due_date
- [ ] Creates draft invoice in Odoo
- [ ] Returns invoice ID

**Commands/Steps**:
Implement method from plan.md lines 773-799

**Verification**: Creates invoice visible in Odoo UI
**Risk Level**: MEDIUM

---

### TASK-G047: Implement get_invoice method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G046
**Estimated Time**: 15 minutes
**Deliverable**: Invoice retrieval working

**Acceptance Criteria**:
- [ ] get_invoice() method complete
- [ ] Returns invoice details dict
- [ ] Includes all required fields
- [ ] Returns None if not found

**Commands/Steps**:
Implement method from plan.md lines 801-811

**Verification**: Retrieves test invoice data
**Risk Level**: LOW

---

### TASK-G048: Implement list_invoices method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G047
**Estimated Time**: 20 minutes
**Deliverable**: Invoice listing working

**Acceptance Criteria**:
- [ ] list_invoices() method complete
- [ ] Supports state filter
- [ ] Supports partner_id filter
- [ ] Returns list of invoice dicts

**Commands/Steps**:
Implement method from plan.md lines 813-832

**Verification**: Lists invoices with filters
**Risk Level**: LOW

---

### TASK-G049: Implement post_invoice method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G047
**Estimated Time**: 15 minutes
**Deliverable**: Invoice posting working

**Acceptance Criteria**:
- [ ] post_invoice() method complete
- [ ] Changes invoice state to posted
- [ ] Returns success boolean
- [ ] Handles errors gracefully

**Commands/Steps**:
Implement method from plan.md lines 834-837

**Verification**: Posts draft invoice successfully
**Risk Level**: MEDIUM

---

### TASK-G050: Implement record_payment method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G049
**Estimated Time**: 25 minutes
**Deliverable**: Payment recording working

**Acceptance Criteria**:
- [ ] record_payment() method complete
- [ ] Creates payment record
- [ ] Links to invoice
- [ ] Reconciles automatically
- [ ] Returns payment ID

**Commands/Steps**:
Implement method from plan.md lines 839-866

**Verification**: Records payment against invoice
**Risk Level**: MEDIUM

---

### TASK-G051: Implement create_expense method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G045
**Estimated Time**: 25 minutes
**Deliverable**: Expense creation working

**Acceptance Criteria**:
- [ ] create_expense() method complete
- [ ] Creates vendor bill
- [ ] Handles optional vendor
- [ ] Returns expense ID

**Commands/Steps**:
Implement method from plan.md lines 870-900

**Verification**: Creates expense in Odoo
**Risk Level**: MEDIUM

---

### TASK-G052: Implement list_expenses method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G051
**Estimated Time**: 20 minutes
**Deliverable**: Expense listing working

**Acceptance Criteria**:
- [ ] list_expenses() method complete
- [ ] Filters by date range
- [ ] Returns expense list
- [ ] Includes all required fields

**Commands/Steps**:
Implement method from plan.md lines 902-920

**Verification**: Lists expenses in date range
**Risk Level**: LOW

---

### TASK-G053: Implement get_revenue method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G048
**Estimated Time**: 20 minutes
**Deliverable**: Revenue calculation working

**Acceptance Criteria**:
- [ ] get_revenue() method complete
- [ ] Filters by date range
- [ ] Only counts posted invoices
- [ ] Returns total as float

**Commands/Steps**:
Implement method from plan.md lines 923-935

**Verification**: Calculates revenue correctly
**Risk Level**: LOW

---

### TASK-G054: Implement get_revenue_by_client method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G053
**Estimated Time**: 20 minutes
**Deliverable**: Client revenue breakdown working

**Acceptance Criteria**:
- [ ] get_revenue_by_client() method complete
- [ ] Groups by client
- [ ] Returns dict of client: amount
- [ ] Only counts posted invoices

**Commands/Steps**:
Implement method from plan.md lines 937-951

**Verification**: Returns revenue by client
**Risk Level**: LOW

---

### TASK-G055: Implement get_outstanding_invoices method

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G048
**Estimated Time**: 20 minutes
**Deliverable**: Outstanding invoice listing working

**Acceptance Criteria**:
- [ ] get_outstanding_invoices() method complete
- [ ] Filters for unpaid/partial
- [ ] Returns invoice list
- [ ] Includes amount_residual

**Commands/Steps**:
Implement method from plan.md lines 953-967

**Verification**: Lists unpaid invoices
**Risk Level**: LOW

---

### TASK-G056: Test all Odoo client methods standalone

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G055
**Estimated Time**: 30 minutes
**Deliverable**: All methods tested

**Acceptance Criteria**:
- [ ] Authentication works
- [ ] Partner creation works
- [ ] Invoice creation works
- [ ] Invoice retrieval works
- [ ] Payment recording works
- [ ] Expense creation works
- [ ] Revenue calculation works
- [ ] All methods handle errors

**Commands/Steps**:
Create comprehensive test script testing each method

**Verification**: All tests pass
**Risk Level**: MEDIUM

---

### TASK-G057: Create MCP server.py structure

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G056
**Estimated Time**: 20 minutes
**Deliverable**: MCP server skeleton

**Acceptance Criteria**:
- [ ] server.py created
- [ ] Imports correct
- [ ] Server app initialized
- [ ] OdooClient instantiated
- [ ] Environment loaded

**Commands/Steps**:
Create server.py with structure from plan.md lines 974-991

**Verification**: File imports without errors
**Risk Level**: LOW

---

### TASK-G058: Implement list_tools endpoint

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G057
**Estimated Time**: 30 minutes
**Deliverable**: Tools listed correctly

**Acceptance Criteria**:
- [ ] @app.list_tools() decorator used
- [ ] Returns list of Tool objects
- [ ] 7 tools defined (per contracts/odoo-mcp-api.md)
- [ ] Each tool has name, description, inputSchema

**Commands/Steps**:
Implement list_tools from plan.md lines 992-1132

**Verification**: MCP server lists tools
**Risk Level**: LOW

---

### TASK-G059: Implement call_tool for create_invoice

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G058
**Estimated Time**: 25 minutes
**Deliverable**: create_invoice tool working

**Acceptance Criteria**:
- [ ] Handles create_invoice tool call
- [ ] Authenticates with Odoo
- [ ] Creates partner if needed
- [ ] Creates invoice
- [ ] Returns formatted response

**Commands/Steps**:
Implement handler from plan.md lines 1138-1160

**Verification**: Tool creates invoice
**Risk Level**: MEDIUM

---

### TASK-G060: Implement call_tool for get_invoice

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G059
**Estimated Time**: 15 minutes
**Deliverable**: get_invoice tool working

**Acceptance Criteria**:
- [ ] Handles get_invoice tool call
- [ ] Retrieves invoice details
- [ ] Formats response nicely
- [ ] Handles not found case

**Commands/Steps**:
Implement handler from plan.md lines 1162-1175

**Verification**: Tool retrieves invoice
**Risk Level**: LOW

---

### TASK-G061: Implement call_tool for list_invoices

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G060
**Estimated Time**: 20 minutes
**Deliverable**: list_invoices tool working

**Acceptance Criteria**:
- [ ] Handles list_invoices tool call
- [ ] Applies filters correctly
- [ ] Formats list nicely
- [ ] Handles empty results

**Commands/Steps**:
Implement handler from plan.md lines 1177-1204

**Verification**: Tool lists invoices
**Risk Level**: LOW

---

### TASK-G062: Implement call_tool for record_payment

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G061
**Estimated Time**: 20 minutes
**Deliverable**: record_payment tool working

**Acceptance Criteria**:
- [ ] Handles record_payment tool call
- [ ] Records payment correctly
- [ ] Returns payment ID
- [ ] Formats response

**Commands/Steps**:
Implement handler from plan.md lines 1206-1217

**Verification**: Tool records payment
**Risk Level**: MEDIUM

---

### TASK-G063: Implement call_tool for create_expense

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G062
**Estimated Time**: 20 minutes
**Deliverable**: create_expense tool working

**Acceptance Criteria**:
- [ ] Handles create_expense tool call
- [ ] Creates expense correctly
- [ ] Returns expense ID
- [ ] Formats response

**Commands/Steps**:
Implement handler from plan.md lines 1219-1232

**Verification**: Tool creates expense
**Risk Level**: MEDIUM

---

### TASK-G064: Implement call_tool for get_revenue

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G063
**Estimated Time**: 15 minutes
**Deliverable**: get_revenue tool working

**Acceptance Criteria**:
- [ ] Handles get_revenue tool call
- [ ] Calculates revenue correctly
- [ ] Formats currency nicely
- [ ] Returns date range

**Commands/Steps**:
Implement handler from plan.md lines 1234-1244

**Verification**: Tool calculates revenue
**Risk Level**: LOW

---

### TASK-G065: Implement call_tool for get_outstanding_invoices

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G064
**Estimated Time**: 20 minutes
**Deliverable**: get_outstanding_invoices tool working

**Acceptance Criteria**:
- [ ] Handles get_outstanding_invoices tool call
- [ ] Lists unpaid invoices
- [ ] Calculates total outstanding
- [ ] Formats list nicely

**Commands/Steps**:
Implement handler from plan.md lines 1246-1266

**Verification**: Tool lists outstanding invoices
**Risk Level**: LOW

---

### TASK-G066: Add error handling to MCP server

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G065
**Estimated Time**: 20 minutes
**Deliverable**: Comprehensive error handling

**Acceptance Criteria**:
- [ ] Try-except wraps all tool handlers
- [ ] Returns formatted error messages
- [ ] Logs errors appropriately
- [ ] Doesn't expose sensitive info

**Commands/Steps**:
Add error handling as shown in plan.md lines 1274-1278

**Verification**: Errors handled gracefully
**Risk Level**: MEDIUM

---

### TASK-G067: Add logging to MCP server

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G066
**Estimated Time**: 15 minutes
**Deliverable**: Logging configured

**Acceptance Criteria**:
- [ ] Logging module imported
- [ ] Log file configured
- [ ] Tool calls logged
- [ ] Errors logged
- [ ] No sensitive data in logs

**Commands/Steps**:
Add logging configuration at top of server.py

**Verification**: Log file created and populated
**Risk Level**: LOW

---

### TASK-G068: Test MCP server standalone

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G067
**Estimated Time**: 20 minutes
**Deliverable**: Server runs without errors

**Acceptance Criteria**:
- [ ] Server starts successfully
- [ ] No import errors
- [ ] Can list tools
- [ ] Environment variables loaded

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault/mcp_servers/odoo_mcp
python server.py
# Should start without errors
```

**Verification**: Server runs
**Risk Level**: MEDIUM

---

### TASK-G069: Add Odoo MCP to Claude Code configuration

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G068
**Estimated Time**: 15 minutes
**Deliverable**: MCP server configured in Claude Code

**Acceptance Criteria**:
- [ ] mcp_settings.json updated
- [ ] Odoo server entry added
- [ ] Environment variables configured
- [ ] Paths correct for Windows

**Commands/Steps**:
Add to ~/.config/claude-code/mcp_settings.json as shown in plan.md lines 1316-1331

**Verification**: Configuration file valid JSON
**Risk Level**: MEDIUM

---

### TASK-G070: Test MCP connection from Claude Code

**Stage**: Stage 2 - Odoo MCP Server Development
**Dependencies**: TASK-G069
**Estimated Time**: 20 minutes
**Deliverable**: MCP tools accessible in Claude Code

**Acceptance Criteria**:
- [ ] Claude Code recognizes Odoo MCP
- [ ] Tools appear in tool list
- [ ] Can invoke create_invoice tool
- [ ] Tool creates invoice in Odoo
- [ ] Response formatted correctly

**Commands/Steps**:
1. Restart Claude Code
2. Check tools: claude-code --list-tools | grep odoo
3. Test in session: "Use create_invoice tool for Test Client, $100"

**Verification**: Tool invocation works end-to-end
**Risk Level**: HIGH (integration point)

---

## Stage 3: Accounting Integration (G071-G090)

### TASK-G071: Create accounting_watcher.py structure

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G070
**Estimated Time**: 20 minutes
**Deliverable**: Accounting watcher skeleton

**Acceptance Criteria**:
- [ ] File created: scripts/accounting_watcher.py
- [ ] Imports watchdog library
- [ ] FileSystemEventHandler subclass defined
- [ ] Main loop structure present

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault/scripts
touch accounting_watcher.py
```

Create basic structure similar to Silver tier watchers

**Verification**: File imports without errors
**Risk Level**: LOW

---

### TASK-G072: Implement invoice approval workflow

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G071
**Estimated Time**: 30 minutes
**Deliverable**: Invoice approval detection

**Acceptance Criteria**:
- [ ] Watches Odoo_Sync/ folder
- [ ] Detects invoice markdown files
- [ ] Parses invoice metadata
- [ ] Moves to Accounting/Invoices/ after processing
- [ ] Logs all actions

**Commands/Steps**:
Implement file watcher for invoice files with frontmatter parsing

**Verification**: Detects and processes test invoice file
**Risk Level**: MEDIUM

---

### TASK-G073: Implement invoice posting to Odoo

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G072
**Estimated Time**: 25 minutes
**Deliverable**: Invoice creation via MCP

**Acceptance Criteria**:
- [ ] Calls Odoo MCP create_invoice tool
- [ ] Passes parsed invoice data
- [ ] Stores Odoo invoice ID in file
- [ ] Handles MCP errors gracefully
- [ ] Updates file status

**Commands/Steps**:
Add MCP tool invocation logic to watcher

**Verification**: Creates invoice in Odoo from file
**Risk Level**: HIGH (integration)

---

### TASK-G074: Implement expense approval workflow

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G071
**Estimated Time**: 30 minutes
**Deliverable**: Expense approval detection

**Acceptance Criteria**:
- [ ] Watches Accounting/Expenses/Pending/ folder
- [ ] Detects expense markdown files
- [ ] Parses expense metadata
- [ ] Applies categorization rules
- [ ] Moves to Approved/ if <$50 or approved

**Commands/Steps**:
Implement expense file watcher with auto-approval logic

**Verification**: Processes test expense file
**Risk Level**: MEDIUM

---

### TASK-G075: Implement expense categorization engine

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G074
**Estimated Time**: 35 minutes
**Deliverable**: Rule-based categorization

**Acceptance Criteria**:
- [ ] Loads expense_categories.json
- [ ] Matches vendor patterns
- [ ] Suggests category
- [ ] Learns from corrections
- [ ] Updates patterns file

**Commands/Steps**:
Create categorization logic using vendor patterns from config

**Verification**: Categorizes expenses correctly
**Risk Level**: MEDIUM

---

### TASK-G076: Implement expense posting to Odoo

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G075
**Estimated Time**: 25 minutes
**Deliverable**: Expense creation via MCP

**Acceptance Criteria**:
- [ ] Calls Odoo MCP create_expense tool
- [ ] Passes categorized expense data
- [ ] Stores Odoo expense ID
- [ ] Handles errors
- [ ] Updates file status

**Commands/Steps**:
Add MCP tool invocation for expenses

**Verification**: Creates expense in Odoo from file
**Risk Level**: HIGH (integration)

---

### TASK-G077: Create expense categorization config

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G075
**Estimated Time**: 20 minutes
**Deliverable**: expense_categories.json

**Acceptance Criteria**:
- [ ] File created: Accounting/Config/expense_categories.json
- [ ] Contains category list
- [ ] Contains vendor patterns
- [ ] JSON valid
- [ ] Matches Odoo chart of accounts

**Commands/Steps**:
Create config file with content from quickstart.md lines 289-309

**Verification**: File loads and parses correctly
**Risk Level**: LOW

---

### TASK-G078: Implement payment recording workflow

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G073
**Estimated Time**: 25 minutes
**Deliverable**: Payment detection and recording

**Acceptance Criteria**:
- [ ] Detects payment notification files
- [ ] Parses payment details
- [ ] Matches to invoice
- [ ] Calls record_payment MCP tool
- [ ] Updates invoice status

**Commands/Steps**:
Add payment handling to accounting watcher

**Verification**: Records payment against invoice
**Risk Level**: MEDIUM

---

### TASK-G079: Create revenue tracking script

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G073
**Estimated Time**: 25 minutes
**Deliverable**: Revenue summary generator

**Acceptance Criteria**:
- [ ] Script created: scripts/generate_revenue_report.py
- [ ] Calls get_revenue MCP tool
- [ ] Generates markdown report
- [ ] Saves to Accounting/Reports/
- [ ] Includes date range and totals

**Commands/Steps**:
Create script that queries Odoo via MCP and formats report

**Verification**: Generates revenue report
**Risk Level**: LOW

---

### TASK-G080: Implement outstanding invoice checker

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G073
**Estimated Time**: 25 minutes
**Deliverable**: Overdue invoice notifications

**Acceptance Criteria**:
- [ ] Script created: scripts/check_outstanding_invoices.py
- [ ] Calls get_outstanding_invoices MCP tool
- [ ] Identifies overdue invoices
- [ ] Creates notification files
- [ ] Saves to Needs_Action/

**Commands/Steps**:
Create script that checks for overdue invoices and creates alerts

**Verification**: Detects overdue invoices
**Risk Level**: LOW

---

### TASK-G081: Add accounting watcher to orchestrator

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G076
**Estimated Time**: 15 minutes
**Deliverable**: Orchestrator manages accounting watcher

**Acceptance Criteria**:
- [ ] orchestrator.py updated
- [ ] Starts accounting_watcher.py
- [ ] Monitors watcher health
- [ ] Restarts on failure
- [ ] Logs watcher status

**Commands/Steps**:
Add accounting watcher to orchestrator's managed processes

**Verification**: Orchestrator starts and monitors watcher
**Risk Level**: MEDIUM

---

### TASK-G082: Create accounting Skills documentation

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G076
**Estimated Time**: 20 minutes
**Deliverable**: Skills/accounting.md

**Acceptance Criteria**:
- [ ] File created with skill metadata
- [ ] Documents invoice workflow
- [ ] Documents expense workflow
- [ ] Documents payment workflow
- [ ] Includes examples

**Commands/Steps**:
Create skill documentation file

**Verification**: Documentation complete and accurate
**Risk Level**: LOW

---

### TASK-G083: Test invoice end-to-end workflow

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G081
**Estimated Time**: 25 minutes
**Deliverable**: Verified invoice workflow

**Acceptance Criteria**:
- [ ] Create test invoice file in Odoo_Sync/
- [ ] Watcher detects file
- [ ] Invoice created in Odoo
- [ ] File moved to Accounting/Invoices/
- [ ] Odoo ID stored in file
- [ ] No errors in logs

**Commands/Steps**:
Create test invoice markdown file and verify processing

**Verification**: Complete workflow works
**Risk Level**: HIGH (integration test)

---

### TASK-G084: Test expense end-to-end workflow

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G081
**Estimated Time**: 25 minutes
**Deliverable**: Verified expense workflow

**Acceptance Criteria**:
- [ ] Create test expense in Pending/
- [ ] Watcher detects file
- [ ] Expense categorized
- [ ] Moved to Approved/ (if <$50)
- [ ] Expense created in Odoo
- [ ] No errors in logs

**Commands/Steps**:
Create test expense file and verify processing

**Verification**: Complete workflow works
**Risk Level**: HIGH (integration test)

---

### TASK-G085: Test payment recording workflow

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G083
**Estimated Time**: 20 minutes
**Deliverable**: Verified payment workflow

**Acceptance Criteria**:
- [ ] Create payment notification file
- [ ] Watcher detects file
- [ ] Payment recorded in Odoo
- [ ] Invoice status updated
- [ ] No errors

**Commands/Steps**:
Create test payment file and verify processing

**Verification**: Payment recorded correctly
**Risk Level**: MEDIUM

---

### TASK-G086: Implement accounting error recovery

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G081
**Estimated Time**: 30 minutes
**Deliverable**: Error handling and retry logic

**Acceptance Criteria**:
- [ ] Detects MCP failures
- [ ] Retries with exponential backoff
- [ ] Moves failed items to Error/ folder
- [ ] Creates error notification
- [ ] Logs detailed error info

**Commands/Steps**:
Add try-except blocks and retry logic to watcher

**Verification**: Handles errors gracefully
**Risk Level**: MEDIUM

---

### TASK-G087: Create accounting dashboard update script

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G079
**Estimated Time**: 25 minutes
**Deliverable**: Dashboard with accounting metrics

**Acceptance Criteria**:
- [ ] Updates Dashboard.md
- [ ] Shows current month revenue
- [ ] Shows outstanding invoices count
- [ ] Shows recent expenses
- [ ] Refreshes on schedule

**Commands/Steps**:
Create script that queries Odoo and updates dashboard

**Verification**: Dashboard shows accounting data
**Risk Level**: LOW

---

### TASK-G088: Implement accounting audit log

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G081
**Estimated Time**: 20 minutes
**Deliverable**: Comprehensive audit trail

**Acceptance Criteria**:
- [ ] All accounting actions logged
- [ ] Includes timestamps
- [ ] Includes user (AI Employee)
- [ ] Includes operation details
- [ ] Stored in Logs/accounting_audit.log

**Commands/Steps**:
Add audit logging to all accounting operations

**Verification**: Audit log captures all actions
**Risk Level**: LOW

---

### TASK-G089: Document accounting workflows

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G085
**Estimated Time**: 30 minutes
**Deliverable**: Accounting workflow documentation

**Acceptance Criteria**:
- [ ] Document created: Docs/accounting_workflows.md
- [ ] Invoice workflow documented
- [ ] Expense workflow documented
- [ ] Payment workflow documented
- [ ] Error handling documented
- [ ] Includes diagrams/flowcharts

**Commands/Steps**:
Create comprehensive workflow documentation

**Verification**: Documentation complete
**Risk Level**: LOW

---

### TASK-G090: Create STAGE3_COMPLETION_REPORT.md

**Stage**: Stage 3 - Accounting Integration
**Dependencies**: TASK-G089
**Estimated Time**: 30 minutes
**Deliverable**: Stage 3 completion report

**Acceptance Criteria**:
- [ ] Report documents integration built
- [ ] Workflows tested and verified
- [ ] Performance metrics included
- [ ] Known issues noted
- [ ] Readiness for Stage 4 assessed

**Verification**: Complete and accurate report
**Risk Level**: LOW

---

## Stage 4: Facebook Integration (G091-G105)

### TASK-G091: Set up Facebook Developer App

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G090
**Estimated Time**: 20 minutes
**Deliverable**: Facebook App created

**Acceptance Criteria**:
- [ ] Facebook Developer account created
- [ ] App created: "Digital FTE Social Manager"
- [ ] App type: Business
- [ ] Facebook Login product added
- [ ] App ID and App Secret obtained

**Commands/Steps**:
Follow quickstart.md lines 131-137

**Verification**: App appears in Facebook Developer dashboard
**Risk Level**: LOW

---

### TASK-G092: Get Facebook Page Access Token

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G091
**Estimated Time**: 25 minutes
**Deliverable**: Long-lived access token

**Acceptance Criteria**:
- [ ] Page access token generated
- [ ] Token extended to 60 days
- [ ] Permissions granted: pages_manage_posts, pages_read_engagement
- [ ] Token stored in .env.gold
- [ ] Token tested and working

**Commands/Steps**:
Follow quickstart.md lines 141-147

**Verification**: Token authenticates successfully
**Risk Level**: HIGH (security)

---

### TASK-G093: Store Facebook credentials securely

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G092
**Estimated Time**: 10 minutes
**Deliverable**: Credentials in .env.gold

**Acceptance Criteria**:
- [ ] FACEBOOK_ACCESS_TOKEN added
- [ ] FACEBOOK_PAGE_ID added
- [ ] File permissions 600
- [ ] Not committed to git

**Commands/Steps**:
Add to .env.gold as shown in quickstart.md lines 159-163

**Verification**: Credentials accessible to scripts
**Risk Level**: HIGH (security)

---

### TASK-G094: Install Facebook SDK

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G093
**Estimated Time**: 10 minutes
**Deliverable**: facebook-sdk installed

**Acceptance Criteria**:
- [ ] facebook-sdk==3.1.0 installed
- [ ] Can import facebook in Python
- [ ] No dependency conflicts

**Commands/Steps**:
```bash
pip install facebook-sdk==3.1.0
```

**Verification**: Import succeeds
**Risk Level**: LOW

---

### TASK-G095: Create Facebook client wrapper

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G094
**Estimated Time**: 30 minutes
**Deliverable**: facebook_client.py

**Acceptance Criteria**:
- [ ] File created: scripts/facebook_client.py
- [ ] FacebookClient class defined
- [ ] Loads credentials from .env
- [ ] Initializes GraphAPI
- [ ] Includes error handling

**Commands/Steps**:
Create wrapper class for Facebook Graph API

**Verification**: Client initializes successfully
**Risk Level**: MEDIUM

---

### TASK-G096: Implement Facebook post creation

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G095
**Estimated Time**: 25 minutes
**Deliverable**: Post creation method

**Acceptance Criteria**:
- [ ] create_post() method implemented
- [ ] Accepts text and optional images
- [ ] Validates content length (<63,206 chars)
- [ ] Returns post ID
- [ ] Handles API errors

**Commands/Steps**:
Implement method using Graph API /feed endpoint

**Verification**: Creates test post on Facebook
**Risk Level**: MEDIUM

---

### TASK-G097: Implement Facebook engagement metrics

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G096
**Estimated Time**: 25 minutes
**Deliverable**: Metrics retrieval method

**Acceptance Criteria**:
- [ ] get_post_metrics() method implemented
- [ ] Retrieves likes, comments, shares
- [ ] Retrieves reach and impressions
- [ ] Calculates engagement rate
- [ ] Returns structured dict

**Commands/Steps**:
Implement method using Graph API insights

**Verification**: Retrieves metrics for test post
**Risk Level**: LOW

---

### TASK-G098: Implement Facebook mentions retrieval

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G095
**Estimated Time**: 25 minutes
**Deliverable**: Mentions retrieval method

**Acceptance Criteria**:
- [ ] get_mentions() method implemented
- [ ] Retrieves comments on posts
- [ ] Retrieves page mentions
- [ ] Filters by date range
- [ ] Returns list of mentions

**Commands/Steps**:
Implement method using Graph API

**Verification**: Retrieves mentions
**Risk Level**: LOW

---

### TASK-G099: Create Facebook post draft workflow

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G096
**Estimated Time**: 30 minutes
**Deliverable**: Draft creation and approval

**Acceptance Criteria**:
- [ ] Creates draft in Social_Media/Drafts/
- [ ] Includes frontmatter with metadata
- [ ] Validates content for Facebook
- [ ] Waits for approval (move to Approved/)
- [ ] Posts when approved

**Commands/Steps**:
Create workflow similar to accounting approval

**Verification**: Draft workflow works end-to-end
**Risk Level**: MEDIUM

---

### TASK-G100: Create facebook_watcher.py

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G099
**Estimated Time**: 30 minutes
**Deliverable**: Facebook watcher script

**Acceptance Criteria**:
- [ ] Watches Social_Media/Approved/ folder
- [ ] Detects Facebook post files
- [ ] Calls facebook_client to post
- [ ] Stores post ID in file
- [ ] Moves to Posted/ folder
- [ ] Logs all actions

**Commands/Steps**:
Create watcher using watchdog library

**Verification**: Watcher detects and posts approved content
**Risk Level**: HIGH (integration)

---

### TASK-G101: Implement Facebook rate limiting

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G100
**Estimated Time**: 20 minutes
**Deliverable**: Rate limit handling

**Acceptance Criteria**:
- [ ] Tracks API calls per hour
- [ ] Limits to 180 calls/hour (buffer)
- [ ] Queues requests when limit approached
- [ ] Handles rate limit errors
- [ ] Logs rate limit status

**Commands/Steps**:
Add rate limiting logic to facebook_client

**Verification**: Respects rate limits
**Risk Level**: MEDIUM

---

### TASK-G102: Test Facebook posting end-to-end

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G101
**Estimated Time**: 25 minutes
**Deliverable**: Verified Facebook workflow

**Acceptance Criteria**:
- [ ] Create test post draft
- [ ] Move to Approved/
- [ ] Watcher detects and posts
- [ ] Post appears on Facebook
- [ ] Post ID stored
- [ ] File moved to Posted/

**Commands/Steps**:
Create test post and verify complete workflow

**Verification**: Post published successfully
**Risk Level**: HIGH (integration test)

---

### TASK-G103: Add Facebook watcher to orchestrator

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G102
**Estimated Time**: 15 minutes
**Deliverable**: Orchestrator manages Facebook watcher

**Acceptance Criteria**:
- [ ] orchestrator.py updated
- [ ] Starts facebook_watcher.py
- [ ] Monitors watcher health
- [ ] Restarts on failure
- [ ] Logs watcher status

**Commands/Steps**:
Add Facebook watcher to orchestrator

**Verification**: Orchestrator manages watcher
**Risk Level**: MEDIUM

---

### TASK-G104: Document Facebook integration

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G103
**Estimated Time**: 25 minutes
**Deliverable**: Facebook documentation

**Acceptance Criteria**:
- [ ] Document created: Docs/facebook_integration.md
- [ ] Setup steps documented
- [ ] Workflow documented
- [ ] API limits documented
- [ ] Troubleshooting guide included

**Verification**: Documentation complete
**Risk Level**: LOW

---

### TASK-G105: Create STAGE4_COMPLETION_REPORT.md

**Stage**: Stage 4 - Facebook Integration
**Dependencies**: TASK-G104
**Estimated Time**: 20 minutes
**Deliverable**: Stage 4 completion report

**Acceptance Criteria**:
- [ ] Report documents Facebook integration
- [ ] Workflows tested
- [ ] API limits noted
- [ ] Known issues documented
- [ ] Readiness for Stage 5 assessed

**Verification**: Complete report
**Risk Level**: LOW

---

## Stage 5: Instagram Integration (G106-G120)

### TASK-G106: Get Instagram Business Account ID

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G092
**Estimated Time**: 15 minutes
**Deliverable**: Instagram account ID obtained

**Acceptance Criteria**:
- [ ] Instagram Business Account linked to Facebook Page
- [ ] Account ID retrieved via Graph API
- [ ] ID stored in .env.gold
- [ ] Account verified as business account

**Commands/Steps**:
Follow quickstart.md lines 149-153

**Verification**: Account ID valid
**Risk Level**: LOW

---

### TASK-G107: Store Instagram credentials

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G106
**Estimated Time**: 5 minutes
**Deliverable**: Credentials in .env.gold

**Acceptance Criteria**:
- [ ] INSTAGRAM_ACCOUNT_ID added to .env.gold
- [ ] Uses same FACEBOOK_ACCESS_TOKEN
- [ ] File permissions maintained (600)

**Commands/Steps**:
Add INSTAGRAM_ACCOUNT_ID to .env.gold

**Verification**: Credentials accessible
**Risk Level**: MEDIUM (security)

---

### TASK-G108: Create Instagram client wrapper

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G107
**Estimated Time**: 30 minutes
**Deliverable**: instagram_client.py

**Acceptance Criteria**:
- [ ] File created: scripts/instagram_client.py
- [ ] InstagramClient class defined
- [ ] Uses Facebook Graph API
- [ ] Loads credentials from .env
- [ ] Includes error handling

**Commands/Steps**:
Create wrapper class for Instagram Graph API

**Verification**: Client initializes successfully
**Risk Level**: MEDIUM

---

### TASK-G109: Implement Instagram post creation

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G108
**Estimated Time**: 30 minutes
**Deliverable**: Post creation method

**Acceptance Criteria**:
- [ ] create_post() method implemented
- [ ] Requires at least one image
- [ ] Validates content length (<2,200 chars)
- [ ] Validates image format and size
- [ ] Returns media ID
- [ ] Handles API errors

**Commands/Steps**:
Implement method using Instagram Graph API container/publish flow

**Verification**: Creates test post on Instagram
**Risk Level**: MEDIUM

---

### TASK-G110: Implement Instagram image optimization

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G109
**Estimated Time**: 25 minutes
**Deliverable**: Image processing method

**Acceptance Criteria**:
- [ ] optimize_image() method implemented
- [ ] Resizes to Instagram specs (1080x1080 for square)
- [ ] Compresses to <8MB
- [ ] Maintains aspect ratio options (1:1, 4:5, 1.91:1)
- [ ] Returns optimized image path

**Commands/Steps**:
Use PIL/Pillow for image processing

**Verification**: Optimizes test images correctly
**Risk Level**: LOW

---

### TASK-G111: Implement Instagram engagement metrics

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G109
**Estimated Time**: 25 minutes
**Deliverable**: Metrics retrieval method

**Acceptance Criteria**:
- [ ] get_post_metrics() method implemented
- [ ] Retrieves likes, comments, saves
- [ ] Retrieves reach and impressions
- [ ] Calculates engagement rate
- [ ] Returns structured dict

**Commands/Steps**:
Implement method using Instagram Graph API insights

**Verification**: Retrieves metrics for test post
**Risk Level**: LOW

---

### TASK-G112: Implement Instagram mentions retrieval

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G108
**Estimated Time**: 25 minutes
**Deliverable**: Mentions retrieval method

**Acceptance Criteria**:
- [ ] get_mentions() method implemented
- [ ] Retrieves comments on posts
- [ ] Retrieves story mentions (if available)
- [ ] Filters by date range
- [ ] Returns list of mentions

**Commands/Steps**:
Implement method using Instagram Graph API

**Verification**: Retrieves mentions
**Risk Level**: LOW

---

### TASK-G113: Create Instagram post draft workflow

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G110
**Estimated Time**: 30 minutes
**Deliverable**: Draft creation and approval

**Acceptance Criteria**:
- [ ] Creates draft in Social_Media/Drafts/
- [ ] Validates content for Instagram (requires image)
- [ ] Optimizes images automatically
- [ ] Waits for approval
- [ ] Posts when approved

**Commands/Steps**:
Create workflow with image validation

**Verification**: Draft workflow works end-to-end
**Risk Level**: MEDIUM

---

### TASK-G114: Create instagram_watcher.py

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G113
**Estimated Time**: 30 minutes
**Deliverable**: Instagram watcher script

**Acceptance Criteria**:
- [ ] Watches Social_Media/Approved/ folder
- [ ] Detects Instagram post files
- [ ] Validates image presence
- [ ] Calls instagram_client to post
- [ ] Stores media ID in file
- [ ] Moves to Posted/ folder

**Commands/Steps**:
Create watcher using watchdog library

**Verification**: Watcher detects and posts approved content
**Risk Level**: HIGH (integration)

---

### TASK-G115: Implement Instagram rate limiting

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G114
**Estimated Time**: 20 minutes
**Deliverable**: Rate limit handling

**Acceptance Criteria**:
- [ ] Shares rate limit with Facebook (200 calls/hour)
- [ ] Tracks combined API calls
- [ ] Queues requests appropriately
- [ ] Handles rate limit errors
- [ ] Logs rate limit status

**Commands/Steps**:
Add rate limiting logic to instagram_client

**Verification**: Respects rate limits
**Risk Level**: MEDIUM

---

### TASK-G116: Test Instagram posting end-to-end

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G115
**Estimated Time**: 25 minutes
**Deliverable**: Verified Instagram workflow

**Acceptance Criteria**:
- [ ] Create test post draft with image
- [ ] Move to Approved/
- [ ] Watcher detects and posts
- [ ] Post appears on Instagram
- [ ] Media ID stored
- [ ] File moved to Posted/

**Commands/Steps**:
Create test post and verify complete workflow

**Verification**: Post published successfully
**Risk Level**: HIGH (integration test)

---

### TASK-G117: Add Instagram watcher to orchestrator

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G116
**Estimated Time**: 15 minutes
**Deliverable**: Orchestrator manages Instagram watcher

**Acceptance Criteria**:
- [ ] orchestrator.py updated
- [ ] Starts instagram_watcher.py
- [ ] Monitors watcher health
- [ ] Restarts on failure
- [ ] Logs watcher status

**Commands/Steps**:
Add Instagram watcher to orchestrator

**Verification**: Orchestrator manages watcher
**Risk Level**: MEDIUM

---

### TASK-G118: Implement cross-platform posting

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G117
**Estimated Time**: 30 minutes
**Deliverable**: Multi-platform post support

**Acceptance Criteria**:
- [ ] Post file can specify multiple platforms
- [ ] Content optimized per platform
- [ ] Posts to Facebook and Instagram simultaneously
- [ ] Tracks post IDs for each platform
- [ ] Handles partial failures

**Commands/Steps**:
Update watchers to support platform array in frontmatter

**Verification**: Single draft posts to both platforms
**Risk Level**: MEDIUM

---

### TASK-G119: Document Instagram integration

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G118
**Estimated Time**: 25 minutes
**Deliverable**: Instagram documentation

**Acceptance Criteria**:
- [ ] Document created: Docs/instagram_integration.md
- [ ] Setup steps documented
- [ ] Image requirements documented
- [ ] Workflow documented
- [ ] Troubleshooting guide included

**Verification**: Documentation complete
**Risk Level**: LOW

---

### TASK-G120: Create STAGE5_COMPLETION_REPORT.md

**Stage**: Stage 5 - Instagram Integration
**Dependencies**: TASK-G119
**Estimated Time**: 20 minutes
**Deliverable**: Stage 5 completion report

**Acceptance Criteria**:
- [ ] Report documents Instagram integration
- [ ] Workflows tested
- [ ] Image optimization verified
- [ ] Known issues documented
- [ ] Readiness for Stage 6 assessed

**Verification**: Complete report
**Risk Level**: LOW

---

## Stage 6: Social Media MCP Server (G121-G145)

### TASK-G121: Create Social Media MCP server structure

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G120
**Estimated Time**: 15 minutes
**Deliverable**: MCP server directory

**Acceptance Criteria**:
- [ ] ~/AI_Employee_Vault/mcp_servers/social_mcp/ exists
- [ ] server.py file created
- [ ] social_client.py file created
- [ ] requirements.txt file created
- [ ] README.md file created

**Commands/Steps**:
```bash
mkdir -p ~/AI_Employee_Vault/mcp_servers/social_mcp
cd ~/AI_Employee_Vault/mcp_servers/social_mcp
touch server.py social_client.py requirements.txt README.md
```

**Verification**: All files exist
**Risk Level**: LOW

---

### TASK-G122: Install Social Media MCP dependencies

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G121
**Estimated Time**: 10 minutes
**Deliverable**: Dependencies installed

**Acceptance Criteria**:
- [ ] mcp package installed
- [ ] facebook-sdk installed
- [ ] python-dotenv installed
- [ ] Pillow installed (for image processing)

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault/mcp_servers/social_mcp
cat > requirements.txt << 'EOF'
mcp>=0.9.0
facebook-sdk==3.1.0
python-dotenv>=1.0.0
Pillow>=10.0.0
EOF

pip install -r requirements.txt
```

**Verification**: All packages installed
**Risk Level**: LOW

---

### TASK-G123: Create unified social_client.py

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G122
**Estimated Time**: 30 minutes
**Deliverable**: Unified social media client

**Acceptance Criteria**:
- [ ] SocialClient class defined
- [ ] Wraps Facebook and Instagram clients
- [ ] Loads credentials from .env
- [ ] Provides unified interface
- [ ] Includes error handling

**Commands/Steps**:
Create wrapper that combines facebook_client and instagram_client

**Verification**: Client initializes successfully
**Risk Level**: MEDIUM

---

### TASK-G124: Implement MCP list_tools for social media

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G123
**Estimated Time**: 30 minutes
**Deliverable**: Tools listed correctly

**Acceptance Criteria**:
- [ ] 8 tools defined (per contracts/social-mcp-api.md)
- [ ] create_post_draft tool
- [ ] publish_post tool
- [ ] get_engagement_metrics tool
- [ ] get_mentions tool
- [ ] analyze_top_content tool
- [ ] optimize_content_for_platform tool
- [ ] schedule_post tool
- [ ] detect_crisis tool

**Commands/Steps**:
Implement list_tools endpoint with all 8 tools

**Verification**: MCP server lists all tools
**Risk Level**: LOW

---

### TASK-G125: Implement create_post_draft tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G124
**Estimated Time**: 30 minutes
**Deliverable**: Draft creation tool working

**Acceptance Criteria**:
- [ ] Accepts content_text, images, target_platforms
- [ ] Validates content per platform
- [ ] Creates draft file in Social_Media/Drafts/
- [ ] Returns draft file path
- [ ] Includes validation results

**Commands/Steps**:
Implement tool handler as specified in contracts/social-mcp-api.md

**Verification**: Tool creates valid draft
**Risk Level**: MEDIUM

---

### TASK-G126: Implement publish_post tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G125
**Estimated Time**: 30 minutes
**Deliverable**: Publishing tool working

**Acceptance Criteria**:
- [ ] Accepts post_id, immediate flag
- [ ] Verifies post in Approved/ folder
- [ ] Calls appropriate platform APIs
- [ ] Returns platform post IDs
- [ ] Handles partial failures

**Commands/Steps**:
Implement tool handler with multi-platform support

**Verification**: Tool publishes to platforms
**Risk Level**: HIGH (integration)

---

### TASK-G127: Implement get_engagement_metrics tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G123
**Estimated Time**: 25 minutes
**Deliverable**: Metrics retrieval tool working

**Acceptance Criteria**:
- [ ] Accepts post_id, platforms
- [ ] Retrieves metrics from each platform
- [ ] Aggregates total engagement
- [ ] Returns structured metrics dict
- [ ] Handles missing data gracefully

**Commands/Steps**:
Implement tool handler using platform clients

**Verification**: Tool retrieves metrics
**Risk Level**: LOW

---

### TASK-G128: Implement get_mentions tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G123
**Estimated Time**: 25 minutes
**Deliverable**: Mentions retrieval tool working

**Acceptance Criteria**:
- [ ] Accepts platforms, since, unread_only
- [ ] Retrieves mentions from each platform
- [ ] Performs sentiment analysis (basic)
- [ ] Flags items requiring response
- [ ] Returns unified mention list

**Commands/Steps**:
Implement tool handler with sentiment detection

**Verification**: Tool retrieves mentions
**Risk Level**: LOW

---

### TASK-G129: Implement analyze_top_content tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G127
**Estimated Time**: 35 minutes
**Deliverable**: Content analysis tool working

**Acceptance Criteria**:
- [ ] Accepts start_date, end_date, metric, limit
- [ ] Retrieves posts from date range
- [ ] Sorts by specified metric
- [ ] Identifies success factors
- [ ] Returns insights and recommendations

**Commands/Steps**:
Implement tool handler with analysis logic

**Verification**: Tool analyzes content
**Risk Level**: LOW

---

### TASK-G130: Implement optimize_content_for_platform tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G123
**Estimated Time**: 30 minutes
**Deliverable**: Content optimization tool working

**Acceptance Criteria**:
- [ ] Accepts content_text, images, target_platform
- [ ] Truncates to platform limits
- [ ] Adds relevant hashtags
- [ ] Optimizes images for platform
- [ ] Returns optimized content and changes list

**Commands/Steps**:
Implement tool handler with platform-specific rules

**Verification**: Tool optimizes content
**Risk Level**: LOW

---

### TASK-G131: Implement schedule_post tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G126
**Estimated Time**: 25 minutes
**Deliverable**: Scheduling tool working

**Acceptance Criteria**:
- [ ] Accepts post_id, scheduled_time
- [ ] Validates time (>10 minutes in future)
- [ ] Updates post metadata with schedule
- [ ] Returns confirmation
- [ ] Integrates with orchestrator scheduling

**Commands/Steps**:
Implement tool handler with schedule validation

**Verification**: Tool schedules posts
**Risk Level**: MEDIUM

---

### TASK-G132: Implement detect_crisis tool

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G128
**Estimated Time**: 35 minutes
**Deliverable**: Crisis detection tool working

**Acceptance Criteria**:
- [ ] Accepts platforms, lookback_hours
- [ ] Analyzes sentiment trends
- [ ] Detects negative spikes
- [ ] Identifies trigger posts
- [ ] Returns severity and recommendations

**Commands/Steps**:
Implement tool handler with sentiment analysis

**Verification**: Tool detects negative sentiment spikes
**Risk Level**: MEDIUM

---

### TASK-G133: Add error handling to Social MCP server

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G132
**Estimated Time**: 20 minutes
**Deliverable**: Comprehensive error handling

**Acceptance Criteria**:
- [ ] Try-except wraps all tool handlers
- [ ] Returns formatted error messages
- [ ] Logs errors appropriately
- [ ] Handles rate limits gracefully
- [ ] Doesn't expose sensitive info

**Commands/Steps**:
Add error handling to all tool handlers

**Verification**: Errors handled gracefully
**Risk Level**: MEDIUM

---

### TASK-G134: Add logging to Social MCP server

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G133
**Estimated Time**: 15 minutes
**Deliverable**: Logging configured

**Acceptance Criteria**:
- [ ] Logging module configured
- [ ] Log file: Logs/social_mcp_{date}.log
- [ ] Tool calls logged
- [ ] Errors logged
- [ ] No sensitive data in logs

**Commands/Steps**:
Add logging configuration

**Verification**: Log file created and populated
**Risk Level**: LOW

---

### TASK-G135: Test Social MCP server standalone

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G134
**Estimated Time**: 25 minutes
**Deliverable**: Server runs without errors

**Acceptance Criteria**:
- [ ] Server starts successfully
- [ ] No import errors
- [ ] Can list tools
- [ ] Environment variables loaded
- [ ] Test tool invocations work

**Commands/Steps**:
```bash
cd ~/AI_Employee_Vault/mcp_servers/social_mcp
python server.py
```

**Verification**: Server runs and responds
**Risk Level**: MEDIUM

---

### TASK-G136: Add Social MCP to Claude Code configuration

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G135
**Estimated Time**: 15 minutes
**Deliverable**: MCP server configured

**Acceptance Criteria**:
- [ ] mcp_settings.json updated
- [ ] Social server entry added
- [ ] Environment variables configured
- [ ] Paths correct for Windows

**Commands/Steps**:
Add to mcp_settings.json as shown in contracts/social-mcp-api.md

**Verification**: Configuration valid
**Risk Level**: MEDIUM

---

### TASK-G137: Test Social MCP from Claude Code

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G136
**Estimated Time**: 25 minutes
**Deliverable**: MCP tools accessible

**Acceptance Criteria**:
- [ ] Claude Code recognizes Social MCP
- [ ] Tools appear in tool list
- [ ] Can invoke create_post_draft tool
- [ ] Can invoke publish_post tool
- [ ] Responses formatted correctly

**Commands/Steps**:
Test in Claude Code session

**Verification**: Tool invocation works end-to-end
**Risk Level**: HIGH (integration point)

---

### TASK-G138: Implement circuit breaker for Social MCP

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G137
**Estimated Time**: 25 minutes
**Deliverable**: Circuit breaker implemented

**Acceptance Criteria**:
- [ ] Opens after 5 consecutive failures
- [ ] Half-open after 300 seconds
- [ ] Closes after 3 successful requests
- [ ] Per contracts/social-mcp-api.md spec

**Commands/Steps**:
Implement circuit breaker pattern

**Verification**: Circuit breaker functions correctly
**Risk Level**: MEDIUM

---

### TASK-G139: Implement retry logic for Social MCP

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G138
**Estimated Time**: 20 minutes
**Deliverable**: Retry logic implemented

**Acceptance Criteria**:
- [ ] Exponential backoff: 2s, 4s, 8s, 16s
- [ ] Maximum 4 retries
- [ ] No retry on validation errors
- [ ] Per contracts/social-mcp-api.md spec

**Commands/Steps**:
Implement retry logic with backoff

**Verification**: Retries work correctly
**Risk Level**: LOW

---

### TASK-G140: Implement health check for Social MCP

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G139
**Estimated Time**: 20 minutes
**Deliverable**: Health check tool

**Acceptance Criteria**:
- [ ] health_check tool implemented
- [ ] Checks Facebook connection
- [ ] Checks Instagram connection
- [ ] Returns token expiry
- [ ] Returns rate limit remaining

**Commands/Steps**:
Implement health_check tool per contracts/social-mcp-api.md

**Verification**: Health check returns status
**Risk Level**: LOW

---

### TASK-G141: Create Social Media Skills documentation

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G137
**Estimated Time**: 25 minutes
**Deliverable**: Skills/social_media.md

**Acceptance Criteria**:
- [ ] File created with skill metadata
- [ ] Documents all 8 tools
- [ ] Includes usage examples
- [ ] Documents workflows
- [ ] Includes best practices

**Commands/Steps**:
Create comprehensive skill documentation

**Verification**: Documentation complete
**Risk Level**: LOW

---

### TASK-G142: Test social media end-to-end workflows

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G141
**Estimated Time**: 35 minutes
**Deliverable**: All workflows verified

**Acceptance Criteria**:
- [ ] Draft creation via MCP works
- [ ] Publishing via MCP works
- [ ] Metrics retrieval works
- [ ] Mentions retrieval works
- [ ] Content analysis works
- [ ] Crisis detection works

**Commands/Steps**:
Test each workflow through Claude Code

**Verification**: All workflows function correctly
**Risk Level**: HIGH (integration test)

---

### TASK-G143: Document Social MCP troubleshooting

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G142
**Estimated Time**: 25 minutes
**Deliverable**: Troubleshooting guide

**Acceptance Criteria**:
- [ ] Document created: Docs/social_mcp_troubleshooting.md
- [ ] Common errors documented
- [ ] Solutions provided
- [ ] Token refresh process documented
- [ ] Rate limit handling documented

**Verification**: Documentation complete
**Risk Level**: LOW

---

### TASK-G144: Implement audit logging for Social MCP

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G137
**Estimated Time**: 20 minutes
**Deliverable**: Audit trail

**Acceptance Criteria**:
- [ ] All operations logged
- [ ] Includes timestamps
- [ ] Includes platform
- [ ] Includes post ID
- [ ] Stored in Logs/social_mcp_{date}.log

**Commands/Steps**:
Add audit logging per contracts/social-mcp-api.md

**Verification**: Audit log captures all actions
**Risk Level**: LOW

---

### TASK-G145: Create STAGE6_COMPLETION_REPORT.md

**Stage**: Stage 6 - Social Media MCP Server
**Dependencies**: TASK-G144
**Estimated Time**: 30 minutes
**Deliverable**: Stage 6 completion report

**Acceptance Criteria**:
- [ ] Report documents MCP server built
- [ ] All tools tested
- [ ] Integration verified
- [ ] Known issues noted
- [ ] Readiness for Stage 7 assessed

**Verification**: Complete report
**Risk Level**: LOW

---

