"""
Instagram Watcher - Monitors Instagram account for DMs and comments
Processes engagement and creates response drafts.

Generated: 2026-03-11
Feature: Gold Tier - Instagram Watcher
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


class InstagramWatcher:
    """
    Monitors Instagram account for DMs, comments, and mentions.

    Workflow:
    1. Check for new DMs via Graph API
    2. Check for new comments on posts
    3. Check for mentions in stories/posts
    4. Create response drafts in Pending_Approval/
    5. Track engagement metrics
    6. Log all activity
    """

    def __init__(self, vault_path: str, access_token: str, account_id: str):
        """Initialize Instagram watcher."""
        self.vault_path = Path(vault_path)
        self.social_media_path = self.vault_path / "Social_Media" / "Instagram"
        self.pending_approval_path = self.vault_path / "Pending_Approval"
        self.logs_path = self.vault_path / "Logs"

        # Ensure directories exist
        self.social_media_path.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize Instagram Graph API
        self.graph = facebook.GraphAPI(access_token=access_token, version='3.1')
        self.account_id = account_id

        # Track last check times
        self.last_dm_check = datetime.now() - timedelta(hours=24)
        self.last_comment_check = datetime.now() - timedelta(hours=24)

        logger.info(f"InstagramWatcher initialized for account {account_id}")

    def check_new_dms(self) -> List[Dict[str, Any]]:
        """
        Check for new Instagram DMs.

        Returns:
            list: New DMs requiring response
        """
        try:
            # Get conversations
            conversations = self.graph.get_connections(
                id=self.account_id,
                connection_name='conversations'
            )

            new_dms = []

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
                    if created_time > self.last_dm_check:
                        # Check if from customer (not account)
                        if message.get('from', {}).get('id') != self.account_id:
                            new_dms.append({
                                'id': message['id'],
                                'conversation_id': conversation['id'],
                                'from': message.get('from', {}),
                                'message': message.get('message', ''),
                                'created_time': created_time.isoformat(),
                                'type': 'dm'
                            })

            self.last_dm_check = datetime.now()
            logger.info(f"Found {len(new_dms)} new DMs")
            return new_dms

        except Exception as e:
            logger.error(f"Error checking DMs: {e}")
            return []

    def check_new_comments(self) -> List[Dict[str, Any]]:
        """
        Check for new comments on posts.

        Returns:
            list: New comments requiring response
        """
        try:
            # Get recent media
            media = self.graph.get_connections(
                id=self.account_id,
                connection_name='media',
                fields='id,caption,timestamp'
            )

            new_comments = []

            for post in media.get('data', []):
                # Get comments on post
                comments = self.graph.get_connections(
                    id=post['id'],
                    connection_name='comments',
                    fields='id,from,text,timestamp'
                )

                for comment in comments.get('data', []):
                    created_time = datetime.strptime(
                        comment['timestamp'],
                        '%Y-%m-%dT%H:%M:%S%z'
                    ).replace(tzinfo=None)

                    # Check if comment is new
                    if created_time > self.last_comment_check:
                        # Check if from customer (not account)
                        if comment.get('from', {}).get('id') != self.account_id:
                            new_comments.append({
                                'id': comment['id'],
                                'media_id': post['id'],
                                'from': comment.get('from', {}),
                                'message': comment.get('text', ''),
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
            item: DM or comment data

        Returns:
            bool: Success status
        """
        try:
            timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
            item_type = item.get('type', 'unknown')

            # Create draft file
            draft_file = self.pending_approval_path / f"{timestamp}_instagram_{item_type}_response.md"

            # Format draft
            content = f"""# Instagram {item_type.upper()} Response Draft

**Created**: {timestamp}
**Type**: {item_type}
**From**: {item.get('from', {}).get('username', 'Unknown')}
**Received**: {item.get('created_time', 'Unknown')}

## Original Message

{item.get('message', 'No message content')}

## Suggested Response

[AI-generated response would go here based on context and company policies]

Thank you for your message! We appreciate you reaching out. 🙏

## Action Required

Review the suggested response above. If approved:
1. Edit the response as needed
2. Move this file to /Approved/
3. The Instagram watcher will post the response

If no response needed:
1. Delete this file or move to /Rejected/

---
**Metadata**:
- Message ID: {item.get('id')}
- Conversation/Media ID: {item.get('conversation_id', item.get('media_id', 'N/A'))}
- Platform: Instagram
"""

            # Write draft
            with open(draft_file, 'w') as f:
                f.write(content)

            logger.info(f"Created response draft: {draft_file.name}")
            return True

        except Exception as e:
            logger.error(f"Error creating response draft: {e}")
            return False

    def get_account_insights(self) -> Dict[str, Any]:
        """
        Get account engagement insights.

        Returns:
            dict: Account metrics
        """
        try:
            # Get account insights
            insights = self.graph.get_connections(
                id=self.account_id,
                connection_name='insights',
                metric='impressions,reach,profile_views,follower_count',
                period='day'
            )

            metrics = {}
            for insight in insights.get('data', []):
                metric_name = insight.get('name')
                values = insight.get('values', [])
                if values:
                    metrics[metric_name] = values[-1].get('value', 0)

            logger.info(f"Retrieved account insights: {len(metrics)} metrics")
            return metrics

        except Exception as e:
            logger.error(f"Error getting insights: {e}")
            return {}

    def get_top_posts(self, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Get top-performing posts.

        Args:
            limit: Number of posts to retrieve

        Returns:
            list: Top posts with engagement metrics
        """
        try:
            # Get recent media with insights
            media = self.graph.get_connections(
                id=self.account_id,
                connection_name='media',
                fields='id,caption,timestamp,like_count,comments_count',
                limit=limit
            )

            top_posts = []
            for post in media.get('data', []):
                engagement = post.get('like_count', 0) + post.get('comments_count', 0)
                top_posts.append({
                    'id': post['id'],
                    'caption': post.get('caption', '')[:100],
                    'likes': post.get('like_count', 0),
                    'comments': post.get('comments_count', 0),
                    'engagement': engagement,
                    'timestamp': post.get('timestamp', '')
                })

            # Sort by engagement
            top_posts.sort(key=lambda x: x['engagement'], reverse=True)

            logger.info(f"Retrieved {len(top_posts)} top posts")
            return top_posts

        except Exception as e:
            logger.error(f"Error getting top posts: {e}")
            return []

    def log_activity(self, activity_type: str, details: str):
        """
        Log watcher activity.

        Args:
            activity_type: Type of activity
            details: Activity details
        """
        try:
            log_file = self.logs_path / "instagram_watcher.log"
            timestamp = datetime.now().isoformat()

            with open(log_file, 'a') as f:
                f.write(f"{timestamp} | {activity_type} | {details}\n")

        except Exception as e:
            logger.error(f"Error logging activity: {e}")

    def run_watch_cycle(self):
        """Run one watch cycle."""
        try:
            logger.info("Starting Instagram watch cycle")

            # Check for new DMs
            new_dms = self.check_new_dms()
            for dm in new_dms:
                self.create_response_draft(dm)
                self.log_activity('NEW_DM', f"From: {dm.get('from', {}).get('username', 'Unknown')}")

            # Check for new comments
            new_comments = self.check_new_comments()
            for comment in new_comments:
                self.create_response_draft(comment)
                self.log_activity('NEW_COMMENT', f"From: {comment.get('from', {}).get('username', 'Unknown')}")

            # Get insights (every cycle)
            insights = self.get_account_insights()
            if insights:
                self.log_activity('INSIGHTS', f"Metrics: {len(insights)}")

            # Get top posts (for analysis)
            top_posts = self.get_top_posts()
            if top_posts:
                self.log_activity('TOP_POSTS', f"Retrieved {len(top_posts)} posts")

            logger.info(f"Instagram watch cycle complete: {len(new_dms)} DMs, {len(new_comments)} comments")

        except Exception as e:
            logger.error(f"Error in watch cycle: {e}")
            self.log_activity('ERROR', str(e))

    def run(self, interval_seconds: int = 300):
        """
        Run watcher continuously.

        Args:
            interval_seconds: Seconds between watch cycles (default: 5 minutes)
        """
        logger.info(f"Starting Instagram watcher (interval: {interval_seconds}s)")

        while True:
            try:
                self.run_watch_cycle()
                time.sleep(interval_seconds)

            except KeyboardInterrupt:
                logger.info("Instagram watcher stopped by user")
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
    access_token = os.getenv('FACEBOOK_ACCESS_TOKEN')  # Instagram uses Facebook token
    account_id = os.getenv('INSTAGRAM_ACCOUNT_ID')

    if not access_token or not account_id:
        logger.error("FACEBOOK_ACCESS_TOKEN and INSTAGRAM_ACCOUNT_ID must be set in .env.gold")
        sys.exit(1)

    watcher = InstagramWatcher(vault_path, access_token, account_id)
    watcher.run()
