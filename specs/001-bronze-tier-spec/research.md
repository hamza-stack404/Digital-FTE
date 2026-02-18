# Research: Bronze Tier Technology Decisions

**Feature**: Bronze Tier Foundation
**Date**: 2026-02-16
**Status**: Complete

## Overview

This document captures technology decisions, best practices, and implementation patterns for Bronze Tier. All decisions align with the project constitution (local-first, file-based, simple before complex).

## 1. Python Watcher Implementation Patterns

### Decision: Python 3.10+ with Async Support

**Rationale**:
- Python 3.10+ provides modern type hints, pattern matching, and performance improvements
- Async/await support enables efficient I/O operations for API calls and file monitoring
- Mature ecosystem for both Gmail API and filesystem monitoring
- Cross-platform compatibility (Windows primary, macOS/Linux future)

**Alternatives Considered**:
- Node.js: Rejected due to user's Python familiarity assumption
- Go: Rejected due to complexity for hackathon timeline
- Shell scripts: Rejected due to limited error handling and cross-platform issues

### Gmail Watcher: google-api-python-client

**Library**: `google-api-python-client==2.108.0` + `google-auth-oauthlib==1.2.0`

**Best Practices**:
- Use OAuth2 with refresh tokens (stored in Config/.env)
- Implement incremental sync using Gmail history API (not full mailbox scan)
- Track last processed historyId in watcher_state.json
- Use labels/filters to reduce API calls (e.g., only monitor INBOX, skip SPAM)
- Respect Gmail API rate limits (250 quota units per user per second)
- Implement exponential backoff for rate limit errors

**Implementation Pattern**:
```python
# Pseudocode structure
class GmailWatcher:
    def __init__(self, credentials_path, state_file):
        self.service = build_gmail_service(credentials_path)
        self.state = load_state(state_file)

    def watch(self, interval=30):
        while True:
            try:
                new_messages = self.fetch_new_messages()
                for msg in new_messages:
                    self.create_inbox_file(msg)
                self.save_state()
            except RateLimitError:
                sleep_with_backoff()
            except Exception as e:
                log_error(e)
            time.sleep(interval)
```

### Filesystem Watcher: watchdog

**Library**: `watchdog==3.0.0`

**Best Practices**:
- Use `Observer` pattern with event handlers
- Monitor specific directory (configured in .env)
- Filter events by file type (e.g., only .pdf, .docx, .txt)
- Debounce rapid file changes (wait 2 seconds after last modification)
- Handle file locks (retry if file is in use)
- Ignore temporary files (.tmp, ~$, .swp)

**Implementation Pattern**:
```python
# Pseudocode structure
class FileSystemWatcher(FileSystemEventHandler):
    def on_created(self, event):
        if self.should_process(event.src_path):
            self.debounce_and_process(event.src_path)

    def on_modified(self, event):
        if self.should_process(event.src_path):
            self.debounce_and_process(event.src_path)
```

## 2. Markdown Frontmatter Standards

### Decision: YAML Frontmatter with Strict Schema

**Format**:
```yaml
---
created-at: "2026-02-16T14:30:00Z"  # ISO 8601 with timezone
source-type: "gmail"                 # gmail | filesystem
file-id: "abc123xyz"                 # Unique identifier
status: "pending"                    # pending | in-progress | done | error
---
```

**Best Practices**:
- Use ISO 8601 timestamps with UTC timezone
- Use lowercase-with-hyphens for keys (Obsidian convention)
- Required fields: created-at, source-type, file-id, status
- Optional fields: priority, deadline, tags, related-files
- Validate frontmatter before writing files (fail fast on schema errors)
- Use `pyyaml` library for parsing (safe_load to prevent code execution)

**Rationale**:
- YAML is human-readable and Obsidian-native
- Strict schema prevents malformed data
- ISO 8601 ensures unambiguous timestamps
- Lowercase-with-hyphens matches Obsidian conventions

## 3. File-Based State Management

### Decision: JSON State File in Config/

**File**: `Config/watcher_state.json`

**Schema**:
```json
{
  "last_check": "2026-02-16T14:30:00Z",
  "processed_items": {
    "gmail": ["msg_id_1", "msg_id_2"],
    "filesystem": ["/path/to/file1.pdf", "/path/to/file2.docx"]
  },
  "gmail_history_id": "12345678",
  "error_count_24h": 3
}
```

**Best Practices**:
- Atomic writes (write to temp file, then rename)
- Lock file during updates (prevent concurrent access)
- Backup state file before updates (state.json.bak)
- Validate JSON schema on load (fail gracefully if corrupted)
- Prune old processed_items (keep last 1000 entries)

**Rationale**:
- JSON is simple and widely supported
- File-based state aligns with constitution (no databases)
- Atomic writes prevent corruption
- Pruning prevents unbounded growth

## 4. Error Handling and Retry Strategies

### Decision: Exponential Backoff with Max Retries

**Pattern**:
```python
def retry_with_backoff(func, max_retries=5, base_delay=1, max_delay=60):
    for attempt in range(max_retries):
        try:
            return func()
        except RetryableError as e:
            delay = min(base_delay * (2 ** attempt), max_delay)
            log_warning(f"Retry {attempt+1}/{max_retries} after {delay}s: {e}")
            time.sleep(delay)
    raise MaxRetriesExceeded()
```

**Retryable Errors**:
- Network timeouts (requests.Timeout)
- Rate limit errors (HTTP 429)
- Temporary API failures (HTTP 503)
- File lock errors (PermissionError on Windows)

**Non-Retryable Errors**:
- Authentication failures (HTTP 401, 403)
- Invalid API requests (HTTP 400)
- File not found (FileNotFoundError)
- Disk full (OSError: No space left on device)

**Best Practices**:
- Log all errors with full context (timestamp, component, error message, stack trace)
- Move problematic files to /Errors folder (don't lose data)
- Alert user via Dashboard when error count exceeds threshold (10 errors in 24h)
- Continue processing other items (don't let one failure block everything)

## 5. Windows File Permissions

### Decision: icacls Command for User-Only Access

**Command**:
```bash
icacls "C:\Users\Username\AI_Employee_Vault" /inheritance:r /grant:r "%USERNAME%:(OI)(CI)F"
```

**Explanation**:
- `/inheritance:r` - Remove inherited permissions
- `/grant:r` - Grant permissions (replace existing)
- `(OI)(CI)F` - Object Inherit, Container Inherit, Full Control
- Result: Only current user has access (equivalent to chmod 700 on Unix)

**Best Practices**:
- Run permission setup during vault creation
- Verify permissions after setup (test read/write/execute)
- Document permission requirements in README
- Provide troubleshooting steps for permission errors

**Rationale**:
- Windows doesn't have chmod, so icacls is the native equivalent
- User-only access protects sensitive data (emails, credentials)
- Inheritance ensures new files/folders get same permissions

## 6. Obsidian Vault Structure Best Practices

### Decision: Flat Folder Structure with Semantic Names

**Rationale**:
- Flat structure (max 2 levels deep) is easier to navigate
- Semantic names (Inbox, Needs_Action) are self-documenting
- PascalCase for top-level folders (Obsidian convention)
- snake_case for subfolders (programming convention)

**Folder Purposes**:
- **Inbox**: Temporary staging (files should move out quickly)
- **Needs_Action**: Human review queue (sorted by priority)
- **In_Progress**: Active work (prevents duplicate processing)
- **Done**: Archive (auto-archive to monthly subfolders after 30 days)
- **Plans**: Claude's reasoning (linked to action items)
- **Logs**: Append-only audit trail (never delete)
- **Skills**: Agent Skill definitions (versioned)
- **Config**: Secrets and state (gitignored)

**Best Practices**:
- Use Obsidian links [[file]] for cross-references
- Tag files with #priority/high, #type/email for filtering
- Use Dataview plugin (optional) for dynamic dashboards
- Keep file names short and descriptive (avoid special characters)

## 7. Agent Skills Definition Format

### Decision: Markdown Files with YAML Frontmatter

**Template**:
```markdown
---
skill-name: "file_processor"
version: "1.0.0"
purpose: "Process inbox files and determine routing"
inputs:
  - name: "file_path"
    type: "string"
    description: "Path to inbox file"
outputs:
  - name: "destination"
    type: "string"
    description: "Target folder (Needs_Action, Done, etc.)"
  - name: "reasoning"
    type: "string"
    description: "Explanation of routing decision"
---

# File Processor Skill

## Description
Reads inbox files, analyzes content, and determines appropriate routing.

## Logic
1. Parse YAML frontmatter
2. Extract content and metadata
3. Apply routing rules from Company_Handbook.md
4. Return destination and reasoning

## Example
Input: `Inbox/20260216_143000_gmail_email_abc123.md`
Output: `{"destination": "Needs_Action", "reasoning": "Email from boss requires response"}`
```

**Best Practices**:
- Version skills (semantic versioning)
- Document inputs/outputs with types
- Provide examples for each skill
- Keep skills focused (single responsibility)
- Test skills independently before integration

**Rationale**:
- Markdown is human-readable and Obsidian-native
- YAML frontmatter provides structured metadata
- Versioning enables skill evolution
- Examples serve as documentation and test cases

## 8. Claude Code Integration Patterns

### Decision: Working Directory + Relative Paths

**Pattern**:
```bash
# Set working directory to vault
cd ~/AI_Employee_Vault

# Invoke Claude with context
claude "Process all files in Inbox/ using Skills/ definitions"
```

**Best Practices**:
- Always set working directory to vault root before invoking Claude
- Use relative paths in prompts (Inbox/, not ~/AI_Employee_Vault/Inbox/)
- Provide context in prompts (reference Company_Handbook.md for rules)
- Use structured prompts with clear instructions
- Log Claude's reasoning to /Logs after each invocation

**Skill Invocation Pattern**:
```
Claude, please:
1. Read all files in Inbox/
2. For each file, apply the file_processor skill from Skills/
3. Move files to destinations determined by the skill
4. Update Dashboard.md with new counts
5. Log all actions to Logs/ with reasoning
```

**Rationale**:
- Working directory simplifies path handling
- Relative paths are portable across systems
- Structured prompts improve consistency
- Logging enables auditability

## Technology Stack Summary

| Component | Technology | Version | Rationale |
|-----------|-----------|---------|-----------|
| Language | Python | 3.10+ | Modern features, mature ecosystem |
| Gmail Watcher | google-api-python-client | 2.108.0 | Official Google library |
| Filesystem Watcher | watchdog | 3.0.0 | Cross-platform, event-driven |
| Config Management | python-dotenv | 1.0.0 | Standard for .env files |
| YAML Parsing | pyyaml | 6.0.1 | Safe parsing, widely used |
| Testing | pytest | 7.4.3 | Industry standard |
| Vault | Obsidian | Latest | Markdown-native, extensible |
| Version Control | Git | Latest | Standard for code versioning |
| AI Engine | Claude Code | Latest | Reasoning and skill execution |

## Implementation Priorities

1. **Start with Filesystem Watcher** (simpler than Gmail, no OAuth setup)
2. **Test with sample files** before connecting real data sources
3. **Implement logging first** (enables debugging from day one)
4. **Build one skill at a time** (file_processor → dashboard_updater → log_writer → task_manager)
5. **Manual testing before automation** (verify each component works independently)

## Risk Mitigation

| Risk | Mitigation |
|------|------------|
| Gmail API quota exceeded | Implement rate limiting, use incremental sync |
| File corruption | Atomic writes, backup state files |
| Watcher crashes | Systemd/Task Scheduler auto-restart, health checks |
| Disk space exhaustion | Monitor disk space, alert at 1GB threshold |
| Permission errors | Verify permissions during setup, document troubleshooting |
| Claude API unavailable | Queue files for later processing, log failures |

## Next Steps

Proceed to Phase 1: Create data-model.md, contracts/, and quickstart.md based on these technology decisions.
