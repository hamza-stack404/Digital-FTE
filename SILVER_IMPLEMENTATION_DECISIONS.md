# Silver Tier Implementation Decisions

**Date**: 2026-02-20
**Phase**: Pre-Implementation (TASK-S005)
**Status**: Confirmed

## Technology Choices

### 1. LinkedIn Integration: Playwright Web Scraping

**Decision**: Use Playwright for LinkedIn monitoring (Option B)

**Rationale**:
- No API approval delays (can start immediately)
- Access to all visible LinkedIn data
- Simpler authentication (login once, session persists)
- Sufficient for Silver Tier monitoring needs
- Can migrate to official API in Gold Tier if needed

**Trade-offs Accepted**:
- UI changes may break scraper (mitigated by robust selectors)
- Potential account restrictions (mitigated by human-like delays)
- Higher resource usage (acceptable for 3 watchers)

**Implementation Notes**:
- Use random delays (2-5 seconds) between actions
- Check every 10-15 minutes (not aggressive)
- Stop immediately if bot detection suspected
- Session stored in ~/linkedin_session/ (outside vault)

---

### 2. Scheduling System: Windows Task Scheduler

**Decision**: Use Windows Task Scheduler (Option A)

**Rationale**:
- Native to Windows 10 (user's platform)
- Reliable, well-tested by Microsoft
- GUI available for management
- Starts orchestrator on user login
- Better integration with Windows services

**Trade-offs Accepted**:
- Windows-only (not cross-platform)
- XML configuration files (more verbose than cron)

**Implementation Notes**:
- Create XML task definitions in Config/scheduled_tasks/
- Configure orchestrator to start on login
- Schedule content generation: Monday/Thursday 8:00 AM
- Schedule weekly review: Sunday 8:00 PM
- All tasks log to /scheduled/ folder

---

### 3. Process Management: Python Multiprocessing

**Decision**: Use Python multiprocessing (native) (Option A)

**Rationale**:
- No additional dependencies (built into Python)
- Works reliably on Windows
- Sufficient for managing 3 watchers + orchestrator
- Simpler than external process managers
- Full control over process lifecycle

**Trade-offs Accepted**:
- Manual process management code required
- No built-in monitoring dashboard (we'll build our own)

**Implementation Notes**:
- Orchestrator uses multiprocessing.Process for each watcher
- Health checks via process.is_alive()
- Restart logic with exponential backoff
- PID tracking in orchestrator state file
- Graceful shutdown on SIGTERM/SIGINT

---

## Alternative Options Considered

### LinkedIn API (Not Chosen)
- Requires approval process (days/weeks delay)
- Limited to approved use cases
- OAuth 2.0 complexity
- **Deferred to Gold Tier** if official API access obtained

### Python schedule Library (Not Chosen)
- Cross-platform but less reliable on Windows
- Requires orchestrator always running (no native autostart)
- **May revisit** if Task Scheduler proves problematic

### PM2 Process Manager (Not Chosen)
- Requires Node.js installation
- Primarily Linux-focused
- Overkill for Silver Tier needs
- **May revisit** in Gold Tier for advanced monitoring

---

## Implementation Impact

These decisions affect the following stages:

- **Stage 2 (WhatsApp)**: Playwright confirmed (consistent with LinkedIn choice)
- **Stage 3 (LinkedIn)**: Playwright web scraping approach
- **Stage 4 (Orchestrator)**: Python multiprocessing architecture
- **Stage 8 (Scheduling)**: Windows Task Scheduler XML configuration

---

## Validation Criteria

Before proceeding to Stage 1, confirm:
- [x] Bronze Tier fully functional
- [x] Bronze backup created (vault_bronze_backup.tar.gz)
- [x] Git tagged: bronze-complete
- [x] BRONZE_FINAL_STATE.md documented
- [x] All Silver specifications reviewed
- [x] Implementation options chosen and documented

**Status**: ✅ READY FOR STAGE 1: SILVER INFRASTRUCTURE SETUP

---

**Approved By**: User
**Documented By**: Claude Sonnet 4.6
**Next Step**: Await GO/NO-GO for Stage 1
