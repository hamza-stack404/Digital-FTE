# Accounting Management Skill

**Skill Name**: Accounting Management
**Category**: Financial Operations
**Tier**: Gold
**Status**: Active

---

## Overview

The Accounting Management skill provides comprehensive financial management capabilities, combining Odoo integration with intelligent automation for invoicing, expense tracking, and financial reporting.

**Key Capabilities:**
- Automated invoice creation and tracking
- Intelligent expense categorization
- Payment recording and reconciliation
- Financial reporting and analysis
- Cash flow monitoring
- Approval workflows for financial transactions

---

## Core Components

### 1. Odoo Integration
- Direct integration with Odoo Community Edition
- XML-RPC API communication
- Real-time financial data synchronization
- Automated backup and recovery

### 2. Accounting Watcher
- Monitors /Odoo_Sync/ folder for new financial items
- Processes invoices, expenses, and payments
- Implements approval workflow
- Syncs approved items to Odoo

### 3. Expense Categorization Engine
- Rule-based categorization using keywords
- Machine learning from corrections
- Auto-approval for small expenses (<$50)
- Human approval for large expenses (≥$50)

### 4. Financial Reporting
- Automated report generation
- Weekly financial summaries in CEO briefing
- Custom reports on demand
- Trend analysis and forecasting

---

## Financial Workflows

### Invoice Lifecycle

**1. Invoice Creation**
```
Trigger: Client work completed or milestone reached
↓
AI creates invoice draft in Odoo
↓
Draft saved to /Odoo_Sync/Pending/
↓
Approval request created in /Pending_Approval/
↓
Human reviews invoice details
↓
Human approves (moves to /Approved/)
↓
AI posts invoice to Odoo
↓
AI sends invoice PDF to client via email
↓
Invoice tracked in receivables
```

**2. Payment Recording**
```
Trigger: Payment received notification
↓
AI identifies corresponding invoice
↓
AI records payment in Odoo
↓
Invoice marked as paid
↓
Payment confirmation sent to client
↓
Cash flow updated
```

**3. Collections Management**
```
Trigger: Invoice overdue
↓
AI identifies overdue invoices
↓
AI sends polite reminder to client
↓
If 7 days overdue: Second reminder
↓
If 14 days overdue: Final notice
↓
If 30 days overdue: Escalate to human
```

---

### Expense Lifecycle

**1. Expense Recording**
```
Trigger: Receipt or bill received
↓
AI extracts expense details
↓
AI categorizes using expense_categories.json
↓
If <$50: Auto-approve and record
If ≥$50: Create approval request
↓
Human reviews (if required)
↓
AI records in Odoo as vendor bill
↓
Expense appears in financial reports
```

**2. Expense Categorization**
```
Input: Expense description and amount
↓
AI searches for keyword matches
↓
AI assigns to best matching category
↓
If confidence low: Request human categorization
↓
Human categorizes (if needed)
↓
AI learns from correction
↓
Future similar expenses auto-categorized
```

**3. Expense Analysis**
```
Trigger: Weekly/monthly review
↓
AI aggregates expenses by category
↓
AI compares to budget/goals
↓
AI identifies overspending categories
↓
AI generates recommendations
↓
Insights included in CEO briefing
```

---

## Financial Reports

### Available Reports

**1. Profit & Loss Statement**
- Revenue by client/service
- Expenses by category
- Net income
- Profit margin
- Period comparison

**2. Balance Sheet**
- Assets (cash, receivables)
- Liabilities (payables)
- Equity
- Financial position snapshot

**3. Cash Flow Statement**
- Operating cash flow
- Investing activities
- Financing activities
- Net cash change

**4. Accounts Receivable Aging**
- Current invoices
- 1-30 days overdue
- 31-60 days overdue
- 61-90 days overdue
- 90+ days overdue

**5. Expense Analysis**
- Expenses by category
- Month-over-month trends
- Budget vs actual
- Top expense categories

**6. Revenue Analysis**
- Revenue by client
- Revenue by service
- Monthly recurring revenue
- Revenue trends

---

## Approval Workflows

### Invoice Approval
**Threshold**: All invoices require approval before posting

**Approval Process:**
1. AI creates invoice draft
2. Approval request with details
3. Human reviews in Odoo web UI
4. Human approves or rejects
5. If approved: AI posts and sends
6. If rejected: AI archives with notes

**Approval Criteria:**
- Client information correct
- Amount accurate
- Description clear
- Payment terms appropriate
- No duplicate invoices

---

### Expense Approval
**Threshold**: Expenses ≥$50 require approval

**Approval Process:**
1. AI categorizes expense
2. If ≥$50: Create approval request
3. Human reviews details
4. Human approves or rejects
5. If approved: AI records in Odoo
6. If rejected: AI archives with reason

**Approval Criteria:**
- Business-related expense
- Properly categorized
- Receipt/documentation available
- Within budget
- Reasonable amount

---

## Chart of Accounts

### Standard Account Structure

**Assets (1000-1999)**
- 1000: Cash and Bank Accounts
- 1100: Accounts Receivable
- 1200: Inventory (if applicable)
- 1500: Fixed Assets

**Liabilities (2000-2999)**
- 2000: Accounts Payable
- 2100: Credit Cards
- 2200: Loans
- 2500: Accrued Expenses

**Equity (3000-3999)**
- 3000: Owner's Equity
- 3100: Retained Earnings
- 3900: Current Year Earnings

**Revenue (4000-4999)**
- 4000: Service Revenue
- 4100: Product Revenue
- 4200: Consulting Revenue
- 4900: Other Income

**Expenses (6000-6999)**
- 6100: Software & Subscriptions
- 6200: Office Supplies
- 6300: Professional Services
- 6400: Marketing & Advertising
- 6500: Travel & Entertainment
- 6600: Utilities
- 6700: Equipment & Hardware
- 6800: Insurance
- 6900: Bank Fees
- 6999: Miscellaneous

---

## Financial Best Practices

### Invoicing
- ✅ Invoice promptly (within 24 hours of work completion)
- ✅ Include clear payment terms (Net 30, Net 60, etc.)
- ✅ Provide detailed line items
- ✅ Send payment reminders for overdue invoices
- ✅ Offer multiple payment methods
- ❌ Don't delay invoicing
- ❌ Don't use vague descriptions
- ❌ Don't ignore overdue invoices

### Expense Management
- ✅ Record expenses immediately
- ✅ Keep all receipts and documentation
- ✅ Categorize consistently
- ✅ Review expenses monthly
- ✅ Set and monitor budgets
- ❌ Don't mix personal and business expenses
- ❌ Don't forget small expenses
- ❌ Don't delay expense recording

### Cash Flow Management
- ✅ Maintain 3-6 months cash reserve
- ✅ Monitor cash flow weekly
- ✅ Forecast cash needs
- ✅ Accelerate receivables
- ✅ Manage payables strategically
- ❌ Don't ignore cash flow warnings
- ❌ Don't overextend credit
- ❌ Don't delay collections

### Financial Reporting
- ✅ Review reports monthly minimum
- ✅ Compare actuals to budget
- ✅ Track key metrics (profit margin, DSO, etc.)
- ✅ Use reports for decision-making
- ✅ Share reports with stakeholders
- ❌ Don't ignore trends
- ❌ Don't wait until tax time
- ❌ Don't make decisions without data

---

## Key Financial Metrics

### Profitability Metrics
- **Gross Profit Margin**: (Revenue - COGS) / Revenue
- **Net Profit Margin**: Net Income / Revenue
- **Operating Margin**: Operating Income / Revenue
- **EBITDA**: Earnings Before Interest, Taxes, Depreciation, Amortization

### Liquidity Metrics
- **Current Ratio**: Current Assets / Current Liabilities
- **Quick Ratio**: (Current Assets - Inventory) / Current Liabilities
- **Cash Ratio**: Cash / Current Liabilities
- **Working Capital**: Current Assets - Current Liabilities

### Efficiency Metrics
- **Days Sales Outstanding (DSO)**: (Accounts Receivable / Revenue) × 365
- **Days Payable Outstanding (DPO)**: (Accounts Payable / COGS) × 365
- **Cash Conversion Cycle**: DSO + DIO - DPO
- **Asset Turnover**: Revenue / Total Assets

### Growth Metrics
- **Revenue Growth Rate**: (Current Revenue - Previous Revenue) / Previous Revenue
- **Customer Acquisition Cost (CAC)**: Marketing Expenses / New Customers
- **Customer Lifetime Value (CLV)**: Average Revenue per Customer × Average Customer Lifespan
- **CLV/CAC Ratio**: Should be >3:1

---

## Tax Compliance

### Record Keeping
- Maintain records for 7 years minimum
- Keep all receipts and invoices
- Document business purpose of expenses
- Track mileage for business travel
- Separate personal and business transactions

### Quarterly Tasks
- Review estimated tax payments
- Reconcile accounts
- Review profit and loss
- Adjust budget if needed
- Prepare for tax filing

### Annual Tasks
- Generate annual financial statements
- Prepare tax documents (1099s, etc.)
- File business tax returns
- Review tax strategy
- Plan for next year

---

## Disaster Recovery

### Backup Strategy
- **Daily**: Automated Odoo database backup
- **Weekly**: Full system backup
- **Monthly**: Off-site backup copy
- **Quarterly**: Backup restoration test

### Recovery Procedures
1. Identify data loss or corruption
2. Stop all financial transactions
3. Assess extent of damage
4. Restore from most recent backup
5. Verify data integrity
6. Resume operations
7. Document incident
8. Improve backup procedures

---

## Integration with Business Intelligence

### Data Flow
```
Odoo Financial Data
↓
Data Collector (weekly_audit.py)
↓
Analyzer (financial health analysis)
↓
Briefing Generator (CEO briefing)
↓
Human Review and Action
```

### Insights Generated
- Financial health status (excellent/good/fair/poor)
- Revenue vs target achievement
- Expense control vs budget
- Profit margin trends
- Cash flow warnings
- Outstanding receivables alerts
- Actionable recommendations

---

## Troubleshooting

### Common Issues

**Issue: Invoice not syncing to Odoo**
- Check Odoo MCP server is running
- Verify API credentials in .env.gold
- Review accounting_watcher.log for errors
- Test Odoo connection manually

**Issue: Expense miscategorized**
- Review expense_categories.json keywords
- Add missing keywords for category
- Manually recategorize (AI will learn)
- Check categorization confidence threshold

**Issue: Financial reports showing incorrect data**
- Verify all transactions posted in Odoo
- Check date ranges in report parameters
- Reconcile accounts in Odoo
- Review for duplicate entries

**Issue: Approval workflow not working**
- Check /Pending_Approval/ folder exists
- Verify file permissions
- Review orchestrator logs
- Test approval file format

---

## Security Considerations

### Access Control
- Limit Odoo access to authorized users only
- Use dedicated API user with minimal permissions
- Rotate API keys every 90 days
- Enable two-factor authentication

### Data Protection
- Encrypt financial data at rest
- Use HTTPS for all API communications
- Regular security audits
- Secure backup storage

### Audit Trail
- Log all financial transactions
- Track who approved what and when
- Maintain immutable audit logs
- Regular audit log reviews

---

## Performance Optimization

### Database Performance
- Regular database maintenance
- Index optimization
- Query performance monitoring
- Archive old data annually

### API Performance
- Implement caching where appropriate
- Batch API calls when possible
- Monitor API rate limits
- Use connection pooling

### Workflow Efficiency
- Automate repetitive tasks
- Streamline approval processes
- Reduce manual data entry
- Optimize report generation

---

**Last Updated**: 2026-03-11
**Version**: 1.0
**Maintainer**: Gold Tier Implementation Team
