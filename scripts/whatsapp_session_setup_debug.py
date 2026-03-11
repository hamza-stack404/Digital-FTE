#!/usr/bin/env python3
"""
WhatsApp Session Setup - DEBUG VERSION
Adds extra logging and window management to help diagnose browser visibility issues.
"""

import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

# Configuration
SESSION_DIR = Path.home() / "whatsapp_session"
SESSION_FILE = SESSION_DIR / "session.json"

def setup_whatsapp_session():
    """Set up WhatsApp session with QR code scanning - DEBUG VERSION."""

    print("=" * 70)
    print("WhatsApp Session Setup - DEBUG MODE")
    print("=" * 70)
    print()
    print("This debug version will:")
    print("1. Show detailed logging of each step")
    print("2. Try to make the browser window more visible")
    print("3. Provide extra guidance for QR code scanning")
    print()
    print("PREREQUISITES:")
    print("- WhatsApp installed on your phone")
    print("- Phone connected to internet")
    print("- Phone nearby (you'll scan a QR code)")
    print()

    input("Press Enter to continue...")
    print()

    # Create session directory
    SESSION_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[DEBUG] Session directory: {SESSION_DIR}")

    print()
    print("[STEP 1] Starting Playwright...")

    with sync_playwright() as p:
        print("[STEP 2] Launching Chromium browser...")
        print("[DEBUG] This should open a visible browser window")
        print()

        browser = p.chromium.launch(
            headless=False,
            args=[
                '--start-maximized',
                '--force-device-scale-factor=1'
            ]
        )

        print("[SUCCESS] Browser process started!")
        print()
        print(">>> LOOK FOR THE BROWSER WINDOW NOW <<<")
        print(">>> Check your taskbar if you don't see it <<<")
        print()

        time.sleep(2)

        print("[STEP 3] Creating browser context...")
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )

        print("[STEP 4] Creating new page...")
        page = context.new_page()

        print("[STEP 5] Navigating to WhatsApp Web...")
        print("[DEBUG] URL: https://web.whatsapp.com")
        print()

        page.goto('https://web.whatsapp.com')

        print("[SUCCESS] WhatsApp Web loaded!")
        print()
        print("=" * 70)
        print("BROWSER WINDOW STATUS CHECK")
        print("=" * 70)
        print()
        print("Can you see a browser window with WhatsApp Web?")
        print("You should see a large QR code in the center.")
        print()

        response = input("Can you see the browser window with QR code? (yes/no): ").lower()

        if response not in ['yes', 'y']:
            print()
            print("[WARNING] Browser window not visible!")
            print()
            print("Quick fixes:")
            print("1. Press Alt+Tab to find the window")
            print("2. Check Windows taskbar for Chrome/Chromium")
            print("3. Check other monitors if you have multiple")
            print()
            print("The browser IS running. Let's continue anyway...")
            print()

        print()
        print("=" * 70)
        print("SCAN QR CODE WITH YOUR PHONE")
        print("=" * 70)
        print()
        print("Steps to scan:")
        print()
        print("ON YOUR PHONE:")
        print("  1. Open WhatsApp app")
        print("  2. Tap the menu icon:")
        print("     - Android: Three dots (⋮) in top right")
        print("     - iPhone: Settings tab in bottom right")
        print("  3. Tap 'Linked Devices'")
        print("  4. Tap 'Link a Device'")
        print("  5. Point camera at the QR code on screen")
        print()
        print("WHAT HAPPENS NEXT:")
        print("  - Phone will vibrate/beep when successful")
        print("  - Browser will show your WhatsApp chats")
        print("  - This script will detect the connection automatically")
        print()
        print("Waiting for QR code scan...")
        print("(You have 2 minutes - no rush)")
        print()

        try:
            print("[STEP 6] Waiting for successful scan...")
            print("[DEBUG] Looking for chat list element...")

            # Wait for the chat list to appear (indicates successful login)
            page.wait_for_selector('[data-testid="chat-list"]', timeout=120000)  # 2 minutes

            print()
            print("[SUCCESS] QR code scanned successfully!")
            print("WhatsApp Web is now connected.")
            print()

            # Wait for full initialization
            print("[STEP 7] Waiting for WhatsApp to fully load...")
            time.sleep(5)
            print("[SUCCESS] WhatsApp fully loaded!")

        except Exception as e:
            print()
            print(f"[WARNING] Timeout or error: {e}")
            print()
            print("Possible reasons:")
            print("- QR code was not scanned within 2 minutes")
            print("- WhatsApp Web interface changed")
            print("- Network connection issues")
            print()
            print("Did you successfully scan the QR code?")
            print("(Check if you can see your chats in the browser)")
            print()
            response = input("Did you scan the QR code successfully? (y/n): ")
            if response.lower() != 'y':
                print("Setup cancelled.")
                browser.close()
                return False

        print()
        print("[STEP 8] Saving session...")

        # Save session state
        context.storage_state(path=str(SESSION_FILE))

        print(f"[SUCCESS] Session saved to: {SESSION_FILE}")
        print()
        print("[STEP 9] Closing browser...")
        browser.close()

        print()
        print("=" * 70)
        print("WHATSAPP SESSION SETUP COMPLETE")
        print("=" * 70)
        print()
        print("Session location:", SESSION_FILE)
        print()
        print("IMPORTANT NOTES:")
        print("- Keep your phone connected to internet")
        print("- Don't log out of WhatsApp Web on your phone")
        print("- Session may expire after 14 days of inactivity")
        print()

        return True


def main():
    """Main entry point."""
    try:
        print()

        # Check if Playwright is installed
        try:
            from playwright.sync_api import sync_playwright
            print("[DEBUG] Playwright imported successfully")
        except ImportError:
            print("[ERROR] Playwright is not installed!")
            print()
            print("Please install it with:")
            print("  pip install playwright")
            print("  playwright install chromium")
            print()
            sys.exit(1)

        # Run setup
        success = setup_whatsapp_session()

        if success:
            print("[SUCCESS] Setup completed successfully!")
            print()
            print("You can now use the regular script:")
            print("  python scripts/whatsapp_session_setup.py")
            print()
            sys.exit(0)
        else:
            print("[ERROR] Setup failed or was cancelled.")
            sys.exit(1)

    except KeyboardInterrupt:
        print()
        print()
        print("[CANCELLED] Setup interrupted by user.")
        sys.exit(1)

    except Exception as e:
        print()
        print(f"[ERROR] Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
