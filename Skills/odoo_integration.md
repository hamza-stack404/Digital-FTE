# Odoo Integration Skill

**Skill Name**: Odoo Integration
**Category**: Financial Management
**Tier**: Gold
**Status**: Active

---

## Overview

The Odoo Integration skill enables the AI Employee to manage financial records, create invoices, track expenses, and generate financial reports through Odoo Community Edition.

**Key Capabilities:**
- Create and manage customer invoices
- Record and categorize expenses
- Track payments and receivables
- Generate financial reports
- Monitor cash flow and profitability

---

## Prerequisites

### Required Setup
1. **Odoo Installation**: Odoo Community Edition 19.0 running (Docker or native)
2. **Database**: Odoo database created and configured
3. **API User**: Dedicated API user with appropriate permissions
4. **MCP Server**: Odoo MCP server running and registered
5. **Environment Variables**: Credentials configured in .env.gold

### Required Permissions
- Accounting: User (read/write invoices, expenses)
- Invoicing: User (create/manage invoices)
- Sales: User (manage customers)

---

## Available Tools

### 1. create_invoice
**Purpose**: Create a customer invoice in Odoo (draft state)

**Parameters:**
- `client_name` (string, required): Customer name
- `amount` (number, required): Invoice amount
- `description` (string, required): Service/product description
- `due_date` (string, optional): Due date (YYYY-MM-DD)

**Example Usage:**
```
Create an invoice for Acme Corp for $2,500 for consulting services, due in 30 days.
```

**Workflow:**
1. AI creates invoice draft in Odoo
2. Invoice saved to /Odoo_Sync/ for review
3. Human approves by moving to /Approved/
4. AI posts invoice to Odoo
5. AI sends invoice to client via email

**Output:**
```
✅ Invoice created successfully!

Invoice ID: 123
Client: Acme Corp
Amount: $2,500
Status: Draft (requires approval to post)

Next steps:
1. Review invoice in Odoo: http://localhost:8069
2. Approve and post invoice
3. Send to client
```

---

### 2. record_expense
**Purpose**: Record a business expense in Odoo

**Parameters:**
- `category` (string, required): Expense category
- `amount` (number, required): Expense amount
- `date` (string, required): Expense date (YYYY-MM-DD)
- `description` (string, required): Expense description
- `vendor` (string, optional): Vendor name

**Example Usage:**
```
Record an expense of $99 for Adobe Creative Cloud subscription on 2026-03-11.
```

**Workflow:**
1. AI categorizes expense using expense_categories.json
2. If amount < $50: Auto-approve and record
3. If amount >= $50: Create approval request
4. Human approves by moving to /Approved/
5. AI records expense in Odoo

**Output:**
```
✅ Expense recorded successfully!

Expense ID: 456
Category: Software & Subscriptions
Amount: $99
Date: 2026-03-11
```

---

### 3. record_payment
**Purpose**: Record payment against an invoice

**Parameters:**
- `invoice_id` (integer, required): Odoo invoice ID
- `amount` (number, required): Payment amount
- `payment_date` (string, optional): Payment date (YYYY-MM-DD)

**Example Usage:**
```
Record a payment of $2,500 for invoice 123 received today.
```

**Output:**
```
✅ Payment recorded successfully!

Payment ID: 789
Invoice ID: 123
Amount: $2,500
```

---

### 4. get_revenue
**Purpose**: Get total revenue for a date range

**Parameters:**
- `start_date` (string, required): Start date (YYYY-MM-DD)
- `end_date` (string, required): End date (YYYY-MM-DD)

**Example Usage:**
```
What was our revenue for March 2026?
```

**Output:**
```
💰 Revenue Report:

Period: 2026-03-01 to 2026-03-31
Total Revenue: $15,750.00
```

---

### 5. get_outstanding_invoices
**Purpose**: Get list of unpaid invoices

**Example Usage:**
```
Show me all outstanding invoices.
```

**Output:**
```
⚠️ Outstanding Invoices (3 invoices):

• INV/2026/001 - Acme Corp - $2,500 - Due: 2026-04-10
• INV/2026/003 - Beta Inc - $1,200 - Due: 2026-04-15
• INV/2026/005 - Gamma LLC - $3,800 - Due: 2026-04-20

Total Outstanding: $7,500.00
```

---

## Common Workflows

### Invoice Creation Workflow
1. **Client requests invoice**: "Create an invoice for [client] for [amount] for [service]"
2. **AI creates draft**: Invoice created in Odoo (draft state)
3. **AI saves for approval**: Draft saved to /Odoo_Sync/
4. **Human reviews**: Check invoice details in Odoo web UI
5. **Human approves**: Move approval file to /Approved/
6. **AI posts invoice**: Invoice posted to Odoo
7. **AI sends invoice**: Email sent to client with PDF attachment

### Expense Recording Workflow
1. **Expense occurs**: Receipt or bill received
2. **AI categorizes**: Matches expense to category using keywords
3. **Auto-approve or request approval**: Based on amount threshold
4. **AI records in Odoo**: Expense recorded as vendor bill
5. **AI updates reports**: Expense appears in financial reports

### Monthly Financial Close Workflow
1. **AI collects data**: Revenue, expenses, payments for month
2. **AI generates reports**: P&L, Balance Sheet, Cash Flow
3. **AI identifies issues**: Outstanding invoices, overdue payments
4. **AI creates briefing**: Financial section of CEO briefing
5. **Human reviews**: Monthly financial review meeting

---

## Best Practices

### Invoice Management
- ✅ Always review invoices before posting
- ✅ Set clear payment terms (Net 30, Net 60, etc.)
- ✅ Follow up on overdue invoices promptly
- ✅ Keep invoice descriptions clear and detailed
- ❌ Don't post invoices without approval
- ❌ Don't skip invoice numbering sequences

### Expense Management
- ✅ Record expenses promptly (same day if possible)
- ✅ Categorize expenses consistently
- ✅ Keep receipts and documentation
- ✅ Review expense reports monthly
- ❌ Don't mix personal and business expenses
- ❌ Don't forget to record small expenses

### Financial Reporting
- ✅ Generate reports monthly at minimum
- ✅ Compare actuals to budget/goals
- ✅ Track trends over time
- ✅ Use reports to make decisions
- ❌ Don't ignore warning signs (declining revenue, rising expenses)
- ❌ Don't wait until tax time to review finances

---

## Troubleshooting

### Issue: "Authentication failed"
**Cause**: Invalid Odoo credentials
**Solution**:
1. Check .env.gold has correct ODOO_USERNAME and ODOO_API_KEY
2. Verify API user exists in Odoo
3. Test authentication: `python test_odoo_api.py`

### Issue: "Invoice creation failed"
**Cause**: Missing required fields or invalid data
**Solution**:
1. Ensure client exists in Odoo (or will be auto-created)
2. Verify amount is positive number
3. Check description is not empty
4. Review Odoo logs for specific error

### Issue: "Expense not categorized"
**Cause**: No matching category found
**Solution**:
1. Add keywords to expense_categories.json
2. Use more specific expense descriptions
3. Manually categorize and AI will learn

### Issue: "Outstanding invoices not showing"
**Cause**: Invoices not posted or already paid
**Solution**:
1. Verify invoices are in "posted" state
2. Check payment_state is "not_paid" or "partial"
3. Review invoice dates and filters

---

## Security Considerations

### Credentials
- Store credentials in .env.gold with 600 permissions
- Never commit credentials to git
- Rotate API keys every 90 days
- Use dedicated API user with minimal permissions

### Data Protection
- Financial data is sensitive - protect access
- Regular backups (daily minimum)
- Test backup restoration monthly
- Encrypt backups if stored off-site

### Audit Trail
- All financial actions logged
- Approval workflow for significant transactions
- Review logs regularly for anomalies
- Maintain 7-year retention for financial records

---

## Integration with Other Skills

### Email Skill
- Send invoices to clients automatically
- Email payment reminders for overdue invoices
- Forward expense receipts for processing

### Calendar Skill
- Schedule invoice due dates
- Set payment reminder tasks
- Block time for monthly financial review

### Business Intelligence
- Financial data feeds into CEO briefing
- Revenue and expense trends analyzed
- Recommendations generated based on financial health

---

## Performance Metrics

Track these metrics to measure Odoo integration effectiveness:

- **Invoice Creation Time**: Target < 5 minutes from request to draft
- **Expense Recording Time**: Target < 2 minutes per expense
- **Data Accuracy**: Target 99%+ accuracy in categorization
- **Approval Turnaround**: Target < 24 hours for approvals
- **Report Generation Time**: Target < 1 minute for standard reports

---

## Future Enhancements

Potential improvements for future versions:

- Automatic invoice generation from project completion
- Predictive cash flow forecasting
- Automated expense receipt OCR and extraction
- Integration with bank feeds for reconciliation
- Multi-currency support
- Advanced financial analytics and dashboards

---

**Last Updated**: 2026-03-11
**Version**: 1.0
**Maintainer**: Gold Tier Implementation Team
