# Data Model: Bronze Tier Entities

**Feature**: Bronze Tier Foundation
**Date**: 2026-02-16
**Status**: Complete

## Overview

This document defines the core entities for Bronze Tier, their attributes, relationships, and validation rules. All entities are represented as markdown files with YAML frontmatter, following the file-based communication principle.

## Entity Definitions

### 1. Inbox Item

**Purpose**: Represents an external event captured by a watcher (email or file).

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| created-at | ISO 8601 string | Yes | Timestamp when item was captured | Must be valid ISO 8601 with timezone |
| source-type | enum | Yes | Source of the item | Must be "gmail" or "filesystem" |
| file-id | string | Yes | Unique identifier | Must be unique across all inbox items |
| status | enum | Yes | Processing status | Must be "pending", "in-progress", "done", or "error" |
| source-metadata | object | Yes | Source-specific data | See source-specific schemas below |

**Source-Specific Metadata**:

**Gmail Source**:
```yaml
source-metadata:
  message-id: "abc123xyz"           # Gmail message ID
  thread-id: "thread_abc123"        # Gmail thread ID
  from: "sender@example.com"        # Sender email
  to: ["recipient@example.com"]     # Recipient list
  subject: "Email subject"          # Email subject line
  snippet: "First 100 chars..."     # Email preview
  labels: ["INBOX", "UNREAD"]       # Gmail labels
  has-attachments: true             # Boolean flag
```

**Filesystem Source**:
```yaml
source-metadata:
  file-path: "/path/to/file.pdf"    # Original file path
  file-name: "document.pdf"         # File name
  file-size: 1048576                # Size in bytes
  file-type: "application/pdf"      # MIME type
  modified-at: "2026-02-16T14:30:00Z"  # Last modified timestamp
  checksum: "sha256:abc123..."      # File hash for deduplication
```

**File Location**: `Inbox/YYYYMMDD_HHMMSS_source_type_id.md`

**Example**: `Inbox/20260216_143000_gmail_email_abc123.md`

**Lifecycle**:
1. Created by watcher in /Inbox
2. Read by Claude during processing
3. Moved to /Needs_Action, /Done, or /Errors by Claude
4. Never modified in place (immutable in /Inbox)

**Relationships**:
- One Inbox Item → Zero or one Action Item (if requires human attention)
- One Inbox Item → Zero or one Plan (if Claude creates reasoning document)
- One Inbox Item → One or more Log Entries (processing history)

---

### 2. Action Item

**Purpose**: Represents a task requiring human attention or approval.

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| created-at | ISO 8601 string | Yes | When action was created | Must be valid ISO 8601 |
| source-type | enum | Yes | Origin of action | "gmail", "filesystem", or "claude" |
| file-id | string | Yes | Unique identifier | Must be unique |
| status | enum | Yes | Action status | "pending", "in-progress", "done" |
| action-required | string | Yes | What needs to be done | 10-500 characters |
| priority | enum | Yes | Urgency level | "high", "medium", "low" |
| deadline | ISO 8601 string | No | When action is due | Must be future date if present |
| context | string | Yes | Background information | 50-2000 characters |
| related-files | list | No | Links to related items | Valid Obsidian links [[file]] |

**File Location**: `Needs_Action/YYYYMMDD_HHMMSS_action_description.md`

**Example**: `Needs_Action/20260216_150000_respond-to-boss-email.md`

**Lifecycle**:
1. Created by Claude in /Needs_Action
2. Moved to /In_Progress when user starts work
3. Moved to /Done when completed
4. Can be edited by human (add notes, update status)

**Relationships**:
- One Action Item → One Inbox Item (source)
- One Action Item → Zero or one Plan (Claude's reasoning)
- One Action Item → One or more Log Entries (status changes)

---

### 3. Plan

**Purpose**: Represents Claude's reasoning and task breakdown for complex actions.

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| created-at | ISO 8601 string | Yes | When plan was created | Must be valid ISO 8601 |
| updated-at | ISO 8601 string | Yes | Last modification time | Must be >= created-at |
| file-id | string | Yes | Unique identifier | Must be unique |
| objective | string | Yes | What the plan achieves | 10-200 characters |
| status | enum | Yes | Plan status | "draft", "active", "completed", "abandoned" |
| success-criteria | list | Yes | How to measure success | 1-10 criteria |
| related-action | string | No | Link to action item | Valid Obsidian link [[file]] |

**Body Structure** (Markdown):
```markdown
## Steps

- [ ] Step 1: Description of first step
- [ ] Step 2: Description of second step
- [x] Step 3: Completed step (checked)

## Notes

Additional context, observations, or decisions made during planning.

## Risks

Potential issues and mitigation strategies.
```

**File Location**: `Plans/YYYYMMDD_HHMMSS_plan_objective.md`

**Example**: `Plans/20260216_151000_plan_respond-to-boss.md`

**Lifecycle**:
1. Created by Claude in /Plans
2. Updated as steps are completed (checkboxes)
3. Status changes from "draft" → "active" → "completed"
4. Archived to /Done when objective achieved

**Relationships**:
- One Plan → One Action Item (what it's planning for)
- One Plan → One or more Log Entries (updates and completions)

---

### 4. Agent Skill

**Purpose**: Defines a reusable AI capability that Claude can invoke.

**Attributes**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| skill-name | string | Yes | Unique skill identifier | lowercase-with-hyphens |
| version | string | Yes | Semantic version | Must match semver (e.g., "1.0.0") |
| purpose | string | Yes | What the skill does | 10-200 characters |
| inputs | list | Yes | Input parameters | 1-10 inputs, each with name/type/description |
| outputs | list | Yes | Output values | 1-10 outputs, each with name/type/description |
| tags | list | No | Categorization | e.g., ["processing", "routing"] |

**Body Structure** (Markdown):
```markdown
# Skill Name

## Description
Detailed explanation of what the skill does and when to use it.

## Logic
Step-by-step algorithm or decision tree.

## Examples
Input/output examples demonstrating usage.

## Error Handling
How the skill handles edge cases and errors.
```

**File Location**: `Skills/skill_name.md`

**Example**: `Skills/file_processor.md`

**Lifecycle**:
1. Created during Bronze tier setup
2. Read by Claude during skill discovery
3. Invoked by Claude during processing
4. Versioned when logic changes (update version field)

**Relationships**:
- Skills are independent (no direct relationships)
- Skills are referenced in Log Entries (which skill was used)

---

### 5. Log Entry

**Purpose**: Records system events for auditability and debugging.

**Format**: JSON (not markdown, for machine readability)

**Schema**:
```json
{
  "timestamp": "2026-02-16T14:30:00.123Z",  // ISO 8601 with milliseconds
  "level": "INFO",                           // INFO, WARNING, ERROR
  "component": "gmail_watcher",              // watcher name, "claude", or skill name
  "message": "Processed new email",          // Human-readable description
  "metadata": {                              // Component-specific data
    "file_id": "abc123",
    "source": "sender@example.com",
    "action": "created_inbox_item",
    "destination": "Inbox/20260216_143000_gmail_email_abc123.md"
  }
}
```

**File Location**: `Logs/YYYYMMDD_component_log.md` (one file per component per day)

**Example**: `Logs/20260216_gmail_watcher_log.md`

**Log Levels**:
- **INFO**: Normal operations (file created, processed, moved)
- **WARNING**: Recoverable errors (retry succeeded, rate limit hit)
- **ERROR**: Failures requiring attention (authentication failed, disk full)

**Lifecycle**:
1. Appended by watchers, Claude, or skills
2. Never modified or deleted (append-only)
3. Archived monthly to /Done/archive_YYYY_MM/logs/

**Relationships**:
- Log Entries reference other entities via file_id in metadata
- Multiple Log Entries per Inbox Item, Action Item, or Plan

---

## Entity Relationships Diagram

```
┌─────────────┐
│ Inbox Item  │
└──────┬──────┘
       │
       ├─────────────┐
       │             │
       ▼             ▼
┌─────────────┐  ┌──────────┐
│ Action Item │  │   Plan   │
└──────┬──────┘  └────┬─────┘
       │              │
       └──────┬───────┘
              │
              ▼
       ┌─────────────┐
       │ Log Entry   │
       └─────────────┘

┌──────────────┐
│ Agent Skill  │  (Independent, referenced by Log Entries)
└──────────────┘
```

**Cardinality**:
- 1 Inbox Item → 0..1 Action Item
- 1 Inbox Item → 0..1 Plan
- 1 Action Item → 0..1 Plan
- 1 Inbox Item → 1..N Log Entries
- 1 Action Item → 1..N Log Entries
- 1 Plan → 1..N Log Entries

---

## Validation Rules

### Cross-Entity Validation

1. **File ID Uniqueness**: All file-id values must be globally unique across all entities
2. **Timestamp Ordering**: updated-at must be >= created-at for all entities
3. **Status Transitions**: Status changes must follow valid state machines (see below)
4. **Link Validity**: All Obsidian links [[file]] must reference existing files

### Status State Machines

**Inbox Item**:
```
pending → in-progress → done
   ↓
 error
```

**Action Item**:
```
pending → in-progress → done
```

**Plan**:
```
draft → active → completed
   ↓
abandoned
```

### File Naming Validation

All files must match pattern: `YYYYMMDD_HHMMSS_category_description.md`
- YYYYMMDD: Valid date (e.g., 20260216)
- HHMMSS: Valid time (e.g., 143000)
- category: Lowercase alphanumeric with hyphens
- description: Lowercase alphanumeric with hyphens, max 50 chars

---

## Data Integrity Constraints

1. **Atomic File Operations**: All file writes must be atomic (write to temp, then rename)
2. **Frontmatter Validation**: All YAML frontmatter must parse successfully before file creation
3. **Required Fields**: All required fields must be present and non-empty
4. **Type Safety**: All fields must match their declared types
5. **Referential Integrity**: All links must reference existing files (checked during validation)

---

## Storage Estimates

**Bronze Tier Expected Load** (10-50 events per day):

| Entity | Avg Size | Daily Count | Monthly Storage |
|--------|----------|-------------|-----------------|
| Inbox Item | 5 KB | 30 | 4.5 MB |
| Action Item | 3 KB | 10 | 900 KB |
| Plan | 2 KB | 5 | 300 KB |
| Log Entry | 500 bytes | 100 | 15 MB |
| **Total** | - | - | **~21 MB/month** |

**Annual Storage**: ~250 MB (well within disk space constraints)

---

## Next Steps

Proceed to creating contract schemas in `contracts/` directory with detailed YAML/JSON schemas for each entity.
