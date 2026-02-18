---
id: 001
title: Create Digital FTE Project Constitution
stage: constitution
date: 2026-02-16
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Noman Traders
command: /sp.constitution
labels: ["constitution", "project-setup", "bronze-tier", "hackathon"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

I'm starting a hackathon project to build a "Personal AI Employee" (Digital FTE - Full-Time Equivalent) that autonomously manages personal and business affairs 24/7.

BRONZE TIER OBJECTIVE: Build the foundational infrastructure for an AI agent system.

PROJECT OVERVIEW:
- This is a local-first, privacy-focused autonomous AI agent
- Uses Claude Code as the reasoning engine (brain)
- Uses Obsidian as the knowledge base and dashboard (memory/GUI)
- Uses Python watcher scripts as sensors (perception)
- Will eventually use MCP servers as action executors (hands)

BRONZE TIER SCOPE:
The minimum viable foundation that includes:
1. A functioning Obsidian vault with proper folder structure
2. ONE working Watcher script (Gmail OR filesystem monitoring)
3. Claude Code successfully reading from and writing to the vault
4. Basic folder structure: /Inbox, /Needs_Action, /Done
5. All AI functionality implemented as Agent Skills (reusable modules)

CORE ARCHITECTURE PRINCIPLES:
- Local-first: All data stays on my machine
- File-based communication: Components communicate via markdown files
- Agent Skills: AI functionality is modular and reusable
- Audit trail: Every action is logged
- Simple before complex: Start with basics, scale up later

PROJECT LOCATION: ~/AI_Employee_Vault/

Please create a comprehensive PROJECT_CONSTITUTION.md file that establishes:

1. PROJECT VISION & MISSION
   - What problem does this solve?
   - What makes this different from a chatbot?
   - Long-term vision (beyond Bronze tier)

2. CORE PRINCIPLES & VALUES
   - Privacy and data ownership
   - Human-in-the-loop philosophy
   - Transparency and auditability
   - Graceful degradation
   - Security-first mindset

3. ARCHITECTURAL PHILOSOPHY
   - Why local-first?
   - Why file-based communication?
   - Why Obsidian as the central hub?
   - Why Agent Skills pattern?

4. BRONZE TIER BOUNDARIES
   - What IS in scope for Bronze
   - What is NOT in scope (defer to Silver/Gold)
   - Success criteria for Bronze completion
   - Quality standards (testing, documentation)

5. TECHNICAL CONSTRAINTS
   - Required software versions
   - Hardware requirements
   - Operating system considerations
   - Security constraints

6. PROJECT STRUCTURE OVERVIEW
   - High-level component diagram
   - Data flow overview
   - Component responsibilities

7. NAMING CONVENTIONS & STANDARDS
   - File naming patterns
   - Folder naming rules
   - Variable/function naming standards
   - Documentation standards

8. DECISION LOG TEMPLATE
   - How we'll track important decisions
   - Format for recording trade-offs

Create this constitution as the foundational document that will guide all subsequent work. This should be the "why" and "what" before we get to the "how".

## Response snapshot

Created comprehensive Digital FTE Project Constitution v1.0.0 at `.specify/memory/constitution.md`.

The constitution establishes:
- **8 Core Principles**: Privacy & Data Ownership, Human-in-the-Loop, Transparency & Auditability, File-Based Communication, Agent Skills Modularity, Graceful Degradation, Security-First, Simple Before Complex (YAGNI)
- **Bronze Tier Boundaries**: Clear in-scope (Obsidian vault, one watcher, one Agent Skill, basic logging) and out-of-scope items (multi-watchers, MCP servers, ML, etc.)
- **Technical Constraints**: Python 3.10+, Obsidian, Claude Code, Windows 10/11 primary target
- **Project Structure**: ASCII component diagram showing Obsidian vault as central hub, with Python watchers (sensors), Claude Code (brain), and Agent Skills (actions)
- **Naming Conventions**: Standardized patterns for files (YYYYMMDD_HHMMSS_source_type_id.md), folders (PascalCase top-level, snake_case subfolders), Python code (snake_case functions, PascalCase classes)
- **Decision Log Template**: Structured format for documenting architectural decisions with problem statement, options, consequences, and reversibility
- **Governance**: Amendment process, semantic versioning policy (MAJOR.MINOR.PATCH), compliance review requirements

The constitution emphasizes local-first architecture, file-based communication for transparency, and modular Agent Skills for reusability. All principles include explicit rationale explaining the "why" behind each decision.

## Outcome

- ✅ Impact: Foundational governance document created; establishes project vision, principles, boundaries, and standards for all future development
- 🧪 Tests: N/A (documentation artifact)
- 📁 Files: 1 created (.specify/memory/constitution.md)
- 🔁 Next prompts: Create feature spec for Bronze tier implementation (/sp.specify), set up Obsidian vault structure, create first watcher script
- 🧠 Reflection: Constitution provides clear guardrails for hackathon development—emphasizes simplicity and incremental delivery, which is critical for time-boxed Bronze tier completion

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Manual review - PASS (all template placeholders filled, principles have rationale, boundaries are clear)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Validate constitution alignment with existing templates (plan-template.md, spec-template.md, tasks-template.md)
