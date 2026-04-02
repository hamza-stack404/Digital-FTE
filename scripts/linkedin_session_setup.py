#!/usr/bin/env python3
"""
LinkedIn Session Setup
Creates a persistent browser session for LinkedIn automation.

Version: 2.0.0 (Fixed)
Updated: 2026-03-28

This script:
- Launches a visible browser window with persistent context
- Navigates to LinkedIn login page
- Waits for user to login manually (including 2FA)
- Saves the authenticated session for reuse
- Session stored in ./sessions/linkedin/
"""

import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

# Configuration
SESSION_DIR = Path("./sessions/linkedin")

# Browser arguments for stability
BROWSER_ARGS = [
    '--disable-blink-features=AutomationControlled',
    '--disable-dev-shm-usage',
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-gpu',
    '--window-size=1280,900',
]

def setup_linkedin_session():
    """Set up LinkedIn session with manual login."""

    print("=" * 70)
    print("LinkedIn Session Setup")
    print("=" * 70)
    print()
    print("This script will:")
    print("1. Open a browser window")
    print("2. Navigate to LinkedIn login page")
    print("3. Wait for you to login (including 2FA if enabled)")
    print("4. Save your session for automated posting")
    print()
    print("IMPORTANT:")
    print("- Do NOT close the browser window manually")
    print("- Complete the full login process including 2FA")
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

        print("Navigating to LinkedIn login page...")
        page.goto('https://www.linkedin.com/login', wait_until='networkidle', timeout=60000)

        print()
        print("=" * 70)
        print("PLEASE LOGIN TO LINKEDIN NOW")
        print("=" * 70)
        print()
        print("Steps:")
        print("1. Enter your email and password")
        print("2. Complete 2FA verification if prompted")
        print("3. Wait until you see your LinkedIn feed/homepage")
        print("4. Come back to this terminal and press Enter")
        print()
        print("DO NOT close the browser window!")
        print()

        input("Press Enter after you have successfully logged in...")

        print()
        print("Verifying login...")

        # Check if we're logged in by looking for common LinkedIn elements
        try:
            # Wait a bit for page to fully load
            time.sleep(3)

            current_url = page.url
            print(f"Current URL: {current_url}")

            if 'feed' in current_url or 'linkedin.com/in/' in current_url:
                print("[SUCCESS] Login verified!")
            else:
                print("[WARNING] You may not be fully logged in.")
                print("Current URL doesn't look like LinkedIn feed.")
                response = input("Continue anyway? (y/n): ")
                if response.lower() != 'y':
                    print("Setup cancelled.")
                    context.close()
                    return False

        except Exception as e:
            print(f"[WARNING] Could not verify login: {e}")
            response = input("Continue anyway? (y/n): ")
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
        print("LINKEDIN SESSION SETUP COMPLETE")
        print("=" * 70)
        print()
        print("Your LinkedIn session has been saved and can now be used for:")
        print("- Automated LinkedIn posting")
        print("- LinkedIn message monitoring")
        print()
        print("Session location:", SESSION_DIR)
        print()
        print("Next steps:")
        print("1. Test LinkedIn posting with a draft post")
        print("2. Start the orchestrator to enable LinkedIn automation")
        print()

        return True


def check_existing_session():
    """Check if a session already exists."""
    if SESSION_FILE.exists():
        print()
        print("[INFO] Existing LinkedIn session found!")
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
        success = setup_linkedin_session()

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
