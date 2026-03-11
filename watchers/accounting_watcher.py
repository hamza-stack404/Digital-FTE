"""
Accounting Watcher - Monitors Odoo_Sync folder for financial items
Processes invoices, expenses, and payments for Odoo integration.

Generated: 2026-03-11
Feature: Gold Tier - Accounting Watcher
"""

import os
import time
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
import shutil

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AccountingWatcher:
    """
    Monitors Odoo_Sync folder for financial items requiring processing.

    Workflow:
    1. Scan Odoo_Sync/Pending/ for new items
    2. Parse and validate financial data
    3. Create approval requests in Pending_Approval/
    4. Process approved items from Approved/
    5. Sync to Odoo via MCP server
    6. Move completed items to Done/
    """

    def __init__(self, vault_path: str):
        """Initialize accounting watcher."""
        self.vault_path = Path(vault_path)
        self.odoo_sync_path = self.vault_path / "Odoo_Sync"
        self.pending_path = self.odoo_sync_path / "Pending"
        self.pending_approval_path = self.vault_path / "Pending_Approval"
        self.approved_path = self.vault_path / "Approved"
        self.done_path = self.odoo_sync_path / "Done"

        # Ensure directories exist
        self.pending_path.mkdir(parents=True, exist_ok=True)
        self.done_path.mkdir(parents=True, exist_ok=True)

        logger.info(f"AccountingWatcher initialized for {vault_path}")

    def scan_pending_items(self) -> List[Path]:
        """
        Scan Pending folder for new financial items.

        Returns:
            list: List of file paths to process
        """
        try:
            items = []

            # Look for JSON files in Pending
            for file_path in self.pending_path.glob("*.json"):
                items.append(file_path)

            # Look for markdown files with financial data
            for file_path in self.pending_path.glob("*.md"):
                items.append(file_path)

            logger.info(f"Found {len(items)} pending items")
            return items

        except Exception as e:
            logger.error(f"Error scanning pending items: {e}")
            return []

    def parse_financial_item(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """
        Parse financial item from file.

        Args:
            file_path: Path to financial item file

        Returns:
            dict: Parsed financial data or None if invalid
        """
        try:
            if file_path.suffix == '.json':
                with open(file_path, 'r') as f:
                    data = json.load(f)
                return data

            elif file_path.suffix == '.md':
                # Parse markdown format
                with open(file_path, 'r') as f:
                    content = f.read()

                # Extract structured data from markdown
                data = self._parse_markdown_financial_item(content)
                return data

            else:
                logger.warning(f"Unsupported file format: {file_path.suffix}")
                return None

        except Exception as e:
            logger.error(f"Error parsing {file_path}: {e}")
            return None

    def _parse_markdown_financial_item(self, content: str) -> Dict[str, Any]:
        """
        Parse financial data from markdown format.

        Expected format:
        # Invoice/Expense
        Type: invoice/expense
        Client/Vendor: Name
        Amount: $100.00
        Description: Service description
        Date: YYYY-MM-DD
        """
        lines = content.strip().split('\n')
        data = {}

        for line in lines:
            if ':' in line and not line.startswith('#'):
                key, value = line.split(':', 1)
                key = key.strip().lower().replace(' ', '_')
                value = value.strip()

                # Clean amount
                if key == 'amount':
                    value = value.replace('$', '').replace(',', '')
                    value = float(value)

                data[key] = value

        return data

    def validate_financial_item(self, data: Dict[str, Any]) -> tuple[bool, str]:
        """
        Validate financial item data.

        Args:
            data: Financial item data

        Returns:
            tuple: (is_valid, error_message)
        """
        try:
            item_type = data.get('type', '').lower()

            if item_type == 'invoice':
                required = ['client', 'amount', 'description']
                for field in required:
                    if field not in data:
                        return False, f"Missing required field: {field}"

                if not isinstance(data['amount'], (int, float)) or data['amount'] <= 0:
                    return False, "Invalid amount"

            elif item_type == 'expense':
                required = ['category', 'amount', 'description', 'date']
                for field in required:
                    if field not in data:
                        return False, f"Missing required field: {field}"

                if not isinstance(data['amount'], (int, float)) or data['amount'] <= 0:
                    return False, "Invalid amount"

            elif item_type == 'payment':
                required = ['invoice_id', 'amount']
                for field in required:
                    if field not in data:
                        return False, f"Missing required field: {field}"

            else:
                return False, f"Unknown type: {item_type}"

            return True, ""

        except Exception as e:
            return False, str(e)

    def create_approval_request(self, data: Dict[str, Any], source_file: Path) -> bool:
        """
        Create approval request for financial item.

        Args:
            data: Financial item data
            source_file: Original file path

        Returns:
            bool: Success status
        """
        try:
            timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
            item_type = data.get('type', 'unknown')

            # Create approval request file
            approval_file = self.pending_approval_path / f"{timestamp}_{item_type}_approval.md"

            # Format approval request
            content = f"""# Financial Item Approval Request

**Type**: {data.get('type', 'Unknown')}
**Created**: {timestamp}
**Source**: {source_file.name}

## Details

"""

            if data.get('type') == 'invoice':
                content += f"""**Client**: {data.get('client', 'N/A')}
**Amount**: ${data.get('amount', 0):.2f}
**Description**: {data.get('description', 'N/A')}
**Due Date**: {data.get('due_date', 'Not specified')}

## Action Required

Review the invoice details above. If approved:
1. Move this file to /Approved/
2. The accounting watcher will create the invoice in Odoo

If rejected:
1. Delete this file or move to /Rejected/
2. Add notes explaining why
"""

            elif data.get('type') == 'expense':
                content += f"""**Category**: {data.get('category', 'N/A')}
**Amount**: ${data.get('amount', 0):.2f}
**Description**: {data.get('description', 'N/A')}
**Date**: {data.get('date', 'N/A')}
**Vendor**: {data.get('vendor', 'Not specified')}

## Action Required

Review the expense details above. If approved:
1. Move this file to /Approved/
2. The accounting watcher will record the expense in Odoo

If rejected:
1. Delete this file or move to /Rejected/
2. Add notes explaining why
"""

            # Add metadata
            content += f"""

---
**Metadata**:
```json
{json.dumps(data, indent=2)}
```
"""

            # Write approval request
            with open(approval_file, 'w') as f:
                f.write(content)

            logger.info(f"Created approval request: {approval_file.name}")
            return True

        except Exception as e:
            logger.error(f"Error creating approval request: {e}")
            return False

    def process_approved_items(self) -> int:
        """
        Process approved financial items.

        Returns:
            int: Number of items processed
        """
        try:
            processed = 0

            # Scan Approved folder
            for file_path in self.approved_path.glob("*_approval.md"):
                # Extract metadata from approval file
                with open(file_path, 'r') as f:
                    content = f.read()

                # Extract JSON metadata
                if '```json' in content:
                    json_start = content.index('```json') + 7
                    json_end = content.index('```', json_start)
                    json_str = content[json_start:json_end].strip()
                    data = json.loads(json_str)

                    # Process based on type
                    success = self._sync_to_odoo(data)

                    if success:
                        # Move to Done
                        done_file = self.done_path / file_path.name
                        shutil.move(str(file_path), str(done_file))
                        processed += 1
                        logger.info(f"Processed and moved to Done: {file_path.name}")
                    else:
                        logger.error(f"Failed to sync to Odoo: {file_path.name}")

            return processed

        except Exception as e:
            logger.error(f"Error processing approved items: {e}")
            return 0

    def _sync_to_odoo(self, data: Dict[str, Any]) -> bool:
        """
        Sync financial item to Odoo via MCP.

        Args:
            data: Financial item data

        Returns:
            bool: Success status
        """
        try:
            item_type = data.get('type')

            # In production, this would call the Odoo MCP server
            # For template, we log the action

            if item_type == 'invoice':
                logger.info(f"Would create invoice in Odoo: {data.get('client')} - ${data.get('amount')}")
                # MCP call: create_invoice(client_name=..., amount=..., description=...)

            elif item_type == 'expense':
                logger.info(f"Would record expense in Odoo: {data.get('category')} - ${data.get('amount')}")
                # MCP call: record_expense(category=..., amount=..., date=..., description=...)

            elif item_type == 'payment':
                logger.info(f"Would record payment in Odoo: Invoice {data.get('invoice_id')} - ${data.get('amount')}")
                # MCP call: record_payment(invoice_id=..., amount=...)

            # Simulate success
            return True

        except Exception as e:
            logger.error(f"Error syncing to Odoo: {e}")
            return False

    def run_watch_cycle(self):
        """Run one watch cycle."""
        try:
            logger.info("Starting accounting watch cycle")

            # Step 1: Scan for new pending items
            pending_items = self.scan_pending_items()

            # Step 2: Process each pending item
            for item_path in pending_items:
                data = self.parse_financial_item(item_path)

                if not data:
                    logger.warning(f"Could not parse: {item_path.name}")
                    continue

                # Validate
                is_valid, error = self.validate_financial_item(data)

                if not is_valid:
                    logger.error(f"Invalid item {item_path.name}: {error}")
                    continue

                # Create approval request
                success = self.create_approval_request(data, item_path)

                if success:
                    # Move original to Done
                    done_file = self.done_path / f"processed_{item_path.name}"
                    shutil.move(str(item_path), str(done_file))

            # Step 3: Process approved items
            processed = self.process_approved_items()
            logger.info(f"Processed {processed} approved items")

            logger.info("Accounting watch cycle complete")

        except Exception as e:
            logger.error(f"Error in watch cycle: {e}")

    def run(self, interval_seconds: int = 300):
        """
        Run watcher continuously.

        Args:
            interval_seconds: Seconds between watch cycles (default: 5 minutes)
        """
        logger.info(f"Starting accounting watcher (interval: {interval_seconds}s)")

        while True:
            try:
                self.run_watch_cycle()
                time.sleep(interval_seconds)

            except KeyboardInterrupt:
                logger.info("Accounting watcher stopped by user")
                break
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                time.sleep(interval_seconds)


if __name__ == "__main__":
    import sys

    vault_path = os.path.expanduser("~/AI_Employee_Vault")

    if len(sys.argv) > 1:
        vault_path = sys.argv[1]

    watcher = AccountingWatcher(vault_path)
    watcher.run()
