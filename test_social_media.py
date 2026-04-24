#!/usr/bin/env python3
"""
Facebook/Instagram API Connection Test
Tests social media API connections for Gold Tier.

Usage:
    python test_social_media.py

Requirements:
    - .env.gold file with Facebook/Instagram API tokens
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

def test_facebook_connection(access_token):
    """Test Facebook API connection."""
    print("\n" + "=" * 70)
    print("FACEBOOK API TEST")
    print("=" * 70)

    if not access_token or access_token == 'your-facebook-access-token':
        print("\n[SKIP] Facebook token not configured")
        print("\nTo configure:")
        print("1. Go to https://developers.facebook.com/")
        print("2. Create app or use existing")
        print("3. Get User Access Token with permissions:")
        print("   - pages_read_engagement")
        print("   - pages_manage_posts")
        print("   - pages_read_user_content")
        print("4. Add to .env.gold:")
        print("   FACEBOOK_ACCESS_TOKEN=your-token-here")
        return False

    print(f"\n1. Token found: {access_token[:20]}... (truncated)")

    # Test API call
    print("\n2. Testing Facebook Graph API...")
    try:
        import requests

        # Test with /me endpoint
        url = "https://graph.facebook.com/v18.0/me"
        params = {'access_token': access_token}

        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()
            print(f"   [OK] Connected as: {data.get('name', 'Unknown')}")
            print(f"   [OK] User ID: {data.get('id', 'Unknown')}")
            return True
        else:
            print(f"   [FAIL] API error: {response.status_code}")
            print(f"   Response: {response.text}")
            return False

    except ImportError:
        print("   [FAIL] 'requests' library not installed")
        print("   Run: pip install requests")
        return False
    except Exception as e:
        print(f"   [FAIL] Connection error: {e}")
        return False

def test_instagram_connection(access_token):
    """Test Instagram API connection."""
    print("\n" + "=" * 70)
    print("INSTAGRAM API TEST")
    print("=" * 70)

    if not access_token or access_token == 'your-instagram-access-token':
        print("\n[SKIP] Instagram token not configured")
        print("\nTo configure:")
        print("1. Go to https://developers.facebook.com/")
        print("2. Create app with Instagram Basic Display or Instagram Graph API")
        print("3. Get Access Token with permissions:")
        print("   - instagram_basic")
        print("   - instagram_manage_insights")
        print("4. Add to .env.gold:")
        print("   INSTAGRAM_ACCESS_TOKEN=your-token-here")
        return False

    print(f"\n1. Token found: {access_token[:20]}... (truncated)")

    # Test API call
    print("\n2. Testing Instagram Graph API...")
    try:
        import requests

        # Test with /me endpoint
        url = "https://graph.instagram.com/me"
        params = {
            'fields': 'id,username',
            'access_token': access_token
        }

        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()
            print(f"   [OK] Connected as: @{data.get('username', 'Unknown')}")
            print(f"   [OK] Account ID: {data.get('id', 'Unknown')}")
            return True
        else:
            print(f"   [FAIL] API error: {response.status_code}")
            print(f"   Response: {response.text}")
            return False

    except ImportError:
        print("   [FAIL] 'requests' library not installed")
        print("   Run: pip install requests")
        return False
    except Exception as e:
        print(f"   [FAIL] Connection error: {e}")
        return False

def main():
    """Main test function."""
    print("=" * 70)
    print("SOCIAL MEDIA API CONNECTION TEST")
    print("=" * 70)

    # Check for .env.gold file
    env_file = Path(__file__).parent / '.env.gold'
    print(f"\n1. Checking for .env.gold file...")
    print(f"   Location: {env_file}")

    if not env_file.exists():
        print("   [FAIL] .env.gold file not found!")
        print("\n   The .env.gold file should already exist.")
        print("   Check project root directory.")
        return False

    print("   [OK] .env.gold file found")

    # Load environment variables
    print("\n2. Loading credentials...")
    load_dotenv(env_file)

    fb_token = os.getenv('FACEBOOK_ACCESS_TOKEN', '')
    ig_token = os.getenv('INSTAGRAM_ACCESS_TOKEN', '')

    # Test Facebook
    fb_success = test_facebook_connection(fb_token)

    # Test Instagram
    ig_success = test_instagram_connection(ig_token)

    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"\nFacebook: {'PASS' if fb_success else 'FAIL/SKIP'}")
    print(f"Instagram: {'PASS' if ig_success else 'FAIL/SKIP'}")

    if fb_success or ig_success:
        print("\n" + "=" * 70)
        print("SUCCESS! At least one social media API is configured!")
        print("=" * 70)
        print("\nWhat happens next:")
        print("- Social media metrics will appear in briefings")
        print("- Post engagement will be tracked")
        print("- Follower growth will be monitored")
        print("\nTo see it in action:")
        print("  Check tomorrow's briefing in Vault/Briefings/")
        return True
    else:
        print("\n" + "=" * 70)
        print("No social media APIs configured yet")
        print("=" * 70)
        print("\nThis is optional - the system works without it.")
        print("Configure when you're ready to track social media metrics.")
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
