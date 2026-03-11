#!/usr/bin/env python3
"""
Email Sender Module
Handles email composition and sending via Gmail SMTP.

Version: 1.0.0
Created: 2026-02-20

This module provides email sending capabilities for the Silver Tier orchestrator.
Uses Gmail SMTP with app-specific passwords for authentication.
"""

import os
import json
import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional
from dotenv import load_dotenv

# Load environment variables from .env.silver
env_file = Path(__file__).parent.parent / ".env.silver"
if env_file.exists():
    load_dotenv(env_file)

# Configuration
VAULT_PATH = Path.home() / "AI_Employee_Vault"
LOGS_PATH = VAULT_PATH / "Logs"
AUDIT_LOG = LOGS_PATH / "email_audit.json"

# Email settings (from environment variables)
GMAIL_USER = os.getenv("SMTP_EMAIL", os.getenv("GMAIL_USER", ""))
GMAIL_APP_PASSWORD = os.getenv("SMTP_PASSWORD", os.getenv("GMAIL_APP_PASSWORD", ""))
DRY_RUN = os.getenv("EMAIL_DRY_RUN", "false").lower() == "true"

# Rate limiting
MAX_EMAILS_PER_HOUR = 50
RATE_LIMIT_FILE = VAULT_PATH / "Config" / "email_rate_limit.json"

# Set up logging
logger = logging.getLogger(__name__)


class EmailSender:
    """Handles email composition and sending."""

    def __init__(self, dry_run: bool = DRY_RUN):
        self.dry_run = dry_run
        self.gmail_user = GMAIL_USER
        self.gmail_password = GMAIL_APP_PASSWORD

        if not self.gmail_user or not self.gmail_password:
            logger.warning("Gmail credentials not configured. Set GMAIL_USER and GMAIL_APP_PASSWORD environment variables.")

        logger.info(f"EmailSender initialized (dry_run={self.dry_run})")

    def _check_rate_limit(self) -> bool:
        """Check if we're within rate limits."""
        try:
            if not RATE_LIMIT_FILE.exists():
                return True

            with open(RATE_LIMIT_FILE, 'r') as f:
                data = json.load(f)

            # Get emails sent in last hour
            now = datetime.now()
            one_hour_ago = now.timestamp() - 3600

            recent_emails = [
                ts for ts in data.get('timestamps', [])
                if ts > one_hour_ago
            ]

            if len(recent_emails) >= MAX_EMAILS_PER_HOUR:
                logger.warning(f"Rate limit exceeded: {len(recent_emails)}/{MAX_EMAILS_PER_HOUR} emails in last hour")
                return False

            return True

        except Exception as e:
            logger.error(f"Error checking rate limit: {e}")
            return True  # Allow on error

    def _update_rate_limit(self):
        """Update rate limit tracking."""
        try:
            RATE_LIMIT_FILE.parent.mkdir(parents=True, exist_ok=True)

            data = {'timestamps': []}
            if RATE_LIMIT_FILE.exists():
                with open(RATE_LIMIT_FILE, 'r') as f:
                    data = json.load(f)

            # Add current timestamp
            data['timestamps'].append(datetime.now().timestamp())

            # Clean old timestamps (older than 1 hour)
            one_hour_ago = datetime.now().timestamp() - 3600
            data['timestamps'] = [
                ts for ts in data['timestamps']
                if ts > one_hour_ago
            ]

            with open(RATE_LIMIT_FILE, 'w') as f:
                json.dump(data, f, indent=2)

        except Exception as e:
            logger.error(f"Error updating rate limit: {e}")

    def _audit_log(self, email_data: Dict, success: bool, error: Optional[str] = None):
        """Log email send to audit file."""
        try:
            AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)

            audit_entry = {
                'timestamp': datetime.now().isoformat(),
                'to': email_data.get('to'),
                'subject': email_data.get('subject'),
                'success': success,
                'dry_run': self.dry_run,
                'error': error
            }

            # Append to audit log
            audit_entries = []
            if AUDIT_LOG.exists():
                with open(AUDIT_LOG, 'r') as f:
                    audit_entries = json.load(f)

            audit_entries.append(audit_entry)

            with open(AUDIT_LOG, 'w') as f:
                json.dump(audit_entries, f, indent=2)

            logger.info(f"Email audit logged: {email_data.get('to')} - {email_data.get('subject')}")

        except Exception as e:
            logger.error(f"Error writing audit log: {e}")

    def send_email(
        self,
        to: str,
        subject: str,
        body: str,
        body_html: Optional[str] = None
    ) -> Dict:
        """
        Send an email via Gmail SMTP.

        Args:
            to: Recipient email address
            subject: Email subject
            body: Plain text body
            body_html: Optional HTML body

        Returns:
            Dict with 'success' (bool) and 'message' (str)
        """

        # Check rate limit
        if not self._check_rate_limit():
            result = {
                'success': False,
                'message': f'Rate limit exceeded ({MAX_EMAILS_PER_HOUR}/hour)'
            }
            self._audit_log({'to': to, 'subject': subject}, False, result['message'])
            return result

        # Dry run mode
        if self.dry_run:
            logger.info(f"[DRY RUN] Would send email to {to}: {subject}")
            result = {
                'success': True,
                'message': 'Email not sent (dry run mode)'
            }
            self._audit_log({'to': to, 'subject': subject}, True)
            return result

        # Check credentials
        if not self.gmail_user or not self.gmail_password:
            result = {
                'success': False,
                'message': 'Gmail credentials not configured'
            }
            self._audit_log({'to': to, 'subject': subject}, False, result['message'])
            return result

        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['From'] = self.gmail_user
            msg['To'] = to
            msg['Subject'] = subject

            # Attach plain text
            msg.attach(MIMEText(body, 'plain'))

            # Attach HTML if provided
            if body_html:
                msg.attach(MIMEText(body_html, 'html'))

            # Send via Gmail SMTP
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(self.gmail_user, self.gmail_password)
                server.send_message(msg)

            logger.info(f"✓ Email sent to {to}: {subject}")

            # Update rate limit
            self._update_rate_limit()

            result = {
                'success': True,
                'message': 'Email sent successfully'
            }
            self._audit_log({'to': to, 'subject': subject}, True)
            return result

        except Exception as e:
            logger.error(f"Error sending email: {e}")
            result = {
                'success': False,
                'message': str(e)
            }
            self._audit_log({'to': to, 'subject': subject}, False, str(e))
            return result


def send_email_from_approval(approval_file: Path) -> Dict:
    """
    Send email based on approved action file.

    Args:
        approval_file: Path to approved action markdown file

    Returns:
        Dict with 'success' (bool) and 'message' (str)
    """
    try:
        # Read approval file
        with open(approval_file, 'r') as f:
            content = f.read()

        # Parse YAML frontmatter
        if not content.startswith('---'):
            return {'success': False, 'message': 'Invalid approval file format'}

        parts = content.split('---', 2)
        if len(parts) < 3:
            return {'success': False, 'message': 'Invalid approval file format'}

        import yaml
        frontmatter = yaml.safe_load(parts[1])

        # Extract email details
        action_type = frontmatter.get('action')
        if action_type != 'send_email':
            return {'success': False, 'message': f'Not an email action: {action_type}'}

        email_data = frontmatter.get('email_data', {})
        to = email_data.get('to')
        subject = email_data.get('subject')
        body = email_data.get('body')

        if not all([to, subject, body]):
            return {'success': False, 'message': 'Missing email fields (to, subject, body)'}

        # Send email
        sender = EmailSender()
        result = sender.send_email(to, subject, body)

        return result

    except Exception as e:
        logger.error(f"Error processing approval file: {e}")
        return {'success': False, 'message': str(e)}


if __name__ == "__main__":
    # Test email sender
    logging.basicConfig(level=logging.INFO)

    sender = EmailSender(dry_run=True)
    result = sender.send_email(
        to="test@example.com",
        subject="Test Email",
        body="This is a test email from the Silver Tier system."
    )

    print(f"Result: {result}")
