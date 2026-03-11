# Odoo MCP Server API Contract

**Version**: 1.0.0
**Protocol**: MCP (Model Context Protocol)
**Transport**: stdio
**Date**: 2026-03-11

## Overview

The Odoo MCP Server provides Claude Code with tools to interact with the self-hosted Odoo ERP system for accounting operations. All operations respect the approval workflow (no direct posting without approval).

---

## Connection

**Server Start Command**:
```bash
python ~/AI_Employee_Vault/mcp_servers/odoo_mcp/server.py
```

**Configuration** (in MCP config):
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
    }
  }
}
```

---

## Tools

### 1. create_invoice_draft

**Purpose**: Create a draft invoice in Odoo

**Parameters**:
- `client_name` (string, required): Client name
- `client_email` (string, required): Client email address
- `line_items` (array, required): Array of line item objects
  - `description` (string): Item description
  - `quantity` (number): Quantity
  - `rate` (number): Rate per unit
- `due_days` (integer, optional): Days until due (default: 30)
- `notes` (string, optional): Additional notes

**Returns**:
```json
{
  "success": true,
  "odoo_invoice_id": 42,
  "invoice_number": "INV-2026-0001",
  "total": 7150.00,
  "due_date": "2026-04-15"
}
```

**Errors**:
- `INVALID_CLIENT`: Client not found in Odoo
- `INVALID_LINE_ITEMS`: Line items validation failed
- `ODOO_CONNECTION_ERROR`: Cannot connect to Odoo

---

### 2. record_expense

**Purpose**: Record an expense in Odoo (after approval)

**Parameters**:
- `amount` (number, required): Expense amount
- `date` (string, required): Expense date (ISO 8601)
- `vendor` (string, required): Vendor name
- `category` (string, required): Expense category
- `description` (string, required): Expense description
- `payment_method` (string, optional): Payment method
- `receipt_path` (string, optional): Path to receipt file

**Returns**:
```json
{
  "success": true,
  "odoo_expense_id": 156,
  "expense_number": "EXP-2026-0123",
  "posted": true
}
```

**Errors**:
- `INVALID_CATEGORY`: Category not found in Odoo
- `INVALID_DATE`: Date in future or invalid format
- `ODOO_CONNECTION_ERROR`: Cannot connect to Odoo

---

### 3. record_payment

**Purpose**: Record a payment against an invoice

**Parameters**:
- `invoice_id` (integer, required): Odoo invoice ID
- `amount` (number, required): Payment amount
- `payment_date` (string, required): Payment date (ISO 8601)
- `payment_method` (string, required): Payment method
- `reference` (string, optional): Payment reference

**Returns**:
```json
{
  "success": true,
  "payment_id": 89,
  "invoice_status": "paid",
  "remaining_balance": 0.00
}
```

**Errors**:
- `INVOICE_NOT_FOUND`: Invoice ID not found
- `AMOUNT_EXCEEDS_BALANCE`: Payment exceeds outstanding balance
- `INVALID_DATE`: Payment date before invoice date

---

### 4. generate_financial_report

**Purpose**: Generate financial report (P&L, Balance Sheet, Cash Flow)

**Parameters**:
- `report_type` (string, required): One of ["profit_loss", "balance_sheet", "cash_flow"]
- `start_date` (string, required): Report start date (ISO 8601)
- `end_date` (string, required): Report end date (ISO 8601)
- `format` (string, optional): Output format ["json", "pdf"] (default: "json")

**Returns**:
```json
{
  "success": true,
  "report_type": "profit_loss",
  "period": "2026-01-01 to 2026-03-31",
  "data": {
    "revenue": 45000.00,
    "expenses": 12500.00,
    "net_profit": 32500.00
  },
  "generated_at": "2026-03-11T10:30:00Z"
}
```

**Errors**:
- `INVALID_REPORT_TYPE`: Unknown report type
- `INVALID_DATE_RANGE`: End date before start date
- `ODOO_CONNECTION_ERROR`: Cannot connect to Odoo

---

### 5. get_invoice_status

**Purpose**: Get current status of an invoice

**Parameters**:
- `invoice_id` (integer, required): Odoo invoice ID

**Returns**:
```json
{
  "success": true,
  "invoice_id": 42,
  "invoice_number": "INV-2026-0001",
  "status": "paid",
  "total": 7150.00,
  "paid_amount": 7150.00,
  "outstanding_balance": 0.00,
  "due_date": "2026-04-15",
  "payment_history": [
    {
      "payment_id": 89,
      "amount": 7150.00,
      "date": "2026-04-10",
      "method": "Bank Transfer"
    }
  ]
}
```

**Errors**:
- `INVOICE_NOT_FOUND`: Invoice ID not found

---

### 6. list_overdue_invoices

**Purpose**: List all overdue invoices

**Parameters**:
- `days_overdue` (integer, optional): Minimum days overdue (default: 1)

**Returns**:
```json
{
  "success": true,
  "overdue_count": 3,
  "invoices": [
    {
      "invoice_id": 38,
      "invoice_number": "INV-2026-0038",
      "client": "Acme Corp",
      "total": 5000.00,
      "outstanding_balance": 5000.00,
      "due_date": "2026-02-15",
      "days_overdue": 25
    }
  ]
}
```

---

### 7. get_expense_summary

**Purpose**: Get expense summary by category for a date range

**Parameters**:
- `start_date` (string, required): Start date (ISO 8601)
- `end_date` (string, required): End date (ISO 8601)
- `group_by` (string, optional): Group by ["category", "vendor", "month"] (default: "category")

**Returns**:
```json
{
  "success": true,
  "period": "2026-01-01 to 2026-03-31",
  "total_expenses": 12500.00,
  "breakdown": [
    {
      "category": "Office Supplies",
      "amount": 3200.00,
      "count": 15
    },
    {
      "category": "Technology",
      "amount": 5800.00,
      "count": 8
    }
  ]
}
```

---

### 8. reconcile_bank_statement

**Purpose**: Reconcile Odoo transactions against bank statement

**Parameters**:
- `statement_file_path` (string, required): Path to bank statement CSV
- `account_id` (integer, required): Odoo bank account ID
- `statement_date` (string, required): Statement date (ISO 8601)

**Returns**:
```json
{
  "success": true,
  "matched_transactions": 45,
  "unmatched_transactions": 2,
  "discrepancies": [
    {
      "bank_transaction_id": "TXN-123",
      "amount": 150.00,
      "date": "2026-03-05",
      "description": "Unknown payment",
      "suggested_matches": []
    }
  ]
}
```

---

## Error Handling

All tools return errors in this format:
```json
{
  "success": false,
  "error_code": "ERROR_CODE",
  "error_message": "Human-readable error message",
  "details": {}
}
```

**Common Error Codes**:
- `ODOO_CONNECTION_ERROR`: Cannot connect to Odoo server
- `AUTHENTICATION_ERROR`: Invalid credentials
- `VALIDATION_ERROR`: Input validation failed
- `NOT_FOUND`: Resource not found
- `PERMISSION_DENIED`: Operation not allowed
- `RATE_LIMIT_EXCEEDED`: Too many requests

---

## Rate Limits

- Maximum 100 requests per minute
- Maximum 1000 requests per hour
- Bulk operations count as single request

---

## Circuit Breaker

- Opens after 5 consecutive failures
- Half-open after 60 seconds
- Closes after 3 successful requests

---

## Retry Policy

- Automatic retry on transient errors
- Exponential backoff: 1s, 2s, 4s, 8s
- Maximum 4 retries
- No retry on validation errors

---

## Audit Logging

All operations logged with:
- Timestamp
- User (Claude Code)
- Operation
- Parameters (sanitized)
- Result (success/failure)
- Execution time

Log location: `~/AI_Employee_Vault/Logs/odoo_mcp_{date}.log`

---

## Health Check

**Endpoint**: `health_check` tool

**Returns**:
```json
{
  "status": "healthy",
  "odoo_version": "19.0",
  "database": "ai_employee_accounting",
  "connection": "ok",
  "last_backup": "2026-03-11T02:00:00Z"
}
```

---

## Security

- Odoo accessible only on localhost (127.0.0.1:8069)
- Credentials stored in environment variables
- No credentials in logs
- TLS not required (localhost only)
- Database encrypted at rest

---

## Testing

**Test Mode**: Set `ODOO_TEST_MODE=true` to use test database

**Mock Responses**: Available for unit testing without Odoo instance
