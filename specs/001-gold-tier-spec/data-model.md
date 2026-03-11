# Data Model: Gold Tier - Autonomous Business Partner

**Feature**: Gold Tier
**Date**: 2026-03-11
**Status**: Complete

## Overview

This document defines the data entities, relationships, validation rules, and state transitions for the Gold Tier implementation. All entities are designed to support the functional requirements defined in spec.md.

---

## Entity Definitions

### 1. Financial Transaction

**Purpose**: Represents any monetary movement in the business

**Attributes**:
- `transaction_id` (string, UUID): Unique identifier
- `type` (enum): One of [invoice, expense, payment, refund]
- `amount` (decimal): Transaction amount (2 decimal places)
- `currency` (string): ISO 4217 currency code (default: USD)
- `date` (datetime): Transaction date (ISO 8601 format)
- `client_vendor` (string): Client name (for invoices/payments) or vendor name (for expenses/refunds)
- `category` (string): Expense category or revenue category
- `description` (text): Transaction description
- `approval_status` (enum): One of [pending, approved, rejected, posted]
- `odoo_id` (integer, nullable): Odoo record ID after posting
- `audit_trail` (array): List of audit events
- `created_at` (datetime): Record creation timestamp
- `updated_at` (datetime): Last update timestamp
- `created_by` (string): User who created the transaction
- `approved_by` (string, nullable): User who approved the transaction
- `approved_at` (datetime, nullable): Approval timestamp

**Relationships**:
- One-to-many with AuditEvent (audit_trail)
- Many-to-one with Invoice (if type=payment)
- Many-to-one with Expense (if type=expense)

**Validation Rules**:
- `amount` must be > 0
- `currency` must be valid ISO 4217 code
- `date` cannot be in the future
- `approval_status` transitions must follow state machine
- `odoo_id` must be null if approval_status != posted

**State Transitions**:
```
pending → approved → posted
pending → rejected (terminal)
```

**Storage**: Markdown files in `Accounting/Pending/` or `Accounting/Approved/` with YAML frontmatter

---

### 2. Invoice

**Purpose**: Represents billable work sent to clients

**Attributes**:
- `invoice_id` (string): Unique invoice number (format: INV-YYYY-NNNN)
- `client` (string): Client name
- `client_email` (string): Client email address
- `line_items` (array): List of InvoiceLineItem objects
- `subtotal` (decimal): Sum of line items before tax
- `tax_rate` (decimal): Tax rate as decimal (e.g., 0.10 for 10%)
- `tax_amount` (decimal): Calculated tax amount
- `total` (decimal): Subtotal + tax
- `due_date` (date): Payment due date
- `status` (enum): One of [draft, sent, paid, overdue, disputed, cancelled]
- `payment_history` (array): List of Payment objects
- `send_date` (datetime, nullable): Date invoice was sent to client
- `paid_date` (datetime, nullable): Date invoice was fully paid
- `notes` (text): Additional notes or terms
- `odoo_id` (integer, nullable): Odoo invoice ID
- `created_at` (datetime): Creation timestamp
- `updated_at` (datetime): Last update timestamp

**Relationships**:
- One-to-many with InvoiceLineItem
- One-to-many with Payment
- One-to-one with FinancialTransaction (when posted)

**Validation Rules**:
- `invoice_id` must be unique
- `line_items` must have at least one item
- `subtotal` must equal sum of line_items
- `total` must equal subtotal + tax_amount
- `due_date` must be >= send_date
- `client_email` must be valid email format
- Status transitions must follow state machine

**State Transitions**:
```
draft → sent → paid (terminal)
draft → sent → overdue → paid (terminal)
draft → sent → disputed → paid (terminal)
draft → cancelled (terminal)
sent → cancelled (terminal)
```

**Storage**: Markdown files in `Accounting/Invoices/` with YAML frontmatter

---

### 3. InvoiceLineItem

**Purpose**: Individual line item on an invoice

**Attributes**:
- `description` (string): Item description
- `quantity` (decimal): Quantity (2 decimal places)
- `rate` (decimal): Rate per unit (2 decimal places)
- `amount` (decimal): Calculated as quantity × rate

**Validation Rules**:
- `quantity` must be > 0
- `rate` must be >= 0
- `amount` must equal quantity × rate

**Storage**: Embedded in Invoice YAML frontmatter as array

---

### 4. Payment

**Purpose**: Payment received against an invoice

**Attributes**:
- `payment_id` (string, UUID): Unique identifier
- `invoice_id` (string): Reference to invoice
- `amount` (decimal): Payment amount
- `payment_date` (date): Date payment received
- `payment_method` (string): Method (e.g., "Bank Transfer", "Check", "Credit Card")
- `reference` (string): Payment reference number
- `notes` (text): Additional notes

**Validation Rules**:
- `amount` must be > 0
- `amount` must not exceed invoice outstanding balance
- `payment_date` must be >= invoice send_date

**Storage**: Embedded in Invoice YAML frontmatter as array

---

### 5. Expense

**Purpose**: Business cost or expenditure

**Attributes**:
- `expense_id` (string, UUID): Unique identifier
- `amount` (decimal): Expense amount
- `date` (date): Expense date
- `vendor` (string): Vendor name
- `category` (string): Expense category
- `description` (text): Expense description
- `receipt_attachment` (string, nullable): Path to receipt file
- `approval_status` (enum): One of [pending, approved, rejected]
- `payment_method` (string): Payment method used
- `reimbursement_status` (enum): One of [not_applicable, pending, reimbursed]
- `auto_category_confidence` (decimal): Confidence score (0-1) for auto-categorization
- `user_correction_history` (array): List of user corrections for learning
- `odoo_id` (integer, nullable): Odoo expense ID
- `created_at` (datetime): Creation timestamp
- `approved_at` (datetime, nullable): Approval timestamp

**Relationships**:
- One-to-one with FinancialTransaction
- Many-to-one with ExpenseCategory

**Validation Rules**:
- `amount` must be > 0
- `date` cannot be in the future
- `auto_category_confidence` must be between 0 and 1
- `category` must exist in predefined categories or learned categories

**State Transitions**:
```
pending → approved → posted (via FinancialTransaction)
pending → rejected (terminal)
```

**Storage**: Markdown files in `Accounting/Expenses/Pending/` or `Accounting/Expenses/Approved/`

---

### 6. ExpenseCategory

**Purpose**: Categorization for expenses with learning capability

**Attributes**:
- `category_name` (string): Category name (e.g., "Office Supplies")
- `vendor_patterns` (array): List of vendor name patterns
- `keyword_patterns` (array): List of description keywords
- `amount_ranges` (array): List of amount range rules
- `confidence_threshold` (decimal): Minimum confidence for auto-assignment
- `learned_rules` (array): User-corrected rules with higher priority
- `usage_count` (integer): Number of times category used

**Validation Rules**:
- `category_name` must be unique
- `confidence_threshold` must be between 0 and 1

**Storage**: JSON file at `Accounting/Config/expense_categories.json`

---

### 7. Business Briefing

**Purpose**: Weekly business intelligence report

**Attributes**:
- `briefing_id` (string): Format YYYY-WW (e.g., "2026-11")
- `week_number` (integer): ISO week number
- `date_range_start` (date): Start of week
- `date_range_end` (date): End of week
- `financial_summary` (object): Revenue, expenses, profit metrics
- `operational_metrics` (object): Task completion, delays, bottlenecks
- `goal_progress` (array): Progress toward quarterly goals
- `recommendations` (array): List of Recommendation objects
- `alerts` (array): List of Alert objects
- `data_sources` (array): List of data sources used
- `generated_at` (datetime): Generation timestamp
- `status` (enum): One of [generating, ready, reviewed]

**Relationships**:
- One-to-many with Recommendation
- One-to-many with Alert

**Validation Rules**:
- `briefing_id` must be unique
- `date_range_end` must be > date_range_start
- `week_number` must be valid ISO week (1-53)

**Storage**: Markdown file at `Briefings/YYYY-MM-DD_Weekly_Briefing.md`

---

### 8. Recommendation

**Purpose**: Actionable business insight from briefing

**Attributes**:
- `recommendation_id` (string, UUID): Unique identifier
- `type` (enum): One of [cost_optimization, revenue_opportunity, process_improvement, risk_mitigation]
- `title` (string): Brief recommendation title
- `description` (text): Detailed recommendation
- `supporting_data` (object): Data supporting the recommendation
- `estimated_impact` (object): Financial or time impact estimate
- `implementation_complexity` (enum): One of [low, medium, high]
- `confidence_level` (decimal): Confidence score (0-1)
- `user_response` (enum, nullable): One of [accepted, rejected, deferred, null]
- `response_notes` (text, nullable): User notes on response

**Validation Rules**:
- `confidence_level` must be between 0 and 1
- `estimated_impact` must include unit (e.g., "$500/month", "5 hours/week")

**Storage**: Embedded in BusinessBriefing markdown

---

### 9. Social Media Post

**Purpose**: Content for publication on social platforms

**Attributes**:
- `post_id` (string, UUID): Unique identifier
- `content_text` (text): Post content
- `images` (array): List of image file paths
- `target_platforms` (array): List of platforms [facebook, instagram]
- `status` (enum): One of [draft, approved, scheduled, posted, failed]
- `scheduled_time` (datetime, nullable): Scheduled publication time
- `actual_post_time` (datetime, nullable): Actual publication time
- `engagement_metrics` (object): Likes, comments, shares, clicks
- `platform_post_ids` (object): Platform-specific post IDs
- `error_message` (text, nullable): Error message if status=failed
- `created_at` (datetime): Creation timestamp
- `approved_at` (datetime, nullable): Approval timestamp

**Relationships**:
- One-to-many with EngagementMetric (historical tracking)

**Validation Rules**:
- `content_text` length must respect platform limits (Facebook: 63,206 chars, Instagram: 2,200 chars)
- `target_platforms` must contain at least one platform
- `scheduled_time` must be in the future if status=scheduled
- `images` must be valid file paths and meet platform requirements

**State Transitions**:
```
draft → approved → scheduled → posted (terminal)
draft → approved → posted (terminal, immediate posting)
scheduled → failed (can retry)
posted → (terminal)
```

**Storage**: Markdown files in `Social_Media/Drafts/`, `Social_Media/Approved/`, or `Social_Media/Posted/`

---

### 10. Autonomous Task

**Purpose**: Multi-step task for Ralph Wiggum loop

**Attributes**:
- `task_id` (string, UUID): Unique identifier
- `objective` (text): Task objective description
- `completion_criteria` (array): List of criteria for completion
- `data_sources` (array): Required data sources
- `steps` (array): List of TaskStep objects
- `current_iteration` (integer): Current iteration number
- `max_iterations` (integer): Maximum allowed iterations (default: 10)
- `timeout_minutes` (integer): Timeout in minutes (default: 30)
- `status` (enum): One of [pending, in_progress, completed, failed, escalated]
- `progress_log` (array): List of ProgressLogEntry objects
- `started_at` (datetime, nullable): Task start time
- `completed_at` (datetime, nullable): Task completion time
- `error_message` (text, nullable): Error if status=failed

**Relationships**:
- One-to-many with TaskStep
- One-to-many with ProgressLogEntry

**Validation Rules**:
- `max_iterations` must be > 0 and <= 20
- `timeout_minutes` must be > 0 and <= 120
- `current_iteration` must be <= max_iterations
- `completion_criteria` must have at least one criterion

**State Transitions**:
```
pending → in_progress → completed (terminal)
pending → in_progress → failed (terminal)
pending → in_progress → escalated (terminal, requires human intervention)
```

**Storage**: Markdown files in `Active_Tasks/`

---

### 11. Business Goal

**Purpose**: Strategic business objective

**Attributes**:
- `goal_id` (string, UUID): Unique identifier
- `goal_description` (text): Goal description
- `target_date` (date): Target completion date
- `success_metrics` (array): List of measurable success criteria
- `current_progress` (decimal): Progress percentage (0-100)
- `related_kpis` (array): List of KPI names
- `quarterly_okrs` (array): List of OKR objects
- `status` (enum): One of [active, completed, deferred, cancelled]
- `created_at` (datetime): Creation timestamp
- `updated_at` (datetime): Last update timestamp

**Validation Rules**:
- `current_progress` must be between 0 and 100
- `target_date` must be in the future for active goals
- `success_metrics` must have at least one metric

**Storage**: Markdown file at `Business_Goals/Business_Goals.md`

---

## Entity Relationships Diagram

```
FinancialTransaction
    ├─→ Invoice (1:1 for type=invoice)
    │   ├─→ InvoiceLineItem (1:many)
    │   └─→ Payment (1:many)
    ├─→ Expense (1:1 for type=expense)
    │   └─→ ExpenseCategory (many:1)
    └─→ AuditEvent (1:many)

BusinessBriefing
    ├─→ Recommendation (1:many)
    └─→ Alert (1:many)

SocialMediaPost
    └─→ EngagementMetric (1:many)

AutonomousTask
    ├─→ TaskStep (1:many)
    └─→ ProgressLogEntry (1:many)

BusinessGoal
    └─→ OKR (1:many)
```

---

## Data Storage Strategy

### File-Based Storage (Obsidian Vault)
- **Invoices**: `Accounting/Invoices/{invoice_id}.md`
- **Expenses**: `Accounting/Expenses/{status}/{expense_id}.md`
- **Briefings**: `Briefings/{date}_Weekly_Briefing.md`
- **Social Posts**: `Social_Media/{status}/{post_id}.md`
- **Tasks**: `Active_Tasks/{task_id}.md`
- **Goals**: `Business_Goals/Business_Goals.md`

### Database Storage (Odoo PostgreSQL)
- All financial transactions synced to Odoo after approval
- Odoo serves as system of record for accounting
- Vault files serve as human-readable interface

### Configuration Storage (JSON)
- **Expense Categories**: `Accounting/Config/expense_categories.json`
- **Categorization Rules**: `Accounting/Config/categorization_rules.json`
- **MCP Server Config**: `Config/mcp_config.json`

---

## Data Validation & Integrity

### Validation Layers
1. **Client-side**: Markdown frontmatter validation before file creation
2. **Orchestrator**: Validation before processing approval workflows
3. **MCP Server**: Validation before Odoo API calls
4. **Odoo**: Final validation at database level

### Integrity Checks
- **Referential Integrity**: Invoice payments must reference valid invoices
- **State Consistency**: Status transitions must follow state machines
- **Audit Trail**: All changes logged with WHO, WHAT, WHEN, WHY
- **Backup Verification**: Daily backup integrity checks

---

## Performance Considerations

### Indexing Strategy
- Odoo database indexes on: transaction_date, client_vendor, category, status
- File system: Organize by status/date for faster lookups

### Caching Strategy
- Cache expense categorization rules in memory
- Cache calendar events for 15 minutes
- Cache social media engagement metrics for 1 hour

### Data Retention
- Financial records: 7 years (regulatory requirement)
- Audit logs: Permanent
- Performance logs: 90 days
- Social media analytics: 1 year

---

## Migration Strategy

### Bronze/Silver → Gold Migration
1. Preserve existing vault structure
2. Add new Gold tier folders
3. No data migration required (additive only)

### Manual → Odoo Migration
1. Export existing manual accounting records to CSV
2. Import to Odoo via import wizard
3. Validate data integrity
4. Mark as historical (read-only)

---

## Security & Privacy

### Sensitive Data
- **Financial Data**: Encrypted at rest in Odoo PostgreSQL
- **API Tokens**: Stored in `Config/.env` (gitignored)
- **Personal Calendar**: Read-only access, no data stored locally

### Access Control
- Single-user system (business owner)
- Future: Role-based access for team members

### Audit Requirements
- All financial transactions logged
- All approval decisions logged
- All API calls logged

---

## Appendix: Sample Data Structures

### Sample Invoice (YAML Frontmatter)
```yaml
---
invoice_id: INV-2026-0001
client: Acme Corp
client_email: billing@acme.com
line_items:
  - description: Website Development
    quantity: 40
    rate: 150.00
    amount: 6000.00
  - description: Hosting Setup
    quantity: 1
    rate: 500.00
    amount: 500.00
subtotal: 6500.00
tax_rate: 0.10
tax_amount: 650.00
total: 7150.00
due_date: 2026-04-15
status: sent
send_date: 2026-03-15T10:30:00Z
payment_history: []
odoo_id: 42
created_at: 2026-03-14T15:00:00Z
updated_at: 2026-03-15T10:30:00Z
---
```

### Sample Expense (YAML Frontmatter)
```yaml
---
expense_id: EXP-2026-0123
amount: 89.99
date: 2026-03-10
vendor: Amazon
category: Office Supplies
description: Printer paper and toner
receipt_attachment: receipts/2026-03-10_amazon.pdf
approval_status: approved
payment_method: Credit Card
reimbursement_status: not_applicable
auto_category_confidence: 0.92
user_correction_history: []
odoo_id: 156
created_at: 2026-03-10T14:20:00Z
approved_at: 2026-03-11T09:15:00Z
---
```
