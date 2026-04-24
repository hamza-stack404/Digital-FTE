#!/usr/bin/env python3
"""
Gmail SMTP Connection Test
Tests Gmail SMTP configuration for email sending.

Usage:
    python test_gmail.py

Requirements:
    - .env.silver file with GMAIL_USER and GMAIL_APP_PASSWORD
"""

import os
import sys
import smtplib
from pathlib import Path
from email.mime.text import MIMEText
from dotenv import load_dotenv

def test_gmail_connection():
    """Test Gmail SMTP connection."""
    print("=" * 70)
    print("GMAIL SMTP CONNECTION TEST")
    print("=" * 70)

    # Check for .env.silver file
    env_file = Path(__file__).parent / '.env.silver'
    print(f"\n1. Checking for .env.silver file...")
    print(f"   Location: {env_file}")

    if not env_file.exists():
        print("   [FAIL] .env.silver file not found!")
        print("\n   To fix:")
        print("   1. Copy .env.silver.template to .env.silver")
        print("   2. Go to https://myaccount.google.com/apppasswords")
        print("   3. Generate app password for 'Mail' + 'Windows Computer'")
        print("   4. Add credentials to .env.silver:")
        print("      GMAIL_USER=your-email@gmail.com")
        print("      GMAIL_APP_PASSWORD=xxxx-xxxx-xxxx-xxxx")
        return False

    print("   [OK] .env.silver file found")

    # Load environment variables
    print("\n2. Loading credentials...")
    load_dotenv(env_file)

    gmail_user = os.getenv('GMAIL_USER') or os.getenv('SMTP_EMAIL')
    gmail_password = os.getenv('GMAIL_APP_PASSWORD') or os.getenv('SMTP_PASSWORD')

    if not gmail_user or not gmail_password:
        print("   [FAIL] Credentials not found in .env.silver")
        print("\n   Required variables:")
        print("   - GMAIL_USER (or SMTP_EMAIL)")
        print("   - GMAIL_APP_PASSWORD (or SMTP_PASSWORD)")
        return False

    print(f"   [OK] Gmail user: {gmail_user}")
    print(f"   [OK] Password: {'*' * len(gmail_password)} (hidden)")

    # Test SMTP connection
    print("\n3. Testing SMTP connection...")
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        print("   [OK] Connected to smtp.gmail.com:587")
    except Exception as e:
        print(f"   [FAIL] Connection error: {e}")
        return False

    # Test STARTTLS
    print("\n4. Starting TLS encryption...")
    try:
        server.starttls()
        server.ehlo()
        print("   [OK] TLS encryption enabled")
    except Exception as e:
        print(f"   [FAIL] TLS error: {e}")
        server.quit()
        return False

    # Test authentication
    print("\n5. Authenticating with Gmail...")
    try:
        server.login(gmail_user, gmail_password)
        print("   [OK] Authentication successful")
    except smtplib.SMTPAuthenticationError:
        print("   [FAIL] Authentication failed!")
        print("\n   Common causes:")
        print("   - Wrong password (must be app password, not regular password)")
        print("   - 2-Step Verification not enabled")
        print("   - App password not generated correctly")
        server.quit()
        return False
    except Exception as e:
        print(f"   [FAIL] Authentication error: {e}")
        server.quit()
        return False

    # Test sending (dry run - don't actually send)
    print("\n6. Testing email composition...")
    try:
        msg = MIMEText("This is a test email from Digital FTE")
        msg['Subject'] = "Digital FTE - Test Email"
        msg['From'] = gmail_user
        msg['To'] = gmail_user  # Send to self for testing

        print("   [OK] Email composed successfully")
        print(f"   From: {gmail_user}")
        print(f"   To: {gmail_user}")
        print("   Subject: Digital FTE - Test Email")
    except Exception as e:
        print(f"   [FAIL] Composition error: {e}")
        server.quit()
        return False

    # Ask if user wants to send test email
    print("\n7. Send test email? (y/n): ", end='')
    response = input().strip().lower()

    if response == 'y':
        try:
            server.send_message(msg)
            print("   [OK] Test email sent successfully!")
            print(f"   Check your inbox: {gmail_user}")
        except Exception as e:
            print(f"   [FAIL] Send error: {e}")
            server.quit()
            return False

    # Close connection
    server.quit()
    print("\n8. Closing connection...")
    print("   [OK] Connection closed")

    # Success
    print("\n" + "=" * 70)
    print("SUCCESS! Gmail SMTP is fully configured!")
    print("=" * 70)
    print("\nWhat happens next:")
    print("- Silver Tier can send emails automatically")
    print("- Approval workflow will send notifications")
    print("- Email actions will be executed")
    print("\nTo see it in action:")
    print("  Create an email action in Pending_Approval/")
    print("  Approve it by moving to Approved/")
    print("  Silver orchestrator will send the email")

    return True

if __name__ == "__main__":
    try:
        success = test_gmail_connection()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
