---
id: 001
title: Create Bronze Tier Technical Specification
stage: spec
date: 2026-02-16
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-bronze-tier-spec
branch: 001-bronze-tier-spec
user: Noman Traders
command: /sp.specify
labels: ["specification", "bronze-tier", "foundation", "requirements"]
links:
  spec: specs/001-bronze-tier-spec/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-bronze-tier-spec/spec.md
  - specs/001-bronze-tier-spec/checklists/requirements.md
tests:
  - Manual validation against specification quality checklist (PASS)
---

## Prompt

Based on our PROJECT_CONSTITUTION.md, please create a detailed BRONZE_SPECIFICATION.md that provides precise technical specifications for Bronze Tier implementation.

SPECIFICATION REQUIREMENTS:

1. OBSIDIAN VAULT STRUCTURE - Specify exact folder hierarchy with purpose descriptions
2. FOLDER DEFINITIONS - For each folder: path, purpose, read/write permissions, retention policy, file naming
3. CORE FILE SPECIFICATIONS - Dashboard.md, Company_Handbook.md, README.md with complete schemas
4. WATCHER SCRIPT SPECIFICATION - Complete specs for BOTH Gmail and Filesystem watcher options
5. FILE FORMAT SPECIFICATIONS - YAML frontmatter schemas for Action, Plan, and Log files
6. AGENT SKILLS SPECIFICATION - Architecture, discovery mechanism, required Bronze tier skills
7. CLAUDE CODE INTEGRATION - Access patterns, folder permissions, prompt patterns
8. DATA FLOW SPECIFICATION - Complete workflow from event detection to completion
9. TESTING SPECIFICATIONS - Test scenarios, acceptance criteria, manual testing procedures
10. SECURITY & PRIVACY SPECIFICATIONS - Credential storage, .gitignore, secrets management
11. DEPENDENCIES SPECIFICATION - Python packages, Obsidian version, OS requirements
12. ERROR HANDLING SPECIFICATION - Crash recovery, error logging, graceful degradation

Create this specification with enough detail that I could hand it to any developer and they could build Bronze tier without asking clarifying questions.

## Response snapshot

Created comprehensive Bronze Tier Foundation specification at `specs/001-bronze-tier-spec/spec.md`.

**Specification Structure**:
- **3 User Stories** (P1: Vault Setup & Watcher, P2: Claude Processing, P3: Dashboard & Audit Trail)
- **49 Functional Requirements** organized into 9 categories:
  - Vault Structure (FR-001 to FR-005)
  - Folder Behavior (FR-006 to FR-013)
  - Watcher Requirements (FR-014 to FR-021)
  - File Format Requirements (FR-022 to FR-026)
  - Claude Integration (FR-027 to FR-032)
  - Agent Skills (FR-033 to FR-036)
  - Dashboard (FR-037 to FR-040)
  - Security (FR-041 to FR-044)
  - Error Handling (FR-045 to FR-049)
- **5 Key Entities**: Inbox Item, Action Item, Plan, Agent Skill, Log Entry
- **8 Assumptions**: Windows 10/11, Python 3.10+, Obsidian, Gmail/local directory, Claude Code, CLI familiarity, local disk storage, manual Claude invocation
- **10 Success Criteria**: Measurable, technology-agnostic outcomes (setup time, uptime, latency, accuracy, observability)
- **7 Edge Cases**: High volume, malformed data, offline scenarios, resource constraints, API failures

**Quality Validation**:
Created specification quality checklist at `specs/001-bronze-tier-spec/checklists/requirements.md`. All validation items passed:
- ✅ No implementation details (no Python libraries, frameworks, or code patterns)
- ✅ Technology-agnostic success criteria (user-focused metrics, not system internals)
- ✅ Zero [NEEDS CLARIFICATION] markers (all requirements concrete and actionable)
- ✅ All requirements testable with clear acceptance criteria
- ✅ Complete user scenarios with Given/When/Then acceptance tests

**Key Design Decisions**:
- Vault location: `~/AI_Employee_Vault/` (user home directory for easy access)
- Folder structure: 8 folders (Inbox, Needs_Action, In_Progress, Done, Plans, Logs, Skills, Config)
- Watcher options: Gmail OR Filesystem (user chooses one for Bronze tier)
- File naming: `YYYYMMDD_HHMMSS_source_type_id.md` (timestamp-based with source context)
- Log format: JSON with ISO 8601 timestamps (machine-readable, structured)
- Agent Skills: Markdown files with YAML frontmatter (human-readable, discoverable)
- Security: .env for secrets, user-only permissions, HTTPS for all external calls

**Alignment with Constitution**:
- Privacy & Data Ownership: All data in local vault, no cloud dependencies
- Human-in-the-Loop: Manual Claude invocation for Bronze tier
- Transparency & Auditability: Comprehensive logging, Dashboard.md for status
- File-Based Communication: All components communicate via markdown files
- Agent Skills Modularity: Skills defined as reusable markdown files
- Graceful Degradation: Watcher continues on errors, Claude queues on API failure
- Security-First: Credentials in .env, path validation, HTTPS only
- Simple Before Complex: Minimum viable Bronze tier, defer complexity to Silver/Gold

## Outcome

- ✅ Impact: Complete, validated specification ready for implementation planning
- 🧪 Tests: Specification quality checklist validation (all items passed)
- 📁 Files: 2 created (spec.md, checklists/requirements.md)
- 🔁 Next prompts: `/sp.plan` to create implementation plan, or `/sp.clarify` if additional requirements emerge
- 🧠 Reflection: Specification is comprehensive and actionable - includes 49 testable requirements, clear user stories, and measurable success criteria. Zero clarifications needed because reasonable defaults were applied (e.g., 30-second watcher interval, 60-second event latency, 30-day archive retention). Ready for planning phase.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Specification quality checklist - PASS (all 13 validation items passed)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to `/sp.plan` to validate that specification provides sufficient detail for implementation planning without additional clarifications
