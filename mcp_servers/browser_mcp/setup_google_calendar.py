#!/usr/bin/env python3
"""
Google Calendar Setup and Test Script
"""
import sys
import os
from pathlib import Path

# Add mcp_servers/browser_mcp to Python path
project_root = Path(__file__).parent.absolute()
mcp_path = project_root / 'mcp_servers' / 'browser_mcp'
sys.path.insert(0, str(mcp_path))

def main():
    print("=" * 70)
    print("GOOGLE CALENDAR SETUP")
    print("=" * 70)
    
    # Import calendar client
    try:
        from calendar_client import CalendarClient
        print("\n[OK] CalendarClient module loaded")
    except Exception as e:
        print(f"\n[ERROR] Failed to import: {e}")
        return False
    
    # Check for credentials
    creds_path = project_root / 'google_credentials.json'
    
    print(f"\n[CHECK] Looking for credentials:")
    print(f"  {creds_path}")
    
    if not creds_path.exists():
        print("\n" + "=" * 70)
        print("SETUP REQUIRED: Credentials Not Found")
        print("=" * 70)
        print("\nYou need to create Google Calendar OAuth credentials.")
        print("\nQUICK STEPS:")
        print("1. Visit: https://console.cloud.google.com/")
        print("2. Create project or select existing")
        print("3. Enable 'Google Calendar API'")
        print("4. Create OAuth credentials (Desktop app)")
        print("5. Download JSON file")
        print("6. Save as: google_credentials.json")
        print(f"   Location: {creds_path}")
        print("\n7. Run this script again")
        print("\nSee GOOGLE_CALENDAR_SETUP_GUIDE.md for detailed instructions")
        return False
    
    print("[OK] Credentials found")
    
    # Test connection
    print("\n" + "=" * 70)
    print("TESTING CONNECTION")
    print("=" * 70)
    
    try:
        print("\n[1/3] Initializing client...")
        client = CalendarClient()
        
        print("[2/3] Authenticating...")
        print("      (Browser will open for authorization)")
        client.authenticate()
        print("[OK] Authenticated")
        
        print("[3/3] Fetching events...")
        events = client.get_upcoming_events(days_ahead=7, max_results=10)
        print(f"[OK] Found {len(events)} events")
        
        if events:
            print("\nUpcoming events:")
            for event in events[:5]:
                summary = event.get('summary', 'No title')
                start = event.get('start', {})
                date_str = start.get('dateTime', start.get('date', ''))
                print(f"  - {summary} ({date_str})")
        else:
            print("\n  No events (calendar may be empty)")
        
        print("\n" + "=" * 70)
        print("SUCCESS! Calendar is working!")
        print("=" * 70)
        print("\nNext: Run orchestrator to see calendar data in briefings")
        print("  python orchestrator_gold.py")
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
