# Social Media Management Skill

**Skill Name**: Social Media Management
**Category**: Marketing & Engagement
**Tier**: Gold
**Status**: Active

---

## Overview

The Social Media Management skill enables the AI Employee to manage Facebook and Instagram presence, create content, monitor engagement, and respond to customer interactions.

**Key Capabilities:**
- Create and publish social media posts
- Monitor comments and direct messages
- Track engagement metrics
- Optimize content for each platform
- Detect and respond to crisis situations
- Analyze top-performing content

---

## Prerequisites

### Required Setup
1. **Facebook Page**: Business page with admin access
2. **Instagram Business Account**: Connected to Facebook page
3. **Graph API Access**: Facebook app with required permissions
4. **Access Tokens**: Long-lived page access tokens (60 days)
5. **MCP Server**: Social Media MCP server running
6. **Watchers**: Facebook and Instagram watchers running

### Required Permissions
- pages_show_list
- pages_read_engagement
- pages_manage_posts
- pages_manage_metadata
- instagram_basic
- instagram_manage_comments
- instagram_manage_messages

---

## Available Tools

### 1. create_post_draft
**Purpose**: Create a draft social media post for approval

**Parameters:**
- `content_text` (string, required): Post content/caption
- `images` (array, optional): List of image file paths
- `target_platforms` (array, optional): ["facebook", "instagram"] (default: both)

**Example Usage:**
```
Create a post announcing our new service launch with the image at /path/to/image.jpg for both Facebook and Instagram.
```

**Workflow:**
1. AI creates post draft with content and images
2. AI validates content for each platform (character limits, image requirements)
3. Draft saved to /Odoo_Sync/Social_Media/ for approval
4. Human reviews and edits if needed
5. Human approves by moving to /Approved/
6. AI publishes to selected platforms

**Output:**
```
📝 Post Draft Created

Post ID: POST-2026-03-11-143022
Preview: Exciting news! We're launching our new...
Target Platforms: facebook, instagram

Platform Validation:
Facebook: ✅ Valid (245/63206 chars)
Instagram: ✅ Valid (245/2200 chars) - 1 images provided

💡 Save this draft to /Odoo_Sync/Social_Media/ for approval workflow
```

---

### 2. publish_post
**Purpose**: Publish approved post to selected platforms

**Parameters:**
- `post_id` (string, required): Post ID from draft
- `content_text` (string, required): Post content
- `images` (array, optional): Image file paths
- `target_platforms` (array, required): Platforms to publish to

**Example Usage:**
```
Publish the approved post POST-2026-03-11-143022 to Facebook and Instagram.
```

**Output:**
```
🚀 Post Publishing Results

Post ID: POST-2026-03-11-143022
Published At: 2026-03-11T14:35:00

Platform Results:
Facebook: ✅ Published - https://facebook.com/123456789
Instagram: ✅ Published - https://instagram.com/p/ABC123
```

---

### 3. get_engagement_metrics
**Purpose**: Get engagement metrics for a published post

**Parameters:**
- `post_id` (string, required): Platform-specific post ID
- `platforms` (array, optional): Platforms to query

**Example Usage:**
```
What's the engagement on our latest Instagram post?
```

**Output:**
```
📊 Engagement Metrics

Post ID: ABC123
Fetched At: 2026-03-11T15:00:00
Total Engagement: 487

Instagram:
  - Likes: 342
  - Comments: 28
  - Saves: 117
  - Total Engagement: 487
```

---

### 4. get_mentions
**Purpose**: Get recent mentions and comments requiring response

**Parameters:**
- `platforms` (array, optional): Platforms to check
- `since_hours` (integer, optional): Hours to look back (default: 24)

**Example Usage:**
```
Check for new mentions and comments in the last 24 hours.
```

**Output:**
```
💬 Recent Mentions

No new mentions requiring response in the last 24 hours.

💡 This feature monitors comments and mentions across platforms.
```

---

### 5. optimize_content_for_platform
**Purpose**: Optimize content for platform-specific requirements

**Parameters:**
- `content_text` (string, required): Original content
- `images` (array, optional): Image file paths
- `target_platform` (string, required): "facebook" or "instagram"

**Example Usage:**
```
Optimize this long caption for Instagram: [long text]
```

**Output:**
```
✨ Content Optimized for Instagram

Changes Made:
- Truncated to 2200 characters
- Resized images to 1080x1080

Optimized Content:
[First 200 chars of optimized content]...

💡 Content has been optimized for platform requirements.
```

---

### 6. detect_crisis
**Purpose**: Detect negative sentiment spikes or crisis situations

**Parameters:**
- `platforms` (array, optional): Platforms to monitor
- `lookback_hours` (integer, optional): Hours to analyze (default: 24)

**Example Usage:**
```
Check for any crisis situations or negative sentiment spikes.
```

**Output:**
```
✅ No Crisis Detected

Severity: low
Negative Mentions: 0
Baseline Sentiment: 5.0%

💡 Social media sentiment is within normal parameters.
```

---

## Content Strategy

### Posting Frequency
- **Facebook**: 3-5 posts per week
- **Instagram**: 4-7 posts per week
- **Best Times**: 10 AM - 2 PM (based on audience activity)

### Content Mix (80/20 Rule)
- 80% Value Content: Educational, entertaining, inspiring
- 20% Promotional: Product/service announcements, offers

### Content Types
1. **Educational**: Tips, how-tos, industry insights
2. **Behind-the-Scenes**: Team, process, culture
3. **User-Generated**: Client testimonials, case studies
4. **Promotional**: New services, special offers
5. **Engagement**: Questions, polls, contests

---

## Response Guidelines

### Response Time Targets
- **Direct Messages**: Within 1 hour during business hours
- **Comments**: Within 2 hours
- **Mentions**: Within 4 hours
- **Reviews**: Within 24 hours

### Response Tone
- Professional yet friendly
- Empathetic and helpful
- Brand voice consistent
- Personalized (use names)

### Response Templates

**Positive Comment:**
```
Thank you so much, [Name]! We're thrilled to hear that. 🙏
Let us know if there's anything else we can help with!
```

**Question:**
```
Great question, [Name]! [Answer].
Feel free to DM us if you need more details. 😊
```

**Complaint:**
```
We're sorry to hear about your experience, [Name].
We'd like to make this right. Please DM us your details
so we can resolve this quickly. 🙏
```

---

## Platform-Specific Best Practices

### Facebook
- **Character Limit**: 63,206 (but keep under 500 for engagement)
- **Image Size**: 1200x630px recommended
- **Video Length**: 1-3 minutes optimal
- **Hashtags**: 1-2 relevant hashtags
- **Links**: Include call-to-action links
- **Engagement**: Ask questions, encourage comments

### Instagram
- **Character Limit**: 2,200 (first 125 chars most important)
- **Image Size**: 1080x1080px (square) or 1080x1350px (portrait)
- **Video Length**: 15-60 seconds for feed, up to 60 min for IGTV
- **Hashtags**: 5-10 relevant hashtags (research trending)
- **Stories**: Use daily for behind-the-scenes content
- **Engagement**: Respond to all comments within 2 hours

---

## Crisis Management Protocol

### Crisis Indicators
- Sudden spike in negative comments (>10 in 1 hour)
- Negative sentiment >20% (baseline: 5%)
- Viral negative post or review
- Media attention on negative issue

### Crisis Response Steps
1. **Detect**: AI monitors sentiment and alerts
2. **Assess**: Determine severity (low/medium/high/critical)
3. **Notify**: Alert human immediately
4. **Pause**: Stop scheduled posts
5. **Respond**: Craft appropriate response
6. **Monitor**: Track situation closely
7. **Document**: Record incident and learnings

### Crisis Response Template
```
We're aware of [issue] and take this very seriously.
We're investigating and will provide an update within [timeframe].
We apologize for any inconvenience and appreciate your patience.
```

---

## Content Calendar

### Weekly Planning
- **Monday**: Plan week's content
- **Tuesday-Thursday**: Create and schedule posts
- **Friday**: Review week's performance
- **Weekend**: Engage with audience, respond to comments

### Monthly Planning
- Review previous month's performance
- Identify top-performing content
- Plan next month's themes and campaigns
- Update content calendar

### Quarterly Planning
- Analyze trends and insights
- Adjust strategy based on data
- Set new goals and KPIs
- Plan major campaigns

---

## Performance Metrics

### Engagement Metrics
- **Engagement Rate**: (Likes + Comments + Shares) / Followers
- **Reach**: Number of unique users who saw content
- **Impressions**: Total times content was displayed
- **Click-Through Rate**: Clicks / Impressions

### Growth Metrics
- **Follower Growth Rate**: New followers / Total followers
- **Audience Demographics**: Age, location, interests
- **Best Performing Content**: Top posts by engagement

### Response Metrics
- **Average Response Time**: Time to first response
- **Response Rate**: % of messages responded to
- **Resolution Rate**: % of issues resolved

---

## Troubleshooting

### Issue: "Post failed to publish"
**Cause**: API rate limit, invalid token, or content violation
**Solution**:
1. Check API rate limits (200 calls/hour for Facebook)
2. Verify access token is valid and not expired
3. Review content for policy violations
4. Wait and retry after rate limit reset

### Issue: "Images not uploading"
**Cause**: File size, format, or permissions
**Solution**:
1. Verify image format (JPG, PNG supported)
2. Check file size (<8MB for Facebook, <8MB for Instagram)
3. Ensure image dimensions meet requirements
4. Verify file permissions (readable)

### Issue: "Engagement metrics not updating"
**Cause**: API delay or permissions issue
**Solution**:
1. Wait 15-30 minutes for metrics to update
2. Verify insights permissions granted
3. Check post is published (not draft)
4. Retry metric fetch

---

## Integration with Other Skills

### Email Skill
- Send social media reports weekly
- Alert on crisis situations
- Forward important DMs to email

### Calendar Skill
- Schedule posts for optimal times
- Block time for content creation
- Set reminders for engagement

### Business Intelligence
- Social media metrics in CEO briefing
- Performance trends analyzed
- Content recommendations generated

---

## Security & Compliance

### Data Privacy
- Never share customer personal information publicly
- Comply with platform privacy policies
- Obtain consent before sharing user content
- Respect user privacy settings

### Brand Safety
- Review all content before publishing
- Avoid controversial topics unless relevant
- Maintain professional tone
- Protect brand reputation

### Access Control
- Limit access to social media accounts
- Use strong passwords and 2FA
- Rotate access tokens regularly
- Monitor for unauthorized access

---

**Last Updated**: 2026-03-11
**Version**: 1.0
**Maintainer**: Gold Tier Implementation Team
