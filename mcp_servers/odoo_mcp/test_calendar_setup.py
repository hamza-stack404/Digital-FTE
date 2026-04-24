#!/usr/bin/env python3
"""
Test script to set up and verify Google Calendar connection.
"""
import sys
import os
from pathlib import Path

# Add mcp_servers/browser_mcp to path
mcp_path = Path(__file__).parent / 'mcp_servers' / 'browser_mcp'
sys.path.insert(0, str(mcp_path))

def check_credentials():
    """Check if credentials file exists."""
    project_root = Path(__file__).parent
    cred_locations = [
        project_root / 'google_credentials.json',
        project_root / 'Config' / 'google_credentials.json',
        mcp_path / 'credentials.json',
    ]
    
    for loc in cred_locations:
        if loc.exists():
            print(f"[FOUND] Credentials at: {loc}")
            return loc
    
    print("[NOT FOUND] No credentials file found")
    print("\nExpected location:")
    print(f"  {project_root / 'google_credentials.json'}")
    return None

def test_calendar_import():
    """Test if calendar client can be imported."""
    try:
        from calendar_client import CalendarClient
        print("[OK] CalendarClient imports successfully")
        return True
    except Exception as e:
        print(f"[FAIL] CalendarClient import failed: {e}")
        return False

def test_calendar_connection():
    """Test actual calendar connection."""
    try:
        from calendar_client import CalendarClient
        
        print("\nAttempting to connect to Google Calendar...")
        client = CalendarClient()
        
        print("[OK] CalendarClient initialized")
        print("\nAuthenticating with Google...")
        
        # This will trigger OAuth flow if needed
        client.authenticate()
        
        print("[OK] Authentication successful")
        print("\nFetching upcoming events...")
        
        events = client.get_upcoming_events(max_results=5)
        
        print(f"[SUCCESS] Retrieved {len(events)} events")
        if events:
            print("\nSample events:")
            for event in events[:3]:
                summary = event.get('summary', 'No title')
                start = event.get('start', {}).get('dateTime', event.get('start', {}).get('date', 'No date'))
                print(f"  - {summary} ({start})")
        else:
            print("  (No upcoming events - calendar may be empty)")
        
        return True
        
    except FileNotFoundError as e:
        print(f"[FAIL] {e}")
        return False
    except Exception as e:
        print(f"[FAIL] Connection test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("Google Calendar Setup Test")
    print("=" * 60)
    
    print("\n1. Testing calendar client import...")
    if not test_calendar_import():
        print("\n[ERROR] Cannot proceed - import failed")
        print("Check that mcp_servers/browser_mcp/calendar_client.py exists")
        sys.exit(1)
    
    print("\n2. Checking for credentials file...")
    creds = check_credentials()
    
    if not creds:
        print("\n" + "=" * 60)
        print("SETUP REQUIRED")
        print("=" * 60)
        print("\nYou need to create Google Calendar credentials.")
        print("\nFollow these steps:")
        print("1. Go to: https://console.cloud.google.com/")
        print("2. Create project: 'Digital FTE Calendar'")
        print("3. Enable: Google Calendar API")
        print("4. Create OAuth credentials (Desktop app)")
        print("5. Download as: google_credentials.json")
        print("6. Save to: " + str(Path(__file__).parent / 'google_credentials.json'))
        print("\nSee GOOGLE_CALENDAR_SETUP_GUIDE.md for detailed instructions")
        print("\nOnce you have the file, run this script again:")
        print("  python test_calendar_setup.py")
        sys.exit(0)
    
    print("\n3. Testing calendar connection...")
    if test_calendar_connection():
        print("\n" + "=" * 60)
        print("[SUCCESS] Google Calendar is fully configured!")
        print("=" * 60)
        print("\nNext steps:")
        print("- Calendar data will now appear in weekly briefings")
        print("- Run: python orchestrator_gold.py")
        print("- Check: Vault/Briefings/ for updated reports")
    else:
        print("\n[PARTIAL] Credentials exist but connection failed")
        print("You may need to:")
        print("- Re-download credentials from Google Cloud Console")
        print("- Check that Calendar API is enabled")
        print("- Delete .google_token.pickle and try again")

