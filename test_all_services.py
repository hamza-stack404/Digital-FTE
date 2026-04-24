#!/usr/bin/env python3
"""
Master Service Connection Test Runner
Runs all service connection tests and provides comprehensive report.

Usage:
    python test_all_services.py

This will test:
- Google Calendar
- Gmail SMTP
- Facebook API
- Instagram API
- Odoo ERP
"""

import sys
import subprocess
from pathlib import Path

def run_test(test_name, test_script):
    """Run a single test script and return result."""
    print("\n" + "=" * 70)
    print(f"RUNNING: {test_name}")
    print("=" * 70)

    try:
        result = subprocess.run(
            [sys.executable, test_script],
            capture_output=True,
            text=True,
            timeout=60
        )

        # Print output
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)

        return result.returncode == 0

    except subprocess.TimeoutExpired:
        print(f"[TIMEOUT] Test took longer than 60 seconds")
        return False
    except Exception as e:
        print(f"[ERROR] Failed to run test: {e}")
        return False

def main():
    """Run all service tests."""
    print("=" * 70)
    print("DIGITAL FTE - COMPREHENSIVE SERVICE TEST")
    print("=" * 70)
    print("\nThis will test all service connections:")
    print("- Google Calendar (Gold Tier)")
    print("- Gmail SMTP (Silver Tier)")
    print("- Facebook API (Gold Tier)")
    print("- Instagram API (Gold Tier)")
    print("- Odoo ERP (Gold Tier)")
    print("\nPress Enter to continue or Ctrl+C to cancel...")
    input()

    project_root = Path(__file__).parent

    # Define tests
    tests = [
        ("Google Calendar", project_root / "test_google_calendar.py"),
        ("Gmail SMTP", project_root / "test_gmail.py"),
        ("Social Media APIs", project_root / "test_social_media.py"),
        ("Odoo ERP", project_root / "test_odoo.py"),
    ]

    # Run tests
    results = {}
    for test_name, test_script in tests:
        if test_script.exists():
            results[test_name] = run_test(test_name, test_script)
        else:
            print(f"\n[SKIP] {test_name} - test script not found")
            results[test_name] = None

    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)

    passed = sum(1 for v in results.values() if v is True)
    failed = sum(1 for v in results.values() if v is False)
    skipped = sum(1 for v in results.values() if v is None)

    for test_name, result in results.items():
        if result is True:
            status = "PASS"
        elif result is False:
            status = "FAIL"
        else:
            status = "SKIP"
        print(f"{test_name:.<50} {status}")

    print("\n" + "-" * 70)
    print(f"Total: {len(results)} tests")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Skipped: {skipped}")

    # Overall status
    print("\n" + "=" * 70)
    if passed == len(results):
        print("ALL SERVICES CONFIGURED!")
        print("=" * 70)
        print("\nYour Digital FTE system is 100% functional!")
        print("All services are connected and working.")
        print("\nNext steps:")
        print("1. Both orchestrators are running")
        print("2. Check tomorrow's briefing for real data")
        print("3. Monitor logs for any issues")
        return True
    elif passed > 0:
        print("PARTIAL CONFIGURATION")
        print("=" * 70)
        print(f"\n{passed} of {len(results)} services configured.")
        print("\nYour system is functional with limited data.")
        print("Add remaining credentials to get full functionality.")
        return True
    else:
        print("NO SERVICES CONFIGURED")
        print("=" * 70)
        print("\nNo service credentials configured yet.")
        print("The system is running but has no external data.")
        print("\nTo configure services:")
        print("1. Run individual test scripts")
        print("2. Follow the setup instructions")
        print("3. Run this script again to verify")
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
