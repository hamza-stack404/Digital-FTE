# Implementation Plan: Silver Tier - Functional Assistant

**Branch**: `002-silver-tier-spec` | **Date**: 2026-02-19 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-silver-tier-spec/spec.md`

## Summary

Silver Tier transforms the Digital FTE from a single-watcher reactive monitoring system (Bronze) into a functional multi-channel assistant capable of autonomous operations, external actions, and proactive content generation. This plan builds systematically ON TOP of the completed Bronze Tier foundation, adding WhatsApp and LinkedIn watchers, implementing human-in-the-loop approval workflow, integrating MCP servers for external actions, and enabling scheduled autonomous operations.

**Primary Requirement**: Extend Bronze's single-channel monitoring to multi-channel orchestration (Gmail + WhatsApp + LinkedIn) with external action capabilities (email sending, LinkedIn posting) gated by human approval workflow.

**Technical Approach**: Python orchestrator manages multiple independent watcher processes; watchers write to shared Obsidian vault; Claude processes actions and generates approval requests; human approves via file movement; MCP servers execute approved external actions; Windows Task Scheduler enables autonomous operations.

## Technical Context

**Language/Version**: Python 3.10+ (consistent with Bronze Tier)

**Primary Dependencies**:
- **Bronze Tier** (inherited): `watchdog`, `python-dotenv`, `pyyaml`, `pytest`
- **Silver Tier** (new): `playwright==1.40.0` (browser automation), `beautifulsoup4==4.12.0` (HTML parsing), `schedule==1.2.0` (scheduling fallback), `psutil` (process monitoring)
- **MCP Server**: `@modelcontextprotocol/server-gmail` (Node.js package, installed globally)
- **Process Management**: Python `multiprocessing` + `subprocess` (orchestrator)

**Storage**: File-based (markdown files in Obsidian vault at `~/AI_Employee_Vault/`)
- **New folders**: `/Pending_Approval`, `/Approved`, `/Rejected`, `/watchers`, `/scheduled`
- **Session storage**: `~/whatsapp_session/` and `~/linkedin_session/` (outside vault, gitignored)

**Testing**: `pytest` for Python unit tests, manual integration testing for end-to-end workflows, 14 Silver-specific test scenarios (TEST-S01 through TEST-S14)

**Target Platform**: Windows 10/11 (primary) with Windows Task Scheduler for scheduling

**Project Type**: Single project with multi-process architecture (orchestrator + 3 watchers + MCP servers)

**Performance Goals**:
- Multi-channel detection: Messages appear in vault within 2 minutes across all channels
- Orchestrator responsiveness: Detect new files within 60 seconds, approved actions within 30 seconds
- Watcher restart: Crashed watchers restarted within 60 seconds
- MCP execution: Approved actions execute within 60 seconds
- System reliability: 99% uptime over 24-hour period, 7-day autonomous operation

**Constraints**:
- **Bronze compatibility**: All Bronze components continue working unchanged
- **Human approval required**: All external actions (email, social posts) require human approval
- **Process isolation**: Each watcher runs independently; one crash doesn't affect others
- **Rate limiting**: WhatsApp (30s intervals), LinkedIn (10-15 min intervals), Email (50/hour)
- **Session persistence**: WhatsApp/LinkedIn sessions must survive restarts
- **No cloud sync**: Session directories excluded from cloud storage

**Scale/Scope**:
- Silver tier: 3 watchers (Filesystem, WhatsApp, LinkedIn), 1 orchestrator, 1 MCP server (email), 4 new Agent Skills
- Expected load: 50+ messages/day across all channels, 10-20 approval requests/day
- Implementation timeline: 28-37 hours across 9 stages

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Silver Tier Vision ✅ PASS
- Multi-channel monitoring: Gmail (Bronze) + WhatsApp + LinkedIn (Silver)
- External actions: Email sending via MCP (read-only → read-write evolution)
- Autonomous operations: Scheduled content generation and daily briefings
- Human-in-the-loop: Approval workflow for all sensitive actions
- Proactive assistance: LinkedIn content generation from business context

### Principle II: Bronze → Silver Transition ✅ PASS
- **Preserved**: Vault structure, YAML frontmatter, Company_Handbook, Dashboard, Agent Skills, logging
- **Enhanced**: Watcher system (single → orchestrated multi-watcher), Dashboard (static → real-time)
- **New**: Orchestrator, MCP layer, approval workflow, scheduler integration, content generator
- **Backward compatible**: Bronze watcher continues working, no breaking changes to vault structure

### Principle III: Multi-Watcher Architecture ✅ PASS
- **Separation of concerns**: Each watcher handles one channel's complexity independently
- **Failure isolation**: Process isolation prevents crash propagation
- **Independent development**: Add/modify watchers without touching others
- **Coordinated management**: Orchestrator manages lifecycle without tight coupling
- **Shared standards**: All watchers use same markdown format and logging conventions

### Principle IV: Human-in-the-Loop Design ✅ PASS
- **Always require approval**: Email to new recipients, social media posts, financial transactions, bulk operations
- **Auto-execute allowed**: File movements, dashboard updates, log entries, draft generation, reading operations
- **Approval workflow**: Pending_Approval → (human review) → Approved/Rejected → Execute/Cancel
- **Audit trail**: All approval decisions logged with timestamp, action, outcome, reasoning
- **Transparency**: Full context and impact shown before approval

### Principle V: MCP Server Philosophy ✅ PASS
- **Standardization**: MCP provides uniform interface across services
- **Security**: Credentials isolated in MCP server, never in main codebase or logs
- **Abstraction**: Claude doesn't need service-specific API knowledge
- **Testability**: Dry-run mode for testing without real API calls
- **Lifecycle management**: MCP servers managed by orchestrator with health checks

### Principle VI: Scheduling & Autonomy ✅ PASS
- **Scheduled operations**: Daily briefings, LinkedIn content generation (Monday/Thursday), weekly reviews
- **Event-driven operations**: Message detection, file creation, approval granted, error conditions
- **Autonomy balance**: Routine operations autonomous, novel situations require human decision
- **Always-on approach**: Watchers run continuously for immediate response
- **Resource awareness**: Multiple processes monitored for resource usage

### Principle VII: Silver Tier Boundaries ✅ PASS
- **In scope**: 2 new watchers, 1 MCP server, approval workflow, basic scheduling, content generation, orchestration
- **Deferred to Gold**: Advanced AI reasoning, learning, predictive analytics, CRM integration, voice, mobile, multi-user
- **Success criteria**: 12 measurable outcomes defined (SC-001 through SC-012)
- **Quality gates**: 30-day production use, security audit, 80% code coverage before Gold

### Principle VIII: Risk Management ✅ PASS
- **External action risks**: Approval workflow, preview before send, rate limiting, credential isolation
- **Multi-watcher risks**: Process isolation, automatic restart, deduplication, resource limits
- **Autonomous scheduling risks**: Timezone handling, execution logging, conflict detection, timeout enforcement
- **Mitigation strategies**: Prevention, detection, response, containment, recovery

### Principle IX: Technical Constraints ✅ PASS
- **WhatsApp limitations**: Browser automation (Playwright), session persistence, rate limiting, no official API
- **LinkedIn restrictions**: OAuth 2.0, 100 requests/day (free tier), 3000 char posts
- **MCP requirements**: Python 3.8+, JSON-RPC, async/await, health checks
- **Process management**: Task Scheduler (Windows), Python multiprocessing, psutil monitoring
- **Scheduling**: Task Scheduler (Windows primary), cron (Linux/Mac documented)

### Principle X: Security Upgrades ✅ PASS
- **API key management**: Separate .env files per service, no keys in code/logs, rotation procedure
- **Session persistence**: Encrypted storage, refresh on expiration, backup for recovery
- **OAuth tokens**: Stored encrypted, automatic renewal, scope limitation, revocation procedure
- **MCP credential isolation**: Each MCP server has own credential store, never passed to Claude
- **Approval workflow security**: Signed timestamps, expiration (24 hours), immutable audit trail

**Overall Assessment**: ✅ ALL GATES PASS - Silver Tier design aligns with constitutional principles. Proceed to Phase 0 research.

## Project Structure

### Documentation (this feature)

```text
specs/002-silver-tier-spec/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0: Technology decisions and implementation patterns
├── data-model.md        # Phase 1: Entity definitions (Approval Request, Watcher Process, MCP Action, Scheduled Task)
├── quickstart.md        # Phase 1: 9-stage implementation guide
├── contracts/           # Phase 1: File format schemas
│   ├── approval-request.schema.yaml
│   ├── watcher-config.schema.yaml
│   ├── orchestrator-config.schema.yaml
│   ├── mcp-action.schema.json
│   └── scheduled-task.schema.yaml
└── tasks.md             # Phase 2: Implementation tasks (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
AI_Employee_Vault/          # Obsidian vault (Bronze foundation + Silver extensions)
├── Inbox/                  # Watchers write here (unchanged from Bronze)
├── Needs_Action/           # Claude writes action items here (unchanged)
├── In_Progress/            # Active work tracking (unchanged)
├── Done/                   # Completed items (unchanged)
├── Plans/                  # Claude's reasoning files (unchanged)
├── Logs/                   # System logs (enhanced with multi-component logging)
│   ├── orchestrator.log    # NEW: Orchestrator activity log
│   ├── watcher_restarts.log # NEW: Watcher restart events
│   └── mcp_actions.json    # NEW: MCP execution log
├── Skills/                 # Agent Skill definitions (Bronze + Silver skills)
│   ├── file_processor.md   # Bronze skill (unchanged)
│   ├── dashboard_updater.md # Bronze skill (unchanged)
│   ├── log_writer.md       # Bronze skill (unchanged)
│   ├── task_manager.md     # Bronze skill (unchanged)
│   ├── approval_request_generator.md # NEW: Silver skill
│   ├── linkedin_content_generator.md # NEW: Silver skill
│   ├── email_composer.md   # NEW: Silver skill
│   └── multi_channel_triager.md # NEW: Silver skill
├── Config/                 # Configuration and secrets
│   ├── .env                # Bronze credentials (unchanged)
│   ├── .env.silver         # NEW: Silver Tier credentials (template)
│   ├── orchestrator_config.yaml # NEW: Orchestrator configuration
│   ├── approval_thresholds.yaml # NEW: Approval rules
│   ├── watcher_state.json  # Bronze watcher state (unchanged)
│   └── scheduled_tasks/    # NEW: Task Scheduler XML templates
├── Pending_Approval/       # NEW: Approval requests awaiting human review
├── Approved/               # NEW: Human-approved actions ready for execution
├── Rejected/               # NEW: Rejected actions (audit trail)
│   └── Expired/            # NEW: Auto-expired approvals
├── watchers/               # NEW: Watcher scripts (moved from scripts/)
│   ├── gmail_watcher.py    # Bronze watcher (moved here)
│   ├── whatsapp_watcher.py # NEW: WhatsApp monitoring
│   ├── whatsapp_session_setup.py # NEW: WhatsApp session initialization
│   ├── linkedin_watcher.py # NEW: LinkedIn monitoring
│   └── linkedin_session_setup.py # NEW: LinkedIn session initialization
├── scheduled/              # NEW: Scheduled job scripts and logs
│   ├── task_execution.log  # Scheduled task execution log
│   └── task_errors.log     # Scheduled task error log
├── Dashboard.md            # System status (enhanced with multi-channel status)
├── Company_Handbook.md     # User-defined rules (enhanced with approval thresholds)
└── README.md               # Setup instructions (updated for Silver)

scripts/                    # Python scripts (in project repo)
├── orchestrator.py         # NEW: Central coordinator for all watchers
├── watchers/               # Watcher scripts (Bronze + Silver)
│   └── common/             # Shared utilities (from Bronze)
│       ├── file_writer.py  # Shared markdown file creation
│       ├── logger.py       # Shared logging utilities
│       └── config.py       # Shared configuration loading
├── setup/
│   ├── create_vault.py     # Vault structure creation (updated for Silver folders)
│   ├── setup_silver_tier.py # NEW: Silver Tier setup script
│   └── setup_permissions.py # File permission setup (Windows)
├── helpers/                # NEW: Helper scripts for testing
│   ├── test_whatsapp.py    # WhatsApp watcher test
│   ├── test_linkedin.py    # LinkedIn watcher test
│   └── test_approval_workflow.py # Approval workflow test
└── tests/
    ├── test_orchestrator.py # NEW: Orchestrator unit tests
    ├── test_approval_workflow.py # NEW: Approval workflow tests
    ├── test_mcp_integration.py # NEW: MCP integration tests
    └── fixtures/           # Test data

# Session storage (outside vault, gitignored)
~/whatsapp_session/         # NEW: WhatsApp Web session persistence
~/linkedin_session/         # NEW: LinkedIn session persistence

# MCP configuration (user home directory)
~/.config/claude-code/
└── mcp_settings.json       # NEW: MCP server configuration

.gitignore                  # Updated to exclude sessions, Silver credentials
requirements.txt            # Updated with Silver dependencies
README.md                   # Updated with Silver setup instructions
```

**Structure Decision**: Silver Tier extends Bronze's single-project structure by adding orchestrator, multiple watchers, and MCP integration. Watchers moved into vault's `/watchers` folder for better organization. Session storage kept outside vault to prevent cloud sync. MCP configuration in standard location (`~/.config/claude-code/`). All Bronze components remain in place and functional.

## Complexity Tracking

> **No violations detected** - Constitution Check passed all gates. Complexity is justified by Silver Tier requirements (multi-channel monitoring, external actions, approval workflow). No simpler alternative meets the functional requirements.

## Phase 0: Research & Technology Decisions

See [research.md](./research.md) for detailed technology decisions, implementation patterns, and risk mitigation strategies.

**Key Research Areas**:
1. **WhatsApp Web Automation**: Playwright vs Selenium, session persistence strategies, anti-bot detection avoidance
2. **LinkedIn Integration**: API vs web scraping trade-offs, rate limiting strategies, OAuth 2.0 flow
3. **Multi-Process Orchestration**: Python multiprocessing patterns, health monitoring, restart strategies
4. **MCP Server Integration**: Gmail MCP setup, credential management, dry-run testing
5. **Approval Workflow Design**: File-based approval mechanism, expiry handling, audit trail
6. **Windows Task Scheduler**: XML task definitions, trigger types, error handling
7. **Process Isolation**: Inter-process communication, shared state management, failure isolation
8. **Session Management**: Browser session persistence, token refresh, recovery procedures

## Phase 1: Design Artifacts

### Data Model
See [data-model.md](./data-model.md) for complete entity definitions, relationships, and validation rules.

**Core Entities**:
- **Approval Request**: Pending action requiring human review (type, action, context, impact, expiry, risk_level)
- **Watcher Process**: Running channel monitor (name, PID, status, last_check, check_interval)
- **MCP Action**: External action executed via MCP (type, parameters, approval_id, result)
- **Scheduled Task**: Recurring autonomous operation (name, schedule, script_path, last_run, next_run)

### File Format Contracts
See [contracts/](./contracts/) for detailed schemas and examples:
- `approval-request.schema.yaml` - Approval request format with expiry and risk assessment
- `watcher-config.schema.yaml` - Watcher configuration format
- `orchestrator-config.schema.yaml` - Orchestrator configuration format
- `mcp-action.schema.json` - MCP action request/response format
- `scheduled-task.schema.yaml` - Task Scheduler XML template

### Quick Start Guide
See [quickstart.md](./quickstart.md) for complete 9-stage implementation guide with verification steps.

**Implementation Stages**:
1. **Stage 1**: Silver Infrastructure Setup (folders, dependencies, configuration)
2. **Stage 2**: WhatsApp Watcher Implementation (session setup, monitoring, error handling)
3. **Stage 3**: LinkedIn Watcher Implementation (session setup, monitoring, anti-bot measures)
4. **Stage 4**: Orchestrator Development (process management, health monitoring, restart logic)
5. **Stage 5**: MCP Server Integration (Gmail MCP setup, email sending, rate limiting)
6. **Stage 6**: Approval Workflow Implementation (approval request generation, expiry handling, execution pipeline)
7. **Stage 7**: LinkedIn Auto-Posting (content generation, approval integration, scheduling)
8. **Stage 8**: Scheduling Setup (Task Scheduler configuration, autostart, scheduled operations)
9. **Stage 9**: Integration & Testing (14 test scenarios, 24-hour reliability test, end-to-end validation)

## Phase 2: Implementation Tasks

Tasks will be generated by `/sp.tasks` command after Phase 1 design is complete. See [tasks.md](./tasks.md) for detailed implementation checklist.

**Expected Task Phases**:
1. **Pre-Implementation**: Bronze verification, git tagging, backup creation, transition snapshot
2. **Stage 1**: Infrastructure setup (folders, dependencies, configuration files, session directories)
3. **Stage 2**: WhatsApp watcher (session initialization, monitoring logic, error handling, testing)
4. **Stage 3**: LinkedIn watcher (session initialization, monitoring logic, anti-bot measures, testing)
5. **Stage 4**: Orchestrator (core logic, process management, health monitoring, logging)
6. **Stage 5**: MCP integration (Gmail MCP setup, email sending skill, rate limiting, testing)
7. **Stage 6**: Approval workflow (request generator skill, orchestrator integration, expiry handling, testing)
8. **Stage 7**: LinkedIn posting (content generator skill, approval integration, scheduling)
9. **Stage 8**: Scheduling (Task Scheduler configuration, autostart, scheduled operations)
10. **Stage 9**: Testing & validation (14 test scenarios, reliability testing, documentation)

## Pre-Implementation Checklist

**Before starting Silver Tier implementation, verify Bronze Tier completion:**

- [ ] Bronze Tier fully functional and tested (all Bronze test scenarios pass)
- [ ] Git repository clean (all changes committed, no uncommitted work)
- [ ] ONE watcher working reliably (Gmail or Filesystem watcher runs for 1+ hour without crashes)
- [ ] Claude Code integration tested (manual invocation processes files correctly)
- [ ] Agent Skills system understood (4 Bronze skills functional)
- [ ] Documentation complete (Bronze spec, plan, tasks, quickstart all present)

**Create Bronze → Silver transition snapshot:**

- [ ] Tag git repository: `git tag bronze-complete -m "Bronze Tier v1.0.0 complete"`
- [ ] Document current state in `BRONZE_FINAL_STATE.md` (working features, known issues, lessons learned)
- [ ] Back up vault: `tar -czf vault_bronze_backup_$(date +%Y%m%d).tar.gz ~/AI_Employee_Vault`
- [ ] Review Bronze lessons learned (what worked well, what to improve in Silver)
- [ ] Verify backup integrity: `tar -tzf vault_bronze_backup_*.tar.gz | head -20`

**Rollback Plan (if Silver implementation fails critically):**

```bash
# Restore Bronze backup
tar -xzf vault_bronze_backup_YYYYMMDD.tar.gz -C ~/

# Check out Bronze git tag
git checkout bronze-complete

# Document what went wrong
echo "Silver implementation failed: [reason]" > SILVER_FAILURE_REPORT.md

# Revise plan before retry
```

## Silver Tier Success Criteria

Silver Tier is complete when ALL of the following criteria are met:

### Functional Criteria
- [ ] All 9 implementation stages completed (Stage 1 through Stage 9)
- [ ] All 14 test scenarios pass (TEST-S01 through TEST-S14)
- [ ] All three watchers (Filesystem, WhatsApp, LinkedIn) running simultaneously
- [ ] Email MCP server successfully sends approved emails
- [ ] LinkedIn posts generated and queued for approval twice per week
- [ ] Scheduled operations execute reliably (daily briefing, content generation)
- [ ] Approval workflow functional (Pending_Approval → Approved → Execute)
- [ ] Orchestrator manages watcher lifecycle (start, stop, restart on failure)

### Reliability Criteria
- [ ] System runs unattended for 48+ hours without manual intervention (excluding approvals)
- [ ] 99% uptime over 24-hour period (watchers operational, no data loss)
- [ ] Orchestrator automatically restarts crashed watchers within 60 seconds
- [ ] No critical bugs in production use for 7 consecutive days
- [ ] Zero data loss during watcher failures (all messages captured)

### Documentation Criteria
- [ ] All design artifacts complete (research.md, data-model.md, quickstart.md, contracts/)
- [ ] All new Agent Skills documented (4 Silver skills with YAML frontmatter)
- [ ] Configuration templates provided (.env.silver, orchestrator_config.yaml, approval_thresholds.yaml)
- [ ] Task Scheduler XML templates created and tested
- [ ] SILVER_COMPLETION_REPORT.md created with lessons learned

### Quality Criteria
- [ ] Code coverage > 70% for new components (orchestrator, watchers, approval workflow)
- [ ] All approval decisions logged with complete audit trail
- [ ] MCP failures handled gracefully with human notification
- [ ] Security audit passed (credentials isolated, approval workflow secure)
- [ ] Git repository up to date (all Silver changes committed)

## Next Steps

1. **Review this plan** and approve approach (verify alignment with Silver Tier vision)
2. **Complete Phase 0**: Generate `research.md` with technology decisions and implementation patterns
3. **Complete Phase 1**: Generate `data-model.md`, `contracts/`, and `quickstart.md`
4. **Run `/sp.tasks`** to generate detailed implementation task list
5. **Execute Pre-Implementation Checklist** (Bronze verification, backup, git tag)
6. **Begin Stage 1**: Silver Infrastructure Setup (see quickstart.md)
7. **Follow 9-stage implementation** through to Silver Tier completion
8. **Execute all 14 test scenarios** and document results
9. **Create SILVER_COMPLETION_REPORT.md** with lessons learned and Gold Tier recommendations

**Estimated Timeline**: 28-37 hours across 9 stages (assumes Bronze Tier complete, intermediate technical skill, includes buffer for troubleshooting)

**Critical Path**: Stage 1 → Stage 4 (Orchestrator) → Stage 5 (MCP) → Stage 6 (Approval Workflow) → Stage 9 (Testing)

**Parallel Work Opportunities**: Stages 2 & 3 (WhatsApp and LinkedIn watchers) can be developed in parallel after Stage 1 completes.
