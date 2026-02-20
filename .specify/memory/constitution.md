<!--
Sync Impact Report:
Version Change: 1.0.0 (Bronze) → 2.0.0 (Silver)
Rationale: MAJOR version bump - significant architectural expansion from single-watcher reactive system to multi-channel proactive assistant with external action capabilities

Modified Principles:
- NEW: All 12 Silver Tier principles established
- Expanded from Bronze's basic monitoring to comprehensive multi-channel orchestration

Added Sections:
1. Silver Tier Vision
2. Bronze → Silver Transition Principles
3. Multi-Watcher Architecture Philosophy
4. Human-in-the-Loop Design Philosophy
5. MCP Server Philosophy
6. Scheduling & Autonomy Philosophy
7. Silver Tier Boundaries
8. Risk Management for Silver
9. Technical Constraints
10. Security Upgrades
11. Silver Tier Architecture Overview
12. Decision Log Requirements

Templates Requiring Updates:
✅ constitution.md - Updated
⚠️ plan-template.md - Review for Silver tier planning requirements
⚠️ spec-template.md - Review for multi-watcher and MCP specifications
⚠️ tasks-template.md - Review for orchestration and approval workflow tasks

Follow-up TODOs:
- Validate template alignment with Silver tier requirements
- Update command files for Silver-specific workflows
- Create Silver tier ADR for architectural decisions
-->

# Digital FTE - Silver Tier Constitution

**Tier**: Silver - Functional Assistant
**Foundation**: Bronze Tier (Complete)
**Objective**: Transform from reactive monitoring to proactive multi-channel assistant with external action capabilities

## Core Principles

### I. Silver Tier Vision

**What Silver Solves That Bronze Doesn't:**
- Bronze monitors ONE channel passively; Silver orchestrates MULTIPLE channels actively
- Bronze requires manual Claude invocation; Silver operates autonomously on schedule
- Bronze only reads and categorizes; Silver takes external actions (send emails, post content)
- Bronze processes everything; Silver implements human approval gates for sensitive actions
- Bronze reacts to events; Silver proactively generates content and suggests actions

**New Capabilities Unlocking New Workflows:**
- Multi-channel monitoring: Email + WhatsApp + LinkedIn simultaneously
- Proactive content generation: LinkedIn posts created from business context
- External action execution: Send emails, post content via MCP servers
- Scheduled autonomous operations: Daily briefings, periodic content posting
- Human-in-the-loop approval: Review before sensitive actions execute

**Daily Operations Transformation:**
- Morning: System has already processed overnight messages across all channels
- Throughout day: Autonomous monitoring continues without manual intervention
- Content creation: LinkedIn posts drafted and queued for approval
- Action execution: Approved emails sent, posts published automatically
- Evening: Daily briefing summarizes all activity across channels

**Experience Improvement:**
- FROM: Check multiple apps manually → TO: Single Obsidian dashboard shows all
- FROM: Manually compose responses → TO: Drafts ready for approval
- FROM: Remember to post content → TO: Content generated and scheduled
- FROM: Context switching between channels → TO: Unified workflow
- FROM: Reactive firefighting → TO: Proactive assistance

### II. Bronze → Silver Transition Principles

**What Stays the Same (Preserve What Works):**
- Obsidian vault structure (8 folders: Inbox, Needs_Action, In_Progress, Done, Plans, Logs, Skills, Config)
- YAML frontmatter for all markdown files
- Company_Handbook.md routing rules
- Dashboard.md for system status
- Agent Skills architecture
- Logging and audit trail approach
- Git-based version control

**What Gets Enhanced (Evolve Existing Components):**
- Watcher system: FROM single filesystem watcher → TO orchestrated multi-watcher system
- Dashboard: FROM static counts → TO real-time multi-channel status
- Skills: FROM basic file operations → TO external action capabilities
- Logs: FROM single watcher log → TO centralized multi-component logging
- Config: FROM simple .env → TO multi-service credential management

**What's Net New (Add Capabilities):**
- Multi-Watcher Orchestrator: Process manager for multiple watchers
- MCP Layer: External action execution framework
- Approval Workflow: /Pending_Approval → /Approved folders and workflow
- Scheduler: Cron/Task Scheduler integration for autonomous operations
- Content Generator: LinkedIn post creation from business context
- Health Monitor: Watcher status tracking and failure recovery

**Backward Compatibility Requirements:**
- Bronze filesystem watcher continues to work unchanged
- Existing Agent Skills remain functional
- Dashboard.md format stays compatible
- Company_Handbook.md rules apply to all channels
- No breaking changes to vault folder structure
- Existing logs and files remain accessible

### III. Multi-Watcher Architecture Philosophy

**Why Multiple Watchers vs One Uber-Watcher:**
- **Separation of Concerns**: Each watcher handles one channel's complexity (WhatsApp Web automation ≠ LinkedIn API ≠ Email IMAP)
- **Failure Isolation**: One watcher crash doesn't bring down entire system
- **Independent Development**: Add/modify watchers without touching others
- **Technology Diversity**: Each channel uses optimal tech (Selenium for WhatsApp, API for LinkedIn, IMAP for email)
- **Scalability**: Add new channels (Slack, Twitter) without refactoring existing watchers

**How Watchers Stay Independent Yet Coordinated:**
- **Independent**: Each watcher is a separate process with own lifecycle
- **Coordinated**: Orchestrator manages startup, shutdown, health monitoring
- **Communication**: Watchers write to Inbox; orchestrator reads health status
- **No Direct Coupling**: Watchers don't know about each other
- **Shared Standards**: All use same markdown format, YAML frontmatter, logging conventions

**Process Isolation vs Shared State Trade-offs:**
- **Process Isolation (Chosen)**: Each watcher runs in separate process
  - PRO: Crash isolation, independent restart, clear resource boundaries
  - CON: More complex orchestration, inter-process communication overhead
- **Shared State (Avoided)**: Watchers share memory/database
  - PRO: Easier coordination, shared caching
  - CON: Crash propagation, race conditions, complex synchronization

**Failure Isolation Strategy:**
- Each watcher has independent error handling and logging
- Orchestrator detects watcher failures via health checks
- Failed watcher restarts automatically (exponential backoff)
- Other watchers continue operating during one watcher's failure
- Critical failures logged to centralized log with alerts
- Graceful degradation: System remains functional with subset of watchers

### IV. Human-in-the-Loop Design Philosophy

**When to Require Approval vs Auto-Execute:**

**ALWAYS Require Approval:**
- Sending emails to NEW recipients (not in approved list)
- Posting to social media (LinkedIn, Twitter, etc.)
- Any financial transactions (payments, transfers)
- Modifying external systems (CRM updates, calendar changes)
- Bulk operations (mass emails, batch deletions)

**Auto-Execute Allowed:**
- Moving files between vault folders (Inbox → Needs_Action)
- Updating Dashboard.md statistics
- Creating log entries
- Generating draft content (not publishing)
- Reading and categorizing incoming messages
- Creating Plan.md files for reasoning

**Approval Threshold Decision Framework:**
```
IF action affects external systems THEN require_approval
IF action is irreversible THEN require_approval
IF action involves money THEN require_approval
IF action is public-facing THEN require_approval
IF action is to new/unknown recipient THEN require_approval
ELSE auto_execute
```

**Audit Trail Requirements:**
- Every approval request logged with timestamp, action details, reasoning
- Human decision (approve/reject) recorded with timestamp
- Execution result logged after action completes
- Approval files preserved in /Logs for compliance
- Monthly audit reports generated automatically
- Approval patterns analyzed for future automation opportunities

**Trust Building Through Transparency:**
- All proposed actions shown with full context and reasoning
- Clear explanation of WHY action is recommended
- Preview of exact content/message before approval
- Dry-run results shown when possible
- Approval history visible in Dashboard
- Easy rollback mechanism for approved actions

### V. MCP Server Philosophy

**Why MCP Over Direct API Calls:**
- **Standardization**: MCP provides uniform interface across different services
- **Security**: Credentials isolated in MCP server, not in main codebase
- **Abstraction**: Claude doesn't need service-specific API knowledge
- **Composability**: MCP servers can be chained and combined
- **Maintainability**: Update service integration without changing Claude logic
- **Testability**: Mock MCP servers for testing without real API calls

**How to Choose Which Actions Need MCP:**
- **Needs MCP**: External service interactions (email, LinkedIn, CRM)
- **Needs MCP**: Actions requiring authentication/authorization
- **Needs MCP**: Operations with rate limits or quotas
- **Doesn't Need MCP**: Local file operations (already handled by Agent Skills)
- **Doesn't Need MCP**: Read-only vault operations
- **Doesn't Need MCP**: Internal state management

**Security Boundary Between Claude and External Systems:**
- Claude requests actions via MCP protocol (JSON-RPC)
- MCP server validates requests against allowed operations
- MCP server handles authentication (API keys, OAuth tokens)
- MCP server enforces rate limits and quotas
- MCP server logs all requests and responses
- Claude never has direct access to credentials or raw APIs

**MCP Server Lifecycle Management:**
- MCP servers start with orchestrator (managed processes)
- Health checks ensure MCP servers are responsive
- Failed MCP servers restart automatically
- MCP server logs integrated into centralized logging
- Version compatibility checked on startup
- Graceful shutdown on system stop

### VI. Scheduling & Autonomy Philosophy

**When Operations Should Be Scheduled vs Event-Driven:**

**Scheduled Operations:**
- Daily briefing generation (morning summary of overnight activity)
- Periodic content posting (LinkedIn posts at optimal times)
- Health checks and system maintenance
- Log rotation and cleanup
- Dashboard statistics refresh
- Approval reminder notifications

**Event-Driven Operations:**
- New message detection (WhatsApp, email, LinkedIn)
- File creation in monitored directories
- Approval granted (execute pending action)
- Error conditions (trigger alerts)
- User commands (manual Claude invocation)

**Balancing Autonomy with Control:**
- Autonomous: Routine operations that follow established patterns
- Controlled: Novel situations require human decision
- Configurable: User sets autonomy level per operation type
- Observable: All autonomous actions logged and visible
- Reversible: Autonomous actions can be undone
- Bounded: Autonomy limited by approval thresholds

**Sleep Mode vs Always-On Trade-offs:**
- **Always-On (Chosen for Silver)**: Watchers run continuously
  - PRO: Immediate response to events, no startup delay
  - CON: Higher resource usage, requires process management
- **Sleep Mode (Deferred to Gold)**: Wake on schedule or trigger
  - PRO: Lower resource usage, simpler deployment
  - CON: Delayed response, missed events during sleep

**Resource Usage Considerations:**
- Multiple Python processes (one per watcher + orchestrator)
- Browser instances for WhatsApp Web automation
- API polling for LinkedIn (rate-limited)
- Disk space for logs and processed files
- Memory for process management and caching
- Network bandwidth for API calls and web scraping

### VII. Silver Tier Boundaries

**What IS in Scope for Silver:**
- ✅ Two additional watchers (WhatsApp + LinkedIn)
- ✅ One working MCP server (email sending)
- ✅ Human-in-the-loop approval workflow
- ✅ Basic scheduling (cron or Task Scheduler)
- ✅ LinkedIn content generation
- ✅ Multi-watcher orchestration
- ✅ Centralized logging
- ✅ Health monitoring
- ✅ Autonomous Plan.md generation

**What is Deferred to Gold Tier:**
- ❌ Advanced AI reasoning (multi-step planning)
- ❌ Learning from user feedback
- ❌ Predictive analytics
- ❌ Integration with CRM/project management tools
- ❌ Voice interface
- ❌ Mobile app
- ❌ Multi-user support
- ❌ Advanced security (encryption, 2FA)
- ❌ Performance optimization (caching, batching)

**Success Criteria for Silver Completion:**
1. All three watchers (Filesystem, WhatsApp, LinkedIn) running simultaneously
2. Email MCP server successfully sends approved emails
3. LinkedIn posts generated and published with approval
4. Scheduled operations execute reliably (daily briefing)
5. Approval workflow functional (Pending_Approval → Approved → Execute)
6. Orchestrator manages watcher lifecycle (start, stop, restart)
7. Centralized logging captures all component activity
8. Dashboard shows multi-channel status
9. Zero data loss during watcher failures
10. Documentation complete for all new components

**Quality Gates Before Gold Tier:**
- All Silver success criteria met
- No critical bugs in production use for 30 days
- User satisfaction with approval workflow
- Performance acceptable (response time < 10 seconds)
- Security audit passed (credentials, approval workflow)
- Code coverage > 80% for new components
- Documentation reviewed and approved
- Architecture review confirms Gold tier readiness

### VIII. Risk Management for Silver

**New Risks from External Actions:**
- **Risk**: Accidental email to wrong recipient
  - **Mitigation**: Approval required for new recipients, preview before send
- **Risk**: Inappropriate social media post
  - **Mitigation**: Human approval required, content guidelines in Company_Handbook
- **Risk**: API rate limit exceeded
  - **Mitigation**: Rate limiting in MCP servers, exponential backoff
- **Risk**: Credential exposure
  - **Mitigation**: Credentials in MCP servers only, never in logs
- **Risk**: Unauthorized actions
  - **Mitigation**: Approval workflow, audit trail, action validation

**New Risks from Multiple Watchers:**
- **Risk**: Watcher crash brings down system
  - **Mitigation**: Process isolation, automatic restart, failure detection
- **Risk**: Duplicate processing (same message processed twice)
  - **Mitigation**: Deduplication in Inbox, processed file tracking
- **Risk**: Resource exhaustion (too many watchers)
  - **Mitigation**: Resource limits per watcher, health monitoring
- **Risk**: Inconsistent state across watchers
  - **Mitigation**: Centralized logging, state reconciliation
- **Risk**: Watcher interference (competing for resources)
  - **Mitigation**: Independent processes, resource allocation

**New Risks from Autonomous Scheduling:**
- **Risk**: Scheduled operation runs at wrong time
  - **Mitigation**: Timezone handling, schedule validation, dry-run mode
- **Risk**: Scheduled operation fails silently
  - **Mitigation**: Execution logging, failure alerts, retry logic
- **Risk**: Scheduled operation conflicts with manual operation
  - **Mitigation**: Lock files, operation queuing, conflict detection
- **Risk**: Runaway scheduled operations
  - **Mitigation**: Execution limits, timeout enforcement, kill switch
- **Risk**: Scheduled operation uses stale data
  - **Mitigation**: Data freshness checks, cache invalidation

**Mitigation Strategies for Each Risk Category:**
1. **Prevention**: Design systems to avoid risks (approval workflow, process isolation)
2. **Detection**: Monitor for risk conditions (health checks, logging)
3. **Response**: Automated recovery (restart, retry, rollback)
4. **Containment**: Limit blast radius (failure isolation, rate limiting)
5. **Recovery**: Restore normal operation (state reconciliation, manual intervention)

### IX. Technical Constraints

**WhatsApp Web Automation Limitations:**
- Requires browser automation (Selenium/Playwright)
- Session persistence needed (QR code scan once)
- Rate limiting by WhatsApp (avoid detection as bot)
- No official API (web scraping fragile to UI changes)
- Media handling complex (images, videos, documents)
- Group messages vs individual messages different handling
- Notification timing unpredictable

**LinkedIn API Restrictions:**
- OAuth 2.0 authentication required
- Rate limits: 100 requests per day (free tier)
- Post character limits: 3000 characters
- Media upload separate API calls
- Hashtag and mention handling
- Analytics data delayed (not real-time)
- Company page posting requires additional permissions

**MCP Server Requirements:**
- Python 3.8+ for MCP SDK
- JSON-RPC protocol implementation
- Async/await for non-blocking operations
- Error handling and retry logic
- Logging integration
- Health check endpoint
- Configuration management

**Process Management Tools Needed:**
- **Windows**: Task Scheduler for scheduling, Python multiprocessing for orchestration
- **Mac/Linux**: cron for scheduling, systemd or supervisord for process management
- Process monitoring: psutil library
- Log aggregation: centralized logging to vault Logs folder
- Health checks: HTTP endpoints or file-based status

**Scheduling System:**
- **Windows**: Task Scheduler (XML task definitions)
- **Mac/Linux**: cron (crontab entries)
- Fallback: Python schedule library for cross-platform
- Timezone handling: UTC for all scheduled operations
- Schedule validation: dry-run before production
- Schedule conflicts: detection and resolution

### X. Security Upgrades for Silver

**API Key Management for Multiple Services:**
- All API keys stored in Config/.env (gitignored)
- Separate .env files per service (email.env, linkedin.env, whatsapp.env)
- Environment variable validation on startup
- Key rotation procedure documented
- No keys in code or logs
- Key access limited to MCP servers only

**Session Persistence for WhatsApp:**
- Browser session stored in Config/whatsapp_session/
- Session directory encrypted at rest
- Session refresh on expiration
- QR code re-scan procedure documented
- Session backup for disaster recovery
- Session isolation per user (future multi-user support)

**OAuth Tokens for LinkedIn:**
- OAuth 2.0 flow implemented in MCP server
- Access tokens stored in Config/linkedin_tokens.json (encrypted)
- Refresh tokens used for automatic renewal
- Token expiration handling
- Scope limitation (minimum required permissions)
- Token revocation procedure

**MCP Server Credential Isolation:**
- Each MCP server has own credential store
- Credentials never passed to Claude
- MCP server validates all requests
- Credential access logged
- Credential rotation without system restart
- Credential backup encrypted

**Approval Workflow Security:**
- Approval files signed with timestamp
- Approval cannot be forged or replayed
- Approval expiration (24 hours)
- Approval revocation mechanism
- Approval audit trail immutable
- Approval delegation (future: approve on behalf)

### XI. Silver Tier Architecture Overview

**Component Interaction Diagram:**
```
┌─────────────────────────────────────────────────────────────┐
│                     ORCHESTRATOR                            │
│  - Manages watcher lifecycle                                │
│  - Health monitoring                                        │
│  - Centralized logging                                      │
│  - Scheduler integration                                    │
└─────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  Filesystem  │    │   WhatsApp   │    │   LinkedIn   │
│   Watcher    │    │   Watcher    │    │   Watcher    │
└──────────────┘    └──────────────┘    └──────────────┘
         │                    │                    │
         └────────────────────┴────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │   INBOX FOLDER   │
                    │  (Markdown files)│
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  CLAUDE CODE     │
                    │  - Reads Inbox   │
                    │  - Applies rules │
                    │  - Generates     │
                    │    content       │
                    └──────────────────┘
                              │
                ┌─────────────┴─────────────┐
                ▼                           ▼
    ┌──────────────────┐        ┌──────────────────┐
    │ APPROVAL NEEDED? │        │  AUTO-EXECUTE    │
    │  /Pending_       │        │  - Move files    │
    │   Approval       │        │  - Update        │
    └──────────────────┘        │    Dashboard     │
                │               └──────────────────┘
                ▼
    ┌──────────────────┐
    │ HUMAN REVIEWS    │
    │  - Approve       │
    │  - Reject        │
    └──────────────────┘
                │
                ▼
    ┌──────────────────┐
    │  /Approved       │
    │  folder          │
    └──────────────────┘
                │
                ▼
    ┌──────────────────┐
    │  MCP SERVERS     │
    │  - Email sender  │
    │  - LinkedIn      │
    │    poster        │
    └──────────────────┘
                │
                ▼
    ┌──────────────────┐
    │ EXTERNAL SYSTEMS │
    │  - Gmail         │
    │  - LinkedIn      │
    └──────────────────┘
```

**Data Flow with Approval Gates:**
1. **Detection**: Watcher detects event (new message, scheduled time)
2. **Capture**: Watcher creates markdown file in Inbox with YAML frontmatter
3. **Processing**: Claude reads Inbox, applies Company_Handbook rules
4. **Decision**: Claude determines if approval needed (external action?)
5. **Approval Path**: If yes, create file in /Pending_Approval with action details
6. **Human Review**: User reviews in Obsidian, moves to /Approved or /Rejected
7. **Execution**: Orchestrator detects approved action, invokes MCP server
8. **Action**: MCP server executes (send email, post to LinkedIn)
9. **Logging**: All steps logged to centralized log
10. **Completion**: File moved to /Done, Dashboard updated

**Watcher → Orchestrator → Claude → MCP Flow:**
```
Watcher:
  - Detects event
  - Creates markdown in Inbox
  - Logs to watcher-specific log
  - Updates health status

Orchestrator:
  - Monitors watcher health
  - Restarts failed watchers
  - Aggregates logs
  - Triggers scheduled operations

Claude:
  - Reads Inbox files
  - Applies routing rules
  - Generates content (LinkedIn posts)
  - Creates approval requests
  - Generates Plan.md for reasoning

MCP Server:
  - Receives action request
  - Validates request
  - Executes external action
  - Returns result
  - Logs execution
```

**Error Handling and Recovery Paths:**
- **Watcher Crash**: Orchestrator detects, logs error, restarts watcher (exponential backoff)
- **MCP Server Failure**: Retry with exponential backoff, log failure, alert user
- **Approval Timeout**: After 24 hours, move to /Expired, notify user
- **Invalid Action Request**: MCP server rejects, logs error, notify Claude
- **Network Failure**: Queue action for retry, log failure, continue other operations
- **Disk Full**: Alert user, pause watchers, cleanup old logs
- **Credential Expiration**: Alert user, pause affected operations, provide renewal instructions

### XII. Decision Log Requirements

**Which Watcher Priority (WhatsApp vs LinkedIn First):**
- **Decision**: Implement LinkedIn watcher first
- **Rationale**:
  - LinkedIn has official API (more stable than WhatsApp web scraping)
  - LinkedIn content generation provides immediate value
  - WhatsApp requires complex browser automation (higher risk)
  - LinkedIn posting demonstrates external action capability
- **Alternative Considered**: WhatsApp first for personal communication
- **Trade-off**: Delay personal message automation for business value

**Which MCP Server to Implement:**
- **Decision**: Email sending MCP server
- **Rationale**:
  - Email is universal communication channel
  - Demonstrates approval workflow clearly
  - Lower risk than social media posting
  - Immediate practical value (send follow-ups, responses)
- **Alternative Considered**: LinkedIn posting MCP server
- **Trade-off**: LinkedIn posting deferred to after email proven

**Platform Choice (cron vs Task Scheduler):**
- **Decision**: Task Scheduler for Windows (user's platform)
- **Rationale**:
  - User is on Windows (detected from paths)
  - Task Scheduler native to Windows
  - GUI for schedule management
  - Better integration with Windows services
- **Alternative Considered**: Python schedule library (cross-platform)
- **Trade-off**: Windows-specific, but better native integration

**LinkedIn Content Strategy:**
- **Decision**: Business insights and industry commentary
- **Rationale**:
  - Aligns with professional networking purpose
  - Demonstrates AI content generation value
  - Lower risk than personal opinions
  - Easier to approve (business context clear)
- **Alternative Considered**: Personal updates and achievements
- **Trade-off**: Less personal, but more professional

**Approval Threshold Levels:**
- **Decision**: Three-tier approval system
  - **Tier 1 (Auto-Execute)**: Internal operations (file moves, dashboard updates)
  - **Tier 2 (Quick Approval)**: Known recipients, routine actions (reply to existing thread)
  - **Tier 3 (Full Approval)**: New recipients, public posts, financial actions
- **Rationale**:
  - Balances autonomy with control
  - Reduces approval fatigue for routine operations
  - Maintains safety for sensitive actions
- **Alternative Considered**: Binary (approve/auto-execute)
- **Trade-off**: More complex, but more flexible

## Governance

**Constitution Authority:**
This Silver Tier Constitution supersedes all Bronze Tier practices where conflicts arise. Bronze principles remain valid where not explicitly modified. All Silver Tier development must comply with these principles.

**Amendment Process:**
1. Proposed amendment documented with rationale
2. Impact analysis on existing components
3. User approval required for principle changes
4. Migration plan for breaking changes
5. Version bump according to semantic versioning
6. Update all dependent templates and documentation

**Compliance Verification:**
- All PRs must reference relevant constitutional principles
- Code reviews verify compliance with architecture philosophy
- Quarterly architecture reviews assess adherence
- Violations documented and addressed in next sprint
- Complexity must be justified against principles

**Development Guidance:**
- Use `.specify/memory/constitution.md` (this file) for architectural decisions
- Consult CLAUDE.md for runtime development guidance
- Create ADRs for significant decisions not covered by constitution
- Update constitution when patterns emerge that should be codified

**Version**: 2.0.0 | **Ratified**: 2026-02-18 | **Last Amended**: 2026-02-18
