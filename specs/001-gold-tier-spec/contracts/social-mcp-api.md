# Social Media MCP Server API Contract

**Version**: 1.0.0
**Protocol**: MCP (Model Context Protocol)
**Transport**: stdio
**Date**: 2026-03-11

## Overview

The Social Media MCP Server provides Claude Code with tools to manage social media presence on Facebook and Instagram via the official Graph API. All posts require explicit approval before publication.

**Supported Platforms**: Facebook, Instagram (via Facebook Graph API)
**Deferred Platforms**: LinkedIn, Twitter/X (API costs - deferred to Platinum tier)

---

## Connection

**Server Start Command**:
```bash
python ~/AI_Employee_Vault/mcp_servers/social_mcp/server.py
```

**Configuration** (in MCP config):
```json
{
  "mcpServers": {
    "social": {
      "command": "python",
      "args": ["~/AI_Employee_Vault/mcp_servers/social_mcp/server.py"],
      "env": {
        "FACEBOOK_ACCESS_TOKEN": "${FACEBOOK_ACCESS_TOKEN}",
        "FACEBOOK_PAGE_ID": "${FACEBOOK_PAGE_ID}",
        "INSTAGRAM_ACCOUNT_ID": "${INSTAGRAM_ACCOUNT_ID}"
      }
    }
  }
}
```

---

## Tools

### 1. create_post_draft

**Purpose**: Create a draft social media post for approval

**Parameters**:
- `content_text` (string, required): Post content
- `images` (array, optional): Array of image file paths
- `target_platforms` (array, required): Platforms ["facebook", "instagram"]
- `scheduled_time` (string, optional): ISO 8601 datetime for scheduling

**Returns**:
```json
{
  "success": true,
  "post_id": "POST-2026-0042",
  "draft_file_path": "~/AI_Employee_Vault/Social_Media/Drafts/POST-2026-0042.md",
  "content_preview": "First 100 characters...",
  "platform_validation": {
    "facebook": {
      "valid": true,
      "character_count": 250,
      "character_limit": 63206
    },
    "instagram": {
      "valid": true,
      "character_count": 250,
      "character_limit": 2200,
      "images_required": true,
      "images_provided": 1
    }
  }
}
```

**Validation Rules**:
- Facebook: Max 63,206 characters
- Instagram: Max 2,200 characters, requires at least 1 image
- Images: Max 10 per post, formats: JPG, PNG
- Scheduled time must be at least 10 minutes in future

**Errors**:
- `CONTENT_TOO_LONG`: Content exceeds platform limit
- `INSTAGRAM_MISSING_IMAGE`: Instagram requires images
- `INVALID_IMAGE_FORMAT`: Image format not supported
- `INVALID_SCHEDULE_TIME`: Schedule time in past or too soon

---

### 2. publish_post

**Purpose**: Publish an approved post to selected platforms

**Parameters**:
- `post_id` (string, required): Post ID from draft
- `immediate` (boolean, optional): Publish immediately vs scheduled (default: true)

**Returns**:
```json
{
  "success": true,
  "post_id": "POST-2026-0042",
  "published_at": "2026-03-11T14:30:00Z",
  "platform_results": {
    "facebook": {
      "success": true,
      "platform_post_id": "123456789_987654321",
      "post_url": "https://facebook.com/123456789/posts/987654321"
    },
    "instagram": {
      "success": true,
      "platform_post_id": "IG_123456789",
      "post_url": "https://instagram.com/p/ABC123/"
    }
  }
}
```

**Errors**:
- `POST_NOT_APPROVED`: Post not in Approved folder
- `PLATFORM_API_ERROR`: Platform API returned error
- `RATE_LIMIT_EXCEEDED`: Platform rate limit reached
- `AUTHENTICATION_ERROR`: Invalid access token

---

### 3. get_engagement_metrics

**Purpose**: Get engagement metrics for a published post

**Parameters**:
- `post_id` (string, required): Post ID
- `platforms` (array, optional): Specific platforms (default: all)

**Returns**:
```json
{
  "success": true,
  "post_id": "POST-2026-0042",
  "metrics": {
    "facebook": {
      "likes": 45,
      "comments": 8,
      "shares": 12,
      "clicks": 23,
      "reach": 1250,
      "impressions": 1890,
      "engagement_rate": 0.052
    },
    "instagram": {
      "likes": 78,
      "comments": 15,
      "saves": 6,
      "reach": 980,
      "impressions": 1456,
      "engagement_rate": 0.101
    }
  },
  "total_engagement": 164,
  "fetched_at": "2026-03-11T15:00:00Z"
}
```

---

### 4. get_mentions

**Purpose**: Get mentions, comments, and messages requiring response

**Parameters**:
- `platforms` (array, optional): Specific platforms (default: all)
- `since` (string, optional): ISO 8601 datetime (default: last 24 hours)
- `unread_only` (boolean, optional): Only unread items (default: true)

**Returns**:
```json
{
  "success": true,
  "mention_count": 5,
  "mentions": [
    {
      "platform": "facebook",
      "type": "comment",
      "post_id": "POST-2026-0042",
      "author": "John Doe",
      "content": "Great post! When is the next event?",
      "timestamp": "2026-03-11T13:45:00Z",
      "requires_response": true,
      "sentiment": "positive"
    }
  ]
}
```

---

### 5. analyze_top_content

**Purpose**: Analyze top-performing content for insights

**Parameters**:
- `start_date` (string, required): Start date (ISO 8601)
- `end_date` (string, required): End date (ISO 8601)
- `metric` (string, optional): Sort by ["engagement_rate", "reach", "likes"] (default: "engagement_rate")
- `limit` (integer, optional): Number of posts to return (default: 10)

**Returns**:
```json
{
  "success": true,
  "period": "2026-01-01 to 2026-03-11",
  "top_posts": [
    {
      "post_id": "POST-2026-0038",
      "content_preview": "First 100 characters...",
      "platforms": ["facebook", "instagram"],
      "published_at": "2026-02-15T10:00:00Z",
      "total_engagement": 245,
      "engagement_rate": 0.125,
      "success_factors": [
        "Posted at optimal time (10am)",
        "Included engaging image",
        "Asked question to audience",
        "Used relevant hashtags"
      ]
    }
  ],
  "insights": {
    "best_posting_time": "10:00-11:00",
    "best_day": "Tuesday",
    "avg_engagement_rate": 0.068,
    "top_hashtags": ["#business", "#productivity"]
  }
}
```

---

### 6. optimize_content_for_platform

**Purpose**: Optimize content for platform-specific requirements

**Parameters**:
- `content_text` (string, required): Original content
- `images` (array, optional): Image file paths
- `target_platform` (string, required): One of ["facebook", "instagram"]

**Returns**:
```json
{
  "success": true,
  "platform": "instagram",
  "optimized_content": "Optimized text with hashtags...",
  "changes_made": [
    "Truncated to 2200 characters",
    "Added 5 relevant hashtags",
    "Resized image to 1080x1080",
    "Added line breaks for readability"
  ],
  "optimized_images": [
    {
      "original_path": "image.jpg",
      "optimized_path": "image_instagram.jpg",
      "original_size": "2048x1536",
      "optimized_size": "1080x1080"
    }
  ]
}
```

---

### 7. schedule_post

**Purpose**: Schedule a post for future publication

**Parameters**:
- `post_id` (string, required): Post ID from approved post
- `scheduled_time` (string, required): ISO 8601 datetime

**Returns**:
```json
{
  "success": true,
  "post_id": "POST-2026-0042",
  "scheduled_time": "2026-03-15T10:00:00Z",
  "status": "scheduled"
}
```

**Errors**:
- `INVALID_SCHEDULE_TIME`: Time in past or less than 10 minutes away
- `POST_NOT_APPROVED`: Post not approved

---

### 8. detect_crisis

**Purpose**: Detect negative sentiment spikes or crisis situations

**Parameters**:
- `platforms` (array, optional): Specific platforms (default: all)
- `lookback_hours` (integer, optional): Hours to analyze (default: 24)

**Returns**:
```json
{
  "success": true,
  "crisis_detected": true,
  "severity": "medium",
  "details": {
    "negative_mentions": 15,
    "negative_sentiment_spike": 0.45,
    "baseline_negative_sentiment": 0.08,
    "trigger_posts": [
      {
        "post_id": "POST-2026-0041",
        "negative_comments": 12,
        "common_complaints": ["pricing", "customer service"]
      }
    ]
  },
  "recommended_actions": [
    "Review and respond to negative comments",
    "Consider issuing statement addressing concerns",
    "Pause scheduled posts until resolved"
  ]
}
```

---

## Platform-Specific Limits

### Facebook
- **Character Limit**: 63,206 characters
- **Images**: Max 10 per post
- **Image Formats**: JPG, PNG, GIF
- **Image Size**: Max 8MB per image
- **Rate Limits**: 200 calls/hour per user

### Instagram
- **Character Limit**: 2,200 characters
- **Images**: Required, max 10 per carousel
- **Image Formats**: JPG, PNG
- **Image Size**: Max 8MB per image
- **Aspect Ratios**: 1:1 (square), 4:5 (portrait), 1.91:1 (landscape)
- **Rate Limits**: 200 calls/hour per user

---

## Error Handling

All tools return errors in this format:
```json
{
  "success": false,
  "error_code": "ERROR_CODE",
  "error_message": "Human-readable error message",
  "platform": "facebook",
  "details": {}
}
```

**Common Error Codes**:
- `AUTHENTICATION_ERROR`: Invalid or expired access token
- `RATE_LIMIT_EXCEEDED`: Platform rate limit reached
- `CONTENT_POLICY_VIOLATION`: Content violates platform policies
- `INVALID_IMAGE`: Image format or size invalid
- `PLATFORM_API_ERROR`: Platform API returned error
- `POST_NOT_FOUND`: Post ID not found

---

## Rate Limits

- **Facebook Graph API**: 200 calls/hour per user
- **Instagram Graph API**: 200 calls/hour per user (shared with Facebook)
- **MCP Server**: Max 100 requests per minute

**Rate Limit Handling**:
- Automatic backoff when approaching limits
- Queue requests when limit reached
- Retry after rate limit reset

---

## Circuit Breaker

- Opens after 5 consecutive platform API failures
- Half-open after 300 seconds (5 minutes)
- Closes after 3 successful requests

---

## Retry Policy

- Automatic retry on transient errors (network, timeout)
- Exponential backoff: 2s, 4s, 8s, 16s
- Maximum 4 retries
- No retry on validation or policy violation errors

---

## Audit Logging

All operations logged with:
- Timestamp
- User (Claude Code)
- Operation
- Platform
- Post ID (if applicable)
- Result (success/failure)
- Execution time

Log location: `~/AI_Employee_Vault/Logs/social_mcp_{date}.log`

---

## Health Check

**Endpoint**: `health_check` tool

**Returns**:
```json
{
  "status": "healthy",
  "platforms": {
    "facebook": {
      "status": "connected",
      "token_expires": "2026-06-11T00:00:00Z",
      "rate_limit_remaining": 185
    },
    "instagram": {
      "status": "connected",
      "token_expires": "2026-06-11T00:00:00Z",
      "rate_limit_remaining": 185
    }
  }
}
```

---

## Security

- Access tokens stored in environment variables
- No tokens in logs
- HTTPS for all API calls
- Token refresh handled automatically
- Tokens expire after 60 days (long-lived tokens)

---

## Testing

**Test Mode**: Set `SOCIAL_TEST_MODE=true` to use test accounts

**Mock Responses**: Available for unit testing without API calls
