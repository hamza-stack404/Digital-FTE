# Implementation Plan: Bronze Tier Foundation

**Branch**: `001-bronze-tier-spec` | **Date**: 2026-02-16 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-bronze-tier-spec/spec.md`

## Summary

Bronze Tier establishes the foundational infrastructure for the Digital FTE (Personal AI Employee) system. This includes creating an Obsidian vault as the central knowledge base, implementing one watcher script (Gmail or Filesystem) to capture external events, defining Agent Skills for modular AI functionality, and integrating Claude Code for intelligent processing. The system uses file-based communication with markdown files, ensuring complete transparency and local-first operation.

**Primary Requirement**: Build minimum viable autonomous AI agent infrastructure with vault setup, event monitoring, Claude processing, and audit logging.

**Technical Approach**: Python-based watcher scripts write markdown files to Obsidian vault folders; Claude Code reads from Inbox, applies Agent Skills, and routes files to appropriate folders; all actions logged for transparency; manual Claude invocation for Bronze tier.

## Technical Context

**Language/Version**: Python 3.10+ (3.13 recommended for latest features and performance)
**Primary Dependencies**:
- Watcher: `watchdog` (filesystem monitoring) or `google-api-python-client` + `google-auth-oauthlib` (Gmail)
- Utilities: `python-dotenv` (environment variables), `pyyaml` (frontmatter parsing)
- Testing: `pytest` (unit tests), manual end-to-end testing

**Storage**: File-based (markdown files in Obsidian vault at `~/AI_Employee_Vault/`)
**Testing**: `pytest` for Python unit tests, manual integration testing for end-to-end workflows
**Target Platform**: Windows 10/11 (primary), with path handling designed for future macOS/Linux support
**Project Type**: Single project (Python scripts + Obsidian vault + Claude Code integration)
**Performance Goals**:
- Watcher detects events within 30 seconds
- Files appear in /Inbox within 60 seconds of event
- Claude processes 10 files in under 5 minutes
- Dashboard updates within 5 seconds

**Constraints**:
- Local-first: All data stays on user's machine
- Offline-capable: Core vault operations work without internet
- Manual invocation: Claude triggered by user (not automatic) for Bronze tier
- Single watcher: Only ONE watcher (Gmail OR Filesystem) for Bronze tier

**Scale/Scope**:
- Bronze tier: 1 watcher, 4 Agent Skills, 8 vault folders, manual Claude invocation
- Expected load: 10-50 events per day, 100-500 files in vault
- Hackathon timeline: 8-12 hours total implementation time

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Privacy & Data Ownership ✅ PASS
- All data stored in local Obsidian vault (`~/AI_Employee_Vault/`)
- No cloud dependencies for core operations (vault, file processing, logging)
- External API calls only for watcher data sources (Gmail API) - user explicitly configures
- Claude API calls are user-initiated (manual invocation)

### Principle II: Human-in-the-Loop ✅ PASS
- Claude invocation is manual for Bronze tier (user runs command)
- No automatic actions without user triggering
- Files moved to /Needs_Action for human review before execution
- Dashboard provides visibility for user oversight

### Principle III: Transparency & Auditability ✅ PASS
- All actions logged to /Logs with timestamp, component, action, reasoning
- Logs are human-readable markdown/JSON files
- Dashboard.md provides at-a-glance system status
- File movements traceable through log entries

### Principle IV: File-Based Communication ✅ PASS
- Watcher writes markdown files to /Inbox
- Claude reads from /Inbox, writes to /Needs_Action, /In_Progress, /Done, /Plans
- No direct API calls between components
- All state changes observable through filesystem

### Principle V: Agent Skills Modularity ✅ PASS
- Four Agent Skills defined: file_processor, dashboard_updater, log_writer, task_manager
- Each skill has single responsibility
- Skills defined in markdown files with clear inputs/outputs
- Skills independently testable and composable

### Principle VI: Graceful Degradation ✅ PASS
- Watcher continues running if Claude is unavailable
- Files remain accessible if Obsidian is closed
- Watcher retries with exponential backoff on network failures
- Error files moved to /Errors folder (not lost)

### Principle VII: Security-First ✅ PASS
- Credentials stored in /Config/.env (excluded from git)
- File permissions set to user-only (chmod 700 equivalent)
- Path validation to prevent directory traversal
- HTTPS for all external API calls

### Principle VIII: Simple Before Complex (YAGNI) ✅ PASS
- Minimum viable Bronze tier: 1 watcher, 4 skills, manual Claude invocation
- No premature optimization (e.g., no automatic triggering, no multi-watcher coordination)
- Defer complexity to Silver/Gold tiers (multi-watchers, MCP servers, ML)
- Simple file-based architecture (no databases, message queues, or complex abstractions)

**Overall Assessment**: ✅ ALL GATES PASS - No constitutional violations. Proceed to Phase 0 research.

## Project Structure

### Documentation (this feature)

```text
specs/001-bronze-tier-spec/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0: Technology decisions and best practices
├── data-model.md        # Phase 1: Entity definitions and file formats
├── quickstart.md        # Phase 1: Step-by-step setup guide
├── contracts/           # Phase 1: File format schemas and examples
│   ├── inbox-item.schema.yaml
│   ├── action-item.schema.yaml
│   ├── plan.schema.yaml
│   ├── log-entry.schema.json
│   └── agent-skill.schema.yaml
└── tasks.md             # Phase 2: Implementation tasks (/sp.tasks command)
```

### Source Code (repository root)

```text
AI_Employee_Vault/          # Obsidian vault (created during setup)
├── Inbox/                  # Watcher writes here
├── Needs_Action/           # Claude writes action items here
├── In_Progress/            # Claude tracks active work here
├── Done/                   # Completed items archived here
│   └── archive_YYYY_MM/    # Monthly archives (auto-created)
├── Plans/                  # Claude's reasoning files
├── Logs/                   # System logs (append-only)
├── Skills/                 # Agent Skill definitions
│   ├── file_processor.md
│   ├── dashboard_updater.md
│   ├── log_writer.md
│   └── task_manager.md
├── Config/                 # Configuration and secrets
│   ├── .env                # API keys and credentials (gitignored)
│   └── watcher_state.json  # Watcher processed items tracking
├── Dashboard.md            # System status dashboard
├── Company_Handbook.md     # User-defined rules
└── README.md               # Setup instructions

scripts/                    # Python watcher scripts (in project repo)
├── watchers/
│   ├── gmail_watcher.py    # Gmail monitoring script
│   ├── filesystem_watcher.py  # Filesystem monitoring script
│   └── common/
│       ├── file_writer.py  # Shared markdown file creation
│       ├── logger.py       # Shared logging utilities
│       └── config.py       # Shared configuration loading
├── setup/
│   ├── create_vault.py     # Vault structure creation script
│   └── setup_permissions.py  # File permission setup (Windows)
└── tests/
    ├── test_watchers.py    # Watcher unit tests
    ├── test_file_writer.py # File writer unit tests
    └── fixtures/           # Test data

.gitignore                  # Excludes Config/.env, Logs/, Done/
requirements.txt            # Python dependencies
README.md                   # Project overview and setup
```

**Structure Decision**: Single project structure with Python scripts in `/scripts` directory and Obsidian vault in `~/AI_Employee_Vault/`. This separation keeps code (versioned in git) separate from data (local vault, not versioned). The vault is the "runtime" environment where the system operates, while scripts are the "source code" that drives the system.

## Complexity Tracking

> **No violations detected** - Constitution Check passed all gates. No complexity justification required.

## Phase 0: Research & Technology Decisions

See [research.md](./research.md) for detailed technology decisions, best practices, and implementation patterns.

**Key Research Areas**:
1. Python watcher implementation patterns (Gmail API vs watchdog library)
2. Markdown frontmatter standards (YAML format, required fields)
3. File-based state management (tracking processed items)
4. Error handling and retry strategies (exponential backoff)
5. Windows file permissions (user-only access)
6. Obsidian vault structure best practices
7. Agent Skills definition format (markdown with YAML frontmatter)
8. Claude Code integration patterns (working directory, file access)

## Phase 1: Design Artifacts

### Data Model
See [data-model.md](./data-model.md) for complete entity definitions, relationships, and validation rules.

**Core Entities**: Inbox Item, Action Item, Plan, Agent Skill, Log Entry

### File Format Contracts
See [contracts/](./contracts/) for detailed schemas and examples:
- `inbox-item.schema.yaml` - Watcher output format
- `action-item.schema.yaml` - Action file format
- `plan.schema.yaml` - Plan file format
- `log-entry.schema.json` - Log entry format
- `agent-skill.schema.yaml` - Agent Skill definition format

### Quick Start Guide
See [quickstart.md](./quickstart.md) for complete step-by-step setup instructions covering all 7 implementation stages.

## Phase 2: Implementation Tasks

Tasks will be generated by `/sp.tasks` command after Phase 1 design is complete. See [tasks.md](./tasks.md) for detailed implementation checklist.

**Expected Task Phases**:
1. Foundation Setup (Python, Obsidian, Git)
2. Vault Infrastructure (folders, permissions, templates)
3. Watcher Development (Gmail OR Filesystem)
4. Agent Skills Implementation (4 skills)
5. Claude Integration (vault access, skill invocation)
6. Testing & Validation (end-to-end scenarios)

## Next Steps

1. Review this plan and approve approach
2. Run `/sp.tasks` to generate detailed implementation tasks
3. Begin Stage 1: Foundation Setup (see quickstart.md)
4. Follow task checklist through to Bronze tier completion

**Estimated Timeline**: 8-12 hours total (assumes intermediate technical skill, includes buffer for troubleshooting)
