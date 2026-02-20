# Feature Specification: Silver Tier - Functional Assistant

**Feature Branch**: `002-silver-tier-spec`
**Created**: 2026-02-18
**Status**: Draft
**Foundation**: Bronze Tier (Complete)
**Input**: Transform from single-watcher reactive system to multi-channel proactive assistant with external action capabilities

## Overview

Silver Tier evolves the Digital FTE from a basic reactive monitoring system (Bronze) into a functional multi-channel assistant capable of autonomous operations, external actions, and proactive content generation. This specification focuses on NEW and CHANGED components - Bronze Tier specifications remain valid and are referenced but not duplicated.

**Bronze → Silver Evolution:**
- Single watcher → Multiple watchers (Gmail + WhatsApp + LinkedIn)
- Read-only monitoring → External actions via MCP servers
- Manual Claude invocation → Scheduled autonomous operations
- Direct execution → Human-in-the-loop approval gates
- Passive monitoring → Proactive content generation

## User Scenarios & Testing

### User Story 1 - Multi-Channel Message Monitoring (Priority: P1)

As a business owner, I need all my communication channels (email, WhatsApp, LinkedIn) monitored simultaneously so I don't miss urgent messages while focusing on deep work.

**Why this priority**: Core value proposition of Silver Tier - without multi-channel monitoring, Silver offers no advantage over Bronze.

**Independent Test**: Can be fully tested by sending messages to all three channels and verifying they appear in the Obsidian vault with correct routing and priority tagging.

**Acceptance Scenarios**:

1. **Given** WhatsApp receives urgent message with keyword "invoice", **When** watcher processes it, **Then** file created in Needs_Action with priority=high and keywords=[invoice]
2. **Given** LinkedIn DM mentions user, **When** watcher processes it, **Then** file created in Needs_Action with type=linkedin_message and sender details
3. **Given** all three channels receive messages simultaneously, **When** orchestrator processes them, **Then** all messages appear in vault within 2 minutes with no data loss
4. **Given** WhatsApp session expires, **When** watcher detects expiry, **Then** system logs error and alerts human without attempting auto-login

---

### User Story 2 - Human-Approved External Actions (Priority: P1)

As a business owner, I need Claude to draft responses and actions for me to approve before execution, so I maintain control while benefiting from AI assistance.

**Why this priority**: Critical safety mechanism - without approval workflow, automated actions pose unacceptable risk.

**Independent Test**: Can be tested by triggering an action that requires approval (e.g., email to new recipient), verifying approval file creation, approving it, and confirming execution.

**Acceptance Scenarios**:

1. **Given** Claude determines email response needed to NEW recipient, **When** action generated, **Then** approval request created in Pending_Approval with full context and impact description
2. **Given** approval file in Pending_Approval, **When** human moves to Approved folder, **Then** orchestrator detects within 30 seconds and executes action via MCP
3. **Given** approval file in Pending_Approval, **When** human moves to Rejected folder, **Then** action cancelled and logged with rejection timestamp
4. **Given** approval file expires (24 hours), **When** orchestrator checks, **Then** file moved to Rejected/Expired and action cancelled
5. **Given** MCP execution fails, **When** error occurs, **Then** approval file moved back to Pending_Approval with ERROR prefix and human notified

---

### User Story 3 - Autonomous LinkedIn Content Generation (Priority: P2)

As a business owner, I need LinkedIn posts automatically drafted from my business activities so I maintain professional presence without manual content creation effort.

**Why this priority**: Proactive value-add feature that demonstrates Silver's content generation capabilities, but not critical for core monitoring function.

**Independent Test**: Can be tested by running content generator skill, verifying 2-3 post drafts created in Pending_Approval with appropriate tone and hashtags.

**Acceptance Scenarios**:

1. **Given** scheduled content generation time (Monday/Thursday 8 AM), **When** scheduler triggers, **Then** 2-3 LinkedIn post drafts created in Pending_Approval based on recent Done tasks
2. **Given** post draft in Approved folder at posting time (9 AM), **When** scheduler checks, **Then** post published to LinkedIn via MCP and result logged
3. **Given** post content includes business context from Company_Handbook, **When** generated, **Then** tone matches professional guidelines and includes 2-3 relevant hashtags
4. **Given** no recent activity in Done folder, **When** content generator runs, **Then** generic industry insight post created or generation skipped with log entry

---

### User Story 4 - Orchestrated Multi-Watcher Management (Priority: P1)

As a system administrator, I need all watcher processes managed centrally with automatic restart on failure so the system remains reliable without manual intervention.

**Why this priority**: Foundation for reliability - without orchestration, multiple watchers create operational chaos.

**Independent Test**: Can be tested by starting orchestrator, verifying all watchers running, killing a watcher process, and confirming automatic restart within 30 seconds.

**Acceptance Scenarios**:

1. **Given** orchestrator starts, **When** initialization completes, **Then** all enabled watchers (Gmail, WhatsApp, LinkedIn) running with PIDs logged
2. **Given** watcher process crashes, **When** orchestrator detects (within 60 seconds), **Then** watcher restarted after 30-second wait and restart logged
3. **Given** watcher crashes 3 times consecutively, **When** third crash detected, **Then** orchestrator stops restart attempts and alerts human via Dashboard update
4. **Given** new files in Needs_Action, **When** orchestrator checks (every 60 seconds), **Then** Claude Code triggered to process files
5. **Given** approved actions in Approved folder, **When** orchestrator checks (every 30 seconds), **Then** MCP servers called to execute actions

---

### User Story 5 - Scheduled Autonomous Operations (Priority: P2)

As a business owner, I need certain operations to run automatically on schedule (daily briefings, content generation) so I benefit from AI assistance without manual triggers.

**Why this priority**: Enhances autonomy but system remains functional without scheduling.

**Independent Test**: Can be tested by configuring Task Scheduler with test schedule, verifying execution at scheduled time, and checking logs.

**Acceptance Scenarios**:

1. **Given** Task Scheduler configured for orchestrator, **When** user logs in, **Then** orchestrator starts automatically and all watchers initialize
2. **Given** scheduled content generation (Monday/Thursday 8 AM), **When** time reached, **Then** linkedin_content_generator skill executes and drafts created
3. **Given** scheduled weekly review (Sunday 8 PM), **When** time reached, **Then** review script executes and summary created in Plans folder
4. **Given** scheduled task fails, **When** error occurs, **Then** error logged to scheduled/task_errors.log with full stack trace

---

### Edge Cases

- **What happens when WhatsApp Web disconnects during message processing?** System logs disconnection, completes processing of already-fetched messages, then retries connection with exponential backoff (30s, 60s, 120s). After 3 failures, alerts human via Dashboard.

- **What happens when LinkedIn detects bot activity and blocks session?** Watcher logs detection, stops polling immediately, and alerts human. Does NOT attempt to bypass detection. Human must manually re-authenticate.

- **What happens when MCP server is unavailable during action execution?** Orchestrator logs MCP unavailability, moves approval file back to Pending_Approval with ERROR prefix, and notifies human via Dashboard. Does NOT retry automatically - requires fresh approval.

- **What happens when multiple approval files for same action exist?** Orchestrator processes in timestamp order (oldest first). If duplicate detected, newer approval marked as DUPLICATE and moved to Rejected.

- **What happens when orchestrator crashes while watcher is processing?** Watchers continue running independently (process isolation). When orchestrator restarts, it detects running watchers and resumes monitoring without restarting them.

- **What happens when approval file expires while human is reviewing it?** File moved to Rejected/Expired at expiry time regardless of human activity. Human must create new approval request if action still needed.

- **What happens when vault storage fills up?** System detects low disk space (< 1GB), stops creating new files, logs critical error, and alerts human. Existing files remain accessible.

## Requirements

### Functional Requirements - Folder Structure

- **FR-001**: System MUST add /Pending_Approval folder to vault for approval requests awaiting human review
- **FR-002**: System MUST add /Approved folder to vault for human-approved actions ready for execution
- **FR-003**: System MUST add /Rejected folder to vault for human-rejected actions (audit trail)
- **FR-004**: System MUST add /watchers folder to vault containing all watcher scripts (gmail_watcher.py, whatsapp_watcher.py, linkedin_watcher.py)
- **FR-005**: System MUST add /scheduled folder to vault for scheduled job scripts and logs
- **FR-006**: Approval files MUST follow naming convention: APPROVAL_{{type}}_{{description}}_{{timestamp}}.md
- **FR-007**: System MUST preserve all Bronze Tier folders unchanged (Inbox, Needs_Action, In_Progress, Done, Plans, Logs, Skills, Config)

### Functional Requirements - WhatsApp Watcher

- **FR-008**: WhatsApp watcher MUST use Playwright for browser automation of WhatsApp Web
- **FR-009**: WhatsApp watcher MUST check for new messages every 30 seconds (configurable via Config/orchestrator_config.yaml)
- **FR-010**: WhatsApp watcher MUST filter messages by keywords: ["urgent", "asap", "invoice", "payment", "help", "quote"]
- **FR-011**: WhatsApp watcher MUST prioritize unread messages over read messages
- **FR-012**: WhatsApp watcher MUST persist session to ~/whatsapp_session/ (NOT in vault, NOT in git)
- **FR-013**: WhatsApp watcher MUST create files in Needs_Action with format: WHATSAPP_{{contact}}_{{timestamp}}.md
- **FR-014**: WhatsApp watcher MUST include YAML frontmatter with: type, from, phone, received, priority, keywords, status
- **FR-015**: WhatsApp watcher MUST handle session expiry by alerting human without attempting auto-login
- **FR-016**: WhatsApp watcher MUST implement exponential backoff on network timeout (30s, 60s, 120s)
- **FR-017**: WhatsApp watcher MUST respect WhatsApp rate limits to avoid account restrictions

### Functional Requirements - LinkedIn Watcher

- **FR-018**: LinkedIn watcher MUST use Playwright automation (Option 2 - web scraping approach)
- **FR-019**: LinkedIn watcher MUST check for new activity every 10-15 minutes (configurable)
- **FR-020**: LinkedIn watcher MUST monitor: direct messages, mentions in posts, connection requests (optional)
- **FR-021**: LinkedIn watcher MUST add random delays (2-5 seconds) between actions to avoid bot detection
- **FR-022**: LinkedIn watcher MUST persist session to ~/linkedin_session/ (NOT in vault, NOT in git)
- **FR-023**: LinkedIn watcher MUST create files in Needs_Action with format: LINKEDIN_{{type}}_{{timestamp}}.md
- **FR-024**: LinkedIn watcher MUST stop polling immediately if bot detection suspected and alert human
- **FR-025**: LinkedIn watcher MUST include YAML frontmatter with: type, from, received, priority, status

### Functional Requirements - Orchestrator

- **FR-026**: Orchestrator MUST manage all watcher processes (start, monitor, restart on failure)
- **FR-027**: Orchestrator MUST check /Needs_Action for new files every 60 seconds
- **FR-028**: Orchestrator MUST trigger Claude Code when new actions detected in Needs_Action
- **FR-029**: Orchestrator MUST check /Approved for ready-to-execute actions every 30 seconds
- **FR-030**: Orchestrator MUST call MCP servers to execute approved actions
- **FR-031**: Orchestrator MUST move completed actions from Approved to Done
- **FR-032**: Orchestrator MUST log all decisions to Logs/orchestrator.log
- **FR-033**: Orchestrator MUST restart crashed watchers after 30-second wait
- **FR-034**: Orchestrator MUST alert human after 3 consecutive watcher crashes (stop restart attempts)
- **FR-035**: Orchestrator MUST allow max 1 concurrent Claude Code process (configurable)
- **FR-036**: Orchestrator MUST timeout Claude Code processes after 300 seconds (configurable)
- **FR-037**: Orchestrator MUST read configuration from Config/orchestrator_config.yaml

### Functional Requirements - Approval Workflow

- **FR-038**: System MUST create approval request files in /Pending_Approval for all sensitive actions
- **FR-039**: Approval files MUST include YAML frontmatter with: type, action, created, expires, priority, risk_level, estimated_cost
- **FR-040**: Approval files MUST include sections: Action Details, Context, Impact, To Approve, To Reject, To Modify
- **FR-041**: System MUST auto-approve routine operations: log entries, dashboard updates, file organization, reading operations
- **FR-042**: System MUST require approval for: sending email to NEW recipient, posting to social media, any payment action, bulk email sends (>5 recipients), deleting user files, external API calls with side effects
- **FR-043**: System MUST implement special rule: email replies to known contacts <100 words auto-approve after 5-minute wait
- **FR-044**: System MUST expire approval requests after 24 hours (configurable)
- **FR-045**: System MUST move expired approvals to /Rejected/Expired/
- **FR-046**: System MUST log all approval decisions with: who, what, when, outcome
- **FR-047**: System MUST preserve approval chain for audit trail (never delete approval files)

### Functional Requirements - MCP Server

- **FR-048**: System MUST use @modelcontextprotocol/server-gmail for email operations
- **FR-049**: MCP server MUST support capabilities: send_email, draft_email, search_emails, get_email
- **FR-050**: MCP server MUST use separate credentials from watcher credentials (isolation)
- **FR-051**: MCP server MUST implement rate limiting (max 50 emails/hour)
- **FR-052**: MCP server MUST support dry-run mode for testing (no actual sends)
- **FR-053**: MCP server MUST log all actions to /Logs/mcp_actions.json (before and after execution)
- **FR-054**: MCP server MUST handle token refresh automatically
- **FR-055**: MCP server configuration MUST be stored in ~/.config/claude-code/mcp_settings.json

### Functional Requirements - LinkedIn Auto-Posting

- **FR-056**: System MUST include linkedin_content_generator Agent Skill
- **FR-057**: Content generator MUST create 2-3 LinkedIn post drafts per week
- **FR-058**: Content generator MUST use inputs: Company_Handbook.md, recent Done tasks, Dashboard.md
- **FR-059**: Generated posts MUST be 150-300 characters with professional tone
- **FR-060**: Generated posts MUST include 2-3 relevant hashtags
- **FR-061**: Generated posts MUST NOT include external links without approval
- **FR-062**: Generated posts MUST focus on: lessons learned, project updates, industry insights
- **FR-063**: System MUST schedule posting for Monday and Thursday at 9:00 AM
- **FR-064**: System MUST save drafts to /Pending_Approval/LINKEDIN_POST_{{date}}.md
- **FR-065**: System MUST publish approved posts via LinkedIn MCP at scheduled time
- **FR-066**: System MUST log posting results and move completed posts to Done

### Functional Requirements - Scheduling

- **FR-067**: System MUST use Windows Task Scheduler for scheduled operations
- **FR-068**: System MUST configure orchestrator to start on user login (run continuously)
- **FR-069**: System MUST schedule LinkedIn content generation for Monday/Thursday 8:00 AM
- **FR-070**: System MUST schedule weekly business review for Sunday 8:00 PM
- **FR-071**: System MUST provide Task Scheduler XML templates in Config/scheduled_tasks/
- **FR-072**: Scheduled tasks MUST log execution to /scheduled/task_execution.log
- **FR-073**: Scheduled tasks MUST log errors to /scheduled/task_errors.log

### Functional Requirements - Agent Skills

- **FR-074**: System MUST include Skills/approval_request_generator.md for generating approval requests
- **FR-075**: System MUST include Skills/linkedin_content_generator.md for creating LinkedIn posts
- **FR-076**: System MUST include Skills/email_composer.md for drafting professional emails
- **FR-077**: System MUST include Skills/multi_channel_triager.md for prioritizing actions across channels
- **FR-078**: All new skills MUST follow Bronze Tier Agent Skills architecture
- **FR-079**: All new skills MUST include YAML frontmatter with: name, purpose, inputs, outputs, dependencies

### Functional Requirements - Error Handling

- **FR-080**: Orchestrator MUST detect crashed watcher processes within 60 seconds
- **FR-081**: Orchestrator MUST wait 30 seconds before restarting crashed watcher
- **FR-082**: Orchestrator MUST log all restarts to /Logs/watcher_restarts.log
- **FR-083**: System MUST alert human via Dashboard update after 3 consecutive crashes
- **FR-084**: System MUST log MCP failures with full error trace
- **FR-085**: System MUST move failed approval files back to Pending_Approval with ERROR prefix
- **FR-086**: System MUST NOT retry failed actions automatically (requires fresh approval)
- **FR-087**: System MUST check approval expiry timestamps on every orchestrator cycle
- **FR-088**: System MUST update Dashboard with expired action count

### Functional Requirements - Security

- **FR-089**: WhatsApp session MUST be stored in ~/whatsapp_session/ (excluded from git)
- **FR-090**: LinkedIn session MUST be stored in ~/linkedin_session/ (excluded from git)
- **FR-091**: Sessions MUST NEVER sync to cloud storage
- **FR-092**: System MUST use .env.silver for Silver Tier credentials (excluded from git)
- **FR-093**: .env.silver MUST include: GMAIL_MCP_CREDENTIALS_PATH, WHATSAPP_SESSION_PATH, LINKEDIN_SESSION_PATH, OPENAI_API_KEY
- **FR-094**: MCP servers MUST run in separate processes from watchers
- **FR-095**: MCP servers MUST NOT have direct vault access (orchestrator mediates)
- **FR-096**: All MCP calls MUST be logged before execution
- **FR-097**: System MUST enforce rate limiting on all MCP operations
- **FR-098**: System MUST log all approval decisions with: timestamp, user, action, outcome, reason
- **FR-099**: System MUST preserve approval chain (never delete approval/rejection records)
- **FR-100**: System MUST generate monthly audit report of all approvals/rejections

### Key Entities

- **Approval Request**: Represents a pending action requiring human review
  - Attributes: type (email_send/linkedin_post/payment), action details, context, impact, created timestamp, expiry timestamp, priority (high/medium/low), risk_level (low/medium/high), estimated_cost
  - Lifecycle: Created in Pending_Approval → Moved to Approved/Rejected by human → Executed or cancelled → Archived in Done/Rejected
  - Relationships: Links to original trigger (message/event), execution result (success/failure), approval decision (who/when/why)

- **Watcher Process**: Represents a running channel monitor
  - Attributes: name (gmail/whatsapp/linkedin), PID, status (running/crashed/stopped), last_check timestamp, check_interval, enabled (true/false)
  - Lifecycle: Started by orchestrator → Monitored continuously → Restarted on crash → Stopped on fatal error
  - Relationships: Managed by orchestrator, creates files in Needs_Action, logs to watcher-specific log file

- **MCP Action**: Represents an external action executed via MCP server
  - Attributes: type (send_email/post_linkedin), parameters, approval_id, execution_timestamp, result (success/failure), error_message
  - Lifecycle: Triggered by approved action → Logged before execution → Executed via MCP → Result logged → Approval file moved to Done
  - Relationships: Links to approval request, execution logs, result artifacts

- **Scheduled Task**: Represents a recurring autonomous operation
  - Attributes: name, schedule (cron/Task Scheduler format), script_path, last_run timestamp, next_run timestamp, enabled (true/false)
  - Lifecycle: Configured in Task Scheduler → Executed at scheduled time → Logs execution → Reschedules for next run
  - Relationships: Creates artifacts (posts/reports), logs to scheduled task logs

## Success Criteria

### Measurable Outcomes

- **SC-001**: All three channels (Gmail, WhatsApp, LinkedIn) monitored simultaneously with 99% uptime over 24-hour period
- **SC-002**: Messages from any channel appear in Obsidian vault within 2 minutes of receipt
- **SC-003**: Orchestrator automatically restarts crashed watchers within 60 seconds with 100% success rate
- **SC-004**: Human can approve/reject actions by moving files between folders (no command-line interaction required)
- **SC-005**: Approved actions execute within 60 seconds of approval with 95% success rate
- **SC-006**: LinkedIn posts generated and queued for approval twice per week (Monday/Thursday) without manual trigger
- **SC-007**: System operates autonomously for 7 consecutive days with zero manual interventions (excluding approvals)
- **SC-008**: All approval decisions logged with complete audit trail (who/what/when/outcome)
- **SC-009**: MCP failures handled gracefully with human notification and no data loss
- **SC-010**: System handles 50+ messages per day across all channels without performance degradation
- **SC-011**: Approval workflow reduces risk of unauthorized actions to zero (100% human review for sensitive operations)
- **SC-012**: Content generation produces professional-quality LinkedIn posts requiring minimal human editing (90% approval rate)

## Assumptions

1. **Bronze Tier Complete**: All Bronze Tier components (vault structure, Gmail watcher, Agent Skills, Dashboard) are fully functional and tested
2. **Windows Environment**: Primary deployment target is Windows 10/11 with Task Scheduler (Linux/Mac alternatives documented but not primary)
3. **WhatsApp Web Access**: User has WhatsApp account and can authenticate via WhatsApp Web (no WhatsApp Business API)
4. **LinkedIn Personal Account**: User has LinkedIn personal account (not company page requiring API approval)
5. **Node.js Installed**: System has Node.js installed for MCP server (@modelcontextprotocol/server-gmail)
6. **Python 3.8+**: System has Python 3.8 or higher for watcher scripts
7. **Playwright Browsers**: User can install Playwright browsers (Chromium) for automation
8. **Gmail OAuth**: User can complete Gmail OAuth flow for MCP server credentials
9. **Obsidian Running**: User keeps Obsidian open during work hours to view vault updates
10. **Single User**: System designed for single-user operation (no multi-user concurrency)
11. **English Language**: All generated content (posts, emails) in English
12. **Business Context Available**: Company_Handbook.md contains sufficient business context for content generation

## Out of Scope (Deferred to Gold Tier)

- **Advanced NLP**: Sentiment analysis, intent classification, entity extraction
- **Multi-User Support**: Role-based access control, team collaboration features
- **Mobile App**: Native mobile interface for approvals
- **Voice Integration**: Voice commands, speech-to-text
- **Advanced Analytics**: Trend analysis, predictive insights, business intelligence dashboards
- **CRM Integration**: Salesforce, HubSpot, or other CRM system integration
- **Payment Processing**: Actual payment execution (invoicing remains manual)
- **Calendar Integration**: Meeting scheduling, calendar sync
- **File Attachments**: Email/message attachment processing beyond text
- **Multi-Language**: Content generation in languages other than English
- **Custom MCP Servers**: Building custom MCP servers beyond email (deferred to Gold)
- **Advanced Scheduling**: Complex scheduling rules, dependencies, conditional execution
- **Machine Learning**: Custom ML models for classification, prediction
- **API Endpoints**: Exposing system functionality via REST/GraphQL APIs

## Dependencies

### Python Packages (requirements.txt additions)

```
# Silver Tier additions
playwright==1.40.0
beautifulsoup4==4.12.0
pyyaml==6.0.1
schedule==1.2.0
```

### Node.js Packages (global installation)

```bash
npm install -g @modelcontextprotocol/server-gmail
npm install -g pm2  # Optional: for process management alternative
```

### System Tools

- **Windows Task Scheduler**: Built-in (Windows 10/11)
- **Playwright Browsers**: Installed via `playwright install chromium`
- **Git**: Already required for Bronze Tier

### External Services

- **Gmail API**: OAuth2 credentials required for MCP server
- **WhatsApp Web**: Active WhatsApp account with phone number
- **LinkedIn**: Active LinkedIn personal account

## Testing Requirements

Silver Tier requires 14 test scenarios (TEST-S01 through TEST-S14) covering:

1. **TEST-S01**: WhatsApp message detection → File creation in Needs_Action
2. **TEST-S02**: LinkedIn mention detection → File creation in Needs_Action
3. **TEST-S03**: Multi-channel simultaneous events (all 3 channels receive messages within 1 minute)
4. **TEST-S04**: Claude creates approval request → File appears in Pending_Approval with correct format
5. **TEST-S05**: Human approves → MCP executes → Result logged → File moved to Done
6. **TEST-S06**: Human rejects → Action cancelled → File moved to Rejected with timestamp
7. **TEST-S07**: Approval expires (24 hours) → Auto-reject → File moved to Rejected/Expired
8. **TEST-S08**: MCP email send success → Email delivered → Confirmation logged
9. **TEST-S09**: MCP email send failure → Error logged → Approval file returned to Pending_Approval with ERROR prefix
10. **TEST-S10**: LinkedIn content generation → 2-3 drafts created → Professional tone verified
11. **TEST-S11**: Scheduled task execution → Task runs at scheduled time → Logs created
12. **TEST-S12**: Orchestrator restart after crash → All watchers resume → No data loss
13. **TEST-S13**: End-to-end: WhatsApp urgent message → Approval request → Human approves → Email reply sent
14. **TEST-S14**: 24-hour reliability test → System runs continuously → All channels monitored → No manual intervention

Each test must document:
- Setup steps (preconditions, test data)
- Expected behavior (what should happen)
- Actual results (what did happen)
- Pass/fail criteria (specific metrics)

## References

- **Bronze Tier Specification**: See `specs/001-bronze-tier-spec/spec.md` for foundation
- **Silver Tier Constitution**: See `.specify/memory/constitution.md` for architectural principles
- **Company Handbook**: See `AI_Employee_Vault/Config/Company_Handbook.md` for routing rules
- **MCP Documentation**: https://modelcontextprotocol.io/
- **Playwright Documentation**: https://playwright.dev/python/
