#!/usr/bin/env python3
"""
Odoo ERP Connection Test
Tests Odoo connection for Gold Tier accounting integration.

Usage:
    python test_odoo.py

Requirements:
    - .env.gold file with Odoo credentials
    - Odoo server running and accessible
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

def test_odoo_connection():
    """Test Odoo ERP connection."""
    print("=" * 70)
    print("ODOO ERP CONNECTION TEST")
    print("=" * 70)

    # Check for .env.gold file
    env_file = Path(__file__).parent / '.env.gold'
    print(f"\n1. Checking for .env.gold file...")
    print(f"   Location: {env_file}")

    if not env_file.exists():
        print("   [FAIL] .env.gold file not found!")
        return False

    print("   [OK] .env.gold file found")

    # Load environment variables
    print("\n2. Loading Odoo credentials...")
    load_dotenv(env_file)

    odoo_url = os.getenv('ODOO_URL', '')
    odoo_db = os.getenv('ODOO_DB', '')
    odoo_username = os.getenv('ODOO_USERNAME', '')
    odoo_password = os.getenv('ODOO_PASSWORD', '')

    if not all([odoo_url, odoo_db, odoo_username, odoo_password]):
        print("   [FAIL] Odoo credentials incomplete in .env.gold")
        print("\n   Required variables:")
        print("   - ODOO_URL (e.g., http://localhost:8069)")
        print("   - ODOO_DB (database name)")
        print("   - ODOO_USERNAME")
        print("   - ODOO_PASSWORD")
        return False

    print(f"   [OK] URL: {odoo_url}")
    print(f"   [OK] Database: {odoo_db}")
    print(f"   [OK] Username: {odoo_username}")
    print(f"   [OK] Password: {'*' * len(odoo_password)} (hidden)")

    # Test XML-RPC connection
    print("\n3. Testing Odoo XML-RPC connection...")
    try:
        import xmlrpc.client

        # Test common endpoint
        common = xmlrpc.client.ServerProxy(f'{odoo_url}/xmlrpc/2/common')
        version = common.version()

        print(f"   [OK] Connected to Odoo")
        print(f"   [OK] Server version: {version.get('server_version', 'Unknown')}")
        print(f"   [OK] Protocol version: {version.get('protocol_version', 'Unknown')}")

    except ConnectionRefusedError:
        print("   [FAIL] Connection refused - Odoo server not running?")
        print("\n   To fix:")
        print("   1. Start Odoo server")
        print("   2. Verify URL is correct")
        print("   3. Check firewall settings")
        return False
    except Exception as e:
        print(f"   [FAIL] Connection error: {e}")
        return False

    # Test authentication
    print("\n4. Testing authentication...")
    try:
        uid = common.authenticate(odoo_db, odoo_username, odoo_password, {})

        if uid:
            print(f"   [OK] Authentication successful")
            print(f"   [OK] User ID: {uid}")
        else:
            print("   [FAIL] Authentication failed - wrong credentials?")
            return False

    except Exception as e:
        print(f"   [FAIL] Authentication error: {e}")
        return False

    # Test object endpoint
    print("\n5. Testing Odoo object access...")
    try:
        models = xmlrpc.client.ServerProxy(f'{odoo_url}/xmlrpc/2/object')

        # Try to read partner count (basic test)
        partner_count = models.execute_kw(
            odoo_db, uid, odoo_password,
            'res.partner', 'search_count',
            [[]]
        )

        print(f"   [OK] Object access working")
        print(f"   [OK] Found {partner_count} partners in database")

    except Exception as e:
        print(f"   [FAIL] Object access error: {e}")
        return False

    # Test invoice access (accounting module)
    print("\n6. Testing accounting module access...")
    try:
        invoice_count = models.execute_kw(
            odoo_db, uid, odoo_password,
            'account.move', 'search_count',
            [[('move_type', 'in', ['out_invoice', 'in_invoice'])]]
        )

        print(f"   [OK] Accounting module accessible")
        print(f"   [OK] Found {invoice_count} invoices")

    except Exception as e:
        print(f"   [WARN] Accounting module error: {e}")
        print("   This may be normal if accounting module not installed")

    # Success
    print("\n" + "=" * 70)
    print("SUCCESS! Odoo ERP is fully configured!")
    print("=" * 70)
    print("\nWhat happens next:")
    print("- Financial data will appear in briefings")
    print("- Revenue and expenses will be tracked")
    print("- Invoice status will be monitored")
    print("- Profit margins will be calculated")
    print("\nTo see it in action:")
    print("  Check tomorrow's briefing in Vault/Briefings/")

    return True

if __name__ == "__main__":
    try:
        success = test_odoo_connection()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
