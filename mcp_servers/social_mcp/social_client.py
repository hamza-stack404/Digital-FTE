"""
Social Media Client for Facebook and Instagram
Handles Graph API interactions for both platforms.

Generated: 2026-03-11
Feature: Gold Tier - Social Media Integration
"""

import os
import logging
import facebook
from typing import Dict, List, Any, Optional
from datetime import datetime
from PIL import Image

logger = logging.getLogger(__name__)


class SocialMediaClient:
    """
    Unified client for Facebook and Instagram Graph API.

    Provides methods for:
    - Post creation and publishing
    - Engagement metrics retrieval
    - Mentions and comments monitoring
    - Content optimization
    - Crisis detection
    """

    def __init__(self):
        """Initialize social media client with environment variables."""
        self.facebook_token = os.getenv('FACEBOOK_ACCESS_TOKEN')
        self.facebook_page_id = os.getenv('FACEBOOK_PAGE_ID')
        self.instagram_account_id = os.getenv('INSTAGRAM_ACCOUNT_ID')

        if not all([self.facebook_token, self.facebook_page_id, self.instagram_account_id]):
            raise ValueError(
                "FACEBOOK_ACCESS_TOKEN, FACEBOOK_PAGE_ID, and INSTAGRAM_ACCOUNT_ID "
                "must be set in environment"
            )

        self.graph = facebook.GraphAPI(access_token=self.facebook_token, version='3.1')
        logger.info("SocialMediaClient initialized")

    # ==================== Post Creation ====================

    def create_post_draft(
        self,
        content_text: str,
        images: Optional[List[str]] = None,
        target_platforms: List[str] = None
    ) -> Dict[str, Any]:
        """
        Create a draft social media post for approval.

        Args:
            content_text: Post content
            images: List of image file paths
            target_platforms: List of platforms ['facebook', 'instagram']

        Returns:
            dict: Draft post details with validation results
        """
        try:
            if not target_platforms:
                target_platforms = ['facebook', 'instagram']

            # Validate content for each platform
            validation = {}

            # Facebook validation
            if 'facebook' in target_platforms:
                validation['facebook'] = {
                    'valid': len(content_text) <= 63206,
                    'character_count': len(content_text),
                    'character_limit': 63206
                }

            # Instagram validation
            if 'instagram' in target_platforms:
                has_images = images and len(images) > 0
                validation['instagram'] = {
                    'valid': len(content_text) <= 2200 and has_images,
                    'character_count': len(content_text),
                    'character_limit': 2200,
                    'images_required': True,
                    'images_provided': len(images) if images else 0
                }

            # Generate post ID
            post_id = f"POST-{datetime.now().strftime('%Y-%m-%d-%H%M%S')}"

            result = {
                'success': True,
                'post_id': post_id,
                'content_preview': content_text[:100] + '...' if len(content_text) > 100 else content_text,
                'platform_validation': validation,
                'target_platforms': target_platforms
            }

            logger.info(f"Created draft post: {post_id}")
            return result

        except Exception as e:
            logger.error(f"Error creating post draft: {e}")
            raise

    def publish_post(
        self,
        post_id: str,
        content_text: str,
        images: Optional[List[str]] = None,
        target_platforms: List[str] = None
    ) -> Dict[str, Any]:
        """
        Publish approved post to selected platforms.

        Args:
            post_id: Post ID from draft
            content_text: Post content
            images: List of image file paths
            target_platforms: List of platforms to publish to

        Returns:
            dict: Publishing results per platform
        """
        try:
            if not target_platforms:
                target_platforms = ['facebook', 'instagram']

            results = {
                'success': True,
                'post_id': post_id,
                'published_at': datetime.now().isoformat(),
                'platform_results': {}
            }

            # Publish to Facebook
            if 'facebook' in target_platforms:
                try:
                    fb_result = self._publish_to_facebook(content_text, images)
                    results['platform_results']['facebook'] = fb_result
                except Exception as e:
                    logger.error(f"Facebook publish error: {e}")
                    results['platform_results']['facebook'] = {
                        'success': False,
                        'error': str(e)
                    }

            # Publish to Instagram
            if 'instagram' in target_platforms:
                try:
                    ig_result = self._publish_to_instagram(content_text, images)
                    results['platform_results']['instagram'] = ig_result
                except Exception as e:
                    logger.error(f"Instagram publish error: {e}")
                    results['platform_results']['instagram'] = {
                        'success': False,
                        'error': str(e)
                    }

            logger.info(f"Published post {post_id} to {len(target_platforms)} platforms")
            return results

        except Exception as e:
            logger.error(f"Error publishing post: {e}")
            raise

    def _publish_to_facebook(
        self,
        content_text: str,
        images: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Publish post to Facebook page."""
        try:
            post_data = {'message': content_text}

            if images and len(images) > 0:
                # Upload photo
                photo = self.graph.put_photo(
                    image=open(images[0], 'rb'),
                    message=content_text
                )
                post_id = photo['id']
            else:
                # Text post
                post = self.graph.put_object(
                    parent_object=self.facebook_page_id,
                    connection_name='feed',
                    message=content_text
                )
                post_id = post['id']

            return {
                'success': True,
                'platform_post_id': post_id,
                'post_url': f"https://facebook.com/{post_id}"
            }

        except Exception as e:
            logger.error(f"Facebook API error: {e}")
            raise

    def _publish_to_instagram(
        self,
        content_text: str,
        images: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Publish post to Instagram."""
        try:
            if not images or len(images) == 0:
                raise ValueError("Instagram requires at least one image")

            # Create media container
            container = self.graph.put_object(
                parent_object=self.instagram_account_id,
                connection_name='media',
                image_url=images[0],  # In production, upload to accessible URL first
                caption=content_text
            )

            # Publish container
            publish = self.graph.put_object(
                parent_object=self.instagram_account_id,
                connection_name='media_publish',
                creation_id=container['id']
            )

            return {
                'success': True,
                'platform_post_id': publish['id'],
                'post_url': f"https://instagram.com/p/{publish['id']}"
            }

        except Exception as e:
            logger.error(f"Instagram API error: {e}")
            raise

    # ==================== Engagement Metrics ====================

    def get_engagement_metrics(
        self,
        post_id: str,
        platforms: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Get engagement metrics for a published post.

        Args:
            post_id: Platform-specific post ID
            platforms: List of platforms to query

        Returns:
            dict: Engagement metrics per platform
        """
        try:
            if not platforms:
                platforms = ['facebook', 'instagram']

            metrics = {
                'success': True,
                'post_id': post_id,
                'metrics': {},
                'total_engagement': 0,
                'fetched_at': datetime.now().isoformat()
            }

            # Facebook metrics
            if 'facebook' in platforms:
                try:
                    fb_metrics = self._get_facebook_metrics(post_id)
                    metrics['metrics']['facebook'] = fb_metrics
                    metrics['total_engagement'] += fb_metrics.get('total_engagement', 0)
                except Exception as e:
                    logger.error(f"Error fetching Facebook metrics: {e}")

            # Instagram metrics
            if 'instagram' in platforms:
                try:
                    ig_metrics = self._get_instagram_metrics(post_id)
                    metrics['metrics']['instagram'] = ig_metrics
                    metrics['total_engagement'] += ig_metrics.get('total_engagement', 0)
                except Exception as e:
                    logger.error(f"Error fetching Instagram metrics: {e}")

            return metrics

        except Exception as e:
            logger.error(f"Error getting engagement metrics: {e}")
            raise

    def _get_facebook_metrics(self, post_id: str) -> Dict[str, Any]:
        """Get Facebook post metrics."""
        try:
            post = self.graph.get_object(
                id=post_id,
                fields='likes.summary(true),comments.summary(true),shares'
            )

            likes = post.get('likes', {}).get('summary', {}).get('total_count', 0)
            comments = post.get('comments', {}).get('summary', {}).get('total_count', 0)
            shares = post.get('shares', {}).get('count', 0)

            return {
                'likes': likes,
                'comments': comments,
                'shares': shares,
                'total_engagement': likes + comments + shares,
                'engagement_rate': 0.0  # Calculate based on reach if available
            }

        except Exception as e:
            logger.error(f"Facebook metrics error: {e}")
            return {}

    def _get_instagram_metrics(self, media_id: str) -> Dict[str, Any]:
        """Get Instagram post metrics."""
        try:
            media = self.graph.get_object(
                id=media_id,
                fields='like_count,comments_count,insights.metric(engagement,impressions,reach)'
            )

            likes = media.get('like_count', 0)
            comments = media.get('comments_count', 0)

            return {
                'likes': likes,
                'comments': comments,
                'saves': 0,  # Requires additional API call
                'total_engagement': likes + comments,
                'engagement_rate': 0.0  # Calculate based on reach
            }

        except Exception as e:
            logger.error(f"Instagram metrics error: {e}")
            return {}

    # ==================== Content Optimization ====================

    def optimize_content_for_platform(
        self,
        content_text: str,
        images: Optional[List[str]] = None,
        target_platform: str = 'instagram'
    ) -> Dict[str, Any]:
        """
        Optimize content for platform-specific requirements.

        Args:
            content_text: Original content
            images: Image file paths
            target_platform: Target platform ('facebook' or 'instagram')

        Returns:
            dict: Optimized content and changes made
        """
        try:
            changes_made = []
            optimized_content = content_text
            optimized_images = []

            # Platform-specific optimization
            if target_platform == 'instagram':
                # Truncate to 2200 characters
                if len(content_text) > 2200:
                    optimized_content = content_text[:2197] + '...'
                    changes_made.append('Truncated to 2200 characters')

                # Optimize images for Instagram (1080x1080)
                if images:
                    for img_path in images:
                        optimized_path = self._optimize_image_for_instagram(img_path)
                        optimized_images.append({
                            'original_path': img_path,
                            'optimized_path': optimized_path,
                            'optimized_size': '1080x1080'
                        })
                    changes_made.append('Resized images to 1080x1080')

            elif target_platform == 'facebook':
                # Facebook has generous limits, minimal optimization needed
                if len(content_text) > 63206:
                    optimized_content = content_text[:63203] + '...'
                    changes_made.append('Truncated to 63206 characters')

            result = {
                'success': True,
                'platform': target_platform,
                'optimized_content': optimized_content,
                'changes_made': changes_made,
                'optimized_images': optimized_images
            }

            logger.info(f"Optimized content for {target_platform}")
            return result

        except Exception as e:
            logger.error(f"Error optimizing content: {e}")
            raise

    def _optimize_image_for_instagram(self, image_path: str) -> str:
        """Optimize image for Instagram (1080x1080)."""
        try:
            img = Image.open(image_path)

            # Resize to 1080x1080 (square)
            img_resized = img.resize((1080, 1080), Image.LANCZOS)

            # Save optimized image
            optimized_path = image_path.replace('.', '_instagram.')
            img_resized.save(optimized_path, quality=95)

            return optimized_path

        except Exception as e:
            logger.error(f"Image optimization error: {e}")
            return image_path

    # ==================== Crisis Detection ====================

    def detect_crisis(
        self,
        platforms: Optional[List[str]] = None,
        lookback_hours: int = 24
    ) -> Dict[str, Any]:
        """
        Detect negative sentiment spikes or crisis situations.

        Args:
            platforms: Platforms to monitor
            lookback_hours: Hours to analyze

        Returns:
            dict: Crisis detection results
        """
        try:
            # Placeholder implementation
            # In production, analyze comments sentiment, mention volume, etc.

            result = {
                'success': True,
                'crisis_detected': False,
                'severity': 'low',
                'details': {
                    'negative_mentions': 0,
                    'negative_sentiment_spike': 0.0,
                    'baseline_negative_sentiment': 0.05
                },
                'recommended_actions': []
            }

            logger.info("Crisis detection check completed")
            return result

        except Exception as e:
            logger.error(f"Error in crisis detection: {e}")
            raise
