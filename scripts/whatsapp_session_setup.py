#!/usr/bin/env python3
"""
WhatsApp Session Setup
Creates a persistent browser session for WhatsApp Web automation.

Version: 2.0.0 (Fixed)
Updated: 2026-03-28

This script:
- Launches a visible browser window with persistent context
- Navigates to WhatsApp Web
- Displays QR code for scanning
- Waits for user to scan with mobile app
- Saves the authenticated session for reuse
- Session stored in ./sessions/whatsapp/
"""

import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

# Configuration
SESSION_DIR = Path("./sessions/whatsapp")

# Browser arguments for stability
BROWSER_ARGS = [
    '--disable-blink-features=AutomationControlled',
    '--disable-dev-shm-usage',
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-gpu',
    '--window-size=1280,900',
]

def setup_whatsapp_session():
    """Set up WhatsApp session with QR code scanning."""

    print("=" * 70)
    print("WhatsApp Session Setup")
    print("=" * 70)
    print()
    print("This script will:")
    print("1. Open a browser window")
    print("2. Navigate to WhatsApp Web")
    print("3. Display a QR code")
    print("4. Wait for you to scan the QR code with your phone")
    print("5. Save your session for automated monitoring")
    print()
    print("IMPORTANT:")
    print("- Have your phone ready with WhatsApp installed")
    print("- Do NOT close the browser window manually")
    print("- Wait for the script to confirm session saved")
    print()

    input("Press Enter to continue...")
    print()

    print("Starting browser...")

    with sync_playwright() as p:
        # Launch persistent context (saves full browser profile)
        context = p.chromium.launch_persistent_context(
            str(SESSION_DIR),
            headless=False,
            args=BROWSER_ARGS,
            viewport={'width': 1280, 'height': 900},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
            chromium_sandbox=False,
        )

        # Set global timeout
        context.set_default_timeout(60000)

        page = context.pages[0] if context.pages else context.new_page()

        print("Navigating to WhatsApp Web...")
        page.goto('https://web.whatsapp.com', wait_until='networkidle', timeout=60000)

        print()
        print("=" * 70)
        print("PLEASE SCAN THE QR CODE NOW")
        print("=" * 70)
        print()
        print("Steps to scan QR code:")
        print("1. Open WhatsApp on your phone")
        print("2. Tap Menu (⋮) or Settings")
        print("3. Tap 'Linked Devices'")
        print("4. Tap 'Link a Device'")
        print("5. Point your phone at the QR code in the browser")
        print()
        print("Waiting for QR code scan...")
        print("(This may take a few seconds to load)")
        print()

        try:
            # Wait for the chat list to appear (indicates successful login)
            # WhatsApp Web shows the chat list after successful QR scan
            print("Waiting for successful login...")
            page.wait_for_selector('[data-testid="chat-list"]', timeout=120000)  # 2 minutes

            print()
            print("[SUCCESS] QR code scanned successfully!")
            print("WhatsApp Web is now connected.")

            # Wait a bit more for full initialization
            print("Waiting for WhatsApp to fully load...")
            time.sleep(5)

        except Exception as e:
            print()
            print(f"[ERROR] Failed to detect successful login: {e}")
            print()
            print("Possible reasons:")
            print("- QR code was not scanned within 2 minutes")
            print("- WhatsApp Web interface changed")
            print("- Network connection issues")
            print()
            response = input("Did you successfully scan the QR code? (y/n): ")
            if response.lower() != 'y':
                print("Setup cancelled.")
                context.close()
                return False

        print()
        print("Session automatically saved to persistent context...")
        print(f"[SUCCESS] Session saved to: {SESSION_DIR}")
        print()
        print("Closing browser...")
        context.close()

        print()
        print("=" * 70)
        print("WHATSAPP SESSION SETUP COMPLETE")
        print("=" * 70)
        print()
        print("Your WhatsApp session has been saved and can now be used for:")
        print("- Automated WhatsApp message monitoring")
        print("- Message triaging and response generation")
        print()
        print("Session location:", SESSION_DIR)
        print()
        print("IMPORTANT NOTES:")
        print("- Keep your phone connected to the internet")
        print("- Don't log out of WhatsApp Web on your phone")
        print("- Session may expire after 14 days of inactivity")
        print()
        print("Next steps:")
        print("1. Start the orchestrator to enable WhatsApp monitoring")
        print("2. Test by sending a message to your WhatsApp")
        print()

        return True


def check_existing_session():
    """Check if a session already exists."""
    if SESSION_FILE.exists():
        print()
        print("[INFO] Existing WhatsApp session found!")
        print(f"Location: {SESSION_FILE}")
        print()
        response = input("Do you want to create a new session? (y/n): ")
        if response.lower() != 'y':
            print("Keeping existing session.")
            return False
    return True


def main():
    """Main entry point."""
    try:
        print()

        # Check for existing session
        if not check_existing_session():
            return

        # Check if Playwright is installed
        try:
            from playwright.sync_api import sync_playwright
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
