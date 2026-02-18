# Feature Specification: Bronze Tier Foundation

**Feature Branch**: `001-bronze-tier-spec`
**Created**: 2026-02-16
**Status**: Draft
**Input**: User description: "Create detailed technical specifications for Bronze Tier implementation of Digital FTE (Personal AI Employee)"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Vault Setup and Watcher Deployment (Priority: P1)

As a hackathon participant, I need to set up the foundational Obsidian vault structure and deploy one working watcher script so that external events (emails or file changes) are automatically captured as markdown files in my vault.

**Why this priority**: This is the absolute foundation - without a working vault and at least one data source, there's nothing for Claude to process. This represents the minimum viable "sensing" capability.

**Independent Test**: Can be fully tested by running the watcher script, triggering an event (sending a test email or creating a test file), and verifying that a properly formatted markdown file appears in the vault's Inbox folder within 60 seconds.

**Acceptance Scenarios**:

1. **Given** I have installed Obsidian and Python 3.10+, **When** I run the vault setup script, **Then** all required folders are created with correct permissions and a README.md file explains the structure
2. **Given** the vault structure exists, **When** I configure and start the watcher script with valid credentials, **Then** the script runs continuously without crashing and logs its status every 5 minutes
3. **Given** the watcher is running, **When** a monitored event occurs (new email or file), **Then** a markdown file with proper YAML frontmatter appears in /Inbox within 60 seconds
4. **Given** the watcher has processed an event, **When** I check the log file, **Then** I see a timestamped entry with event details and processing status

---

### User Story 2 - Claude Processing and Task Management (Priority: P2)

As a user, I need Claude Code to read files from the Inbox, process them using Agent Skills, and move them to appropriate folders (Needs_Action, In_Progress, Done) so that I can review and act on items that require my attention.

**Why this priority**: This is the "brain" of the system - Claude's ability to understand, categorize, and route information. Without this, the system is just a file collector with no intelligence.

**Independent Test**: Can be tested by manually placing a test markdown file in /Inbox, invoking Claude Code with a processing command, and verifying that Claude reads the file, applies appropriate skills, writes a summary to /Plans, and moves the file to the correct destination folder.

**Acceptance Scenarios**:

1. **Given** there are files in /Inbox, **When** I invoke Claude Code with the "process inbox" command, **Then** Claude reads each file, determines its category, and moves it to the appropriate folder
2. **Given** Claude is processing a file, **When** the file requires human action, **Then** Claude writes a detailed action plan to /Plans and moves the original file to /Needs_Action
3. **Given** Claude encounters an ambiguous file, **When** it cannot determine the correct action, **Then** Claude creates a clarification request in /Needs_Action and logs the uncertainty
4. **Given** Claude completes processing, **When** I check the Dashboard.md file, **Then** I see updated statistics (inbox count, pending actions, completed tasks) with timestamps

---

### User Story 3 - Dashboard and Audit Trail (Priority: P3)

As a user, I need a central Dashboard.md file that shows system status and a comprehensive audit log of all actions so that I can monitor the system's health and trace any decision back to its source.

**Why this priority**: Transparency and observability are core principles. The dashboard provides at-a-glance status, while logs enable debugging and trust-building. This is essential for long-term use but not required for initial proof-of-concept.

**Independent Test**: Can be tested by running the system for 24 hours, then reviewing Dashboard.md for accurate statistics and checking /Logs for complete records of all watcher events and Claude actions.

**Acceptance Scenarios**:

1. **Given** the system has been running for 1 hour, **When** I open Dashboard.md in Obsidian, **Then** I see current counts for each folder, last update timestamp, and system health indicators
2. **Given** Claude has processed 10 files, **When** I check /Logs, **Then** I see 10 corresponding log entries with timestamps, file paths, actions taken, and reasoning
3. **Given** the watcher has encountered an error, **When** I check the watcher log, **Then** I see the error message, timestamp, and recovery action taken
4. **Given** I want to understand why a file was categorized a certain way, **When** I search the logs for the file ID, **Then** I find Claude's reasoning and the Agent Skill that was applied

---

### Edge Cases

- What happens when the Inbox contains 100+ files? (System should process in batches, not crash)
- What happens when a file has malformed YAML frontmatter? (System should log error and move to a /Errors folder)
- What happens when Obsidian is closed while Claude is writing files? (Files should still be written; Obsidian will sync when reopened)
- What happens when the watcher loses internet connection? (Watcher should retry with exponential backoff and log the outage)
- What happens when disk space is below 1GB? (System should stop writing new files and alert user via Dashboard)
- What happens when two files have the same timestamp? (File naming should include milliseconds and a random suffix to prevent collisions)
- What happens when Claude API is unavailable? (Files remain in Inbox; system logs the API failure and retries on next invocation)

## Requirements *(mandatory)*

### Functional Requirements

#### Vault Structure Requirements

- **FR-001**: System MUST create an Obsidian vault at `~/AI_Employee_Vault/` with the following folder structure: /Inbox, /Needs_Action, /In_Progress, /Done, /Plans, /Logs, /Skills, /Config
- **FR-002**: System MUST set folder permissions to user-only (read/write/execute for owner, no access for group/others)
- **FR-003**: System MUST create a Dashboard.md file in the vault root that displays real-time system statistics
- **FR-004**: System MUST create a Company_Handbook.md file in the vault root for user-defined rules and preferences
- **FR-005**: System MUST create a README.md file in the vault root with setup instructions and architecture diagram

#### Folder Behavior Requirements

- **FR-006**: /Inbox MUST be write-only for watchers and read-only for Claude (files are moved out, never modified in place)
- **FR-007**: /Needs_Action MUST contain files requiring human review, with each file having a clear action description
- **FR-008**: /In_Progress MUST contain files Claude is actively working on (prevents duplicate processing)
- **FR-009**: /Done MUST serve as an archive with files older than 30 days automatically moved to /Done/archive_YYYY_MM/
- **FR-010**: /Plans MUST contain Claude's reasoning files with checkboxes for task tracking
- **FR-011**: /Logs MUST contain append-only log files organized by date (YYYYMMDD_component_log.md)
- **FR-012**: /Skills MUST contain Agent Skill definition files that Claude can discover and invoke
- **FR-013**: /Config MUST contain configuration files including .env for secrets (excluded from git)

#### Watcher Requirements

- **FR-014**: System MUST provide TWO watcher options: Gmail watcher and Filesystem watcher (user chooses ONE for Bronze tier)
- **FR-015**: Watcher MUST run continuously as a background process and restart automatically on crash
- **FR-016**: Watcher MUST check for new events every 30 seconds (configurable via environment variable)
- **FR-017**: Watcher MUST track processed items to prevent duplicate processing (using state file in /Config)
- **FR-018**: Watcher MUST create markdown files in /Inbox with standardized YAML frontmatter (source, timestamp, type, id)
- **FR-019**: Watcher MUST log all events (new items, errors, state changes) to /Logs with ISO 8601 timestamps
- **FR-020**: Gmail watcher MUST use OAuth2 for authentication (credentials stored in /Config/.env)
- **FR-021**: Filesystem watcher MUST monitor a user-specified directory for create/modify events (path in /Config/.env)

#### File Format Requirements

- **FR-022**: All markdown files MUST include YAML frontmatter with required fields: created-at, source-type, file-id, status
- **FR-023**: Action files in /Needs_Action MUST include fields: action-required, priority, deadline, context
- **FR-024**: Plan files in /Plans MUST include fields: objective, steps (as checkboxes), success-criteria, status
- **FR-025**: Log files MUST use JSON format with fields: timestamp, level, component, message, metadata
- **FR-026**: File naming MUST follow pattern: YYYYMMDD_HHMMSS_source_type_id.md (with milliseconds if needed for uniqueness)

#### Claude Integration Requirements

- **FR-027**: Claude Code MUST access the vault by setting working directory to `~/AI_Employee_Vault/`
- **FR-028**: Claude MUST read from /Inbox, /Needs_Action, /In_Progress, and /Skills folders
- **FR-029**: Claude MUST write to /Needs_Action, /In_Progress, /Done, /Plans, and /Logs folders
- **FR-030**: Claude MUST update Dashboard.md after each processing session with new statistics
- **FR-031**: Claude MUST use Agent Skills for all processing tasks (no hardcoded logic)
- **FR-032**: Claude MUST log every action taken with reasoning to /Logs

#### Agent Skills Requirements

- **FR-033**: System MUST provide a skill discovery mechanism (Claude scans /Skills folder on startup)
- **FR-034**: Each Agent Skill MUST be defined in a markdown file with frontmatter: skill-name, purpose, inputs, outputs, example
- **FR-035**: Bronze tier MUST include these skills: file_processor, dashboard_updater, log_writer, task_manager
- **FR-036**: Skills MUST be invokable by Claude via a standardized interface (skill name + input parameters)

#### Dashboard Requirements

- **FR-037**: Dashboard.md MUST display: inbox count, needs-action count, in-progress count, done count, last-updated timestamp
- **FR-038**: Dashboard.md MUST display: watcher status (running/stopped), last event timestamp, error count (last 24h)
- **FR-039**: Dashboard.md MUST be updated by Claude after each processing session (not by watchers)
- **FR-040**: Dashboard.md MUST be human-editable (users can add notes without breaking automation)

#### Security Requirements

- **FR-041**: System MUST store all API keys and credentials in /Config/.env file (never in code or markdown)
- **FR-042**: System MUST include a .gitignore file that excludes /Config/.env, /Logs, and /Done
- **FR-043**: System MUST validate all file paths to prevent directory traversal attacks
- **FR-044**: System MUST use HTTPS for all external API calls (Gmail API, Claude API)

#### Error Handling Requirements

- **FR-045**: Watcher MUST retry failed operations with exponential backoff (1s, 2s, 4s, 8s, max 60s)
- **FR-046**: Watcher MUST continue running after non-fatal errors (log error and skip problematic item)
- **FR-047**: System MUST move files with processing errors to /Errors folder with error details in frontmatter
- **FR-048**: System MUST alert user via Dashboard when disk space is below 1GB
- **FR-049**: System MUST gracefully handle Claude API unavailability (queue files for later processing)

### Key Entities

- **Inbox Item**: Represents an external event captured by a watcher. Attributes: source (gmail/filesystem), timestamp, type (email/file), unique ID, raw content, metadata (sender, subject, file path, etc.)
- **Action Item**: Represents a task requiring human attention. Attributes: priority (high/medium/low), deadline, action description, context, related files, status (pending/in-progress/done)
- **Plan**: Represents Claude's reasoning and task breakdown. Attributes: objective, steps (list with checkboxes), success criteria, current status, created timestamp, last updated
- **Agent Skill**: Represents a reusable AI capability. Attributes: skill name, purpose, input schema, output schema, example usage, version
- **Log Entry**: Represents a system event. Attributes: timestamp (ISO 8601), log level (INFO/WARNING/ERROR), component (watcher/claude/skill), message, metadata (JSON object)

### Assumptions

- User has Windows 10/11 with administrator access for setting folder permissions
- User has Obsidian installed and knows how to open a vault
- User has Python 3.10+ installed and can run pip install commands
- User has a Gmail account (for Gmail watcher option) or a local directory to monitor (for Filesystem watcher option)
- User has Claude Code installed and configured with API key
- User has basic command-line familiarity for running Python scripts
- Vault will be stored on local disk (not network drive or cloud sync folder)
- User will manually invoke Claude Code for Bronze tier (automatic triggering is Silver tier)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: User can complete vault setup in under 10 minutes following README instructions
- **SC-002**: Watcher script runs continuously for 24 hours without crashing or requiring manual intervention
- **SC-003**: New events (emails or files) appear in /Inbox within 60 seconds of occurrence
- **SC-004**: Claude processes 10 inbox items in under 5 minutes with 100% success rate (no crashes)
- **SC-005**: Dashboard.md displays accurate statistics within 5 seconds of Claude completing processing
- **SC-006**: All system actions are logged with complete information (timestamp, component, action, reasoning)
- **SC-007**: User can trace any file's journey from /Inbox to final destination using log files
- **SC-008**: System handles 100 inbox items without performance degradation or memory leaks
- **SC-009**: Watcher recovers automatically from network outages within 2 minutes of connectivity restoration
- **SC-010**: User can understand system status at a glance by opening Dashboard.md (no need to check logs for routine status)
