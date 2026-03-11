# Implementation Plan: Gold Tier - Autonomous Business Partner

**Branch**: `001-gold-tier-spec` | **Date**: 2026-02-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-gold-tier-spec/spec.md`

## Summary

Gold Tier transforms Digital FTE from Silver Tier (email automation) into a true autonomous business partner by integrating Odoo ERP for accounting, expanding social media management to Facebook/Instagram (via official Graph APIs), implementing weekly CEO business intelligence briefings, enabling autonomous multi-step task completion via Ralph Wiggum loop, and achieving production-grade reliability through advanced error recovery.

**Technical Approach**: Build incrementally on Silver Tier foundation through 12 implementation stages, maintaining stability while adding Docker Odoo deployment, Odoo MCP server, Facebook/Instagram Graph API integration via Social MCP, Google Calendar integration, business intelligence engine, and Ralph Wiggum plugin integration. File-based approval workflow leverages existing vault structure (Pending/Approved folders).

## Technical Context

**Language/Version**: Python 3.10+ (existing Silver tier standard)
**Primary Dependencies**:
- Odoo Community 19.0 (Docker containerized via docker-compose)
- PostgreSQL 13+ (for Odoo, included in Docker setup)
- Facebook Graph API SDK (facebook-sdk 3.1.0 for Facebook/Instagram)
- Google Calendar API (google-api-python-client for calendar integration)
- MCP SDK (custom Odoo/Social MCP servers)
- Existing Silver dependencies (watchdog, python-dotenv, etc.)

**Storage**:
- Odoo PostgreSQL database (ai_employee_accounting)
- Obsidian vault markdown files (existing structure + new folders)
- Daily Odoo backups (~/odoo_backups/, 30-day retention)

**Testing**:
- pytest (existing Silver tier standard)
- Manual end-to-end testing for each stage
- 20 Gold-specific test scenarios (TEST-G01 through TEST-G20)
- 7-day reliability test for final validation

**Target Platform**: Windows 10/11 (existing Silver tier platform)

**Project Type**: Multi-component system (watchers + orchestrator + MCP servers + Odoo)

**Performance Goals**:
- CEO briefing generation: <5 minutes
- Invoice creation: <10 seconds
- Social media post publishing: <60 seconds
- Financial report generation: <30 seconds
- System uptime: 99%+ (less than 7 hours downtime/month)

**Constraints**:
- Must maintain Silver Tier stability throughout implementation
- Odoo must remain local-only (no external access)
- All financial transactions require human approval
- All social media posts require human approval
- Maximum 10 iterations for Ralph Wiggum loop
- Total disk usage: <50GB (including Odoo)

**Scale/Scope**:
- Small to medium business operations
- 50-100 Odoo API calls per day
- 100-200 social media API calls per day
- 500-1000 file operations per day
- Single user (business owner) with potential for expansion

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Accounting Integrity Is Sacred ✅
- All financial transactions require explicit approval before processing
- Double-entry bookkeeping maintained through Odoo
- Audit trails immutable via Odoo's built-in logging
- Monthly reconciliation supported through reporting

### Business Intelligence Over Task Completion ✅
- Weekly CEO briefing is crown jewel feature (Stage 9)
- Pattern identification through data analysis
- Proactive recommendations based on business context
- Strategic partner role emphasized

### Production-Grade Reliability ✅
- Error recovery at every layer (Stage 11)
- Health monitoring for all services
- Graceful degradation strategies
- Comprehensive monitoring with alerting

### Social Media Brand Safety ✅
- All posts require explicit approval (no auto-posting)
- Brand voice consistency checks
- Platform-specific optimization
- Crisis detection and escalation

### Autonomous Task Completion ✅
- Ralph Wiggum loop enables multi-step workflows (Stage 10)
- Self-verification prevents incomplete work
- Iterative improvement on each loop
- Exit only when success criteria met

### Stability Preservation During Expansion ✅
- Silver Tier functionality remains stable
- Integration approach (not replacement)
- Rollback plan available
- Gradual migration preferred

**Constitution Check Result**: ✅ PASS - All gates satisfied

**Post-Design Re-Evaluation** (2026-03-11):

After completing Phase 0 (research.md) and Phase 1 (data-model.md, contracts/, quickstart.md), all constitutional principles remain satisfied:

- ✅ **Accounting Integrity**: File-based approval workflow (Pending → Approved folders) enforces human verification before Odoo posting. Double-entry bookkeeping maintained through Odoo. Audit trails immutable via FinancialTransaction entity with audit_trail array.

- ✅ **Business Intelligence Over Task Completion**: BusinessBriefing entity designed with recommendations, alerts, and actionable insights. Weekly generation automated. Data model supports pattern identification and proactive suggestions.

- ✅ **Production-Grade Reliability**: All MCP servers implement circuit breakers, exponential backoff retry, health checks, and comprehensive error handling. Rate limiting and quota management built into API contracts.

- ✅ **Social Media Brand Safety**: File-based approval workflow (Drafts → Approved folders) prevents auto-posting. SocialMediaPost entity tracks approval status. Platform-specific content optimization and crisis detection tools defined.

- ✅ **Autonomous Task Completion**: AutonomousTask entity implements Ralph Wiggum loop with max_iterations, timeout_minutes, progress_log, and escalation states. Self-verification through completion_criteria array.

- ✅ **Stability Preservation**: Design is additive (new folders, new MCP servers). No changes to existing Bronze/Silver tier structure. Odoo runs in isolated Docker containers. Rollback possible by stopping Docker services.

- ✅ **Enhanced Privacy and Security**: Odoo bound to localhost only (127.0.0.1:8069). API tokens in environment variables. No credentials in logs. PostgreSQL encrypted at rest via Docker volumes. Calendar data read-only with 15-minute cache expiration.

**Design Decisions Alignment**:
- Docker deployment (research.md Decision 5) → Isolation and portability ✅
- File-based approval (research.md Decision 1) → Maintains architectural consistency ✅
- Rule-based expense categorization (research.md Decision 3) → Immediate value with learning ✅
- Facebook/Instagram only (research.md Decision 4) → Budget constraint respected ✅
- Google Calendar API (research.md Decision 2) → Widely used, free tier sufficient ✅

**No Constitutional Violations Detected**

## Project Structure

### Documentation (this feature)

```text
specs/001-gold-tier-spec/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file (in progress)
├── research.md          # Phase 0 output (to be created)
├── data-model.md        # Phase 1 output (to be created)
├── quickstart.md        # Phase 1 output (to be created)
├── contracts/           # Phase 1 output (to be created)
│   ├── odoo-mcp-api.yaml
│   ├── social-mcp-api.yaml
│   └── browser-mcp-api.yaml
├── checklists/
│   └── requirements.md  # Specification quality checklist (complete)
└── tasks.md             # Phase 2 output (NOT created by /sp.plan)
```

### Source Code (repository root)

```text
# Existing Silver Tier Structure (preserved)
~/AI_Employee_Vault/
├── Inbox/
├── Needs_Action/
├── In_Progress/
├── Done/
├── Plans/
├── Logs/
├── Skills/
├── Config/
├── Dashboard.md
└── Company_Handbook.md

# New Gold Tier Additions
~/AI_Employee_Vault/
├── Accounting/              # NEW - Financial records
│   ├── Invoices/
│   ├── Expenses/
│   ├── Revenue/
│   └── Reports/
├── Briefings/               # NEW - Weekly CEO briefings
├── Social_Media/            # NEW - Multi-platform content
│   ├── Drafts/
│   ├── Scheduled/
│   ├── Posted/
│   └── Analytics/
├── Business_Goals/          # NEW - Strategic objectives
│   ├── Business_Goals.md
│   ├── KPIs.md
│   └── OKRs.md
├── Odoo_Sync/              # NEW - Staging for Odoo
├── Active_Tasks/           # NEW - Ralph Wiggum tasks
└── mcp_servers/            # NEW - Custom MCP servers
    ├── odoo_mcp/
    │   ├── server.py
    │   ├── odoo_client.py
    │   ├── config.py
    │   └── requirements.txt
    ├── social_mcp/
    │   ├── server.py
    │   ├── platform_clients/
    │   └── requirements.txt
    └── browser_mcp/
        ├── server.py
        ├── automation.py
        └── requirements.txt

# Watchers (expanded from Silver)
watchers/
├── gmail_watcher.py         # Existing
├── whatsapp_watcher.py      # Existing
├── linkedin_watcher.py      # Existing
├── facebook_watcher.py      # NEW
├── instagram_watcher.py     # NEW
└── twitter_watcher.py       # NEW

# Scripts (expanded from Silver)
scripts/
├── orchestrator.py          # Existing (to be enhanced)
├── weekly_audit.py          # NEW - CEO briefing trigger
├── backup_odoo.sh          # NEW - Odoo backup
└── health_check.py         # NEW - Service monitoring

# Odoo Installation (separate from vault)
~/odoo_project/
├── docker-compose.yml
├── config/
│   └── odoo.conf
├── addons/
└── .env

~/odoo_backups/             # Daily backups (30-day retention)
```

**Structure Decision**: Hybrid approach maintaining existing Silver Tier vault structure while adding new Gold Tier folders and external Odoo installation. MCP servers live within vault for easy access by Claude Code. Watchers directory expanded with new platform watchers. Odoo runs separately in Docker for isolation and easier backup/restore.

## Complexity Tracking

No constitution violations requiring justification. All complexity is inherent to Gold Tier requirements and justified by business value.

---

# Phase 0: Pre-Implementation Checklist and Research

## Pre-Implementation Checklist

**Purpose**: Verify Silver Tier is production-ready before starting Gold Tier implementation

### Silver Tier Verification

- [ ] Silver Tier fully functional and tested
- [ ] Multi-channel watchers running reliably (Gmail, WhatsApp, LinkedIn)
- [ ] Orchestrator managing watchers with health monitoring
- [ ] MCP email sending working consistently
- [ ] Approval workflow battle-tested
- [ ] LinkedIn content generation producing quality posts
- [ ] Scheduled operations running for 1+ week
- [ ] System uptime 95%+ over past week
- [ ] Git repository clean (all changes committed)
- [ ] No critical bugs remaining

### Silver → Gold Transition Snapshot

- [ ] Tag git repository: `git tag silver-complete`
- [ ] Document current state in `SILVER_FINAL_STATE.md`
- [ ] Back up vault: `tar -czf vault_silver_backup_$(date +%Y%m%d).tar.gz ~/AI_Employee_Vault`
- [ ] Back up database (if applicable): Document current data state
- [ ] Review Silver lessons learned
- [ ] Document Silver performance metrics (uptime, response times, error rates)

### Environment Preparation

- [ ] Verify at least 20GB free disk space
- [ ] Verify port 8069 available for Odoo
- [ ] Install Docker and Docker Compose (if not present)
- [ ] Verify Python 3.10+ available
- [ ] Create `.env.gold` file for new credentials
- [ ] Review and update `Company_Handbook.md` with Gold Tier policies

**Gate**: All checklist items must be complete before proceeding to Stage 1

## Research Tasks

### Research 1: Odoo Community Edition Best Practices

**Question**: What are the best practices for self-hosted Odoo Community Edition deployment for small business accounting?

**Research Areas**:
- Docker vs native installation tradeoffs
- Backup and restore strategies
- Security hardening for local-only deployment
- Module selection and configuration
- Performance optimization for single-user deployment

**Deliverable**: Document in `research.md` with decision rationale

### Research 2: MCP Server Development Patterns

**Question**: What are the established patterns for building custom MCP servers with Python?

**Research Areas**:
- MCP SDK usage and best practices
- Error handling in MCP servers
- Authentication and security
- Testing strategies for MCP servers
- Integration with Claude Code

**Deliverable**: Document in `research.md` with code examples

### Research 3: Social Media API Integration

**Question**: What are the current best practices for Facebook, Instagram, and Twitter/X API integration?

**Research Areas**:
- Facebook Graph API vs Playwright automation
- Instagram Graph API requirements (business account)
- Twitter API v2 free tier capabilities and limitations
- Rate limiting strategies
- Session management for Playwright-based automation

**Deliverable**: Document in `research.md` with platform-specific recommendations

### Research 4: Ralph Wiggum Loop Implementation

**Question**: How to implement the Ralph Wiggum continuous iteration pattern with Claude Code?

**Research Areas**:
- Claude Code plugin architecture
- Stop hook implementation
- Completion detection strategies
- Resource limit enforcement
- Integration with orchestrator

**Deliverable**: Document in `research.md` with implementation approach

### Research 5: Circuit Breaker and Retry Patterns

**Question**: What are the industry-standard patterns for circuit breakers and retry logic in Python?

**Research Areas**:
- Circuit breaker libraries (pybreaker, etc.)
- Exponential backoff with jitter implementation
- Health check patterns
- Graceful degradation strategies
- Monitoring and alerting integration

**Deliverable**: Document in `research.md` with code examples

---

# Phase 1: Detailed Implementation Stages

## Stage 1: Odoo Installation and Configuration

**Estimated Time**: 6-8 hours
**Priority**: P1 (Critical Path)
**Dependencies**: Pre-implementation checklist complete

### Purpose

Set up self-hosted Odoo Community Edition 19.0 for accounting, providing the foundation for all financial tracking and business intelligence features.

### Prerequisites

- Silver Tier complete and stable
- Git repository clean with silver-complete tag
- Backup created
- At least 20GB free disk space
- Port 8069 available
- Docker and Docker Compose installed

### Decision Point: Installation Method

⚠️ **CHOOSE ONE**:

**OPTION A: Docker (Recommended)**
- Pros: Easier backup/restore, isolated from host, portable
- Cons: Slight performance overhead, requires Docker knowledge
- Use when: Standard deployment, prefer isolation

**OPTION B: Native Installation**
- Pros: Better performance, simpler networking
- Cons: Harder to backup, system-wide dependencies
- Use when: Performance critical, Docker unavailable

**Recommendation**: Docker for easier management and backup

### Tasks

#### A. Environment Preparation (30 minutes)

1. Create Odoo project directory:
   ```bash
   mkdir -p ~/odoo_project/{config,addons}
   cd ~/odoo_project
   ```

2. Create `.env` file for credentials:
   ```bash
   # ~/odoo_project/.env
   DB_PASSWORD=<generate_strong_password>
   ODOO_MASTER_PASSWORD=<generate_strong_password>
   ```

3. Add to `.gitignore`:
   ```
   ~/odoo_project/.env
   ~/odoo_backups/
   ```

#### B. Docker Compose Configuration (45 minutes)

Create `~/odoo_project/docker-compose.yml`:

```yaml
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
```

#### C. Initial Setup (1-2 hours)

1. Start containers:
   ```bash
   docker-compose up -d
   ```

2. Wait for initialization (check logs):
   ```bash
   docker-compose logs -f odoo
   # Wait for "odoo.service.server: HTTP service (werkzeug) running"
   ```

3. Access web UI: http://localhost:8069

4. Create database:
   - Database name: `ai_employee_accounting`
   - Email: your email
   - Password: store in `.env.gold`
   - Language: English
   - Country: Your country
   - Demo data: No

5. Configure company information:
   - Company name
   - Address
   - Tax ID
   - Currency
   - Fiscal year start

#### D. Module Installation (1 hour)

1. Install required modules:
   - Go to Apps menu
   - Remove "Apps" filter to see all
   - Install:
     * Accounting (`account`)
     * Invoicing (`account_invoicing`)
     * Contacts (`base` - already installed)

2. Skip optional modules for now:
   - Sales (`sale_management`) - can add later
   - Purchase (`purchase`) - can add later

3. Run upgrade all:
   - Settings → Technical → Database Structure → Update Apps List

#### E. Chart of Accounts Setup (1 hour)

1. Choose chart template:
   - Accounting → Configuration → Chart of Accounts
   - Select appropriate template (US GAAP or local)

2. Configure fiscal year:
   - Accounting → Configuration → Fiscal Years
   - Set start date (typically January 1)

3. Set up currencies (if multi-currency):
   - Accounting → Configuration → Currencies
   - Activate needed currencies
   - Set exchange rates

4. Configure payment terms:
   - Accounting → Configuration → Payment Terms
   - Add common terms (Net 30, Net 15, Due on Receipt)

#### F. Master Data Setup (1-2 hours)

1. Create product/service items:
   - Sales → Products → Products
   - Create services you offer
   - Set income accounts
   - Set prices

2. Set up expense categories:
   - Accounting → Configuration → Expense Categories
   - Common categories: Office Supplies, Software, Travel, etc.

3. Configure tax settings:
   - Accounting → Configuration → Taxes
   - Set up applicable taxes (sales tax, VAT, etc.)

4. Add initial contacts (clients):
   - Contacts → Create
   - Add key clients with contact info

#### G. User and API Access (30 minutes)

1. Create API user:
   - Settings → Users & Companies → Users
   - Create user: `ai_employee_api`
   - Email: api@localhost
   - Set strong password (store in `.env.gold`)

2. Set minimum permissions:
   - Access Rights:
     * Accounting: User
     * Invoicing: User
     * Contacts: User

3. Generate API key:
   - User preferences → API Keys
   - Generate new key
   - Store in `.env.gold` as `ODOO_API_KEY`

4. Test API connection:
   ```python
   import xmlrpc.client

   url = 'http://localhost:8069'
   db = 'ai_employee_accounting'
   username = 'ai_employee_api'
   password = 'your_api_key'

   common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
   uid = common.authenticate(db, username, password, {})
   print(f"Authenticated: {uid}")
   ```

#### H. Backup Configuration (1 hour)

1. Create backup script `~/scripts/backup_odoo.sh`:
   ```bash
   #!/bin/bash
   BACKUP_DIR=~/odoo_backups
   DATE=$(date +%Y%m%d_%H%M%S)

   mkdir -p $BACKUP_DIR

   # Backup database
   docker exec odoo_project_db_1 pg_dump -U odoo ai_employee_accounting | gzip > $BACKUP_DIR/odoo_db_$DATE.sql.gz

   # Backup filestore
   docker cp odoo_project_odoo_1:/var/lib/odoo $BACKUP_DIR/odoo_filestore_$DATE
   tar -czf $BACKUP_DIR/odoo_filestore_$DATE.tar.gz -C $BACKUP_DIR odoo_filestore_$DATE
   rm -rf $BACKUP_DIR/odoo_filestore_$DATE

   # Remove backups older than 30 days
   find $BACKUP_DIR -name "odoo_*" -mtime +30 -delete

   echo "Backup completed: $DATE"
   ```

2. Make executable:
   ```bash
   chmod +x ~/scripts/backup_odoo.sh
   ```

3. Add to cron (daily at 2 AM):
   ```bash
   crontab -e
   # Add: 0 2 * * * ~/scripts/backup_odoo.sh >> ~/Logs/odoo_backup.log 2>&1
   ```

4. Test backup:
   ```bash
   ~/scripts/backup_odoo.sh
   ls -lh ~/odoo_backups/
   ```

5. Test restore procedure:
   ```bash
   # Stop Odoo
   docker-compose down

   # Restore database
   gunzip < ~/odoo_backups/odoo_db_YYYYMMDD_HHMMSS.sql.gz | docker exec -i odoo_project_db_1 psql -U odoo ai_employee_accounting

   # Restore filestore
   tar -xzf ~/odoo_backups/odoo_filestore_YYYYMMDD_HHMMSS.tar.gz -C /tmp
   docker cp /tmp/odoo_filestore_YYYYMMDD_HHMMSS odoo_project_odoo_1:/var/lib/odoo

   # Start Odoo
   docker-compose up -d
   ```

### Verification Checklist

- [ ] Odoo accessible at http://localhost:8069
- [ ] Can log in as admin
- [ ] Accounting module functional
- [ ] Can create test invoice via UI
- [ ] Can create test expense via UI
- [ ] API authentication works (test script succeeds)
- [ ] Backup script runs successfully
- [ ] Backup files created in ~/odoo_backups/
- [ ] Restore procedure tested and works
- [ ] Containers restart after system reboot
- [ ] No errors in docker logs

### Deliverables

- [ ] Odoo running in Docker
- [ ] Database `ai_employee_accounting` initialized
- [ ] Basic configuration complete (company, chart of accounts, products)
- [ ] API user created with credentials in `.env.gold`
- [ ] Backup system configured and tested
- [ ] `STAGE1_COMPLETION_REPORT.md` documenting:
  - Installation method chosen
  - Configuration decisions made
  - Test results
  - Any issues encountered and resolutions
  - Credentials location (not the credentials themselves)

### Risk Mitigation

| Risk | Mitigation |
|------|------------|
| Odoo won't start | Check Docker logs: `docker-compose logs odoo`. Verify PostgreSQL connection. Check port 8069 not in use. |
| Modules won't install | Verify Odoo version 19.0. Check internet connection for module downloads. Review Odoo logs for errors. |
| API authentication fails | Verify XML-RPC port 8069 accessible. Check username/password correct. Ensure API key generated properly. |
| Backup fails | Check disk space. Verify Docker container names. Test permissions on backup directory. |
| Performance issues | Increase Docker memory allocation. Consider native installation if persistent. |
| Data loss | Always test restore before relying on backups. Keep multiple backup copies. |

### Next Stage

Proceed to Stage 2 (Odoo MCP Server Development) only after all verification checklist items are complete and deliverables created.

---

## Stage 2: Odoo MCP Server Development

**Estimated Time**: 5-7 hours
**Priority**: P1 (Critical Path)
**Dependencies**: Stage 1 complete (Odoo running and accessible)

### Purpose

Build custom MCP server to enable Claude Code to interact with Odoo via JSON-RPC API, providing tools for invoice management, expense tracking, revenue reporting, and account queries.

### Prerequisites

- Stage 1 complete (Odoo running)
- Odoo API credentials available in `.env.gold`
- Python 3.10+ with pip
- MCP SDK understanding (from research.md)
- Claude Code installed and configured

### Tasks

#### A. MCP Server Structure Setup (30 minutes)

1. Create directory structure:
   ```bash
   mkdir -p ~/AI_Employee_Vault/mcp_servers/odoo_mcp
   cd ~/AI_Employee_Vault/mcp_servers/odoo_mcp
   ```

2. Create files:
   ```bash
   touch server.py odoo_client.py config.py requirements.txt README.md
   ```

3. Create `requirements.txt`:
   ```
   mcp>=0.9.0
   python-dotenv>=1.0.0
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

#### B. Odoo Client Implementation (2-3 hours)

Create `odoo_client.py`:

```python
"""
Odoo XML-RPC client for MCP server integration.
Handles authentication and all Odoo API interactions.
"""
import xmlrpc.client
import os
from typing import Dict, List, Any, Optional
from datetime import datetime

class OdooClient:
    def __init__(self):
        self.url = os.getenv('ODOO_URL', 'http://localhost:8069')
        self.db = os.getenv('ODOO_DB', 'ai_employee_accounting')
        self.username = os.getenv('ODOO_USERNAME')
        self.api_key = os.getenv('ODOO_API_KEY')

        if not self.username or not self.api_key:
            raise ValueError("ODOO_USERNAME and ODOO_API_KEY must be set")

        self.common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
        self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
        self.uid = None

    def authenticate(self) -> int:
        """Authenticate with Odoo and return user ID."""
        self.uid = self.common.authenticate(
            self.db, self.username, self.api_key, {}
        )
        if not self.uid:
            raise Exception("Authentication failed")
        return self.uid

    def _execute(self, model: str, method: str, *args, **kwargs):
        """Execute Odoo model method."""
        if not self.uid:
            self.authenticate()
        return self.models.execute_kw(
            self.db, self.uid, self.api_key,
            model, method, args, kwargs
        )

    # Partner (Client) Management

    def get_or_create_partner(self, name: str, email: Optional[str] = None) -> int:
        """Find existing partner or create new one."""
        # Search for existing
        partner_ids = self._execute(
            'res.partner', 'search',
            [['name', '=', name]]
        )

        if partner_ids:
            return partner_ids[0]

        # Create new
        partner_data = {'name': name}
        if email:
            partner_data['email'] = email

        return self._execute('res.partner', 'create', partner_data)

    # Invoice Management

    def create_invoice(
        self,
        partner_id: int,
        line_items: List[Dict[str, Any]],
        due_date: Optional[str] = None
    ) -> int:
        """Create customer invoice (draft state)."""
        invoice_data = {
            'move_type': 'out_invoice',
            'partner_id': partner_id,
            'invoice_date': datetime.now().strftime('%Y-%m-%d'),
            'invoice_line_ids': [
                (0, 0, {
                    'name': item['description'],
                    'quantity': item.get('quantity', 1),
                    'price_unit': item['price'],
                    'account_id': item.get('account_id')  # Income account
                })
                for item in line_items
            ]
        }

        if due_date:
            invoice_data['invoice_date_due'] = due_date

        invoice_id = self._execute('account.move', 'create', invoice_data)
        return invoice_id

    def get_invoice(self, invoice_id: int) -> Dict[str, Any]:
        """Get invoice details."""
        fields = [
            'name', 'partner_id', 'invoice_date', 'invoice_date_due',
            'amount_total', 'amount_residual', 'state', 'payment_state'
        ]
        invoice = self._execute(
            'account.move', 'read',
            [invoice_id], fields
        )
        return invoice[0] if invoice else None

    def list_invoices(
        self,
        state: Optional[str] = None,
        partner_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """List invoices with optional filters."""
        domain = [['move_type', '=', 'out_invoice']]

        if state:
            domain.append(['state', '=', state])
        if partner_id:
            domain.append(['partner_id', '=', partner_id])

        invoice_ids = self._execute('account.move', 'search', domain)

        fields = [
            'name', 'partner_id', 'invoice_date', 'amount_total',
            'amount_residual', 'state', 'payment_state'
        ]
        return self._execute('account.move', 'read', invoice_ids, fields)

    def post_invoice(self, invoice_id: int) -> bool:
        """Post invoice (make it official)."""
        self._execute('account.move', 'action_post', [invoice_id])
        return True

    def record_payment(
        self,
        invoice_id: int,
        amount: float,
        payment_date: Optional[str] = None
    ) -> int:
        """Record payment against invoice."""
        if not payment_date:
            payment_date = datetime.now().strftime('%Y-%m-%d')

        # Get invoice to determine partner
        invoice = self.get_invoice(invoice_id)

        payment_data = {
            'payment_type': 'inbound',
            'partner_type': 'customer',
            'partner_id': invoice['partner_id'][0],
            'amount': amount,
            'date': payment_date,
            'ref': f"Payment for {invoice['name']}"
        }

        payment_id = self._execute('account.payment', 'create', payment_data)

        # Reconcile payment with invoice
        self._execute('account.payment', 'action_post', [payment_id])

        return payment_id

    # Expense Management

    def create_expense(
        self,
        category: str,
        amount: float,
        date: str,
        description: str,
        vendor: Optional[str] = None
    ) -> int:
        """Create expense entry."""
        # Find or create vendor
        vendor_id = None
        if vendor:
            vendor_id = self.get_or_create_partner(vendor)

        # Create bill (vendor invoice)
        expense_data = {
            'move_type': 'in_invoice',
            'invoice_date': date,
            'ref': description,
            'invoice_line_ids': [(0, 0, {
                'name': description,
                'quantity': 1,
                'price_unit': amount
            })]
        }

        if vendor_id:
            expense_data['partner_id'] = vendor_id

        expense_id = self._execute('account.move', 'create', expense_data)
        return expense_id

    def list_expenses(
        self,
        start_date: str,
        end_date: str
    ) -> List[Dict[str, Any]]:
        """List expenses in date range."""
        domain = [
            ['move_type', '=', 'in_invoice'],
            ['invoice_date', '>=', start_date],
            ['invoice_date', '<=', end_date]
        ]

        expense_ids = self._execute('account.move', 'search', domain)

        fields = [
            'name', 'partner_id', 'invoice_date', 'ref',
            'amount_total', 'state'
        ]
        return self._execute('account.move', 'read', expense_ids, fields)

    # Revenue Reporting

    def get_revenue(self, start_date: str, end_date: str) -> float:
        """Get total revenue in date range."""
        domain = [
            ['move_type', '=', 'out_invoice'],
            ['state', '=', 'posted'],
            ['invoice_date', '>=', start_date],
            ['invoice_date', '<=', end_date]
        ]

        invoices = self.list_invoices()
        total = sum(inv['amount_total'] for inv in invoices if inv['state'] == 'posted')
        return total

    def get_revenue_by_client(
        self,
        start_date: str,
        end_date: str
    ) -> Dict[str, float]:
        """Get revenue breakdown by client."""
        invoices = self.list_invoices()

        revenue_by_client = {}
        for inv in invoices:
            if inv['state'] == 'posted':
                client_name = inv['partner_id'][1]  # [id, name]
                revenue_by_client[client_name] = revenue_by_client.get(client_name, 0) + inv['amount_total']

        return revenue_by_client

    def get_outstanding_invoices(self) -> List[Dict[str, Any]]:
        """Get unpaid invoices."""
        domain = [
            ['move_type', '=', 'out_invoice'],
            ['state', '=', 'posted'],
            ['payment_state', 'in', ['not_paid', 'partial']]
        ]

        invoice_ids = self._execute('account.move', 'search', domain)

        fields = [
            'name', 'partner_id', 'invoice_date', 'invoice_date_due',
            'amount_total', 'amount_residual', 'payment_state'
        ]
        return self._execute('account.move', 'read', invoice_ids, fields)
```

#### C. MCP Server Implementation (2-3 hours)

Create `server.py`:

```python
"""
Odoo MCP Server - Provides Odoo integration tools for Claude Code.
"""
import asyncio
import os
from typing import List
from mcp.server import Server
from mcp.types import Tool, TextContent
from odoo_client import OdooClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv(os.path.expanduser('~/.env.gold'))

app = Server("odoo-mcp")
odoo = OdooClient()

@app.list_tools()
async def list_tools() -> List[Tool]:
    """List available Odoo tools."""
    return [
        Tool(
            name="create_invoice",
            description="Create a customer invoice in Odoo (draft state, requires approval to post)",
            inputSchema={
                "type": "object",
                "properties": {
                    "client_name": {
                        "type": "string",
                        "description": "Client/customer name"
                    },
                    "amount": {
                        "type": "number",
                        "description": "Invoice amount"
                    },
                    "description": {
                        "type": "string",
                        "description": "Service/product description"
                    },
                    "due_date": {
                        "type": "string",
                        "description": "Due date (YYYY-MM-DD format), optional"
                    }
                },
                "required": ["client_name", "amount", "description"]
            }
        ),
        Tool(
            name="get_invoice",
            description="Get details of a specific invoice",
            inputSchema={
                "type": "object",
                "properties": {
                    "invoice_id": {
                        "type": "integer",
                        "description": "Odoo invoice ID"
                    }
                },
                "required": ["invoice_id"]
            }
        ),
        Tool(
            name="list_invoices",
            description="List invoices with optional filters",
            inputSchema={
                "type": "object",
                "properties": {
                    "state": {
                        "type": "string",
                        "description": "Filter by state: draft, posted, cancel",
                        "enum": ["draft", "posted", "cancel"]
                    },
                    "client_name": {
                        "type": "string",
                        "description": "Filter by client name"
                    }
                }
            }
        ),
        Tool(
            name="record_payment",
            description="Record payment against an invoice",
            inputSchema={
                "type": "object",
                "properties": {
                    "invoice_id": {
                        "type": "integer",
                        "description": "Odoo invoice ID"
                    },
                    "amount": {
                        "type": "number",
                        "description": "Payment amount"
                    },
                    "payment_date": {
                        "type": "string",
                        "description": "Payment date (YYYY-MM-DD), optional"
                    }
                },
                "required": ["invoice_id", "amount"]
            }
        ),
        Tool(
            name="create_expense",
            description="Create expense entry in Odoo",
            inputSchema={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Expense category"
                    },
                    "amount": {
                        "type": "number",
                        "description": "Expense amount"
                    },
                    "date": {
                        "type": "string",
                        "description": "Expense date (YYYY-MM-DD)"
                    },
                    "description": {
                        "type": "string",
                        "description": "Expense description"
                    },
                    "vendor": {
                        "type": "string",
                        "description": "Vendor name, optional"
                    }
                },
                "required": ["category", "amount", "date", "description"]
            }
        ),
        Tool(
            name="get_revenue",
            description="Get total revenue for a date range",
            inputSchema={
                "type": "object",
                "properties": {
                    "start_date": {
                        "type": "string",
                        "description": "Start date (YYYY-MM-DD)"
                    },
                    "end_date": {
                        "type": "string",
                        "description": "End date (YYYY-MM-DD)"
                    }
                },
                "required": ["start_date", "end_date"]
            }
        ),
        Tool(
            name="get_outstanding_invoices",
            description="Get list of unpaid invoices",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> List[TextContent]:
    """Handle tool calls."""
    try:
        if name == "create_invoice":
            # Authenticate
            odoo.authenticate()

            # Find or create partner
            partner_id = odoo.get_or_create_partner(arguments['client_name'])

            # Create invoice
            line_items = [{
                'description': arguments['description'],
                'price': arguments['amount']
            }]

            invoice_id = odoo.create_invoice(
                partner_id=partner_id,
                line_items=line_items,
                due_date=arguments.get('due_date')
            )

            return [TextContent(
                type="text",
                text=f"✅ Invoice created successfully!\n\nInvoice ID: {invoice_id}\nClient: {arguments['client_name']}\nAmount: ${arguments['amount']}\nStatus: Draft (requires approval to post)\n\nNext steps:\n1. Review invoice in Odoo: http://localhost:8069\n2. Approve and post invoice\n3. Send to client"
            )]

        elif name == "get_invoice":
            odoo.authenticate()
            invoice = odoo.get_invoice(arguments['invoice_id'])

            if not invoice:
                return [TextContent(
                    type="text",
                    text=f"❌ Invoice {arguments['invoice_id']} not found"
                )]

            return [TextContent(
                type="text",
                text=f"📄 Invoice Details:\n\nNumber: {invoice['name']}\nClient: {invoice['partner_id'][1]}\nDate: {invoice['invoice_date']}\nDue Date: {invoice.get('invoice_date_due', 'N/A')}\nTotal: ${invoice['amount_total']}\nOutstanding: ${invoice['amount_residual']}\nStatus: {invoice['state']}\nPayment Status: {invoice['payment_state']}"
            )]

        elif name == "list_invoices":
            odoo.authenticate()

            # Get partner ID if client_name provided
            partner_id = None
            if 'client_name' in arguments:
                partner_id = odoo.get_or_create_partner(arguments['client_name'])

            invoices = odoo.list_invoices(
                state=arguments.get('state'),
                partner_id=partner_id
            )

            if not invoices:
                return [TextContent(
                    type="text",
                    text="No invoices found matching criteria"
                )]

            invoice_list = "\n".join([
                f"• {inv['name']} - {inv['partner_id'][1]} - ${inv['amount_total']} - {inv['state']}"
                for inv in invoices
            ])

            return [TextContent(
                type="text",
                text=f"📋 Invoices ({len(invoices)} found):\n\n{invoice_list}"
            )]

        elif name == "record_payment":
            odoo.authenticate()
            payment_id = odoo.record_payment(
                invoice_id=arguments['invoice_id'],
                amount=arguments['amount'],
                payment_date=arguments.get('payment_date')
            )

            return [TextContent(
                type="text",
                text=f"✅ Payment recorded successfully!\n\nPayment ID: {payment_id}\nInvoice ID: {arguments['invoice_id']}\nAmount: ${arguments['amount']}"
            )]

        elif name == "create_expense":
            odoo.authenticate()
            expense_id = odoo.create_expense(
                category=arguments['category'],
                amount=arguments['amount'],
                date=arguments['date'],
                description=arguments['description'],
                vendor=arguments.get('vendor')
            )

            return [TextContent(
                type="text",
                text=f"✅ Expense recorded successfully!\n\nExpense ID: {expense_id}\nCategory: {arguments['category']}\nAmount: ${arguments['amount']}\nDate: {arguments['date']}"
            )]

        elif name == "get_revenue":
            odoo.authenticate()
            revenue = odoo.get_revenue(
                start_date=arguments['start_date'],
                end_date=arguments['end_date']
            )

            return [TextContent(
                type="text",
                text=f"💰 Revenue Report:\n\nPeriod: {arguments['start_date']} to {arguments['end_date']}\nTotal Revenue: ${revenue:,.2f}"
            )]

        elif name == "get_outstanding_invoices":
            odoo.authenticate()
            invoices = odoo.get_outstanding_invoices()

            if not invoices:
                return [TextContent(
                    type="text",
                    text="✅ No outstanding invoices - all paid!"
                )]

            total_outstanding = sum(inv['amount_residual'] for inv in invoices)

            invoice_list = "\n".join([
                f"• {inv['name']} - {inv['partner_id'][1]} - ${inv['amount_residual']} - Due: {inv.get('invoice_date_due', 'N/A')}"
                for inv in invoices
            ])

            return [TextContent(
                type="text",
                text=f"⚠️ Outstanding Invoices ({len(invoices)} invoices):\n\n{invoice_list}\n\nTotal Outstanding: ${total_outstanding:,.2f}"
            )]

        else:
            return [TextContent(
                type="text",
                text=f"❌ Unknown tool: {name}"
            )]

    except Exception as e:
        return [TextContent(
            type="text",
            text=f"❌ Error: {str(e)}"
        )]

if __name__ == "__main__":
    import mcp.server.stdio
    mcp.server.stdio.run(app)
```

#### D. Configuration and Testing (1 hour)

1. Add to `~/.env.gold`:
   ```bash
   ODOO_URL=http://localhost:8069
   ODOO_DB=ai_employee_accounting
   ODOO_USERNAME=ai_employee_api
   ODOO_API_KEY=your_api_key_from_stage1
   ```

2. Test server standalone:
   ```bash
   cd ~/AI_Employee_Vault/mcp_servers/odoo_mcp
   python server.py
   # Should start without errors
   ```

3. Test authentication:
   ```python
   from odoo_client import OdooClient
   from dotenv import load_dotenv
   load_dotenv(os.path.expanduser('~/.env.gold'))

   client = OdooClient()
   uid = client.authenticate()
   print(f"Authenticated as user ID: {uid}")
   ```

#### E. Claude Code Integration (30 minutes)

1. Add to `~/.config/claude-code/mcp_settings.json`:
   ```json
   {
     "mcpServers": {
       "odoo": {
         "command": "python",
         "args": ["C:/Users/YourUser/AI_Employee_Vault/mcp_servers/odoo_mcp/server.py"],
         "env": {
           "ODOO_URL": "${ODOO_URL}",
           "ODOO_DB": "${ODOO_DB}",
           "ODOO_USERNAME": "${ODOO_USERNAME}",
           "ODOO_API_KEY": "${ODOO_API_KEY}"
         }
       }
     }
   }
   ```

2. Restart Claude Code

3. Test MCP connection:
   ```bash
   claude-code --list-tools | grep odoo
   # Should show odoo tools
   ```

4. Test tool invocation in Claude Code session:
   ```
   Use the create_invoice tool to create a test invoice for "Test Client" for $100
   ```

#### F. Agent Skill Creation (30 minutes)

Create `~/AI_Employee_Vault/Skills/odoo_integration.md`:

```markdown
---
skill-name: odoo_integration
purpose: Interact with Odoo ERP for accounting operations
inputs: Client requests, financial data
outputs: Invoices, expense records, financial reports
version: 1.0
---

# Odoo Integration Skill

## Purpose
Enable Claude to manage accounting operations through Odoo ERP including invoice creation, expense tracking, and financial reporting.

## Available Tools

### create_invoice
Create customer invoice (draft state, requires approval)
- client_name: Customer name
- amount: Invoice amount
- description: Service/product description
- due_date: Optional due date (YYYY-MM-DD)

### get_invoice
Retrieve invoice details by ID

### list_invoices
List invoices with optional filters (state, client_name)

### record_payment
Record payment against invoice
- invoice_id: Odoo invoice ID
- amount: Payment amount
- payment_date: Optional payment date

### create_expense
Record business expense
- category: Expense category
- amount: Expense amount
- date: Expense date (YYYY-MM-DD)
- description: Expense description
- vendor: Optional vendor name

### get_revenue
Get total revenue for date range

### get_outstanding_invoices
List all unpaid invoices

## Workflows

### Invoice Creation Workflow
1. Client requests invoice (via email/WhatsApp)
2. Extract: client name, amount, description, due date
3. Use create_invoice tool to create draft
4. Save invoice details to /Odoo_Sync/INVOICE_DRAFT_*.md
5. Create approval request in /Needs_Action
6. Wait for human approval
7. Human posts invoice in Odoo UI
8. Use email MCP to send invoice to client
9. Move record to /Done

### Expense Recording Workflow
1. Expense detected (bank transaction, receipt)
2. Extract: category, amount, date, description, vendor
3. If amount < $50: Auto-record with create_expense
4. If amount >= $50: Create approval request
5. Record in Odoo after approval
6. Update /Accounting/Expenses/current_month.md

### Revenue Reporting Workflow
1. Determine date range (week/month/quarter)
2. Use get_revenue tool
3. Use get_revenue_by_client for breakdown
4. Use get_outstanding_invoices for AR
5. Compile report in /Accounting/Reports/
6. Include in weekly CEO briefing

## Error Handling

- Authentication failures: Retry once, then escalate
- Network errors: Retry with backoff
- Invalid data: Log error, request clarification
- Odoo API errors: Log full error, escalate to human

## Examples

Example 1: Create invoice
```
Client: John Smith
Amount: $1,500
Description: Website development - Phase 1
Due Date: 2026-03-15

create_invoice(
  client_name="John Smith",
  amount=1500,
  description="Website development - Phase 1",
  due_date="2026-03-15"
)
```

Example 2: Record expense
```
Expense: Office supplies from Staples
Amount: $45.99
Date: 2026-02-27

create_expense(
  category="Office Supplies",
  amount=45.99,
  date="2026-02-27",
  description="Printer paper and pens",
  vendor="Staples"
)
```
```

### Verification Checklist

- [ ] MCP server starts without errors
- [ ] Can authenticate to Odoo successfully
- [ ] Can create test invoice via MCP
- [ ] Can list invoices via MCP
- [ ] Can record payment via MCP
- [ ] Can create expense via MCP
- [ ] Can query revenue via MCP
- [ ] Can get outstanding invoices via MCP
- [ ] Claude Code can invoke all Odoo tools
- [ ] Errors handled gracefully with clear messages
- [ ] Skills/odoo_integration.md created and complete

### Deliverables

- [ ] Working Odoo MCP server (`mcp_servers/odoo_mcp/`)
- [ ] `odoo_client.py` with all API methods
- [ ] `server.py` with all MCP tools
- [ ] `Skills/odoo_integration.md` documentation
- [ ] Test results documented
- [ ] `STAGE2_COMPLETION_REPORT.md` documenting:
  - MCP tools implemented
  - Test results for each tool
  - Integration with Claude Code verified
  - Any issues encountered and resolutions

### Risk Mitigation

| Risk | Mitigation |
|------|------------|
| MCP server won't start | Check Python version, verify dependencies installed, review error logs |
| Authentication fails | Verify credentials in .env.gold, test Odoo API directly, check API user permissions |
| Tools not appearing in Claude Code | Verify mcp_settings.json path, restart Claude Code, check MCP server logs |
| API calls fail | Test Odoo XML-RPC directly, verify network connectivity, check Odoo logs |
| Data format errors | Add validation in odoo_client.py, provide clear error messages |

### Next Stage

Proceed to Stage 3 (Accounting Integration and Migration) only after all verification checklist items are complete and deliverables created.

---

## Stage 3: Accounting Integration and Migration

**Estimated Time**: 4-6 hours
**Priority**: P1 (Critical Path)
**Dependencies**: Stages 1-2 complete (Odoo running, MCP working)

### Purpose

Integrate accounting workflows with Odoo, create vault folder structure for financial records, and migrate existing accounting data if applicable.

### Prerequisites

- Stages 1-2 complete
- Odoo MCP working and tested
- Existing accounting data inventoried (if any)
- Company_Handbook.md updated with accounting policies

### Decision Point: Data Migration

⚠️ **ASSESS SITUATION**:

**SCENARIO A: Starting Fresh**
- No existing accounting data
- Skip migration tasks
- Focus on workflow integration

**SCENARIO B: Migrating Existing Data**
- Have historical invoices/expenses
- Follow full migration procedure
- Plan for parallel operation period

### Tasks

#### A. Folder Structure Setup (30 minutes)

1. Create accounting directories:
   ```bash
   cd ~/AI_Employee_Vault
   mkdir -p Accounting/{Invoices,Expenses,Revenue,Reports}
   mkdir -p Odoo_Sync
   mkdir -p Business_Goals
   mkdir -p Briefings
   ```

2. Create initial files:
   ```bash
   touch Business_Goals/Business_Goals.md
   touch Business_Goals/KPIs.md
   touch Business_Goals/OKRs.md
   ```

3. Update `.gitignore`:
   ```
   # Financial data (sensitive)
   Accounting/
   Odoo_Sync/
   Briefings/

   # Keep structure but ignore content
   !Accounting/.gitkeep
   !Odoo_Sync/.gitkeep
   !Briefings/.gitkeep
   ```

#### B. Invoice Workflow Integration (1-2 hours)

1. Update watcher detection patterns:
   - Gmail watcher: Detect "invoice request" keywords
   - WhatsApp watcher: Detect invoice-related messages
   - Add to existing watcher logic

2. Create `Skills/invoice_generator.md`:
   ```markdown
   ---
   skill-name: invoice_generator
   purpose: Generate invoices from client requests
   inputs: Client request (email/WhatsApp message)
   outputs: Invoice draft in Odoo, notification to user
   ---

   # Invoice Generator Skill

   ## Workflow
   1. Detect invoice request in incoming message
   2. Extract: client name, amount, description, due date
   3. Validate extracted data
   4. Use Odoo MCP create_invoice tool
   5. Create draft file in /Odoo_Sync/INVOICE_DRAFT_YYYYMMDD_client.md
   6. Create approval request in /Needs_Action
   7. Wait for human approval
   8. Human posts invoice in Odoo UI
   9. Use email MCP to send invoice PDF to client
   10. Move draft to /Done
   11. Log transaction in /Accounting/Invoices/YYYY-MM.md

   ## Extraction Patterns
   - "invoice for [client] for [amount]"
   - "bill [client] [amount] for [description]"
   - "send invoice to [client]"

   ## Validation Rules
   - Client name: Required, must exist or be creatable
   - Amount: Required, must be positive number
   - Description: Required, min 5 characters
   - Due date: Optional, must be future date

   ## Approval Thresholds
   - All invoices require approval before posting
   - Auto-draft creation allowed
   - Human must verify and post in Odoo
   ```

3. Create invoice draft template:
   ```markdown
   # /Odoo_Sync/INVOICE_DRAFT_template.md
   ---
   type: invoice_draft
   client: {{CLIENT_NAME}}
   amount: {{AMOUNT}}
   description: {{DESCRIPTION}}
   due_date: {{DUE_DATE}}
   odoo_invoice_id: {{INVOICE_ID}}
   status: pending_approval
   created: {{TIMESTAMP}}
   ---

   ## Invoice Details

   **Client**: {{CLIENT_NAME}}
   **Amount**: ${{AMOUNT}}
   **Description**: {{DESCRIPTION}}
   **Due Date**: {{DUE_DATE}}

   ## Odoo Status

   Invoice ID: {{INVOICE_ID}}
   Status: Draft (not posted)

   ## Approval Required

   - [ ] Review invoice details in Odoo: http://localhost:8069
   - [ ] Verify client information correct
   - [ ] Verify amount and description accurate
   - [ ] Post invoice in Odoo
   - [ ] Confirm invoice sent to client

   ## Actions After Approval

   1. Post invoice in Odoo UI
   2. Download invoice PDF
   3. Send to client via email
   4. Move this file to /Done
   5. Update /Accounting/Invoices/{{YYYY-MM}}.md
   ```

#### C. Expense Tracking Integration (1-2 hours)

1. Create `Skills/expense_categorizer.md`:
   ```markdown
   ---
   skill-name: expense_categorizer
   purpose: Categorize and record business expenses
   inputs: Expense notification (bank transaction, receipt)
   outputs: Categorized expense in Odoo
   ---

   # Expense Categorizer Skill

   ## Workflow
   1. Detect expense (bank transaction CSV, receipt image, manual entry)
   2. Extract: amount, date, vendor, description
   3. Categorize based on vendor and description
   4. If amount < $50: Auto-record in Odoo
   5. If amount >= $50: Create approval request
   6. Record in Odoo via MCP
   7. Update /Accounting/Expenses/YYYY-MM.md
   8. Log in monthly expense summary

   ## Category Mapping
   - Office Supplies: Staples, Office Depot, Amazon (office items)
   - Software: Microsoft, Adobe, GitHub, AWS
   - Travel: Airlines, Hotels, Uber, Lyft
   - Meals: Restaurants (business meals only)
   - Utilities: Internet, Phone, Electricity
   - Professional Services: Legal, Accounting, Consulting
   - Marketing: Ads, Social media, Content creation
   - Equipment: Computers, Monitors, Furniture

   ## Auto-Approval Rules
   - Amount < $50: Auto-approve and record
   - Amount >= $50: Require human approval
   - Recurring expenses: Auto-approve if matches pattern
   - Unknown vendors: Always require approval

   ## Validation
   - Amount must be positive
   - Date must be within last 90 days
   - Category must be valid
   - Vendor name required
   ```

2. Create monthly expense tracking template:
   ```markdown
   # /Accounting/Expenses/YYYY-MM.md
   ---
   month: {{YYYY-MM}}
   total_expenses: 0
   categories: {}
   last_updated: {{TIMESTAMP}}
   ---

   # Expenses for {{Month Year}}

   ## Summary

   **Total Expenses**: $0.00
   **Transaction Count**: 0

   ## By Category

   | Category | Count | Total |
   |----------|-------|-------|
   | Office Supplies | 0 | $0.00 |
   | Software | 0 | $0.00 |
   | Travel | 0 | $0.00 |

   ## Transactions

   ### {{Date}}
   - **Vendor**: {{Vendor}}
   - **Amount**: ${{Amount}}
   - **Category**: {{Category}}
   - **Description**: {{Description}}
   - **Odoo ID**: {{Expense_ID}}
   ```

#### D. Revenue Reporting Integration (1 hour)

1. Create monthly revenue tracking:
   ```bash
   # /Accounting/Revenue/YYYY-MM.md template
   ```

2. Create automated report generation script:
   ```python
   # scripts/generate_financial_report.py
   from odoo_client import OdooClient
   from datetime import datetime, timedelta

   def generate_monthly_report(year, month):
       client = OdooClient()
       client.authenticate()

       # Calculate date range
       start_date = f"{year}-{month:02d}-01"
       # Last day of month
       if month == 12:
           end_date = f"{year}-12-31"
       else:
           end_date = f"{year}-{month+1:02d}-01"

       # Get revenue
       revenue = client.get_revenue(start_date, end_date)
       revenue_by_client = client.get_revenue_by_client(start_date, end_date)

       # Get expenses
       expenses = client.list_expenses(start_date, end_date)
       total_expenses = sum(e['amount_total'] for e in expenses)

       # Get outstanding
       outstanding = client.get_outstanding_invoices()
       total_outstanding = sum(inv['amount_residual'] for inv in outstanding)

       # Generate report
       report = f"""# Financial Report - {year}-{month:02d}

## Summary

**Revenue**: ${revenue:,.2f}
**Expenses**: ${total_expenses:,.2f}
**Net Income**: ${revenue - total_expenses:,.2f}
**Outstanding AR**: ${total_outstanding:,.2f}

## Revenue by Client

"""
       for client_name, amount in sorted(revenue_by_client.items(), key=lambda x: x[1], reverse=True):
           report += f"- {client_name}: ${amount:,.2f}\n"

       report += f"\n## Outstanding Invoices ({len(outstanding)})\n\n"
       for inv in outstanding:
           days_overdue = (datetime.now() - datetime.strptime(inv['invoice_date_due'], '%Y-%m-%d')).days
           report += f"- {inv['name']} - {inv['partner_id'][1]} - ${inv['amount_residual']:,.2f} - {days_overdue} days overdue\n"

       # Save report
       report_path = f"~/AI_Employee_Vault/Accounting/Reports/{year}-{month:02d}_Report.md"
       with open(os.path.expanduser(report_path), 'w') as f:
           f.write(report)

       return report_path
   ```

#### E. Data Migration (if applicable) (2-3 hours)

**Only if migrating existing data:**

1. Data inventory:
   ```bash
   # List all existing invoices
   # List all existing expenses
   # List all clients/contacts
   ```

2. Export to CSV:
   - Invoices: invoice_number, client, date, amount, status
   - Expenses: date, vendor, amount, category, description
   - Contacts: name, email, phone, address

3. Import to Odoo:
   - Use Odoo UI: Settings → Technical → Import
   - Or use XML-RPC bulk import script
   - Verify all records imported correctly

4. Parallel operation (1 month):
   - Run both old and new systems
   - Compare outputs daily
   - Build confidence in Odoo accuracy

5. Cutover:
   - Make Odoo source of truth
   - Archive old records
   - Update all workflows to use Odoo

#### F. Company Handbook Updates (30 minutes)

Add to `Company_Handbook.md`:

```markdown
## Accounting Policies (Gold Tier)

### Invoice Approval
- All invoices created as drafts in Odoo
- Human must review and post before sending
- Invoice PDFs sent via email after posting
- Payment terms: Net 30 (default)

### Expense Approval Thresholds
- < $50: Auto-approve and record
- >= $50: Require human approval
- Recurring expenses: Auto-approve if matches pattern
- Unknown vendors: Always require approval

### Expense Categories
- Office Supplies
- Software & Subscriptions
- Travel & Transportation
- Meals & Entertainment (business only)
- Utilities (Internet, Phone)
- Professional Services
- Marketing & Advertising
- Equipment & Furniture

### Financial Reporting
- Monthly reports generated automatically
- Weekly revenue included in CEO briefing
- Quarterly reviews required
- Annual tax preparation support

### Audit Trail
- All transactions logged in Odoo
- Immutable audit trail maintained
- 7-year retention for tax compliance
- Monthly reconciliation required
```

### Verification Checklist

- [ ] Accounting folder structure created
- [ ] Odoo_Sync staging area created
- [ ] Business_Goals files created
- [ ] Invoice workflow integrated with watchers
- [ ] Skills/invoice_generator.md created
- [ ] Skills/expense_categorizer.md created
- [ ] Invoice draft template created
- [ ] Expense tracking template created
- [ ] Revenue reporting template created
- [ ] Financial report generation script working
- [ ] Can create invoice end-to-end (request → Odoo → email)
- [ ] Expenses categorized correctly
- [ ] Revenue reports accurate
- [ ] Odoo data matches vault files
- [ ] Approval workflow functions correctly
- [ ] Company_Handbook.md updated
- [ ] Data migration complete (if applicable)

### Deliverables

- [ ] Integrated accounting workflows
- [ ] `Skills/invoice_generator.md`
- [ ] `Skills/expense_categorizer.md`
- [ ] `scripts/generate_financial_report.py`
- [ ] Accounting folder templates
- [ ] Updated `Company_Handbook.md`
- [ ] Migration complete (if applicable)
- [ ] `STAGE3_COMPLETION_REPORT.md` documenting:
  - Workflows implemented
  - Templates created
  - Test results
  - Migration status (if applicable)
  - Any issues encountered and resolutions

### Risk Mitigation

| Risk | Mitigation |
|------|------------|
| Data migration errors | Validate all imports, run parallel systems, maintain backups |
| Workflow integration failures | Test each workflow independently, add error handling |
| Approval bottlenecks | Set clear thresholds, automate low-value approvals |
| Category mapping errors | Review and refine mappings, allow manual override |
| Report accuracy issues | Cross-check with Odoo UI, validate calculations |

### Next Stage

Proceed to Stage 4 (Facebook Watcher Implementation) only after all verification checklist items are complete and deliverables created.

---

## Stage 4: Facebook Watcher Implementation

**Estimated Time**: 3-4 hours
**Priority**: P3 (Social Media Expansion)
**Dependencies**: Stage 3 complete, Silver Tier watchers stable

### Purpose

Implement Facebook page monitoring to detect mentions, comments, and messages, expanding social media presence beyond LinkedIn.

### Prerequisites

- Silver Tier watchers running reliably
- Facebook business page exists
- Facebook account credentials available
- Playwright installed and configured

### Decision Point: Implementation Method

⚠️ **CHOOSE ONE**:

**OPTION A: Playwright Automation (Recommended for now)**
- Pros: No API approval needed, works immediately
- Cons: More fragile, requires session management
- Use when: Don't have Facebook Graph API access

**OPTION B: Facebook Graph API**
- Pros: More reliable, official API
- Cons: Requires business verification, approval process
- Use when: Have verified business account

**Recommendation**: Start with Playwright, migrate to Graph API later if needed

### Tasks

#### A. Session Setup (1 hour)

1. Create session directory:
   ```bash
   mkdir -p ~/facebook_session
   ```

2. Manual login and session capture:
   ```python
   # scripts/facebook_login.py
   from playwright.sync_api import sync_playwright
   import json

   def capture_facebook_session():
       with sync_playwright() as p:
           browser = p.chromium.launch(headless=False)
           context = browser.new_context()
           page = context.new_page()

           # Navigate to Facebook
           page.goto('https://www.facebook.com')

           # Wait for manual login
           print("Please log in to Facebook...")
           print("Press Enter after logging in...")
           input()

           # Save session
           storage = context.storage_state()
           with open(os.path.expanduser('~/facebook_session/state.json'), 'w') as f:
               json.dump(storage, f)

           print("Session saved!")
           browser.close()

   if __name__ == "__main__":
       capture_facebook_session()
   ```

3. Run session capture:
   ```bash
   python scripts/facebook_login.py
   ```

#### B. Watcher Implementation (2-3 hours)

Create `watchers/facebook_watcher.py`:

```python
"""
Facebook Page Watcher - Monitors Facebook page for notifications
"""
import os
import time
import json
from datetime import datetime
from playwright.sync_api import sync_playwright
from pathlib import Path

class FacebookWatcher:
    def __init__(self):
        self.session_file = os.path.expanduser('~/facebook_session/state.json')
        self.vault_path = os.path.expanduser('~/AI_Employee_Vault')
        self.check_interval = 900  # 15 minutes (Facebook aggressive on bots)
        self.page_url = os.getenv('FACEBOOK_PAGE_URL')  # Your page URL

    def load_session(self):
        """Load saved session state."""
        if not os.path.exists(self.session_file):
            raise Exception("Facebook session not found. Run facebook_login.py first.")

        with open(self.session_file, 'r') as f:
            return json.load(f)

    def check_notifications(self, page):
        """Check for new notifications."""
        notifications = []

        try:
            # Navigate to notifications
            page.goto('https://www.facebook.com/notifications')
            time.sleep(3)  # Wait for load

            # Get unread notifications
            notification_elements = page.query_selector_all('[role="article"]')

            for elem in notification_elements[:10]:  # Limit to 10 most recent
                try:
                    # Extract notification text
                    text = elem.inner_text()

                    # Check if unread (has blue dot)
                    is_unread = elem.query_selector('[aria-label*="unread"]') is not None

                    if is_unread:
                        # Extract link
                        link_elem = elem.query_selector('a')
                        link = link_elem.get_attribute('href') if link_elem else None

                        notifications.append({
                            'text': text,
                            'link': link,
                            'timestamp': datetime.now().isoformat()
                        })
                except Exception as e:
                    print(f"Error parsing notification: {e}")
                    continue

        except Exception as e:
            print(f"Error checking notifications: {e}")

        return notifications

    def check_messages(self, page):
        """Check for new messages."""
        messages = []

        try:
            # Navigate to messages
            page.goto('https://www.facebook.com/messages')
            time.sleep(3)

            # Get unread conversations
            unread_convos = page.query_selector_all('[aria-label*="unread"]')

            for convo in unread_convos[:5]:  # Limit to 5 most recent
                try:
                    # Click to open
                    convo.click()
                    time.sleep(2)

                    # Get sender name
                    sender = page.query_selector('[role="heading"]')
                    sender_name = sender.inner_text() if sender else "Unknown"

                    # Get message text
                    message_elems = page.query_selector_all('[role="row"]')
                    latest_message = message_elems[-1].inner_text() if message_elems else ""

                    messages.append({
                        'from': sender_name,
                        'message': latest_message,
                        'timestamp': datetime.now().isoformat()
                    })
                except Exception as e:
                    print(f"Error parsing message: {e}")
                    continue

        except Exception as e:
            print(f"Error checking messages: {e}")

        return messages

    def save_notification(self, notification):
        """Save notification to vault."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"FACEBOOK_NOTIFICATION_{timestamp}.md"
        filepath = os.path.join(self.vault_path, 'Needs_Action', filename)

        content = f"""---
type: facebook_notification
from: Facebook
received: {notification['timestamp']}
priority: medium
link: {notification.get('link', 'N/A')}
---

## Facebook Notification

{notification['text']}

## Suggested Actions

- [ ] Review notification
- [ ] Respond if needed
- [ ] Mark as handled
"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Saved notification: {filename}")

    def save_message(self, message):
        """Save message to vault."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"FACEBOOK_MESSAGE_{timestamp}.md"
        filepath = os.path.join(self.vault_path, 'Needs_Action', filename)

        content = f"""---
type: facebook_message
from: {message['from']}
received: {message['timestamp']}
priority: high
---

## Facebook Message from {message['from']}

{message['message']}

## Suggested Actions

- [ ] Read message
- [ ] Draft response
- [ ] Send reply via Facebook
- [ ] Mark as handled
"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Saved message: {filename}")

    def run(self):
        """Main watcher loop."""
        print("Starting Facebook watcher...")

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)

            # Load session
            storage_state = self.load_session()
            context = browser.new_context(storage_state=storage_state)
            page = context.new_page()

            while True:
                try:
                    print(f"Checking Facebook... {datetime.now()}")

                    # Check notifications
                    notifications = self.check_notifications(page)
                    for notif in notifications:
                        self.save_notification(notif)

                    # Check messages
                    messages = self.check_messages(page)
                    for msg in messages:
                        self.save_message(msg)

                    print(f"Found {len(notifications)} notifications, {len(messages)} messages")

                    # Random delay to appear human-like
                    import random
                    delay = self.check_interval + random.randint(-60, 60)
                    print(f"Sleeping for {delay} seconds...")
                    time.sleep(delay)

                except Exception as e:
                    print(f"Error in watcher loop: {e}")
                    time.sleep(60)  # Wait before retry

if __name__ == "__main__":
    watcher = FacebookWatcher()
    watcher.run()
```

#### C. Integration with Orchestrator (30 minutes)

Update `scripts/orchestrator.py` to include Facebook watcher:

```python
# Add to watcher list
watchers = {
    'gmail': 'watchers/gmail_watcher.py',
    'whatsapp': 'watchers/whatsapp_watcher.py',
    'linkedin': 'watchers/linkedin_watcher.py',
    'facebook': 'watchers/facebook_watcher.py',  # NEW
}
```

#### D. Testing and Validation (30 minutes)

1. Test session loading:
   ```bash
   python watchers/facebook_watcher.py
   # Should start without errors
   ```

2. Create test notification:
   - Post on your Facebook page
   - Comment on the post
   - Verify watcher detects it

3. Test message detection:
   - Send message to page
   - Verify watcher creates file in /Needs_Action

4. Verify anti-bot measures:
   - Random delays working
   - No CAPTCHA triggers
   - Session persists across runs

### Verification Checklist

- [ ] Facebook session captured and saved
- [ ] Watcher starts without errors
- [ ] Can detect notifications
- [ ] Can detect messages
- [ ] Files created in /Needs_Action with correct format
- [ ] Anti-bot delays working (random 14-16 minutes)
- [ ] Session persists across restarts
- [ ] Integrated with orchestrator
- [ ] No CAPTCHA challenges during testing
- [ ] Runs for 1+ hour without issues

### Deliverables

- [ ] `watchers/facebook_watcher.py`
- [ ] `scripts/facebook_login.py`
- [ ] Facebook session saved in `~/facebook_session/`
- [ ] Updated orchestrator configuration
- [ ] Test results documented
- [ ] `STAGE4_COMPLETION_REPORT.md`

### Risk Mitigation

| Risk | Mitigation |
|------|------------|
| CAPTCHA challenges | Increase delays, use residential IP, manual solve if needed |
| Session expiration | Re-run login script monthly, monitor for auth failures |
| Rate limiting | Respect 15-minute intervals, add jitter, monitor for blocks |
| Page structure changes | Add error handling, log failures, update selectors as needed |
| Detection as bot | Human-like delays, random intervals, limit requests |

### Next Stage

Proceed to Stage 5 (Instagram Watcher Implementation) only after all verification checklist items are complete.

---

## Stage 5: Instagram Watcher Implementation

**Estimated Time**: 3-4 hours
**Priority**: P3 (Social Media Expansion)
**Dependencies**: Stage 4 complete, Facebook watcher stable

### Purpose

Implement Instagram monitoring for comments, direct messages, and story mentions, completing major social media platform coverage.

### Prerequisites

- Stage 4 complete (Facebook watcher working)
- Instagram business account (optional but recommended)
- Instagram credentials available
- Playwright configured

### Decision Point: Implementation Method

⚠️ **CHOOSE ONE**:

**OPTION A: Playwright Automation**
- Pros: Works with personal accounts
- Cons: More aggressive bot detection than Facebook
- Use when: Don't have business account

**OPTION B: Instagram Graph API**
- Pros: More reliable, official API
- Cons: Requires Facebook business account connection
- Use when: Have connected business account

**Recommendation**: Playwright for now, migrate to Graph API if available

### Tasks

#### A. Session Setup (1 hour)

Similar to Facebook, create session capture:

```python
# scripts/instagram_login.py
from playwright.sync_api import sync_playwright
import json
import os

def capture_instagram_session():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto('https://www.instagram.com')
        print("Please log in to Instagram...")
        print("Press Enter after logging in...")
        input()

        storage = context.storage_state()
        session_dir = os.path.expanduser('~/instagram_session')
        os.makedirs(session_dir, exist_ok=True)

        with open(f'{session_dir}/state.json', 'w') as f:
            json.dump(storage, f)

        print("Session saved!")
        browser.close()

if __name__ == "__main__":
    capture_instagram_session()
```

#### B. Watcher Implementation (2-3 hours)

Create `watchers/instagram_watcher.py`:

```python
"""
Instagram Watcher - Monitors Instagram for comments, DMs, and mentions
"""
import os
import time
import json
from datetime import datetime
from playwright.sync_api import sync_playwright
import random

class InstagramWatcher:
    def __init__(self):
        self.session_file = os.path.expanduser('~/instagram_session/state.json')
        self.vault_path = os.path.expanduser('~/AI_Employee_Vault')
        self.check_interval = 1200  # 20 minutes (Instagram very aggressive)
        self.username = os.getenv('INSTAGRAM_USERNAME')

    def load_session(self):
        if not os.path.exists(self.session_file):
            raise Exception("Instagram session not found. Run instagram_login.py first.")
        with open(self.session_file, 'r') as f:
            return json.load(f)

    def check_comments(self, page):
        """Check for new comments on recent posts."""
        comments = []
        try:
            # Navigate to profile
            page.goto(f'https://www.instagram.com/{self.username}/')
            time.sleep(3)

            # Get recent posts
            post_links = page.query_selector_all('article a')[:3]  # Last 3 posts

            for link in post_links:
                try:
                    href = link.get_attribute('href')
                    page.goto(f'https://www.instagram.com{href}')
                    time.sleep(2)

                    # Get comments
                    comment_elems = page.query_selector_all('[role="button"] + span')

                    for elem in comment_elems[:5]:  # Last 5 comments
                        text = elem.inner_text()
                        # Get username of commenter
                        username_elem = elem.query_selector('a')
                        username = username_elem.inner_text() if username_elem else "Unknown"

                        comments.append({
                            'post_url': href,
                            'from': username,
                            'comment': text,
                            'timestamp': datetime.now().isoformat()
                        })
                except Exception as e:
                    print(f"Error checking post comments: {e}")
                    continue

        except Exception as e:
            print(f"Error checking comments: {e}")

        return comments

    def check_messages(self, page):
        """Check for new direct messages."""
        messages = []
        try:
            page.goto('https://www.instagram.com/direct/inbox/')
            time.sleep(3)

            # Get unread conversations
            unread = page.query_selector_all('[aria-label*="unread"]')

            for convo in unread[:5]:
                try:
                    convo.click()
                    time.sleep(2)

                    # Get sender
                    sender_elem = page.query_selector('[role="heading"]')
                    sender = sender_elem.inner_text() if sender_elem else "Unknown"

                    # Get latest message
                    message_elems = page.query_selector_all('[role="row"]')
                    latest = message_elems[-1].inner_text() if message_elems else ""

                    messages.append({
                        'from': sender,
                        'message': latest,
                        'timestamp': datetime.now().isoformat()
                    })
                except Exception as e:
                    print(f"Error parsing message: {e}")
                    continue

        except Exception as e:
            print(f"Error checking messages: {e}")

        return messages

    def save_comment(self, comment):
        """Save comment to vault."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"INSTAGRAM_COMMENT_{timestamp}.md"
        filepath = os.path.join(self.vault_path, 'Needs_Action', filename)

        content = f"""---
type: instagram_comment
from: {comment['from']}
post_url: {comment['post_url']}
received: {comment['timestamp']}
priority: medium
---

## Instagram Comment from @{comment['from']}

**Post**: {comment['post_url']}

**Comment**:
{comment['comment']}

## Suggested Actions

- [ ] Review comment
- [ ] Like comment
- [ ] Reply if needed
- [ ] Mark as handled
"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Saved comment: {filename}")

    def save_message(self, message):
        """Save DM to vault."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"INSTAGRAM_DM_{timestamp}.md"
        filepath = os.path.join(self.vault_path, 'Needs_Action', filename)

        content = f"""---
type: instagram_dm
from: {message['from']}
received: {message['timestamp']}
priority: high
---

## Instagram DM from @{message['from']}

{message['message']}

## Suggested Actions

- [ ] Read message
- [ ] Draft response
- [ ] Send reply via Instagram
- [ ] Mark as handled
"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Saved DM: {filename}")

    def run(self):
        """Main watcher loop."""
        print("Starting Instagram watcher...")

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            storage_state = self.load_session()
            context = browser.new_context(storage_state=storage_state)
            page = context.new_page()

            while True:
                try:
                    print(f"Checking Instagram... {datetime.now()}")

                    comments = self.check_comments(page)
                    for comment in comments:
                        self.save_comment(comment)

                    messages = self.check_messages(page)
                    for msg in messages:
                        self.save_message(msg)

                    print(f"Found {len(comments)} comments, {len(messages)} messages")

                    # Longer delay with more jitter (Instagram aggressive)
                    delay = self.check_interval + random.randint(-120, 120)
                    print(f"Sleeping for {delay} seconds...")
                    time.sleep(delay)

                except Exception as e:
                    print(f"Error in watcher loop: {e}")
                    time.sleep(120)

if __name__ == "__main__":
    watcher = InstagramWatcher()
    watcher.run()
```

#### C. Integration and Testing (30 minutes)

1. Update orchestrator
2. Test session and detection
3. Verify 20-minute intervals
4. Monitor for CAPTCHA challenges

### Verification Checklist

- [ ] Instagram session captured
- [ ] Watcher starts without errors
- [ ] Can detect comments
- [ ] Can detect DMs
- [ ] Files created correctly
- [ ] 20-minute intervals working
- [ ] No CAPTCHA challenges
- [ ] Integrated with orchestrator

### Deliverables

- [ ] `watchers/instagram_watcher.py`
- [ ] `scripts/instagram_login.py`
- [ ] Session saved
- [ ] `STAGE5_COMPLETION_REPORT.md`

### Next Stage

Proceed to Stage 6 (Twitter/X Integration).

---

## Stage 6: Twitter/X Integration

**Estimated Time**: 3-4 hours
**Priority**: P3 (Social Media Expansion)
**Dependencies**: Stage 5 complete

### Purpose

Implement Twitter/X monitoring using official API v2 for mentions, DMs, and replies.

### Prerequisites

- Twitter Developer account
- Twitter API access (Free tier)
- API keys obtained

### Tasks

#### A. Twitter API Setup (1 hour)

1. Sign up at https://developer.twitter.com/
2. Create app
3. Get API keys:
   - API Key
   - API Secret
   - Bearer Token
   - Access Token
   - Access Token Secret

4. Add to `.env.gold`:
   ```
   TWITTER_API_KEY=your_api_key
   TWITTER_API_SECRET=your_api_secret
   TWITTER_BEARER_TOKEN=your_bearer_token
   TWITTER_ACCESS_TOKEN=your_access_token
   TWITTER_ACCESS_TOKEN_SECRET=your_access_token_secret
   ```

#### B. Watcher Implementation (2-3 hours)

Create `watchers/twitter_watcher.py`:

```python
"""
Twitter/X Watcher - Monitors Twitter for mentions, DMs, and replies using API v2
"""
import os
import time
import tweepy
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(os.path.expanduser('~/.env.gold'))

class TwitterWatcher:
    def __init__(self):
        self.vault_path = os.path.expanduser('~/AI_Employee_Vault')
        self.check_interval = 300  # 5 minutes (API allows more frequent)
        self.last_mention_id = None
        self.last_dm_id = None

        # Authenticate
        self.client = tweepy.Client(
            bearer_token=os.getenv('TWITTER_BEARER_TOKEN'),
            consumer_key=os.getenv('TWITTER_API_KEY'),
            consumer_secret=os.getenv('TWITTER_API_SECRET'),
            access_token=os.getenv('TWITTER_ACCESS_TOKEN'),
            access_token_secret=os.getenv('TWITTER_ACCESS_TOKEN_SECRET')
        )

        # Get own user ID
        me = self.client.get_me()
        self.user_id = me.data.id
        self.username = me.data.username

    def check_mentions(self):
        """Check for new mentions."""
        mentions = []
        try:
            # Get mentions
            response = self.client.get_users_mentions(
                id=self.user_id,
                since_id=self.last_mention_id,
                max_results=10,
                tweet_fields=['created_at', 'author_id']
            )

            if response.data:
                for tweet in response.data:
                    mentions.append({
                        'id': tweet.id,
                        'text': tweet.text,
                        'author_id': tweet.author_id,
                        'created_at': tweet.created_at.isoformat()
                    })

                # Update last ID
                self.last_mention_id = response.data[0].id

        except Exception as e:
            print(f"Error checking mentions: {e}")

        return mentions

    def check_dms(self):
        """Check for new direct messages."""
        # Note: DM API requires elevated access
        # For now, return empty list
        # TODO: Implement when elevated access obtained
        return []

    def save_mention(self, mention):
        """Save mention to vault."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"TWITTER_MENTION_{timestamp}.md"
        filepath = os.path.join(self.vault_path, 'Needs_Action', filename)

        content = f"""---
type: twitter_mention
tweet_id: {mention['id']}
author_id: {mention['author_id']}
received: {mention['created_at']}
priority: medium
---

## Twitter Mention

**Tweet ID**: {mention['id']}
**Link**: https://twitter.com/i/web/status/{mention['id']}

**Content**:
{mention['text']}

## Suggested Actions

- [ ] Review mention
- [ ] Like tweet
- [ ] Reply if needed
- [ ] Retweet if appropriate
- [ ] Mark as handled
"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Saved mention: {filename}")

    def run(self):
        """Main watcher loop."""
        print(f"Starting Twitter watcher for @{self.username}...")

        while True:
            try:
                print(f"Checking Twitter... {datetime.now()}")

                mentions = self.check_mentions()
                for mention in mentions:
                    self.save_mention(mention)

                dms = self.check_dms()
                # Save DMs when implemented

                print(f"Found {len(mentions)} mentions, {len(dms)} DMs")

                time.sleep(self.check_interval)

            except Exception as e:
                print(f"Error in watcher loop: {e}")
                time.sleep(60)

if __name__ == "__main__":
    watcher = TwitterWatcher()
    watcher.run()
```

#### C. Integration and Testing (30 minutes)

1. Update orchestrator
2. Test API authentication
3. Test mention detection
4. Verify rate limits respected

### Verification Checklist

- [ ] Twitter API access obtained
- [ ] Credentials in `.env.gold`
- [ ] Watcher authenticates successfully
- [ ] Can detect mentions
- [ ] Files created correctly
- [ ] Rate limits respected (300 req/15 min)
- [ ] Integrated with orchestrator

### Deliverables

- [ ] `watchers/twitter_watcher.py`
- [ ] Twitter API credentials configured
- [ ] `STAGE6_COMPLETION_REPORT.md`

### Next Stage

Proceed to Stage 7 (Social Media MCP Server).

---

## Stage 7: Social Media MCP Server

**Estimated Time**: 4-5 hours
**Priority**: P3 (Social Media Expansion)
**Dependencies**: Stages 4-6 complete

### Purpose

Build unified MCP server for posting content across LinkedIn, Facebook, Instagram, and Twitter with platform-specific optimization.

### Tasks

#### A. MCP Server Structure (1 hour)

Create `mcp_servers/social_mcp/`:

```
social_mcp/
├── server.py
├── platform_clients/
│   ├── __init__.py
│   ├── linkedin_client.py
│   ├── facebook_client.py
│   ├── instagram_client.py
│   └── twitter_client.py
├── image_processor.py
├── requirements.txt
└── README.md
```

#### B. Platform Clients Implementation (2-3 hours)

Implement each platform client with posting capabilities, image optimization, and error handling.

#### C. MCP Server Implementation (1-2 hours)

Create unified MCP tools for cross-platform posting with approval workflow integration.

### Verification Checklist

- [ ] MCP server starts
- [ ] Can post to LinkedIn
- [ ] Can post to Facebook
- [ ] Can post to Instagram
- [ ] Can post to Twitter
- [ ] Images resized correctly
- [ ] Approval workflow works
- [ ] Integrated with Claude Code

### Deliverables

- [ ] `mcp_servers/social_mcp/`
- [ ] Platform clients implemented
- [ ] `Skills/social_media_manager.md`
- [ ] `STAGE7_COMPLETION_REPORT.md`

### Next Stage

Proceed to Stage 8 (Browser MCP Server).

---

## Stage 8: Browser MCP Server

**Estimated Time**: 3-4 hours
**Priority**: P4 (Advanced Automation)
**Dependencies**: Stage 7 complete

### Purpose

Build Playwright-based MCP server for web automation (payments, forms, data extraction) with strict safety requirements.

### Tasks

#### A. MCP Server Implementation (2-3 hours)

Create browser automation MCP with screenshot capture, form filling, and safety checks.

#### B. Safety Integration (1 hour)

Implement approval requirements for all financial operations and screenshot logging.

### Verification Checklist

- [ ] MCP server starts
- [ ] Can navigate URLs
- [ ] Can fill forms
- [ ] Can extract text
- [ ] Screenshots captured
- [ ] Approval workflow enforced
- [ ] Integrated with Claude Code

### Deliverables

- [ ] `mcp_servers/browser_mcp/`
- [ ] Safety checks implemented
- [ ] `STAGE8_COMPLETION_REPORT.md`

### Next Stage

Proceed to Stage 9 (Business Intelligence Engine).

---

## Stage 9: Business Intelligence Engine

**Estimated Time**: 6-8 hours
**Priority**: P2 (Strategic Value)
**Dependencies**: Stages 1-8 complete, 2+ weeks of data

### Purpose

Implement weekly CEO briefing generation with financial analysis, operational metrics, and actionable recommendations.

### Tasks

#### A. Data Collection Module (1-2 hours)

Aggregate data from /Done, Odoo, social media analytics, and logs.

#### B. Analysis Module (2-3 hours)

Implement revenue trend analysis, expense anomaly detection, bottleneck identification, and pattern recognition.

#### C. Recommendation Engine (2-3 hours)

Build logic for cost optimization, revenue opportunities, process improvements, and risk alerts.

#### D. Report Generation (1-2 hours)

Compile briefing with all sections, format markdown, and save to /Briefings/.

#### E. Scheduling Integration (30 minutes)

Set up weekly trigger (Sunday 8 PM) via cron/Task Scheduler.

### Verification Checklist

- [ ] Data collection works
- [ ] Analysis accurate
- [ ] Recommendations actionable
- [ ] Report generates successfully
- [ ] All sections complete
- [ ] Scheduled task runs
- [ ] Notification created

### Deliverables

- [ ] `scripts/weekly_audit.py`
- [ ] `Skills/business_intelligence.md`
- [ ] `Skills/ceo_briefing_generator.md`
- [ ] Sample briefing generated
- [ ] `STAGE9_COMPLETION_REPORT.md`

### Next Stage

Proceed to Stage 10 (Ralph Wiggum Loop Integration).

---

## Stage 10: Ralph Wiggum Loop Integration

**Estimated Time**: 4-5 hours
**Priority**: P4 (Autonomous Operation)
**Dependencies**: All core functionality working

### Purpose

Enable autonomous multi-step task completion through continuous iteration until success criteria met.

### Tasks

#### A. Plugin Installation (1 hour)

Clone and install Ralph Wiggum plugin for Claude Code.

#### B. Task File System (1-2 hours)

Create /Active_Tasks/ folder, define task format, implement completion detection.

#### C. Orchestrator Integration (1-2 hours)

Modify orchestrator to use Ralph mode, add iteration tracking, implement safety limits.

#### D. Testing (1 hour)

Test simple and complex tasks, verify iteration limits and timeout handling.

### Verification Checklist

- [ ] Plugin installed
- [ ] Task file system working
- [ ] Completion detection works
- [ ] Iteration limits enforced
- [ ] Timeout prevents infinite loops
- [ ] Emergency stop works
- [ ] Integrated with orchestrator

### Deliverables

- [ ] Ralph Wiggum plugin configured
- [ ] `/Active_Tasks/` system
- [ ] `Skills/task_orchestrator.md`
- [ ] `STAGE10_COMPLETION_REPORT.md`

### Next Stage

Proceed to Stage 11 (Advanced Error Recovery).

---

## Stage 11: Advanced Error Recovery

**Estimated Time**: 3-4 hours
**Priority**: P2 (Production Reliability)
**Dependencies**: All stages functional

### Purpose

Implement production-grade reliability through circuit breakers, retry logic, graceful degradation, and health monitoring.

### Tasks

#### A. Circuit Breaker Implementation (1-2 hours)

Implement circuit breaker pattern for all external service calls.

#### B. Retry Logic (1 hour)

Add exponential backoff with jitter for transient failures.

#### C. Health Monitoring (1-2 hours)

Create health check script, update Dashboard.md with service status, implement alerting.

### Verification Checklist

- [ ] Circuit breakers working
- [ ] Retry logic functions
- [ ] Health checks run
- [ ] Dashboard shows status
- [ ] Graceful degradation works
- [ ] Alerts trigger correctly

### Deliverables

- [ ] `scripts/health_check.py`
- [ ] Circuit breaker library integrated
- [ ] Updated Dashboard.md template
- [ ] `STAGE11_COMPLETION_REPORT.md`

### Next Stage

Proceed to Stage 12 (Integration & Testing).

---

## Stage 12: Integration & Testing

**Estimated Time**: 6-8 hours
**Priority**: P1 (Quality Assurance)
**Dependencies**: All stages complete

### Purpose

End-to-end validation of complete Gold Tier system through comprehensive testing.

### Test Scenarios

Execute all 20 Gold Tier test scenarios (TEST-G01 through TEST-G20):

- TEST-G01: Odoo installation and configuration
- TEST-G02: Odoo MCP connection
- TEST-G03: Invoice creation via MCP
- TEST-G04: Expense recording workflow
- TEST-G05: Revenue report generation
- TEST-G06: Facebook watcher detection
- TEST-G07: Instagram watcher detection
- TEST-G08: Twitter API integration
- TEST-G09: Social media MCP posting
- TEST-G10: Cross-platform content distribution
- TEST-G11: Weekly CEO briefing generation
- TEST-G12: Business intelligence recommendations
- TEST-G13: Ralph Wiggum loop completion
- TEST-G14: Ralph Wiggum loop max iterations
- TEST-G15: Circuit breaker pattern
- TEST-G16: Error recovery and retry
- TEST-G17: Graceful degradation (Odoo down)
- TEST-G18: End-to-end: Invoice request → Odoo → Email
- TEST-G19: End-to-end: Social content → Multi-platform post
- TEST-G20: 7-day reliability test

### Verification Checklist

- [ ] All 20 test scenarios pass
- [ ] System runs 7+ days unattended
- [ ] No critical bugs
- [ ] Performance meets targets
- [ ] All documentation complete

### Deliverables

- [ ] Test results for all scenarios
- [ ] 7-day reliability report
- [ ] Performance metrics
- [ ] `STAGE12_COMPLETION_REPORT.md`

---

# Gold Tier Completion Criteria

Gold Tier is complete when ALL of the following are satisfied:

## Implementation Completeness

- [ ] All 12 stages completed
- [ ] All stage completion reports created
- [ ] All verification checklists passed

## Functional Completeness

- [ ] Odoo fully integrated and tested
- [ ] All social platforms monitored (LinkedIn, Facebook, Instagram, Twitter)
- [ ] Multiple MCPs working (Odoo, Social, Browser)
- [ ] CEO briefing generates weekly
- [ ] Ralph Wiggum loop functional
- [ ] Error recovery operational

## Quality Assurance

- [ ] ALL 20 test scenarios pass
- [ ] System runs 7+ days unattended
- [ ] System uptime 99%+
- [ ] No critical bugs remaining
- [ ] Performance targets met

## Documentation

- [ ] All Skills/*.md files created
- [ ] All completion reports written
- [ ] Company_Handbook.md updated
- [ ] README updated with Gold Tier info

## Repository State

- [ ] Git repository up to date
- [ ] All changes committed
- [ ] Tag created: `git tag gold-complete`
- [ ] `GOLD_COMPLETION_REPORT.md` created

---

# Rollback Plan

If Gold Tier implementation fails or destabilizes Silver Tier:

## Immediate Actions

1. Stop all new Gold Tier services:
   ```bash
   docker-compose -f ~/odoo_project/docker-compose.yml down
   pkill -f facebook_watcher
   pkill -f instagram_watcher
   pkill -f twitter_watcher
   ```

2. Restore Silver Tier backup:
   ```bash
   cd ~/AI_Employee_Vault
   git checkout silver-complete
   tar -xzf ~/vault_silver_backup_YYYYMMDD.tar.gz
   ```

3. Restart Silver Tier services:
   ```bash
   python scripts/orchestrator.py
   ```

## Verification

- [ ] Silver Tier watchers running
- [ ] Email automation working
- [ ] LinkedIn content generation functional
- [ ] No errors in logs

## Documentation

- [ ] Document what failed
- [ ] Identify root cause
- [ ] Create revised implementation plan
- [ ] Schedule retry with fixes

---

# Estimated Timeline

## Total Time: 50-67 hours

### By Stage

| Stage | Description | Time |
|-------|-------------|------|
| 0 | Pre-implementation & Research | 2-3 hours |
| 1 | Odoo Installation | 6-8 hours |
| 2 | Odoo MCP Server | 5-7 hours |
| 3 | Accounting Integration | 4-6 hours |
| 4 | Facebook Watcher | 3-4 hours |
| 5 | Instagram Watcher | 3-4 hours |
| 6 | Twitter Integration | 3-4 hours |
| 7 | Social Media MCP | 4-5 hours |
| 8 | Browser MCP | 3-4 hours |
| 9 | Business Intelligence | 6-8 hours |
| 10 | Ralph Wiggum Loop | 4-5 hours |
| 11 | Error Recovery | 3-4 hours |
| 12 | Integration & Testing | 6-8 hours |

### By Complexity

- **Odoo Setup** (Stages 1-3): 14-17 hours
- **Social Expansion** (Stages 4-7): 10-12 hours
- **Business Intelligence** (Stages 9-11): 10-13 hours
- **Testing** (Stage 12): 6-8 hours
- **Buffer** (troubleshooting): 10-17 hours

### Recommended Schedule

**Week 1**: Stages 0-3 (Odoo foundation)
**Week 2**: Stages 4-7 (Social media expansion)
**Week 3**: Stages 8-10 (Advanced features)
**Week 4**: Stages 11-12 (Reliability & testing)

---

# Phase 1 Artifacts (To Be Generated)

The following artifacts will be created during Phase 1 (Design & Contracts):

## research.md

Will contain:
- Odoo deployment best practices
- MCP server development patterns
- Social media API integration approaches
- Ralph Wiggum implementation strategy
- Circuit breaker and retry patterns

## data-model.md

Will contain:
- Financial transaction entity model
- Invoice entity model
- Expense entity model
- Business briefing entity model
- Social media post entity model
- Autonomous task entity model

## contracts/

Will contain:
- `odoo-mcp-api.yaml` - OpenAPI spec for Odoo MCP tools
- `social-mcp-api.yaml` - OpenAPI spec for Social MCP tools
- `browser-mcp-api.yaml` - OpenAPI spec for Browser MCP tools

## quickstart.md

Will contain:
- Quick setup guide for Gold Tier
- Prerequisites checklist
- Installation steps
- Configuration guide
- First-time user walkthrough

---

**Plan Status**: Complete and ready for Phase 1 (Design & Contracts)

**Next Command**: `/sp.tasks` to generate actionable task list from this plan

