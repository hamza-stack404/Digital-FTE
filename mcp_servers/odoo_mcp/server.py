"""
Odoo MCP Server - Provides Odoo integration tools for Claude Code
Implements Model Context Protocol for accounting operations.

Generated: 2026-03-11
Feature: Gold Tier - Odoo MCP Server
"""

import asyncio
import os
import logging
from typing import List
from mcp.server import Server
from mcp.types import Tool, TextContent
from odoo_client import OdooClient
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables from project root
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
env_path = os.path.join(project_root, '.env.gold')
if os.path.exists(env_path):
    load_dotenv(env_path)
    logger.info(f"Loaded environment from {env_path}")
else:
    logger.warning(f"Environment file not found: {env_path}")

# Initialize MCP server and Odoo client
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
                text=f"✅ Invoice created successfully!\n\n"
                     f"Invoice ID: {invoice_id}\n"
                     f"Client: {arguments['client_name']}\n"
                     f"Amount: ${arguments['amount']}\n"
                     f"Status: Draft (requires approval to post)\n\n"
                     f"Next steps:\n"
                     f"1. Review invoice in Odoo: http://localhost:8069\n"
                     f"2. Approve and post invoice\n"
                     f"3. Send to client"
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
                text=f"📄 Invoice Details:\n\n"
                     f"Number: {invoice['name']}\n"
                     f"Client: {invoice['partner_id'][1]}\n"
                     f"Date: {invoice['invoice_date']}\n"
                     f"Due Date: {invoice.get('invoice_date_due', 'N/A')}\n"
                     f"Total: ${invoice['amount_total']}\n"
                     f"Outstanding: ${invoice['amount_residual']}\n"
                     f"Status: {invoice['state']}\n"
                     f"Payment Status: {invoice['payment_state']}"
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
                text=f"✅ Payment recorded successfully!\n\n"
                     f"Payment ID: {payment_id}\n"
                     f"Invoice ID: {arguments['invoice_id']}\n"
                     f"Amount: ${arguments['amount']}"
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
                text=f"✅ Expense recorded successfully!\n\n"
                     f"Expense ID: {expense_id}\n"
                     f"Category: {arguments['category']}\n"
                     f"Amount: ${arguments['amount']}\n"
                     f"Date: {arguments['date']}"
            )]

        elif name == "get_revenue":
            odoo.authenticate()
            revenue = odoo.get_revenue(
                start_date=arguments['start_date'],
                end_date=arguments['end_date']
            )

            return [TextContent(
                type="text",
                text=f"💰 Revenue Report:\n\n"
                     f"Period: {arguments['start_date']} to {arguments['end_date']}\n"
                     f"Total Revenue: ${revenue:,.2f}"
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
                f"• {inv['name']} - {inv['partner_id'][1]} - "
                f"${inv['amount_residual']} - Due: {inv.get('invoice_date_due', 'N/A')}"
                for inv in invoices
            ])

            return [TextContent(
                type="text",
                text=f"⚠️ Outstanding Invoices ({len(invoices)} invoices):\n\n"
                     f"{invoice_list}\n\n"
                     f"Total Outstanding: ${total_outstanding:,.2f}"
            )]

        else:
            return [TextContent(
                type="text",
                text=f"❌ Unknown tool: {name}"
            )]

    except Exception as e:
        logger.error(f"Error executing tool {name}: {e}", exc_info=True)
        return [TextContent(
            type="text",
            text=f"❌ Error: {str(e)}"
        )]


if __name__ == "__main__":
    import mcp.server.stdio
    logger.info("Starting Odoo MCP Server...")
    mcp.server.stdio.run(app)
