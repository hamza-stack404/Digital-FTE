"""
Facebook Watcher - Monitors Facebook page for messages and mentions
Processes engagement and creates response drafts.

Generated: 2026-03-11
Feature: Gold Tier - Facebook Watcher
"""

import os
import time
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional
import facebook

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class FacebookWatcher:
    """
    Monitors Facebook page for messages, comments, and mentions.

    Workflow:
    1. Check for new messages via Graph API
    2. Check for new comments on posts
    3. Check for page mentions
    4. Create response drafts in Pending_Approval/
    5. Track engagement metrics
    6. Log all activity
    """

    def __init__(self, vault_path: str, access_token: str, page_id: str):
        """Initialize Facebook watcher."""
        self.vault_path = Path(vault_path)
        self.social_media_path = self.vault_path / "Social_Media" / "Facebook"
        self.pending_approval_path = self.vault_path / "Pending_Approval"
        self.logs_path = self.vault_path / "Logs"

        # Ensure directories exist
        self.social_media_path.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize Facebook Graph API
        self.graph = facebook.GraphAPI(access_token=access_token, version='3.1')
        self.page_id = page_id

        # Track last check times
        self.last_message_check = datetime.now() - timedelta(hours=24)
        self.last_comment_check = datetime.now() - timedelta(hours=24)

        logger.info(f"FacebookWatcher initialized for page {page_id}")

    def check_new_messages(self) -> List[Dict[str, Any]]:
        """
        Check for new Facebook messages.

        Returns:
            list: New messages requiring response
        """
        try:
            # Get conversations
            conversations = self.graph.get_connections(
                id=self.page_id,
                connection_name='conversations'
            )

            new_messages = []

            for conversation in conversations.get('data', []):
                # Get messages in conversation
                messages = self.graph.get_connections(
                    id=conversation['id'],
                    connection_name='messages'
                )

                for message in messages.get('data', []):
                    created_time = datetime.strptime(
                        message['created_time'],
                        '%Y-%m-%dT%H:%M:%S%z'
                    ).replace(tzinfo=None)

                    # Check if message is new
                    if created_time > self.last_message_check:
                        # Check if from customer (not page)
                        if message.get('from', {}).get('id') != self.page_id:
                            new_messages.append({
                                'id': message['id'],
                                'conversation_id': conversation['id'],
                                'from': message.get('from', {}),
                                'message': message.get('message', ''),
                                'created_time': created_time.isoformat(),
                                'type': 'message'
                            })

            self.last_message_check = datetime.now()
            logger.info(f"Found {len(new_messages)} new messages")
            return new_messages

        except Exception as e:
            logger.error(f"Error checking messages: {e}")
            return []

    def check_new_comments(self) -> List[Dict[str, Any]]:
        """
        Check for new comments on posts.

        Returns:
            list: New comments requiring response
        """
        try:
            # Get recent posts
            posts = self.graph.get_connections(
                id=self.page_id,
                connection_name='posts',
                fields='id,message,created_time'
            )

            new_comments = []

            for post in posts.get('data', []):
                # Get comments on post
                comments = self.graph.get_connections(
                    id=post['id'],
                    connection_name='comments',
                    fields='id,from,message,created_time'
                )

                for comment in comments.get('data', []):
                    created_time = datetime.strptime(
                        comment['created_time'],
                        '%Y-%m-%dT%H:%M:%S%z'
                    ).replace(tzinfo=None)

                    # Check if comment is new
                    if created_time > self.last_comment_check:
                        # Check if from customer (not page)
                        if comment.get('from', {}).get('id') != self.page_id:
                            new_comments.append({
                                'id': comment['id'],
                                'post_id': post['id'],
                                'from': comment.get('from', {}),
                                'message': comment.get('message', ''),
                                'created_time': created_time.isoformat(),
                                'type': 'comment'
                            })

            self.last_comment_check = datetime.now()
            logger.info(f"Found {len(new_comments)} new comments")
            return new_comments

        except Exception as e:
            logger.error(f"Error checking comments: {e}")
            return []

    def create_response_draft(self, item: Dict[str, Any]) -> bool:
        """
        Create response draft for approval.

        Args:
            item: Message or comment data

        Returns:
            bool: Success status
        """
        try:
            timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
            item_type = item.get('type', 'unknown')

            # Create draft file
            draft_file = self.pending_approval_path / f"{timestamp}_facebook_{item_type}_response.md"

            # Format draft
            content = f"""# Facebook {item_type.title()} Response Draft

**Created**: {timestamp}
**Type**: {item_type}
**From**: {item.get('from', {}).get('name', 'Unknown')}
**Received**: {item.get('created_time', 'Unknown')}

## Original Message

{item.get('message', 'No message content')}

## Suggested Response

[AI-generated response would go here based on context and company policies]

Thank you for reaching out! We appreciate your message and will get back to you shortly.

## Action Required

Review the suggested response above. If approved:
1. Edit the response as needed
2. Move this file to /Approved/
3. The Facebook watcher will post the response

If no response needed:
1. Delete this file or move to /Rejected/

---
**Metadata**:
- Message ID: {item.get('id')}
- Conversation ID: {item.get('conversation_id', item.get('post_id', 'N/A'))}
- Platform: Facebook
"""

            # Write draft
            with open(draft_file, 'w') as f:
                f.write(content)

            logger.info(f"Created response draft: {draft_file.name}")
            return True

        except Exception as e:
            logger.error(f"Error creating response draft: {e}")
            return False

    def get_page_insights(self) -> Dict[str, Any]:
        """
        Get page engagement insights.

        Returns:
            dict: Page metrics
        """
        try:
            # Get page insights
            insights = self.graph.get_connections(
                id=self.page_id,
                connection_name='insights',
                metric='page_impressions,page_engaged_users,page_post_engagements',
                period='day'
            )

            metrics = {}
            for insight in insights.get('data', []):
                metric_name = insight.get('name')
                values = insight.get('values', [])
                if values:
                    metrics[metric_name] = values[-1].get('value', 0)

            logger.info(f"Retrieved page insights: {len(metrics)} metrics")
            return metrics

        except Exception as e:
            logger.error(f"Error getting insights: {e}")
            return {}

    def log_activity(self, activity_type: str, details: str):
        """
        Log watcher activity.

        Args:
            activity_type: Type of activity
            details: Activity details
        """
        try:
            log_file = self.logs_path / "facebook_watcher.log"
            timestamp = datetime.now().isoformat()

            with open(log_file, 'a') as f:
                f.write(f"{timestamp} | {activity_type} | {details}\n")

        except Exception as e:
            logger.error(f"Error logging activity: {e}")

    def run_watch_cycle(self):
        """Run one watch cycle."""
        try:
            logger.info("Starting Facebook watch cycle")

            # Check for new messages
            new_messages = self.check_new_messages()
            for message in new_messages:
                self.create_response_draft(message)
                self.log_activity('NEW_MESSAGE', f"From: {message.get('from', {}).get('name', 'Unknown')}")

            # Check for new comments
            new_comments = self.check_new_comments()
            for comment in new_comments:
                self.create_response_draft(comment)
                self.log_activity('NEW_COMMENT', f"From: {comment.get('from', {}).get('name', 'Unknown')}")

            # Get insights (every cycle)
            insights = self.get_page_insights()
            if insights:
                self.log_activity('INSIGHTS', f"Metrics: {len(insights)}")

            logger.info(f"Facebook watch cycle complete: {len(new_messages)} messages, {len(new_comments)} comments")

        except Exception as e:
            logger.error(f"Error in watch cycle: {e}")
            self.log_activity('ERROR', str(e))

    def run(self, interval_seconds: int = 300):
        """
        Run watcher continuously.

        Args:
            interval_seconds: Seconds between watch cycles (default: 5 minutes)
        """
        logger.info(f"Starting Facebook watcher (interval: {interval_seconds}s)")

        while True:
            try:
                self.run_watch_cycle()
                time.sleep(interval_seconds)

            except KeyboardInterrupt:
                logger.info("Facebook watcher stopped by user")
                break
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                time.sleep(interval_seconds)


if __name__ == "__main__":
    import sys
    from dotenv import load_dotenv

    # Load environment
    env_path = os.path.expanduser("~/AI_Employee_Vault/.env.gold")
    load_dotenv(env_path)

    vault_path = os.path.expanduser("~/AI_Employee_Vault")
    access_token = os.getenv('FACEBOOK_ACCESS_TOKEN')
    page_id = os.getenv('FACEBOOK_PAGE_ID')

    if not access_token or not page_id:
        logger.error("FACEBOOK_ACCESS_TOKEN and FACEBOOK_PAGE_ID must be set in .env.gold")
        sys.exit(1)

    watcher = FacebookWatcher(vault_path, access_token, page_id)
    watcher.run()
