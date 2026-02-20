# Data Model: Silver Tier Entities

**Feature**: Silver Tier - Functional Assistant
**Date**: 2026-02-19
**Status**: Phase 1 Complete

## Overview

This document defines the core entities for Silver Tier, their attributes, relationships, validation rules, and state transitions. All entities build on Bronze Tier's file-based architecture using markdown files with YAML frontmatter.

## Entity Definitions

### 1. Approval Request

**Purpose**: Represents a pending action requiring human review before execution.

**File Location**: `/Pending_Approval/APPROVAL_{{type}}_{{description}}_{{timestamp}}.md`

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `type` | string | Yes | Action category | One of: email_send, linkedin_post, payment, bulk_operation, api_call |
| `action` | string | Yes | Specific action to execute | Non-empty string, max 100 chars |
| `created` | datetime | Yes | Creation timestamp (ISO 8601) | Valid ISO 8601 format |
| `expires` | datetime | Yes | Expiration timestamp (ISO 8601) | Must be > created, typically created + 24h |
| `priority` | string | Yes | Urgency level | One of: low, medium, high |
| `risk_level` | string | Yes | Risk assessment | One of: low, medium, high |
| `estimated_cost` | string | Yes | Financial impact | Format: $X.XX or "N/A" |
| `approval_id` | string | Yes | Unique identifier | Format: APPR_YYYYMMDD_HHMMSS_TYPE |
| `trigger_source` | string | Yes | What triggered this action | One of: whatsapp, linkedin, gmail, scheduled, manual |
| `trigger_id` | string | No | Reference to trigger file | Path to original message file |
| `recipient` | string | No | Action target (email/post) | Valid email or "public" for posts |
| `is_new_recipient` | boolean | No | First time contacting | true/false, required for email_send |
| `content_preview` | string | No | Preview of content | Max 500 chars |
| `context` | string | Yes | Why this action is needed | Non-empty, max 1000 chars |
| `impact` | string | Yes | What will happen | Non-empty, max 500 chars |
| `approved_by` | string | No | Who approved (set on approval) | Username or "system" |
| `approved_at` | datetime | No | When approved (set on approval) | ISO 8601 format |
| `rejected_by` | string | No | Who rejected (set on rejection) | Username or "system" |
| `rejected_at` | datetime | No | When rejected (set on rejection) | ISO 8601 format |
| `rejection_reason` | string | No | Why rejected | Max 500 chars |

**State Transitions**:
```
Created (Pending_Approval)
    ↓
    ├─→ Approved (moved to /Approved) → Executed → Done
    ├─→ Rejected (moved to /Rejected) → Archived
    └─→ Expired (moved to /Rejected/Expired) → Archived
```

**Lifecycle**:
1. **Created**: Claude generates approval request, saves to `/Pending_Approval`
2. **Pending**: Human reviews in Obsidian
3. **Approved**: Human moves file to `/Approved`, orchestrator detects within 30s
4. **Executed**: Orchestrator calls MCP server, logs result
5. **Completed**: File moved to `/Done` with execution result appended
6. **Rejected**: Human moves to `/Rejected`, action cancelled
7. **Expired**: Orchestrator moves to `/Rejected/Expired` after 24h

**Validation Rules**:
- `expires` must be after `created`
- `approval_id` must be unique across all approval files
- `type` determines required fields (e.g., email_send requires `recipient`)
- `risk_level` must match approval threshold rules in Company_Handbook
- File must be valid markdown with YAML frontmatter

**Relationships**:
- **Triggers**: Links to original message file via `trigger_id`
- **Execution**: Links to MCP Action via `approval_id`
- **Audit**: Links to log entries in `Logs/mcp_actions.json`

**Example**:
```yaml
---
type: email_send
action: send_email
created: 2026-02-19T10:30:00Z
expires: 2026-02-20T10:30:00Z
priority: medium
risk_level: low
estimated_cost: $0.00
approval_id: APPR_20260219_103000_EMAIL
trigger_source: whatsapp
trigger_id: Inbox/WHATSAPP_John_20260219_102500.md
recipient: john@example.com
is_new_recipient: true
content_preview: "Hi John, Attached is the invoice you requested..."
context: "WhatsApp message from John requesting invoice"
impact: "Sends email to new recipient john@example.com"
---

# Approval Request: Send Email to john@example.com

[Content as shown in research.md]
```

---

### 2. Watcher Process

**Purpose**: Represents a running channel monitor managed by orchestrator.

**File Location**: In-memory (orchestrator state), logged to `Logs/orchestrator.log`

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `name` | string | Yes | Watcher identifier | One of: gmail, whatsapp, linkedin, filesystem |
| `pid` | integer | Yes | Process ID | Valid OS process ID |
| `status` | string | Yes | Current state | One of: running, crashed, stopped, starting |
| `last_check` | datetime | Yes | Last health check time | ISO 8601 format |
| `check_interval` | integer | Yes | Seconds between checks | 30-900 (30s to 15min) |
| `enabled` | boolean | Yes | Should orchestrator manage | true/false |
| `restart_count` | integer | Yes | Consecutive crash count | 0-3 (stop after 3) |
| `last_restart` | datetime | No | Last restart time | ISO 8601 format |
| `uptime_start` | datetime | Yes | When current run started | ISO 8601 format |
| `total_events` | integer | Yes | Events detected lifetime | Non-negative integer |
| `errors_today` | integer | Yes | Error count (resets daily) | Non-negative integer |
| `config_path` | string | Yes | Path to watcher config | Valid file path |
| `log_path` | string | Yes | Path to watcher log | Valid file path |
| `session_path` | string | No | Path to session storage | Valid directory path (WhatsApp/LinkedIn only) |

**State Transitions**:
```
Stopped
    ↓
Starting → Running → Crashed → Starting (retry)
    ↓           ↓
    ↓       Stopped (after 3 crashes)
    ↓
Running (stable)
```

**Lifecycle**:
1. **Stopped**: Initial state, watcher not running
2. **Starting**: Orchestrator launching watcher process
3. **Running**: Watcher operational, health checks passing
4. **Crashed**: Process died unexpectedly, orchestrator detected
5. **Restarting**: Orchestrator waiting (exponential backoff), then relaunching
6. **Stopped** (permanent): After 3 consecutive crashes, requires manual intervention

**Validation Rules**:
- `check_interval` must be appropriate for channel (WhatsApp: 30s, LinkedIn: 600s)
- `restart_count` resets to 0 after 1 hour of stable operation
- `pid` must be valid and process must exist
- `status` must match actual process state

**Relationships**:
- **Orchestrator**: Managed by single orchestrator instance
- **Files**: Creates files in `/Inbox` when events detected
- **Logs**: Writes to watcher-specific log file
- **Config**: Reads from `Config/orchestrator_config.yaml`

**Example** (in orchestrator memory):
```python
WatcherProcess(
    name='whatsapp',
    pid=12345,
    status='running',
    last_check=datetime(2026, 2, 19, 10, 30, 0),
    check_interval=30,
    enabled=True,
    restart_count=0,
    last_restart=None,
    uptime_start=datetime(2026, 2, 19, 8, 0, 0),
    total_events=47,
    errors_today=0,
    config_path='Config/orchestrator_config.yaml',
    log_path='Logs/whatsapp_watcher.log',
    session_path='~/whatsapp_session/'
)
```

---

### 3. MCP Action

**Purpose**: Represents an external action executed via MCP server.

**File Location**: Logged to `Logs/mcp_actions.json` (append-only)

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `action_id` | string | Yes | Unique identifier | Format: MCP_YYYYMMDD_HHMMSS_TYPE |
| `type` | string | Yes | MCP operation | One of: send_email, draft_email, post_linkedin, search_emails |
| `approval_id` | string | Yes | Linked approval request | Must match existing approval |
| `mcp_server` | string | Yes | Which MCP server | One of: gmail, linkedin |
| `parameters` | object | Yes | Action parameters | Valid JSON object |
| `execution_timestamp` | datetime | Yes | When executed | ISO 8601 format |
| `result` | string | Yes | Outcome | One of: success, failure, timeout |
| `response` | object | No | MCP server response | Valid JSON object |
| `error_message` | string | No | Error details (if failed) | Max 1000 chars |
| `retry_count` | integer | Yes | Retry attempts | 0-3 |
| `duration_ms` | integer | Yes | Execution time | Non-negative integer |
| `rate_limit_remaining` | integer | No | Remaining quota | Non-negative integer |

**State Transitions**:
```
Queued → Executing → Success → Logged
              ↓
              └─→ Failure → Retry (up to 3x) → Logged
                      ↓
                      └─→ Permanent Failure → Logged
```

**Lifecycle**:
1. **Queued**: Approval detected in `/Approved`, action queued for execution
2. **Executing**: MCP server called, waiting for response
3. **Success**: MCP returned success, result logged
4. **Failure**: MCP returned error, retry logic triggered
5. **Logged**: Final result written to `mcp_actions.json`

**Validation Rules**:
- `approval_id` must reference existing approval file
- `parameters` must match MCP server schema for `type`
- `retry_count` max 3, then permanent failure
- `duration_ms` timeout at 30000ms (30 seconds)

**Relationships**:
- **Approval Request**: Links via `approval_id`
- **MCP Server**: Executed by specific MCP server
- **Logs**: Appended to `mcp_actions.json`
- **Audit**: Part of approval audit trail

**Example**:
```json
{
  "action_id": "MCP_20260219_103100_EMAIL",
  "type": "send_email",
  "approval_id": "APPR_20260219_103000_EMAIL",
  "mcp_server": "gmail",
  "parameters": {
    "to": "john@example.com",
    "subject": "Re: Invoice Request",
    "body": "Hi John, Attached is the invoice you requested...",
    "attachments": []
  },
  "execution_timestamp": "2026-02-19T10:31:00Z",
  "result": "success",
  "response": {
    "message_id": "18d5e2f3a4b6c7d8",
    "thread_id": "18d5e2f3a4b6c7d8"
  },
  "error_message": null,
  "retry_count": 0,
  "duration_ms": 1247,
  "rate_limit_remaining": 49
}
```

---

### 4. Scheduled Task

**Purpose**: Represents a recurring autonomous operation.

**File Location**: Windows Task Scheduler (XML) + execution logs in `/scheduled/`

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `name` | string | Yes | Task identifier | Alphanumeric + underscores |
| `schedule` | string | Yes | When to run | Cron format or Task Scheduler XML |
| `script_path` | string | Yes | What to execute | Valid file path or command |
| `arguments` | string | No | Command arguments | Max 500 chars |
| `working_directory` | string | Yes | Execution context | Valid directory path |
| `last_run` | datetime | No | Last execution time | ISO 8601 format |
| `next_run` | datetime | Yes | Next scheduled time | ISO 8601 format |
| `enabled` | boolean | Yes | Is task active | true/false |
| `last_result` | string | No | Last execution outcome | One of: success, failure, timeout |
| `last_duration_ms` | integer | No | Last execution time | Non-negative integer |
| `consecutive_failures` | integer | Yes | Failure streak | 0-5 (alert after 3) |
| `total_runs` | integer | Yes | Lifetime execution count | Non-negative integer |
| `log_path` | string | Yes | Execution log location | Valid file path |

**State Transitions**:
```
Disabled → Enabled → Scheduled → Executing → Success → Scheduled (next)
                          ↓            ↓
                          ↓            └─→ Failure → Retry → Scheduled
                          ↓
                          └─→ Timeout → Logged → Scheduled
```

**Lifecycle**:
1. **Disabled**: Task exists but won't execute
2. **Enabled**: Task active, waiting for schedule
3. **Scheduled**: Next run time calculated
4. **Executing**: Task running, timeout monitoring active
5. **Success**: Task completed, result logged
6. **Failure**: Task failed, retry logic triggered
7. **Rescheduled**: Next run time calculated

**Validation Rules**:
- `schedule` must be valid cron expression or Task Scheduler format
- `script_path` must exist and be executable
- `next_run` must be in the future
- `consecutive_failures` > 3 triggers alert

**Relationships**:
- **Task Scheduler**: Managed by Windows Task Scheduler
- **Logs**: Writes to `/scheduled/task_execution.log`
- **Errors**: Writes to `/scheduled/task_errors.log`
- **Dashboard**: Status shown in Dashboard.md

**Example** (Task Scheduler XML):
```xml
<Task version="1.2">
  <RegistrationInfo>
    <Description>Generate LinkedIn content twice per week</Description>
  </RegistrationInfo>
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>2026-02-19T08:00:00</StartBoundary>
      <ScheduleByWeek>
        <DaysOfWeek>
          <Monday />
          <Thursday />
        </DaysOfWeek>
      </ScheduleByWeek>
    </CalendarTrigger>
  </Triggers>
  <Actions>
    <Exec>
      <Command>claude-code</Command>
      <Arguments>--prompt "Generate LinkedIn posts"</Arguments>
      <WorkingDirectory>C:\...\AI_Employee_Vault</WorkingDirectory>
    </Exec>
  </Actions>
</Task>
```

---

## Entity Relationships

```
Approval Request
    ├─→ triggers MCP Action (via approval_id)
    ├─→ references Trigger File (via trigger_id)
    └─→ logged in Audit Trail

Watcher Process
    ├─→ managed by Orchestrator
    ├─→ creates Inbox Files
    └─→ logs to Watcher Log

MCP Action
    ├─→ linked to Approval Request (via approval_id)
    ├─→ executed by MCP Server
    └─→ logged to mcp_actions.json

Scheduled Task
    ├─→ managed by Task Scheduler
    ├─→ creates Approval Requests (for content generation)
    └─→ logs to task_execution.log
```

## Validation Summary

All entities must:
- Use ISO 8601 format for timestamps
- Include required fields in YAML frontmatter (for file-based entities)
- Follow naming conventions (UPPERCASE_type_description_timestamp)
- Validate against schemas in `/contracts` directory
- Log state transitions to appropriate log files

## Next Steps

1. Create `/contracts` directory with JSON/YAML schemas for each entity
2. Create `quickstart.md` with 9-stage implementation guide
3. Run `/sp.tasks` to generate detailed task list
