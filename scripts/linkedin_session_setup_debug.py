#!/usr/bin/env python3
"""
LinkedIn Session Setup - DEBUG VERSION
Adds extra logging and window management to help diagnose browser visibility issues.
"""

import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

# Configuration
SESSION_DIR = Path.home() / "linkedin_session"
SESSION_FILE = SESSION_DIR / "session.json"

def setup_linkedin_session():
    """Set up LinkedIn session with manual login - DEBUG VERSION."""

    print("=" * 70)
    print("LinkedIn Session Setup - DEBUG MODE")
    print("=" * 70)
    print()
    print("This debug version will:")
    print("1. Show detailed logging of each step")
    print("2. Try to make the browser window more visible")
    print("3. Wait longer at each step")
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
        print("[DEBUG] Check your taskbar for a new Chrome/Chromium window")
        print()

        # Launch browser with more aggressive visibility settings
        browser = p.chromium.launch(
            headless=False,
            args=[
                '--start-maximized',
                '--force-device-scale-factor=1',
                '--disable-blink-features=AutomationControlled'
            ]
        )

        print("[SUCCESS] Browser process started!")
        print("[DEBUG] Browser executable:", p.chromium.executable_path)
        print()
        print(">>> LOOK FOR THE BROWSER WINDOW NOW <<<")
        print(">>> Check your taskbar, other monitors, or behind this window <<<")
        print()

        time.sleep(2)  # Give time for window to appear

        print("[STEP 3] Creating browser context...")
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )

        print("[STEP 4] Creating new page...")
        page = context.new_page()

        print("[STEP 5] Navigating to LinkedIn login page...")
        print("[DEBUG] URL: https://www.linkedin.com/login")
        print()

        page.goto('https://www.linkedin.com/login')

        print("[SUCCESS] Page loaded!")
        print()
        print("=" * 70)
        print("BROWSER WINDOW STATUS CHECK")
        print("=" * 70)
        print()
        print("Can you see a browser window with LinkedIn login page?")
        print()
        print("If YES:")
        print("  - The browser is working correctly")
        print("  - Proceed with login")
        print()
        print("If NO:")
        print("  - Check your taskbar for a Chrome/Chromium icon")
        print("  - Check if window is minimized")
        print("  - Check other monitors (if you have multiple)")
        print("  - Try Alt+Tab to find the window")
        print()

        response = input("Can you see the browser window? (yes/no): ").lower()

        if response not in ['yes', 'y']:
            print()
            print("[WARNING] Browser window not visible!")
            print()
            print("Troubleshooting steps:")
            print("1. Check Windows taskbar for Chrome/Chromium")
            print("2. Press Alt+Tab to cycle through windows")
            print("3. Check if window is on another monitor")
            print("4. Try running as administrator")
            print()
            print("The browser IS running in the background.")
            print("Let's try to continue anyway...")
            print()

        print()
        print("=" * 70)
        print("PLEASE LOGIN TO LINKEDIN NOW")
        print("=" * 70)
        print()
        print("Steps:")
        print("1. Find the browser window (check taskbar if needed)")
        print("2. Enter your email and password")
        print("3. Complete 2FA verification if prompted")
        print("4. Wait until you see your LinkedIn feed/homepage")
        print("5. Come back to this terminal and press Enter")
        print()
        print("DO NOT close the browser window!")
        print()
        print("Waiting for you to login...")
        print("(Take your time - no rush)")
        print()

        input("Press Enter after you have successfully logged in...")

        print()
        print("[STEP 6] Verifying login...")

        try:
            time.sleep(3)
            current_url = page.url
            print(f"[DEBUG] Current URL: {current_url}")

            if 'feed' in current_url or 'linkedin.com/in/' in current_url:
                print("[SUCCESS] Login verified!")
            else:
                print("[WARNING] You may not be fully logged in.")
                print("Current URL doesn't look like LinkedIn feed.")
                response = input("Continue anyway? (y/n): ")
                if response.lower() != 'y':
                    print("Setup cancelled.")
                    browser.close()
                    return False

        except Exception as e:
            print(f"[WARNING] Could not verify login: {e}")
            response = input("Continue anyway? (y/n): ")
            if response.lower() != 'y':
                print("Setup cancelled.")
                browser.close()
                return False

        print()
        print("[STEP 7] Saving session...")

        # Save session state
        context.storage_state(path=str(SESSION_FILE))

        print(f"[SUCCESS] Session saved to: {SESSION_FILE}")
        print()
        print("[STEP 8] Closing browser...")
        browser.close()

        print()
        print("=" * 70)
        print("LINKEDIN SESSION SETUP COMPLETE")
        print("=" * 70)
        print()
        print("Session location:", SESSION_FILE)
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
        success = setup_linkedin_session()

        if success:
            print("[SUCCESS] Setup completed successfully!")
            print()
            print("You can now use the regular script:")
            print("  python scripts/linkedin_session_setup.py")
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
