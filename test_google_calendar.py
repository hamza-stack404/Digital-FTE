#!/usr/bin/env python3
"""
Google Calendar Connection Test
Tests Google Calendar API connection and retrieves sample events.

Usage:
    python test_google_calendar.py

Requirements:
    - google_credentials.json in project root
    - Google Calendar API enabled in Google Cloud Console
"""

import sys
import os
from pathlib import Path

# Add mcp_servers to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / 'mcp_servers' / 'browser_mcp'))

def test_calendar_connection():
    """Test Google Calendar connection."""
    print("=" * 70)
    print("GOOGLE CALENDAR CONNECTION TEST")
    print("=" * 70)

    # Check for credentials file
    creds_file = project_root / 'google_credentials.json'
    print(f"\n1. Checking for credentials file...")
    print(f"   Location: {creds_file}")

    if not creds_file.exists():
        print("   [FAIL] Credentials file not found!")
        print("\n   To fix:")
        print("   1. Go to https://console.cloud.google.com/")
        print("   2. Create OAuth credentials (Desktop app)")
        print("   3. Download as google_credentials.json")
        print("   4. Place in project root")
        return False

    print("   [OK] Credentials file found")

    # Try to import calendar client
    print("\n2. Importing calendar client...")
    try:
        from calendar_client import CalendarClient
        print("   [OK] CalendarClient imported successfully")
    except Exception as e:
        print(f"   [FAIL] Import error: {e}")
        return False

    # Try to initialize client
    print("\n3. Initializing calendar client...")
    try:
        client = CalendarClient()
        print("   [OK] Client initialized")
    except Exception as e:
        print(f"   [FAIL] Initialization error: {e}")
        return False

    # Try to authenticate
    print("\n4. Authenticating with Google...")
    print("   (Browser window may open for authorization)")
    try:
        client.authenticate()
        print("   [OK] Authentication successful")
    except Exception as e:
        print(f"   [FAIL] Authentication error: {e}")
        return False

    # Try to fetch events
    print("\n5. Fetching calendar events...")
    try:
        events = client.get_upcoming_events(days_ahead=7, max_results=10)
        print(f"   [OK] Retrieved {len(events)} events")

        if events:
            print("\n   Sample events:")
            for i, event in enumerate(events[:5], 1):
                summary = event.get('summary', 'No title')
                start = event.get('start', {})
                date_str = start.get('dateTime', start.get('date', 'No date'))
                print(f"   {i}. {summary}")
                print(f"      {date_str}")
        else:
            print("\n   No upcoming events found")
            print("   (This is normal if your calendar is empty)")

    except Exception as e:
        print(f"   [FAIL] Failed to fetch events: {e}")
        return False

    # Success
    print("\n" + "=" * 70)
    print("SUCCESS! Google Calendar is fully configured!")
    print("=" * 70)
    print("\nWhat happens next:")
    print("- Calendar data will appear in daily briefings")
    print("- Meeting hours will be tracked automatically")
    print("- Time utilization metrics will be calculated")
    print("\nTo see it in action:")
    print("  Check tomorrow's briefing in Vault/Briefings/")

    return True

if __name__ == "__main__":
    try:
        success = test_calendar_connection()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
