#!/usr/bin/env python3
"""
Simple Browser Visibility Test
Tests if you can see a Playwright browser window at all.
"""

from playwright.sync_api import sync_playwright
import time

print("=" * 70)
print("BROWSER VISIBILITY TEST")
print("=" * 70)
print()
print("This test will:")
print("1. Open a browser window")
print("2. Navigate to a simple webpage")
print("3. Display a large message")
print("4. Wait for you to confirm you can see it")
print()

input("Press Enter to start the test...")
print()

print("[1/5] Starting Playwright...")
with sync_playwright() as p:
    print("[2/5] Launching browser...")
    print()
    print(">>> BROWSER SHOULD OPEN NOW <<<")
    print(">>> CHECK YOUR SCREEN AND TASKBAR <<<")
    print()

    browser = p.chromium.launch(
        headless=False,
        args=['--start-maximized']
    )

    context = browser.new_context(viewport={'width': 1920, 'height': 1080})
    page = context.new_page()

    print("[3/5] Loading test page...")

    # Create a simple HTML page with a large visible message
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Browser Visibility Test</title>
        <style>
            body {
                margin: 0;
                padding: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                font-family: Arial, sans-serif;
            }
            .container {
                text-align: center;
                color: white;
                padding: 50px;
                background: rgba(0,0,0,0.3);
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }
            h1 {
                font-size: 72px;
                margin: 0 0 30px 0;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
            }
            p {
                font-size: 32px;
                margin: 20px 0;
            }
            .success {
                font-size: 48px;
                margin-top: 40px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>✅ SUCCESS!</h1>
            <p>If you can see this message,</p>
            <p>the browser window is working correctly!</p>
            <div class="success">🎉 Browser is visible! 🎉</div>
            <p style="margin-top: 60px; font-size: 24px;">
                Go back to your terminal and press Enter
            </p>
        </div>
    </body>
    </html>
    """

    page.set_content(html_content)

    print("[4/5] Test page loaded!")
    print()
    print("=" * 70)
    print("LOOK AT YOUR SCREEN NOW")
    print("=" * 70)
    print()
    print("You should see a browser window with:")
    print("- Purple gradient background")
    print("- Large text saying 'SUCCESS!'")
    print("- Message about browser visibility")
    print()
    print("If you can see this window:")
    print("  ✅ Your browser setup is working correctly")
    print("  ✅ The LinkedIn setup should work too")
    print()
    print("If you CANNOT see this window:")
    print("  ❌ There's a display/window management issue")
    print("  ❌ Try Alt+Tab or check taskbar")
    print()

    response = input("Can you see the colorful test page? (yes/no): ").lower()

    print()
    if response in ['yes', 'y']:
        print("✅ EXCELLENT! Browser visibility is working!")
        print()
        print("This means:")
        print("- Playwright is installed correctly")
        print("- Browser can launch and display")
        print("- The LinkedIn setup script should work")
        print()
        print("Next steps:")
        print("1. Run: python scripts/linkedin_session_setup.py")
        print("2. Look for the browser window (you know it works now!)")
        print("3. Complete the LinkedIn login")
        print()
    else:
        print("❌ Browser window not visible")
        print()
        print("Troubleshooting:")
        print("1. Press Alt+Tab right now - can you see it?")
        print("2. Check Windows taskbar for Chrome icon")
        print("3. Check if you have multiple monitors")
        print("4. Try running as administrator")
        print()
        print("The browser IS running (this script is working)")
        print("It's just a window visibility issue")
        print()

    print("[5/5] Closing browser...")
    browser.close()

    print()
    print("Test complete!")
    print()

print("=" * 70)
print("TEST FINISHED")
print("=" * 70)
