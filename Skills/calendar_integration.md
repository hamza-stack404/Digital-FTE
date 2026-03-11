# Calendar Integration Skill

**Skill Name**: Calendar Integration
**Category**: Time Management & Scheduling
**Tier**: Gold
**Status**: Active

---

## Overview

The Calendar Integration skill enables the AI Employee to manage Google Calendar, check availability, suggest meeting times, and optimize time utilization.

**Key Capabilities:**
- Check calendar availability
- Get upcoming events
- Detect working hours patterns
- Identify vacation periods
- Suggest optimal meeting times
- Fetch web data for research

---

## Prerequisites

### Required Setup
1. **Google Cloud Project**: Project with Calendar API enabled
2. **OAuth2 Credentials**: Desktop app credentials downloaded
3. **Credentials File**: .google_credentials.json in vault
4. **MCP Server**: Browser MCP server running
5. **First-Time Auth**: Browser authorization flow completed

### Required Permissions
- Google Calendar API: Read-only access (calendar.readonly scope)

---

## Available Tools

### 1. get_calendar_availability
**Purpose**: Get calendar availability for a date range

**Parameters:**
- `start_date` (string, required): Start date (YYYY-MM-DD)
- `end_date` (string, required): End date (YYYY-MM-DD)

**Example Usage:**
```
What's my availability next week?
```

**Output:**
```
📅 Calendar Availability

Period: 2026-03-17 to 2026-03-21
Total Hours: 120.0h
Busy Hours: 32.5h
Free Hours: 87.5h
Utilization: 27.1%

Busy Slots: 8 time blocks
```

---

### 2. get_upcoming_events
**Purpose**: Get upcoming calendar events

**Parameters:**
- `days_ahead` (integer, optional): Days to look ahead (default: 7)
- `max_results` (integer, optional): Max events to return (default: 10)

**Example Usage:**
```
Show me my meetings for the next 3 days.
```

**Output:**
```
📅 Upcoming Events (5 found)

**Client Meeting - Acme Corp**
  📅 2026-03-12T10:00:00 → 2026-03-12T11:00:00
  📍 Zoom
  👥 3 attendees

**Team Standup**
  📅 2026-03-12T14:00:00 → 2026-03-12T14:30:00
  📍 Office
  👥 5 attendees

[... more events ...]
```

---

### 3. check_time_slot_available
**Purpose**: Check if a specific time slot is available

**Parameters:**
- `start_time` (string, required): Start time (ISO 8601)
- `end_time` (string, required): End time (ISO 8601)

**Example Usage:**
```
Am I free tomorrow at 2 PM for a 1-hour meeting?
```

**Output:**
```
✅ Time Slot Available

Start: 2026-03-12T14:00:00
End: 2026-03-12T15:00:00

No conflicts found - this time slot is free!
```

---

### 4. get_working_hours
**Purpose**: Detect typical working hours from calendar patterns

**Parameters:**
- `lookback_days` (integer, optional): Days to analyze (default: 30)

**Example Usage:**
```
What are my typical working hours?
```

**Output:**
```
⏰ Working Hours Pattern

Analysis Period: Last 30 days

Monday: 09:00 - 18:00 (12 events)
Tuesday: 09:00 - 17:00 (10 events)
Wednesday: 09:00 - 18:00 (15 events)
Thursday: 09:00 - 17:00 (11 events)
Friday: 09:00 - 16:00 (8 events)
Saturday: No data (0 events)
Sunday: No data (0 events)

💡 Based on calendar event patterns
```

---

### 5. detect_vacation_periods
**Purpose**: Detect vacation periods from calendar

**Parameters:**
- `lookback_days` (integer, optional): Days to analyze (default: 90)

**Example Usage:**
```
When was I on vacation in the last 3 months?
```

**Output:**
```
🏖️ Vacation Periods Detected (2 found)

**Summer Vacation**
  📅 2025-12-20 → 2026-01-03

**Long Weekend**
  📅 2026-02-14 → 2026-02-17
```

---

### 6. suggest_meeting_times
**Purpose**: Suggest available meeting times

**Parameters:**
- `duration_minutes` (integer, required): Meeting duration
- `days_ahead` (integer, optional): Days to look ahead (default: 7)
- `preferred_start_hour` (integer, optional): Preferred start hour (default: 9)
- `preferred_end_hour` (integer, optional): Preferred end hour (default: 17)

**Example Usage:**
```
Suggest 5 times for a 60-minute meeting this week.
```

**Output:**
```
💡 Meeting Time Suggestions

Duration: 60 minutes
Preferred Hours: 9:00 - 17:00

Available Slots:
1. 2026-03-12T10:00:00 → 2026-03-12T11:00:00 (60 min)
2. 2026-03-12T14:00:00 → 2026-03-12T15:00:00 (60 min)
3. 2026-03-13T09:00:00 → 2026-03-13T10:00:00 (60 min)
4. 2026-03-13T15:00:00 → 2026-03-13T16:00:00 (60 min)
5. 2026-03-14T11:00:00 → 2026-03-14T12:00:00 (60 min)
```

---

### 7. fetch_web_data
**Purpose**: Fetch data from a web page for research

**Parameters:**
- `url` (string, required): URL to fetch
- `selector` (string, optional): CSS selector for specific content

**Example Usage:**
```
Fetch the main content from https://example.com/article
```

**Output:**
```
🌐 Web Data Fetched

URL: https://example.com/article
Title: Example Article Title
Selector: Full page

Content Preview:
[First 500 characters of content]...
```

---

## Common Workflows

### Meeting Scheduling Workflow
1. **Client requests meeting**: "Schedule a meeting with [client] next week"
2. **AI checks availability**: Queries calendar for free slots
3. **AI suggests times**: Provides 3-5 options
4. **Human selects time**: Chooses preferred slot
5. **AI confirms**: Sends meeting invite (via email skill)
6. **AI adds to calendar**: Creates calendar event

### Time Blocking Workflow
1. **AI analyzes utilization**: Reviews calendar patterns
2. **AI identifies gaps**: Finds unscheduled time
3. **AI suggests blocks**: Proposes focus time blocks
4. **Human approves**: Confirms time blocks
5. **AI creates events**: Adds "Focus Time" blocks to calendar

### Vacation Planning Workflow
1. **Human plans vacation**: "I'll be on vacation March 20-27"
2. **AI checks conflicts**: Reviews calendar for scheduled events
3. **AI identifies issues**: Flags conflicting meetings
4. **AI suggests reschedule**: Proposes alternative times
5. **AI creates OOO**: Adds vacation block to calendar
6. **AI sets auto-reply**: Configures email auto-responder

---

## Best Practices

### Calendar Management
- ✅ Block focus time for deep work (2-4 hour blocks)
- ✅ Schedule breaks between meetings
- ✅ Set realistic meeting durations
- ✅ Include meeting agendas in descriptions
- ✅ Add video/location details
- ❌ Don't overbook your calendar (>80% utilization)
- ❌ Don't schedule back-to-back meetings all day
- ❌ Don't forget to block personal time

### Meeting Optimization
- ✅ Default to 25 or 50-minute meetings (not 30/60)
- ✅ Decline meetings without clear agendas
- ✅ Batch similar meetings together
- ✅ Schedule important meetings during peak energy times
- ❌ Don't accept every meeting invitation
- ❌ Don't schedule meetings during focus time
- ❌ Don't forget to prepare for meetings

### Time Utilization
- **Optimal Utilization**: 60-70% (balance of meetings and focus time)
- **Warning Zone**: 70-80% (risk of burnout)
- **Overbooked**: >80% (unsustainable)
- **Underutilized**: <40% (opportunity for more client work)

---

## Time Management Strategies

### Time Blocking
- **Morning Block (9-12)**: Deep work, creative tasks
- **Afternoon Block (1-3)**: Meetings, collaboration
- **Late Afternoon (3-5)**: Admin, email, planning

### Meeting Batching
- **Meeting Days**: Tuesday, Thursday (heavy meeting load)
- **Focus Days**: Monday, Wednesday, Friday (minimal meetings)
- **Admin Day**: Friday afternoon (planning, review)

### Energy Management
- **Peak Energy**: 9 AM - 12 PM (schedule important work)
- **Post-Lunch Dip**: 1-3 PM (schedule lighter tasks or meetings)
- **Second Wind**: 3-5 PM (good for collaboration)

---

## Integration with Other Skills

### Email Skill
- Send meeting invites automatically
- Sync calendar with email responses
- Send meeting reminders

### Task Management
- Convert calendar events to tasks
- Block time for task completion
- Track time spent on projects

### Business Intelligence
- Calendar utilization in CEO briefing
- Meeting patterns analyzed
- Productivity recommendations

---

## Troubleshooting

### Issue: "Authentication failed"
**Cause**: Invalid or expired OAuth token
**Solution**:
1. Delete .google_token.pickle
2. Run calendar client again
3. Complete browser authorization flow
4. New token will be saved

### Issue: "No events found"
**Cause**: Wrong calendar, date range, or permissions
**Solution**:
1. Verify querying correct calendar (primary)
2. Check date range is valid
3. Ensure calendar.readonly permission granted
4. Test with Google Calendar web UI

### Issue: "Rate limit exceeded"
**Cause**: Too many API calls in short time
**Solution**:
1. Google Calendar API limit: 1,000,000 queries/day
2. Implement caching for frequently accessed data
3. Batch requests when possible
4. Wait and retry after rate limit reset

### Issue: "Time zone issues"
**Cause**: Mismatched time zones
**Solution**:
1. All times stored in UTC internally
2. Convert to local time for display
3. Verify calendar time zone settings
4. Use ISO 8601 format with time zone

---

## Privacy & Security

### Data Access
- Read-only access to calendar (cannot modify)
- Only accesses primary calendar
- No access to other users' calendars
- Respects calendar privacy settings

### Data Storage
- OAuth token stored locally (.google_token.pickle)
- Token encrypted at rest
- Token expires after inactivity
- No calendar data stored permanently

### Best Practices
- Review OAuth permissions regularly
- Revoke access if no longer needed
- Don't share credentials or tokens
- Use separate calendar for sensitive events

---

## Performance Metrics

Track these metrics for calendar integration:

- **API Response Time**: Target < 2 seconds
- **Availability Check Accuracy**: Target 100%
- **Meeting Suggestion Quality**: Target 90% acceptance rate
- **Time Zone Accuracy**: Target 100%
- **Uptime**: Target 99%+

---

## Future Enhancements

Potential improvements for future versions:

- Write access for creating/modifying events
- Multi-calendar support
- Automatic meeting scheduling with AI
- Smart meeting duration suggestions
- Travel time calculation and blocking
- Integration with video conferencing platforms
- Meeting analytics and insights

---

**Last Updated**: 2026-03-11
**Version**: 1.0
**Maintainer**: Gold Tier Implementation Team
