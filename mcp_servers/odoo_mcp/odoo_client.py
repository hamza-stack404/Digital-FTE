"""
Odoo XML-RPC Client for MCP Server Integration
Handles authentication and all Odoo API interactions.

Generated: 2026-03-11
Feature: Gold Tier - Odoo Integration
"""

import xmlrpc.client
import os
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class OdooClient:
    """
    Odoo XML-RPC client for managing accounting operations.

    Provides methods for:
    - Partner (customer/vendor) management
    - Invoice creation and management
    - Payment recording
    - Expense tracking
    - Revenue reporting
    """

    def __init__(self):
        """Initialize Odoo client with environment variables."""
        self.url = os.getenv('ODOO_URL', 'http://localhost:8069')
        self.db = os.getenv('ODOO_DB', 'ai_employee_accounting')
        self.username = os.getenv('ODOO_USERNAME')
        self.api_key = os.getenv('ODOO_API_KEY')

        if not self.username or not self.api_key:
            raise ValueError("ODOO_USERNAME and ODOO_API_KEY must be set in environment")

        self.common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
        self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
        self.uid = None

        logger.info(f"OdooClient initialized for {self.url}/{self.db}")

    def authenticate(self) -> int:
        """
        Authenticate with Odoo and return user ID.

        Returns:
            int: Authenticated user ID

        Raises:
            Exception: If authentication fails
        """
        try:
            self.uid = self.common.authenticate(
                self.db, self.username, self.api_key, {}
            )
            if not self.uid:
                raise Exception("Authentication failed - invalid credentials")

            logger.info(f"Authenticated as user ID: {self.uid}")
            return self.uid

        except Exception as e:
            logger.error(f"Authentication error: {e}")
            raise

    def _execute(self, model: str, method: str, *args, **kwargs):
        """
        Execute Odoo model method with automatic authentication.

        Args:
            model: Odoo model name (e.g., 'res.partner', 'account.move')
            method: Method to call (e.g., 'search', 'create', 'write')
            *args: Positional arguments for the method
            **kwargs: Keyword arguments for the method

        Returns:
            Result from Odoo API call
        """
        if not self.uid:
            self.authenticate()

        try:
            result = self.models.execute_kw(
                self.db, self.uid, self.api_key,
                model, method, args, kwargs
            )
            return result

        except Exception as e:
            logger.error(f"Odoo API error: {model}.{method} - {e}")
            raise

    # ==================== Partner Management ====================

    def get_or_create_partner(self, name: str, email: Optional[str] = None) -> int:
        """
        Find existing partner or create new one.

        Args:
            name: Partner name
            email: Optional email address

        Returns:
            int: Partner ID
        """
        try:
            # Search for existing partner
            partner_ids = self._execute(
                'res.partner', 'search',
                [['name', '=', name]]
            )

            if partner_ids:
                logger.info(f"Found existing partner: {name} (ID: {partner_ids[0]})")
                return partner_ids[0]

            # Create new partner
            partner_data = {'name': name}
            if email:
                partner_data['email'] = email

            partner_id = self._execute('res.partner', 'create', partner_data)
            logger.info(f"Created new partner: {name} (ID: {partner_id})")
            return partner_id

        except Exception as e:
            logger.error(f"Error managing partner {name}: {e}")
            raise

    # ==================== Invoice Management ====================

    def create_invoice(
        self,
        partner_id: int,
        line_items: List[Dict[str, Any]],
        due_date: Optional[str] = None
    ) -> int:
        """
        Create customer invoice in draft state.

        Args:
            partner_id: Customer partner ID
            line_items: List of invoice line items, each with:
                - description: str
                - quantity: float (default: 1)
                - price: float
                - account_id: int (optional, income account)
            due_date: Optional due date (YYYY-MM-DD format)

        Returns:
            int: Invoice ID
        """
        try:
            invoice_data = {
                'move_type': 'out_invoice',
                'partner_id': partner_id,
                'invoice_date': datetime.now().strftime('%Y-%m-%d'),
                'invoice_line_ids': [
                    (0, 0, {
                        'name': item['description'],
                        'quantity': item.get('quantity', 1),
                        'price_unit': item['price'],
                        'account_id': item.get('account_id')
                    })
                    for item in line_items
                ]
            }

            if due_date:
                invoice_data['invoice_date_due'] = due_date

            invoice_id = self._execute('account.move', 'create', invoice_data)
            logger.info(f"Created invoice ID: {invoice_id} for partner {partner_id}")
            return invoice_id

        except Exception as e:
            logger.error(f"Error creating invoice: {e}")
            raise

    def get_invoice(self, invoice_id: int) -> Dict[str, Any]:
        """
        Get invoice details.

        Args:
            invoice_id: Invoice ID

        Returns:
            dict: Invoice details
        """
        try:
            fields = [
                'name', 'partner_id', 'invoice_date', 'invoice_date_due',
                'amount_total', 'amount_residual', 'state', 'payment_state'
            ]

            invoices = self._execute(
                'account.move', 'read',
                [invoice_id], fields
            )

            if not invoices:
                logger.warning(f"Invoice {invoice_id} not found")
                return None

            return invoices[0]

        except Exception as e:
            logger.error(f"Error retrieving invoice {invoice_id}: {e}")
            raise

    def list_invoices(
        self,
        state: Optional[str] = None,
        partner_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        List invoices with optional filters.

        Args:
            state: Filter by state ('draft', 'posted', 'cancel')
            partner_id: Filter by partner ID

        Returns:
            list: List of invoice dictionaries
        """
        try:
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

            invoices = self._execute('account.move', 'read', invoice_ids, fields)
            logger.info(f"Retrieved {len(invoices)} invoices")
            return invoices

        except Exception as e:
            logger.error(f"Error listing invoices: {e}")
            raise

    def post_invoice(self, invoice_id: int) -> bool:
        """
        Post invoice (make it official).

        Args:
            invoice_id: Invoice ID

        Returns:
            bool: Success status
        """
        try:
            self._execute('account.move', 'action_post', [invoice_id])
            logger.info(f"Posted invoice ID: {invoice_id}")
            return True

        except Exception as e:
            logger.error(f"Error posting invoice {invoice_id}: {e}")
            raise

    def record_payment(
        self,
        invoice_id: int,
        amount: float,
        payment_date: Optional[str] = None
    ) -> int:
        """
        Record payment against invoice.

        Args:
            invoice_id: Invoice ID
            amount: Payment amount
            payment_date: Optional payment date (YYYY-MM-DD)

        Returns:
            int: Payment ID
        """
        try:
            if not payment_date:
                payment_date = datetime.now().strftime('%Y-%m-%d')

            # Get invoice to determine partner
            invoice = self.get_invoice(invoice_id)
            if not invoice:
                raise ValueError(f"Invoice {invoice_id} not found")

            payment_data = {
                'payment_type': 'inbound',
                'partner_type': 'customer',
                'partner_id': invoice['partner_id'][0],
                'amount': amount,
                'date': payment_date,
                'ref': f"Payment for {invoice['name']}"
            }

            payment_id = self._execute('account.payment', 'create', payment_data)

            # Post payment
            self._execute('account.payment', 'action_post', [payment_id])

            logger.info(f"Recorded payment ID: {payment_id} for invoice {invoice_id}")
            return payment_id

        except Exception as e:
            logger.error(f"Error recording payment: {e}")
            raise

    # ==================== Expense Management ====================

    def create_expense(
        self,
        category: str,
        amount: float,
        date: str,
        description: str,
        vendor: Optional[str] = None
    ) -> int:
        """
        Create expense entry (vendor bill).

        Args:
            category: Expense category
            amount: Expense amount
            date: Expense date (YYYY-MM-DD)
            description: Expense description
            vendor: Optional vendor name

        Returns:
            int: Expense ID
        """
        try:
            # Find or create vendor
            vendor_id = None
            if vendor:
                vendor_id = self.get_or_create_partner(vendor)

            # Create vendor bill
            expense_data = {
                'move_type': 'in_invoice',
                'invoice_date': date,
                'ref': description,
                'invoice_line_ids': [(0, 0, {
                    'name': f"{category}: {description}",
                    'quantity': 1,
                    'price_unit': amount
                })]
            }

            if vendor_id:
                expense_data['partner_id'] = vendor_id

            expense_id = self._execute('account.move', 'create', expense_data)
            logger.info(f"Created expense ID: {expense_id} - {category}: ${amount}")
            return expense_id

        except Exception as e:
            logger.error(f"Error creating expense: {e}")
            raise

    def list_expenses(
        self,
        start_date: str,
        end_date: str
    ) -> List[Dict[str, Any]]:
        """
        List expenses in date range.

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            list: List of expense dictionaries
        """
        try:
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

            expenses = self._execute('account.move', 'read', expense_ids, fields)
            logger.info(f"Retrieved {len(expenses)} expenses")
            return expenses

        except Exception as e:
            logger.error(f"Error listing expenses: {e}")
            raise

    # ==================== Revenue Reporting ====================

    def get_revenue(self, start_date: str, end_date: str) -> float:
        """
        Get total revenue in date range.

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            float: Total revenue
        """
        try:
            invoices = self.list_invoices()

            total = sum(
                inv['amount_total']
                for inv in invoices
                if inv['state'] == 'posted'
                and start_date <= inv['invoice_date'] <= end_date
            )

            logger.info(f"Revenue {start_date} to {end_date}: ${total:,.2f}")
            return total

        except Exception as e:
            logger.error(f"Error calculating revenue: {e}")
            raise

    def get_revenue_by_client(
        self,
        start_date: str,
        end_date: str
    ) -> Dict[str, float]:
        """
        Get revenue breakdown by client.

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            dict: Client name to revenue mapping
        """
        try:
            invoices = self.list_invoices()

            revenue_by_client = {}
            for inv in invoices:
                if (inv['state'] == 'posted' and
                    start_date <= inv['invoice_date'] <= end_date):
                    client_name = inv['partner_id'][1]  # [id, name]
                    revenue_by_client[client_name] = (
                        revenue_by_client.get(client_name, 0) + inv['amount_total']
                    )

            logger.info(f"Revenue by client: {len(revenue_by_client)} clients")
            return revenue_by_client

        except Exception as e:
            logger.error(f"Error calculating revenue by client: {e}")
            raise

    def get_outstanding_invoices(self) -> List[Dict[str, Any]]:
        """
        Get list of unpaid invoices.

        Returns:
            list: List of outstanding invoice dictionaries
        """
        try:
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

            invoices = self._execute('account.move', 'read', invoice_ids, fields)
            logger.info(f"Found {len(invoices)} outstanding invoices")
            return invoices

        except Exception as e:
            logger.error(f"Error retrieving outstanding invoices: {e}")
            raise
