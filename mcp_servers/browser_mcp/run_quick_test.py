#!/usr/bin/env python3
"""
Quick test of Digital FTE components without external services
"""
import sys
from pathlib import Path

print("=" * 70)
print("DIGITAL FTE - COMPONENT TEST")
print("=" * 70)

# Test 1: Business Intelligence
print("\n[TEST 1] Business Intelligence")
sys.path.insert(0, 'business_intelligence')
try:
    from data_collector import DataCollector
    from analyzer import Analyzer
    from briefing_generator import BriefingGenerator
    
    print("  [OK] All BI modules import successfully")
    
    # Try to generate a briefing
    gen = BriefingGenerator()
    print("  [OK] BriefingGenerator can initialize")
    
except Exception as e:
    print(f"  [FAIL] {e}")

# Test 2: Watchers
print("\n[TEST 2] Gold Tier Watchers")
sys.path.insert(0, 'watchers')
try:
    from accounting_watcher import AccountingWatcher
    from facebook_watcher import FacebookWatcher
    from instagram_watcher import InstagramWatcher
    
    print("  [OK] All Gold watchers import successfully")
    
    # Try to initialize one
    watcher = AccountingWatcher('~/AI_Employee_Vault')
    print("  [OK] AccountingWatcher can initialize")
    
except Exception as e:
    print(f"  [FAIL] {e}")

# Test 3: MCP Clients
print("\n[TEST 3] MCP Clients")
sys.path.insert(0, 'mcp_servers/odoo_mcp')
try:
    from odoo_client import OdooClient
    print("  [OK] OdooClient imports")
except Exception as e:
    print(f"  [FAIL] Odoo: {e}")

sys.path.insert(0, 'mcp_servers/browser_mcp')
try:
    from calendar_client import CalendarClient
    print("  [OK] CalendarClient imports")
except Exception as e:
    print(f"  [FAIL] Calendar: {e}")

# Test 4: Vault Structure
print("\n[TEST 4] Vault Structure")
vault = Path.home() / 'AI_Employee_Vault'
if vault.exists():
    print(f"  [OK] Vault exists at {vault}")
    
    folders = ['Needs_Action', 'Approved', 'Pending_Approval', 'Logs', 'Briefings']
    for folder in folders:
        path = vault / folder
        exists = "✓" if path.exists() else "✗"
        print(f"  {exists} {folder}")
else:
    print(f"  [FAIL] Vault not found at {vault}")

# Test 5: Recent Activity
print("\n[TEST 5] Recent Activity")
log_file = vault / 'Logs' / 'orchestrator_gold.log'
if log_file.exists():
    import os
    size = os.path.getsize(log_file)
    mtime = os.path.getmtime(log_file)
    from datetime import datetime
    mod_time = datetime.fromtimestamp(mtime)
    
    print(f"  [OK] Gold orchestrator log exists")
    print(f"      Size: {size/1024:.1f} KB")
    print(f"      Last modified: {mod_time}")
    
    # Check if it ran today
    if mod_time.date() == datetime.now().date():
        print("  [OK] System ran TODAY!")
    else:
        print(f"  [INFO] Last run: {mod_time.date()}")
else:
    print("  [INFO] No orchestrator log found")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)

