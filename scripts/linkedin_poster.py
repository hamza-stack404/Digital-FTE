#!/usr/bin/env python3
"""
LinkedIn Poster - Content Generation and Posting
Generates LinkedIn post drafts and posts approved content.

Version: 1.0.0
Created: 2026-02-22

Features:
- Reads business context from Company_Handbook.md
- Extracts recent accomplishments from Done/ folder
- Generates professional LinkedIn post drafts
- Creates approval requests in Pending_Approval/
- Posts approved content to LinkedIn via Playwright
"""

import os
import sys
import json
import yaml
from pathlib import Path
from datetime import datetime, timedelta, timezone
import logging
from typing import Dict, List, Optional, Tuple
import random

# Configuration
VAULT_PATH = Path.home() / "AI_Employee_Vault"
COMPANY_HANDBOOK = VAULT_PATH / "Company_Handbook.md"
DONE_PATH = VAULT_PATH / "Done"
DASHBOARD_PATH = VAULT_PATH / "Dashboard.md"
PENDING_APPROVAL_PATH = VAULT_PATH / "Pending_Approval"
LOGS_PATH = VAULT_PATH / "Logs"
LINKEDIN_AUDIT_LOG = LOGS_PATH / "linkedin_audit.json"

# LinkedIn posting constraints
MIN_POST_LENGTH = 150
MAX_POST_LENGTH = 300
OPTIMAL_POST_LENGTH = 200
MAX_HASHTAGS = 3
MIN_HASHTAGS = 2

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class LinkedInPoster:
    """Handles LinkedIn content generation and posting."""

    def __init__(self):
        """Initialize the LinkedIn poster."""
        self.vault_path = VAULT_PATH
        self.company_handbook = COMPANY_HANDBOOK
        self.done_path = DONE_PATH
        self.dashboard_path = DASHBOARD_PATH
        self.pending_approval_path = PENDING_APPROVAL_PATH
        self.audit_log = LINKEDIN_AUDIT_LOG

        # Ensure directories exist
        self.pending_approval_path.mkdir(parents=True, exist_ok=True)
        LOGS_PATH.mkdir(parents=True, exist_ok=True)

    def read_business_context(self) -> Dict[str, str]:
        """
        Read business context from Company_Handbook.md.

        Returns:
            Dictionary with business context information
        """
        context = {
            "business_name": "Unknown",
            "industry": "Unknown",
            "goals": [],
            "values": [],
            "tone": "professional"
        }

        try:
            if not self.company_handbook.exists():
                logger.warning(f"Company handbook not found: {self.company_handbook}")
                return context

            with open(self.company_handbook, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract business name (first heading)
            lines = content.split('\n')
            for line in lines:
                if line.startswith('# '):
                    context["business_name"] = line.replace('# ', '').strip()
                    break

            # Extract goals (look for "Goals" or "Objectives" section)
            if "## Goals" in content or "## Objectives" in content:
                goals_section = content.split("## Goals" if "## Goals" in content else "## Objectives")[1]
                goals_section = goals_section.split("##")[0]  # Get until next section
                goals = [line.strip('- ').strip() for line in goals_section.split('\n') if line.strip().startswith('-')]
                context["goals"] = goals[:3]  # Top 3 goals

            logger.info(f"Read business context: {context['business_name']}")
            return context

        except Exception as e:
            logger.error(f"Error reading business context: {e}")
            return context

    def read_recent_accomplishments(self, days: int = 7) -> List[Dict[str, str]]:
        """
        Read recent accomplishments from Done/ folder.

        Args:
            days: Number of days to look back

        Returns:
            List of accomplishment dictionaries
        """
        accomplishments = []

        try:
            if not self.done_path.exists():
                logger.warning(f"Done folder not found: {self.done_path}")
                return accomplishments

            cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)

            # Get recent files from Done/
            for file_path in self.done_path.glob("*.md"):
                try:
                    # Check file modification time
                    mtime = datetime.fromtimestamp(file_path.stat().st_mtime, tz=timezone.utc)

                    if mtime >= cutoff_date:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()

                        # Extract title (first heading)
                        title = file_path.stem.replace('_', ' ').title()
                        for line in content.split('\n'):
                            if line.startswith('# '):
                                title = line.replace('# ', '').strip()
                                break

                        accomplishments.append({
                            "title": title,
                            "file": file_path.name,
                            "date": mtime.strftime("%Y-%m-%d"),
                            "content_preview": content[:200]
                        })

                except Exception as e:
                    logger.error(f"Error reading file {file_path}: {e}")
                    continue

            logger.info(f"Found {len(accomplishments)} recent accomplishments")
            return accomplishments

        except Exception as e:
            logger.error(f"Error reading accomplishments: {e}")
            return accomplishments

    def generate_post_draft(
        self,
        post_type: str = "project_update",
        tone: str = "professional",
        context: Optional[Dict] = None,
        accomplishments: Optional[List[Dict]] = None
    ) -> Tuple[str, List[str]]:
        """
        Generate a LinkedIn post draft.

        Args:
            post_type: Type of post (project_update, lesson_learned, milestone)
            tone: Desired tone (professional, casual, technical)
            context: Business context dictionary
            accomplishments: List of recent accomplishments

        Returns:
            Tuple of (post_content, hashtags)
        """
        if context is None:
            context = self.read_business_context()

        if accomplishments is None:
            accomplishments = self.read_recent_accomplishments()

        # Generate post based on type
        if post_type == "project_update" and accomplishments:
            post = self._generate_project_update(accomplishments, tone)
        elif post_type == "lesson_learned" and accomplishments:
            post = self._generate_lesson_learned(accomplishments, tone)
        elif post_type == "milestone":
            post = self._generate_milestone(context, tone)
        else:
            post = self._generate_generic_update(context, tone)

        # Generate hashtags
        hashtags = self._generate_hashtags(post_type, context)

        # Enforce character limits
        post = self._enforce_character_limit(post, hashtags)

        return post, hashtags

    def _generate_project_update(self, accomplishments: List[Dict], tone: str) -> str:
        """Generate a project update post."""
        if not accomplishments:
            return "Exciting progress on recent projects! More updates coming soon."

        # Pick most recent accomplishment
        recent = accomplishments[0]
        title = recent["title"]

        if tone == "professional":
            templates = [
                f"Completed {title} this week. The implementation streamlined our workflow and improved efficiency.",
                f"Wrapped up {title}. Excited about the impact this will have on our operations.",
                f"Successfully delivered {title}. Another step forward in our automation journey."
            ]
        elif tone == "casual":
            templates = [
                f"Just finished {title}! Pretty excited about how this turned out.",
                f"Wrapped up {title} this week. Learning a ton along the way!",
                f"Got {title} done! On to the next challenge."
            ]
        else:  # technical
            templates = [
                f"Implemented {title} using automated workflows and approval gates.",
                f"Deployed {title}. Architecture includes multi-channel monitoring and health checks.",
                f"Built {title} with focus on reliability and maintainability."
            ]

        return random.choice(templates)

    def _generate_lesson_learned(self, accomplishments: List[Dict], tone: str) -> str:
        """Generate a lesson learned post."""
        lessons = [
            "Key lesson: Always build approval gates for automated actions. Trust but verify!",
            "Learning: Good architecture beats quick hacks every time. Invest in the foundation.",
            "Insight: Monitoring and logging are not optional. You can't fix what you can't see.",
            "Takeaway: Start simple, iterate fast. Perfect is the enemy of done.",
            "Reminder: Documentation is a love letter to your future self. Write it."
        ]
        return random.choice(lessons)

    def _generate_milestone(self, context: Dict, tone: str) -> str:
        """Generate a milestone post."""
        business = context.get("business_name", "our business")
        milestones = [
            f"Milestone reached at {business}! Automated workflow now handling 50+ tasks daily.",
            f"Celebrating progress: {business} automation system running smoothly for 30 days.",
            f"Achievement unlocked: Multi-channel monitoring system fully operational at {business}."
        ]
        return random.choice(milestones)

    def _generate_generic_update(self, context: Dict, tone: str) -> str:
        """Generate a generic update post."""
        updates = [
            "Building automation systems that work while you sleep. The future is now.",
            "Focused on creating reliable, maintainable automation workflows.",
            "Progress update: Automation infrastructure growing stronger every day."
        ]
        return random.choice(updates)

    def _generate_hashtags(self, post_type: str, context: Dict) -> List[str]:
        """Generate relevant hashtags."""
        hashtag_pool = {
            "project_update": ["#Automation", "#ProductivityTools", "#AI", "#WorkflowAutomation"],
            "lesson_learned": ["#SoftwareEngineering", "#BestPractices", "#TechLessons", "#CodingLife"],
            "milestone": ["#Achievement", "#BusinessGrowth", "#Automation", "#Success"],
            "generic": ["#Technology", "#Innovation", "#Automation", "#AI"]
        }

        available = hashtag_pool.get(post_type, hashtag_pool["generic"])
        num_tags = random.randint(MIN_HASHTAGS, MAX_HASHTAGS)
        return random.sample(available, min(num_tags, len(available)))

    def _enforce_character_limit(self, post: str, hashtags: List[str]) -> str:
        """Enforce character limit on post."""
        hashtag_str = " ".join(hashtags)
        full_post = f"{post} {hashtag_str}"

        if len(full_post) > MAX_POST_LENGTH:
            # Truncate post to fit
            available_chars = MAX_POST_LENGTH - len(hashtag_str) - 1
            post = post[:available_chars].rsplit(' ', 1)[0]  # Cut at word boundary
        elif len(full_post) < MIN_POST_LENGTH:
            # Expand if too short (add context)
            post += " Excited to share more updates soon!"

        return post

    def create_approval_request(
        self,
        post_content: str,
        hashtags: List[str],
        post_type: str = "project_update",
        scheduled_time: Optional[datetime] = None
    ) -> Path:
        """
        Create an approval request file for the LinkedIn post.

        Args:
            post_content: The post text
            hashtags: List of hashtags
            post_type: Type of post
            scheduled_time: When to post (default: next business day 9 AM)

        Returns:
            Path to created approval request file
        """
        if scheduled_time is None:
            # Default: next business day at 9 AM
            scheduled_time = datetime.now(timezone.utc) + timedelta(days=1)
            scheduled_time = scheduled_time.replace(hour=9, minute=0, second=0, microsecond=0)

        # Create approval request
        now = datetime.now(timezone.utc)
        expires = now + timedelta(hours=12)  # 12 hour approval window

        full_post = f"{post_content} {' '.join(hashtags)}"

        approval_content = f"""---
type: linkedin_post
action: post_to_linkedin
created: {now.isoformat()}
expires: {expires.isoformat()}
priority: medium
risk_level: high
scheduled_time: {scheduled_time.isoformat()}
---

# Approval Request: LinkedIn Post

## Post Content

{full_post}

## Context
- **Type**: {post_type}
- **Character Count**: {len(full_post)}
- **Hashtags**: {len(hashtags)}
- **Scheduled For**: {scheduled_time.strftime("%A, %I:%M %p UTC")}

## Posting Details
- **Platform**: LinkedIn
- **Visibility**: Public
- **Optimal Time**: {"Yes" if 8 <= scheduled_time.hour <= 10 else "No"} (high engagement window)

## To Approve
Move this file to: ../Approved/

## To Reject
Move this file to: ../Rejected/

## To Modify
Edit the post content above, then move to ../Approved/

---

**Generated**: {now.strftime("%Y-%m-%d %H:%M:%S UTC")}
**Expires**: {expires.strftime("%Y-%m-%d %H:%M:%S UTC")}
"""

        # Save to Pending_Approval/
        timestamp = now.strftime("%Y%m%d_%H%M%S")
        filename = f"linkedin_post_{timestamp}.md"
        filepath = self.pending_approval_path / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(approval_content)

        logger.info(f"Created approval request: {filepath}")
        return filepath

    def post_to_linkedin(self, approval_file: Path) -> Dict[str, any]:
        """
        Post approved content to LinkedIn.

        Args:
            approval_file: Path to approved request file

        Returns:
            Result dictionary with status and details
        """
        result = {
            "success": False,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "approval_file": str(approval_file),
            "error": None
        }

        try:
            # Read approval file
            with open(approval_file, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract post content (between ## Post Content and ## Context)
            if "## Post Content" not in content:
                raise ValueError("Invalid approval file format")

            post_section = content.split("## Post Content")[1].split("##")[0].strip()

            # Log the posting attempt
            logger.info(f"Posting to LinkedIn: {post_section[:50]}...")

            # TODO: Implement actual LinkedIn posting via Playwright
            # For now, this is a dry-run that logs the action
            result["success"] = True
            result["post_content"] = post_section
            result["note"] = "DRY RUN - LinkedIn session not configured. Set up session with linkedin_session_setup.py"

            # Log to audit file
            self._log_to_audit(result)

            logger.info(f"LinkedIn post successful (dry-run): {approval_file.name}")
            return result

        except Exception as e:
            result["error"] = str(e)
            logger.error(f"Error posting to LinkedIn: {e}")
            self._log_to_audit(result)
            return result

    def _log_to_audit(self, result: Dict):
        """Log posting result to audit file."""
        try:
            # Read existing audit log
            if self.audit_log.exists():
                with open(self.audit_log, 'r', encoding='utf-8') as f:
                    audit_data = json.load(f)
            else:
                audit_data = []

            # Append new result
            audit_data.append(result)

            # Write back
            with open(self.audit_log, 'w', encoding='utf-8') as f:
                json.dump(audit_data, f, indent=2)

        except Exception as e:
            logger.error(f"Error writing to audit log: {e}")


def generate_linkedin_post(post_type: str = "project_update", tone: str = "professional") -> Path:
    """
    Generate a LinkedIn post and create approval request.

    Args:
        post_type: Type of post to generate
        tone: Desired tone

    Returns:
        Path to approval request file
    """
    poster = LinkedInPoster()

    # Read context and accomplishments
    context = poster.read_business_context()
    accomplishments = poster.read_recent_accomplishments(days=7)

    # Generate post
    post_content, hashtags = poster.generate_post_draft(
        post_type=post_type,
        tone=tone,
        context=context,
        accomplishments=accomplishments
    )

    # Create approval request
    approval_file = poster.create_approval_request(
        post_content=post_content,
        hashtags=hashtags,
        post_type=post_type
    )

    return approval_file


def post_approved_linkedin(approval_file: Path) -> Dict:
    """
    Post an approved LinkedIn post.

    Args:
        approval_file: Path to approved request file

    Returns:
        Result dictionary
    """
    poster = LinkedInPoster()
    return poster.post_to_linkedin(approval_file)


if __name__ == "__main__":
    # Test content generation
    print("Testing LinkedIn content generation...")

    poster = LinkedInPoster()
    context = poster.read_business_context()
    accomplishments = poster.read_recent_accomplishments()

    print(f"\nBusiness Context: {context['business_name']}")
    print(f"Recent Accomplishments: {len(accomplishments)}")

    # Generate test post
    post, hashtags = poster.generate_post_draft(
        post_type="project_update",
        tone="professional",
        context=context,
        accomplishments=accomplishments
    )

    print(f"\nGenerated Post:")
    print(f"{post} {' '.join(hashtags)}")
    print(f"\nCharacter Count: {len(post + ' ' + ' '.join(hashtags))}")

    # Create approval request
    approval_file = poster.create_approval_request(post, hashtags)
    print(f"\nApproval request created: {approval_file}")
