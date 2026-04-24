#!/usr/bin/env python3
"""
System Health Check
Validates entire Digital FTE system health and configuration.

Usage:
    python system_health_check.py

Checks:
- Orchestrator status
- Watcher status
- Service connections
- Log files
- Vault structure
- Recent activity
"""

import sys
import os
import subprocess
from pathlib import Path
from datetime import datetime, timedelta

def check_orchestrators():
    """Check if orchestrators are running."""
    print("\n" + "=" * 70)
    print("ORCHESTRATOR STATUS")
    print("=" * 70)

    results = {}

    # Check Gold orchestrator
    print("\n1. Gold Tier Orchestrator:")
    gold_log = Path.home() / "AI_Employee_Vault" / "Logs" / "orchestrator_gold.log"

    if gold_log.exists():
        # Check recent activity (last 5 minutes)
        mtime = datetime.fromtimestamp(gold_log.stat().st_mtime)
        age = datetime.now() - mtime

        if age < timedelta(minutes=5):
            print(f"   [OK] Active (last log: {age.seconds}s ago)")
            results['gold_orchestrator'] = True
        else:
            print(f"   [WARN] Inactive (last log: {age} ago)")
            results['gold_orchestrator'] = False
    else:
        print("   [FAIL] Log file not found")
        results['gold_orchestrator'] = False

    # Check Silver orchestrator
    print("\n2. Silver Tier Orchestrator:")
    silver_log = Path.home() / "AI_Employee_Vault" / "Logs" / "orchestrator.log"
    silver_temp_log = Path("/tmp/silver_orchestrator.log")

    log_to_check = silver_temp_log if silver_temp_log.exists() else silver_log

    if log_to_check.exists():
        mtime = datetime.fromtimestamp(log_to_check.stat().st_mtime)
        age = datetime.now() - mtime

        if age < timedelta(minutes=5):
            print(f"   [OK] Active (last log: {age.seconds}s ago)")
            results['silver_orchestrator'] = True
        else:
            print(f"   [WARN] Inactive (last log: {age} ago)")
            results['silver_orchestrator'] = False
    else:
        print("   [FAIL] Log file not found")
        results['silver_orchestrator'] = False

    return results

def check_vault_structure():
    """Check vault directory structure."""
    print("\n" + "=" * 70)
    print("VAULT STRUCTURE")
    print("=" * 70)

    vault_path = Path.home() / "AI_Employee_Vault"
    required_folders = [
        "Needs_Action",
        "Pending_Approval",
        "Approved",
        "Rejected",
        "Done",
        "Logs",
        "Briefings",
        "Config"
    ]

    results = {}
    for folder in required_folders:
        folder_path = vault_path / folder
        if folder_path.exists():
            print(f"   [OK] {folder}")
            results[folder] = True
        else:
            print(f"   [FAIL] {folder} - missing")
            results[folder] = False

    return results

def check_recent_activity():
    """Check for recent system activity."""
    print("\n" + "=" * 70)
    print("RECENT ACTIVITY")
    print("=" * 70)

    vault_path = Path.home() / "AI_Employee_Vault"

    # Check latest briefing
    print("\n1. Latest Briefing:")
    briefings_path = Path("Vault/Briefings")
    if briefings_path.exists():
        briefings = sorted(briefings_path.glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
        if briefings:
            latest = briefings[0]
            mtime = datetime.fromtimestamp(latest.stat().st_mtime)
            age = datetime.now() - mtime
            print(f"   [OK] {latest.name}")
            print(f"   Generated: {age.days} days ago")
        else:
            print("   [WARN] No briefings found")
    else:
        print("   [FAIL] Briefings directory not found")

    # Check action items
    print("\n2. Action Items:")
    needs_action = vault_path / "Needs_Action"
    if needs_action.exists():
        items = list(needs_action.glob("*.md"))
        print(f"   Needs_Action: {len(items)} items")

    pending = vault_path / "Pending_Approval"
    if pending.exists():
        items = list(pending.glob("*.md"))
        print(f"   Pending_Approval: {len(items)} items")

    # Check logs
    print("\n3. Log Files:")
    logs_path = vault_path / "Logs"
    if logs_path.exists():
        logs = list(logs_path.glob("*.log"))
        print(f"   Total log files: {len(logs)}")

        # Check for recent errors
        gold_log = logs_path / "orchestrator_gold.log"
        if gold_log.exists():
            with open(gold_log, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
                recent_errors = [l for l in lines[-100:] if 'ERROR' in l]
                if recent_errors:
                    print(f"   [WARN] {len(recent_errors)} errors in last 100 lines")
                else:
                    print("   [OK] No recent errors")

def check_credentials():
    """Check which service credentials are configured."""
    print("\n" + "=" * 70)
    print("SERVICE CREDENTIALS")
    print("=" * 70)

    project_root = Path.cwd()
    results = {}

    # Google Calendar
    print("\n1. Google Calendar:")
    if (project_root / "google_credentials.json").exists():
        print("   [OK] Credentials file found")
        results['google_calendar'] = True
    else:
        print("   [SKIP] Not configured")
        results['google_calendar'] = False

    # Gmail
    print("\n2. Gmail SMTP:")
    if (project_root / ".env.silver").exists():
        print("   [OK] .env.silver file found")
        results['gmail'] = True
    else:
        print("   [SKIP] Not configured")
        results['gmail'] = False

    # Facebook/Instagram
    print("\n3. Social Media:")
    if (project_root / ".env.gold").exists():
        from dotenv import load_dotenv
        load_dotenv(project_root / ".env.gold")

        fb_token = os.getenv('FACEBOOK_ACCESS_TOKEN', '')
        ig_token = os.getenv('INSTAGRAM_ACCESS_TOKEN', '')

        if fb_token and fb_token != 'your-facebook-access-token':
            print("   [OK] Facebook configured")
            results['facebook'] = True
        else:
            print("   [SKIP] Facebook not configured")
            results['facebook'] = False

        if ig_token and ig_token != 'your-instagram-access-token':
            print("   [OK] Instagram configured")
            results['instagram'] = True
        else:
            print("   [SKIP] Instagram not configured")
            results['instagram'] = False
    else:
        print("   [SKIP] .env.gold not found")
        results['facebook'] = False
        results['instagram'] = False

    # Odoo
    print("\n4. Odoo ERP:")
    if (project_root / ".env.gold").exists():
        from dotenv import load_dotenv
        load_dotenv(project_root / ".env.gold")

        odoo_url = os.getenv('ODOO_URL', '')
        if odoo_url and odoo_url != 'http://localhost:8069':
            print("   [OK] Odoo configured")
            results['odoo'] = True
        else:
            print("   [SKIP] Odoo not configured")
            results['odoo'] = False
    else:
        results['odoo'] = False

    return results

def main():
    """Run complete system health check."""
    print("=" * 70)
    print("DIGITAL FTE - SYSTEM HEALTH CHECK")
    print("=" * 70)
    print(f"\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Run checks
    orchestrator_results = check_orchestrators()
    vault_results = check_vault_structure()
    check_recent_activity()
    credential_results = check_credentials()

    # Overall summary
    print("\n" + "=" * 70)
    print("OVERALL SYSTEM HEALTH")
    print("=" * 70)

    total_checks = 0
    passed_checks = 0

    # Orchestrators
    print("\nOrchestrators:")
    for name, status in orchestrator_results.items():
        total_checks += 1
        if status:
            passed_checks += 1
            print(f"  {name}: RUNNING")
        else:
            print(f"  {name}: STOPPED")

    # Vault structure
    vault_ok = all(vault_results.values())
    total_checks += 1
    if vault_ok:
        passed_checks += 1
        print("\nVault Structure: OK")
    else:
        print("\nVault Structure: INCOMPLETE")

    # Credentials
    print("\nService Connections:")
    for name, status in credential_results.items():
        total_checks += 1
        if status:
            passed_checks += 1
            print(f"  {name}: CONFIGURED")
        else:
            print(f"  {name}: NOT CONFIGURED")

    # Final score
    percentage = (passed_checks / total_checks * 100) if total_checks > 0 else 0
    print("\n" + "=" * 70)
    print(f"HEALTH SCORE: {passed_checks}/{total_checks} ({percentage:.0f}%)")
    print("=" * 70)

    if percentage >= 80:
        print("\nStatus: EXCELLENT - System is fully operational")
        return True
    elif percentage >= 60:
        print("\nStatus: GOOD - System is mostly operational")
        return True
    elif percentage >= 40:
        print("\nStatus: FAIR - System needs configuration")
        return False
    else:
        print("\nStatus: POOR - System needs attention")
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nHealth check cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
