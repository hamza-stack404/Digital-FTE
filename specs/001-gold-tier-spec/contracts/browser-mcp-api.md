# Browser MCP Server API Contract

**Version**: 1.0.0
**Protocol**: MCP (Model Context Protocol)
**Transport**: stdio
**Date**: 2026-03-11

## Overview

The Browser MCP Server provides Claude Code with tools for Google Calendar integration and web-based data gathering. Primary focus is calendar availability checking for cross-domain scheduling.

**Primary Use Case**: Google Calendar integration for personal/business availability
**Secondary Use Case**: Web data gathering for business intelligence (if needed)

---

## Connection

**Server Start Command**:
```bash
python ~/AI_Employee_Vault/mcp_servers/browser_mcp/server.py
```

**Configuration** (in MCP config):
```json
{
  "mcpServers": {
    "browser": {
      "command": "python",
      "args": ["~/AI_Employee_Vault/mcp_servers/browser_mcp/server.py"],
      "env": {
        "GOOGLE_CALENDAR_CREDENTIALS": "${GOOGLE_CALENDAR_CREDENTIALS_PATH}"
      }
    }
  }
}
```

---

## Tools

### 1. get_calendar_availability

**Purpose**: Check calendar availability for scheduling

**Parameters**:
- `start_datetime` (string, required): Start of time range (ISO 8601)
- `end_datetime` (string, required): End of time range (ISO 8601)
- `calendars` (array, optional): Specific calendar IDs (default: all accessible calendars)
- `include_tentative` (boolean, optional): Include tentative events as busy (default: true)

**Returns**:
```json
{
  "success": true,
  "time_range": {
    "start": "2026-03-15T09:00:00Z",
    "end": "2026-03-15T17:00:00Z"
  },
  "busy_periods": [
    {
      "start": "2026-03-15T10:00:00Z",
      "end": "2026-03-15T11:00:00Z",
      "calendar": "personal",
      "event_title": "Doctor Appointment",
      "event_type": "personal"
    },
    {
      "start": "2026-03-15T14:00:00Z",
      "end": "2026-03-15T15:30:00Z",
      "calendar": "business",
      "event_title": "Client Meeting",
      "event_type": "business"
    }
  ],
  "free_periods": [
    {
      "start": "2026-03-15T09:00:00Z",
      "end": "2026-03-15T10:00:00Z",
      "duration_minutes": 60
    },
    {
      "start": "2026-03-15T11:00:00Z",
      "end": "2026-03-15T14:00:00Z",
      "duration_minutes": 180
    }
  ],
  "availability_summary": {
    "total_minutes": 480,
    "busy_minutes": 150,
    "free_minutes": 330,
    "availability_percentage": 68.75
  }
}
```

**Errors**:
- `AUTHENTICATION_ERROR`: Invalid Google Calendar credentials
- `CALENDAR_NOT_FOUND`: Calendar ID not found
- `INVALID_TIME_RANGE`: End time before start time
- `API_QUOTA_EXCEEDED`: Google Calendar API quota exceeded

---

### 2. get_upcoming_events

**Purpose**: Get upcoming calendar events for context awareness

**Parameters**:
- `days_ahead` (integer, optional): Number of days to look ahead (default: 7)
- `calendars` (array, optional): Specific calendar IDs (default: all)
- `event_types` (array, optional): Filter by type ["personal", "business", "all"] (default: "all")

**Returns**:
```json
{
  "success": true,
  "event_count": 12,
  "events": [
    {
      "event_id": "evt_123456",
      "title": "Team Standup",
      "start": "2026-03-12T09:00:00Z",
      "end": "2026-03-12T09:30:00Z",
      "calendar": "business",
      "event_type": "business",
      "location": "Zoom",
      "attendees": 5,
      "status": "confirmed"
    },
    {
      "event_id": "evt_789012",
      "title": "Vacation",
      "start": "2026-03-20T00:00:00Z",
      "end": "2026-03-27T00:00:00Z",
      "calendar": "personal",
      "event_type": "personal",
      "all_day": true,
      "status": "confirmed"
    }
  ]
}
```

---

### 3. check_time_slot_available

**Purpose**: Check if a specific time slot is available

**Parameters**:
- `start_datetime` (string, required): Proposed start time (ISO 8601)
- `duration_minutes` (integer, required): Duration in minutes
- `calendars` (array, optional): Calendars to check (default: all)
- `buffer_minutes` (integer, optional): Buffer time before/after (default: 0)

**Returns**:
```json
{
  "success": true,
  "time_slot": {
    "start": "2026-03-15T14:00:00Z",
    "end": "2026-03-15T15:00:00Z",
    "duration_minutes": 60
  },
  "available": false,
  "conflicts": [
    {
      "event_title": "Client Meeting",
      "start": "2026-03-15T14:00:00Z",
      "end": "2026-03-15T15:30:00Z",
      "calendar": "business"
    }
  ],
  "alternative_slots": [
    {
      "start": "2026-03-15T15:30:00Z",
      "end": "2026-03-15T16:30:00Z",
      "available": true
    },
    {
      "start": "2026-03-16T14:00:00Z",
      "end": "2026-03-16T15:00:00Z",
      "available": true
    }
  ]
}
```

---

### 4. get_working_hours

**Purpose**: Get user's typical working hours for scheduling optimization

**Parameters**:
- `analyze_days` (integer, optional): Days of history to analyze (default: 30)

**Returns**:
```json
{
  "success": true,
  "working_hours": {
    "monday": {"start": "09:00", "end": "17:00"},
    "tuesday": {"start": "09:00", "end": "17:00"},
    "wednesday": {"start": "09:00", "end": "17:00"},
    "thursday": {"start": "09:00", "end": "17:00"},
    "friday": {"start": "09:00", "end": "16:00"},
    "saturday": null,
    "sunday": null
  },
  "most_productive_hours": ["10:00-12:00", "14:00-16:00"],
  "typical_meeting_times": ["10:00", "14:00", "15:00"],
  "analysis_period": "2026-02-10 to 2026-03-11"
}
```

---

### 5. detect_vacation_periods

**Purpose**: Detect vacation or out-of-office periods

**Parameters**:
- `start_date` (string, required): Start of search range (ISO 8601)
- `end_date` (string, required): End of search range (ISO 8601)

**Returns**:
```json
{
  "success": true,
  "vacation_periods": [
    {
      "start": "2026-03-20",
      "end": "2026-03-27",
      "duration_days": 7,
      "type": "vacation",
      "calendar": "personal"
    }
  ],
  "out_of_office_days": 7,
  "working_days_available": 23
}
```

---

### 6. suggest_meeting_times

**Purpose**: Suggest optimal meeting times based on availability and preferences

**Parameters**:
- `duration_minutes` (integer, required): Meeting duration
- `preferred_days` (array, optional): Preferred days of week (default: weekdays)
- `preferred_time_range` (object, optional): Preferred time range {"start": "09:00", "end": "17:00"}
- `days_ahead` (integer, optional): How many days to search (default: 14)
- `num_suggestions` (integer, optional): Number of suggestions (default: 5)

**Returns**:
```json
{
  "success": true,
  "suggestions": [
    {
      "start": "2026-03-12T10:00:00Z",
      "end": "2026-03-12T11:00:00Z",
      "score": 0.95,
      "reasons": [
        "Within productive hours (10am-12pm)",
        "No conflicts",
        "Preferred day (Tuesday)",
        "Buffer time before/after"
      ]
    },
    {
      "start": "2026-03-13T14:00:00Z",
      "end": "2026-03-13T15:00:00Z",
      "score": 0.88,
      "reasons": [
        "Within working hours",
        "No conflicts",
        "Common meeting time"
      ]
    }
  ]
}
```

---

### 7. fetch_web_data (Secondary Use Case)

**Purpose**: Fetch data from web pages for business intelligence

**Parameters**:
- `url` (string, required): URL to fetch
- `selectors` (array, optional): CSS selectors for specific data
- `wait_for` (string, optional): CSS selector to wait for before extracting

**Returns**:
```json
{
  "success": true,
  "url": "https://example.com/pricing",
  "data": {
    "title": "Pricing Page",
    "extracted_data": {
      "price": "$99/month",
      "features": ["Feature 1", "Feature 2"]
    }
  },
  "fetched_at": "2026-03-11T15:00:00Z"
}
```

**Note**: Use sparingly; primarily for competitor research or data not available via APIs

---

## Google Calendar API Integration

### Authentication
- OAuth2 flow for initial setup
- Credentials stored in `Config/google_calendar_credentials.json`
- Automatic token refresh
- Tokens expire after 7 days (refresh tokens valid indefinitely)

### Permissions Required
- `https://www.googleapis.com/auth/calendar.readonly` - Read calendar events
- `https://www.googleapis.com/auth/calendar.events.readonly` - Read event details

### API Limits
- **Free Tier**: 1,000,000 queries/day
- **Rate Limit**: 10 queries/second per user
- **Quota**: Far exceeds expected usage (50-100 queries/day)

---

## Error Handling

All tools return errors in this format:
```json
{
  "success": false,
  "error_code": "ERROR_CODE",
  "error_message": "Human-readable error message",
  "details": {}
}
```

**Common Error Codes**:
- `AUTHENTICATION_ERROR`: Invalid or expired credentials
- `CALENDAR_NOT_FOUND`: Calendar ID not found
- `API_QUOTA_EXCEEDED`: Google Calendar API quota exceeded
- `INVALID_TIME_RANGE`: Invalid date/time range
- `NETWORK_ERROR`: Network connection failed
- `PERMISSION_DENIED`: Insufficient permissions

---

## Rate Limits

- **Google Calendar API**: 10 queries/second per user
- **MCP Server**: Max 100 requests per minute
- **Caching**: Calendar data cached for 15 minutes

---

## Circuit Breaker

- Opens after 5 consecutive Google API failures
- Half-open after 60 seconds
- Closes after 3 successful requests

---

## Retry Policy

- Automatic retry on transient errors (network, timeout)
- Exponential backoff: 1s, 2s, 4s, 8s
- Maximum 4 retries
- No retry on authentication or permission errors

---

## Caching Strategy

**Calendar Events**:
- Cache duration: 15 minutes
- Cache key: calendar_id + time_range
- Invalidate on: manual refresh request

**Working Hours Analysis**:
- Cache duration: 24 hours
- Recalculate: daily at midnight

---

## Audit Logging

All operations logged with:
- Timestamp
- User (Claude Code)
- Operation
- Calendar(s) accessed
- Time range queried
- Result (success/failure)
- Execution time

Log location: `~/AI_Employee_Vault/Logs/browser_mcp_{date}.log`

---

## Health Check

**Endpoint**: `health_check` tool

**Returns**:
```json
{
  "status": "healthy",
  "google_calendar": {
    "status": "connected",
    "calendars_accessible": 2,
    "token_expires": "2026-03-18T00:00:00Z",
    "quota_remaining": 999850
  },
  "cache_status": {
    "cached_entries": 5,
    "cache_hit_rate": 0.75
  }
}
```

---

## Privacy & Security

- **Read-Only Access**: No calendar modification capabilities
- **Local Storage**: No calendar data stored permanently (cache only)
- **Credentials**: Stored encrypted in vault Config/
- **No Logging**: Event details not logged (only metadata)
- **HTTPS**: All API calls over HTTPS

---

## Testing

**Test Mode**: Set `BROWSER_TEST_MODE=true` to use mock calendar data

**Mock Responses**: Available for unit testing without Google API calls
