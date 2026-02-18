---
id: 002
title: Create Bronze Tier Implementation Plan
stage: plan
date: 2026-02-16
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-bronze-tier-spec
branch: 001-bronze-tier-spec
user: Noman Traders
command: /sp.plan
labels: ["planning", "bronze-tier", "implementation", "architecture"]
links:
  spec: specs/001-bronze-tier-spec/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-bronze-tier-spec/plan.md
  - specs/001-bronze-tier-spec/research.md
  - specs/001-bronze-tier-spec/data-model.md
  - specs/001-bronze-tier-spec/quickstart.md
  - specs/001-bronze-tier-spec/contracts/inbox-item.schema.yaml
  - specs/001-bronze-tier-spec/contracts/action-item.schema.yaml
  - specs/001-bronze-tier-spec/contracts/plan.schema.yaml
  - specs/001-bronze-tier-spec/contracts/log-entry.schema.json
  - specs/001-bronze-tier-spec/contracts/agent-skill.schema.yaml
tests:
  - Constitution Check validation (all 8 principles passed)
---

## Prompt

Based on PROJECT_CONSTITUTION.md and BRONZE_SPECIFICATION.md, create a detailed BRONZE_IMPLEMENTATION_PLAN.md.

This plan should be the step-by-step roadmap for building Bronze tier from scratch, including:
- 7 implementation stages (Foundation Setup, Vault Infrastructure, Core Templates, Watcher Development, Agent Skills, Claude Integration, Testing & Validation)
- Detailed technical context and dependencies
- Constitution compliance check
- Technology research and decisions
- Data model with 5 core entities
- File format contracts with schemas
- Comprehensive quickstart guide with step-by-step instructions
- Dependency graphs, rollback procedures, decision points, progress tracking, common pitfalls, quality gates, and timeline estimates

## Response snapshot

Created comprehensive Bronze Tier implementation plan with complete Phase 0 (Research) and Phase 1 (Design) artifacts.

**Main Plan** (`plan.md`):
- Technical Context: Python 3.10+, watchdog/Gmail API, file-based storage, pytest testing
- Constitution Check: ✅ ALL 8 PRINCIPLES PASS (Privacy, Human-in-Loop, Transparency, File-Based, Modularity, Graceful Degradation, Security, YAGNI)
- Project Structure: Single project with Python scripts in /scripts, Obsidian vault in ~/AI_Employee_Vault/
- Performance Goals: 30s event detection, 60s inbox latency, 5min processing for 10 files
- Constraints: Local-first, offline-capable, manual Claude invocation, single watcher for Bronze

**Research Document** (`research.md`):
- 8 key research areas with technology decisions
- Gmail Watcher: google-api-python-client with OAuth2, incremental sync, rate limiting
- Filesystem Watcher: watchdog library with event handlers, debouncing, file type filtering
- Markdown frontmatter: YAML format with ISO 8601 timestamps, strict schema validation
- State management: JSON file in Config/ with atomic writes, backup, pruning
- Error handling: Exponential backoff (1s→60s max), retryable vs non-retryable errors
- Windows permissions: icacls command for user-only access (chmod 700 equivalent)
- Agent Skills: Markdown files with YAML frontmatter, versioned, independently testable
- Claude integration: Working directory pattern, relative paths, structured prompts

**Data Model** (`data-model.md`):
- 5 core entities: Inbox Item, Action Item, Plan, Agent Skill, Log Entry
- Complete attribute definitions with types, validation rules, and constraints
- Entity relationships diagram showing cardinality (1:0..1, 1:1..N)
- Status state machines for each entity
- File naming validation patterns
- Storage estimates: ~21 MB/month for Bronze tier load

**File Format Contracts** (`contracts/`):
- inbox-item.schema.yaml: Gmail and Filesystem source schemas with examples
- action-item.schema.yaml: Action file format with priority, deadline, context fields
- plan.schema.yaml: Plan format with steps (checkboxes), success criteria, status
- log-entry.schema.json: JSON log format with INFO/WARNING/ERROR levels
- agent-skill.schema.yaml: Skill definition format with inputs/outputs, examples

**Quick Start Guide** (`quickstart.md`):
- 7-stage implementation roadmap with time estimates (8-12 hours total)
- Stage 1: Foundation Setup (Python, uv, Obsidian, Git) - 1-2 hours
- Stage 2: Vault Infrastructure (folders, permissions) - 30min-1hr
- Stage 3: Core Templates (Dashboard, Handbook, README) - 1 hour
- Stage 4: Watcher Development (Gmail OR Filesystem choice) - 2-3 hours
- Stage 5: Agent Skills (4 skills) - 2 hours
- Stage 6: Claude Integration - 1 hour
- Stage 7: Testing & Validation - 1-2 hours
- Detailed step-by-step instructions with commands, verification steps, troubleshooting
- Progress tracking checklist for all stages
- Risk assessments and rollback procedures for each stage

**Key Architectural Decisions**:
- Python 3.10+ for modern features and async support
- File-based communication (no databases or message queues)
- Single watcher for Bronze (Gmail OR Filesystem, user chooses)
- Manual Claude invocation (automatic triggering deferred to Silver tier)
- JSON logs for machine readability, markdown for human readability
- Atomic file writes with temp-then-rename pattern
- Exponential backoff for retries (1s, 2s, 4s, 8s, max 60s)
- User-only permissions via icacls on Windows

**Constitution Alignment**:
All 8 constitutional principles validated and passed:
- Privacy: Local vault, no cloud dependencies
- Human-in-Loop: Manual Claude invocation, no automatic actions
- Transparency: Complete logging, Dashboard visibility
- File-Based: All communication via markdown files
- Modularity: 4 Agent Skills with single responsibilities
- Graceful Degradation: Watcher continues on errors, files queued on API failure
- Security: .env for secrets, user-only permissions, HTTPS only
- YAGNI: Minimum viable Bronze tier, defer complexity to Silver/Gold

## Outcome

- ✅ Impact: Complete implementation plan ready for task generation and execution
- 🧪 Tests: Constitution Check (8/8 principles passed)
- 📁 Files: 9 created (plan, research, data-model, quickstart, 5 contract schemas)
- 🔁 Next prompts: `/sp.tasks` to generate detailed implementation tasks, then begin Stage 1 of quickstart guide
- 🧠 Reflection: Plan provides comprehensive roadmap with all necessary technical details, schemas, and step-by-step instructions. Bronze tier is well-scoped (8-12 hours), aligns with constitution, and follows YAGNI principle. Ready for task generation and implementation.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Constitution Check - PASS (all 8 principles validated)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Generate tasks with `/sp.tasks` and validate that plan provides sufficient detail for implementation without additional clarifications
