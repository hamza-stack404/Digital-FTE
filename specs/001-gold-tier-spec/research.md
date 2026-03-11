# Research & Technology Decisions: Gold Tier

**Feature**: Gold Tier - Autonomous Business Partner
**Date**: 2026-03-11
**Status**: Complete

## Overview

This document captures research findings and technology decisions made during the planning phase for Gold Tier implementation. All decisions align with the clarifications captured in spec.md and the Gold Tier constitution principles.

---

## Decision 1: Approval Workflow Mechanism

**Decision**: File-based approval in vault (move files between Pending/Approved folders or edit status field)

**Rationale**:
- Maintains architectural consistency with Bronze/Silver tier patterns
- Leverages existing vault structure (Pending → Approved workflow already proven in Silver tier)
- No additional UI development required
- Aligns with local-first philosophy
- User already familiar with Obsidian vault interface
- Simple to implement and debug

**Alternatives Considered**:
1. Web UI dashboard - Rejected: Requires additional web server, authentication, and frontend development
2. CLI commands - Rejected: Less intuitive than visual file management in Obsidian
3. Email-based approval - Rejected: Adds email dependency and complexity

**Implementation Notes**:
- Financial transactions: Create markdown files in `Accounting/Pending/`, user moves to `Accounting/Approved/`
- Social media posts: Create markdown files in `Social_Media/Drafts/`, user moves to `Social_Media/Approved/`
- Status field alternative: YAML frontmatter with `status: pending` → `status: approved`
- Orchestrator watches for file moves/status changes and triggers actions

---

## Decision 2: Calendar Integration Source

**Decision**: Google Calendar API (personal + Google Workspace business calendars)

**Rationale**:
- Most widely used calendar system for small-to-medium businesses
- Excellent API documentation and Python client library (google-api-python-client)
- Supports both personal and business accounts (Google Workspace)
- OAuth2 authentication well-established and secure
- Aligns with existing Google services usage (Gmail in Silver tier)
- Free tier sufficient for expected usage (read calendar events, check availability)
- Reliable uptime and performance

**Alternatives Considered**:
1. Microsoft Outlook/Office 365 - Rejected: User already using Google ecosystem
2. Multiple calendar support (Google + Outlook + iCal) - Rejected: Unnecessary complexity for single-user system
3. Local calendar files only - Rejected: Doesn't sync with user's actual calendar usage

**Implementation Notes**:
- Use google-api-python-client library
- OAuth2 flow for authentication (store tokens securely in vault Config/)
- Read-only access to calendar events for availability checking
- Support multiple calendars (personal + business) under same Google account
- Cache calendar data locally to reduce API calls

**API Limits**: Google Calendar API free tier: 1,000,000 queries/day (far exceeds needs)

---

## Decision 3: Expense Categorization Approach

**Decision**: Rule-based patterns with learning (vendor patterns, keywords, amount ranges; learns from user corrections)

**Rationale**:
- Provides immediate value through predefined rules without training data
- Builds learning database from user corrections over time
- More reliable than pure ML (which requires training data not yet available)
- More intelligent than pure manual mapping
- Strikes balance between automation and accuracy
- Suitable for small-to-medium business transaction volumes

**Alternatives Considered**:
1. Manual category mapping only - Rejected: No automation benefit
2. Machine learning model - Rejected: Requires training data and ongoing model maintenance
3. Hybrid (start rules, transition to ML) - Rejected: Unnecessary complexity for expected scale

**Implementation Approach**:
- **Vendor Pattern Matching**: "Amazon" → Office Supplies, "Starbucks" → Meals & Entertainment
- **Keyword Detection**: "hosting" → Technology, "lunch" → Meals & Entertainment
- **Amount Range Rules**: <$50 → Miscellaneous, $50-500 → Office Supplies, >$500 → Equipment
- **Learning Mechanism**: Store user corrections in `categorization_rules.json`, prioritize learned rules over defaults
- **Confidence Scoring**: Assign confidence (0-1) to each categorization, flag low-confidence for review

**Data Structure**:
```json
{
  "vendor_patterns": {
    "amazon": {"category": "Office Supplies", "confidence": 0.9},
    "starbucks": {"category": "Meals & Entertainment", "confidence": 0.85}
  },
  "keyword_patterns": {
    "hosting": {"category": "Technology", "confidence": 0.8}
  },
  "learned_rules": {
    "vendor_exact_match": {
      "AWS": {"category": "Technology", "confidence": 1.0, "learned_from": "user_correction"}
    }
  }
}
```

---

## Decision 4: Social Media Platform Scope

**Decision**: Use official APIs only for platforms with genuinely free tiers (Facebook + Instagram); defer LinkedIn and Twitter/X to future tier due to API costs

**Rationale**:
- **Budget Constraint**: User requires free solutions only
- **Silver Tier Lessons**: Browser automation (Playwright/Selenium) proven incompatible with platform anti-bot detection
- **Facebook Graph API**: Free for basic posting with reasonable rate limits
- **Instagram Graph API**: Free (part of Facebook Graph API)
- **Twitter API v2**: Free tier only allows 50 tweets/month (not viable); Basic tier $100/month
- **LinkedIn API**: Posting requires Marketing Developer Platform access (restricted, typically not free)

**Alternatives Considered**:
1. Browser automation for all platforms - Rejected: Already failed in Silver tier (anti-bot detection)
2. Pay for Twitter/LinkedIn APIs - Rejected: Budget constraint
3. Third-party services (Zapier, Buffer) - Rejected: Recurring costs

**Implementation Notes**:
- Use facebook-sdk Python library (version 3.1.0+)
- Single Graph API integration handles both Facebook and Instagram
- OAuth2 authentication with long-lived access tokens
- Support for posting text, images, and basic engagement metrics
- Monitor API rate limits (200 calls/hour per user for Graph API)

**Future Expansion**: LinkedIn and Twitter/X can be added in Platinum tier if budget allows

---

## Decision 5: Odoo Deployment Method

**Decision**: Docker containerized (docker-compose with Odoo + PostgreSQL containers)

**Rationale**:
- **Ease of Setup**: docker-compose simplifies multi-container orchestration
- **Portability**: Entire Odoo environment encapsulated in containers
- **Isolation**: Odoo and PostgreSQL isolated from host system
- **Backup/Restore**: Docker volumes simplify backup strategy
- **Version Management**: Easy to upgrade Odoo versions by changing image tags
- **Community Support**: Well-documented in Odoo community
- **Production-Grade**: Docker is production-ready for small-to-medium deployments

**Alternatives Considered**:
1. Bare metal installation - Rejected: Complex setup, harder to maintain, difficult rollback
2. Cloud VM - Rejected: Recurring costs, violates local-first principle
3. WSL2 - Rejected: Windows-specific, less portable than Docker

**Implementation Approach**:
```yaml
# docker-compose.yml structure
services:
  postgres:
    image: postgres:13
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
  odoo:
    image: odoo:19.0
    depends_on:
      - postgres
    ports:
      - "8069:8069"
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons
```

**Backup Strategy**:
- Daily automated backup of PostgreSQL volume
- 30-day retention policy
- Backup script: `docker exec odoo-postgres pg_dump -U odoo > backup_$(date +%Y%m%d).sql`
- Store backups in `~/odoo_backups/`

**Security**:
- Odoo accessible only on localhost (127.0.0.1:8069)
- PostgreSQL not exposed externally
- Database encryption at rest via Docker volume encryption
- Regular security updates via image updates

---

## Decision 6: MCP Server Architecture

**Decision**: Custom MCP servers for Odoo, Social Media, and Browser automation

**Rationale**:
- MCP (Model Context Protocol) provides standardized interface for Claude Code
- Encapsulates complex API interactions behind simple tool interfaces
- Enables Claude to interact with Odoo, social platforms, and browsers without direct API knowledge
- Supports error handling, retry logic, and rate limiting at server level
- Aligns with Gold Tier constitution principle of production-grade reliability

**MCP Servers Required**:
1. **Odoo MCP Server**: CRUD operations on invoices, expenses, payments, reports
2. **Social MCP Server**: Post creation, scheduling, engagement tracking for Facebook/Instagram
3. **Browser MCP Server**: Google Calendar integration, web-based data gathering (if needed)

**Implementation Notes**:
- Each MCP server runs as separate Python process
- Orchestrator manages MCP server lifecycle (start, stop, health check)
- MCP servers communicate via stdio (standard input/output)
- Error handling includes circuit breakers and exponential backoff
- Health check endpoints for monitoring

---

## Technology Stack Summary

| Component | Technology | Version | Rationale |
|-----------|-----------|---------|-----------|
| **Accounting** | Odoo Community | 19.0 | Self-hosted, open-source, comprehensive ERP |
| **Database** | PostgreSQL | 13+ | Required by Odoo, reliable, well-supported |
| **Containerization** | Docker + docker-compose | Latest | Isolation, portability, ease of deployment |
| **Social Media** | Facebook Graph API | v18.0 | Free tier, supports Facebook + Instagram |
| **Calendar** | Google Calendar API | v3 | Free, widely used, excellent Python support |
| **Python** | Python | 3.10+ | Existing Silver tier standard |
| **MCP Framework** | Custom MCP SDK | Latest | Standardized Claude Code integration |
| **Orchestration** | Enhanced orchestrator.py | N/A | Existing Silver tier component |

---

## Risk Assessment

| Risk | Mitigation |
|------|-----------|
| **Facebook API changes** | Monitor API changelog, implement version pinning, graceful degradation |
| **Docker resource usage** | Set memory/CPU limits in docker-compose, monitor with health checks |
| **Odoo upgrade complexity** | Test upgrades in separate environment first, maintain backups |
| **Google Calendar API quota** | Cache calendar data, implement rate limiting, monitor quota usage |
| **Learning database corruption** | Regular backups of categorization_rules.json, validation on load |

---

## Open Questions

None - all critical decisions resolved through /sp.clarify session on 2026-03-11.

---

## References

- [Facebook Graph API Documentation](https://developers.facebook.com/docs/graph-api/)
- [Google Calendar API Documentation](https://developers.google.com/calendar/api)
- [Odoo Docker Documentation](https://hub.docker.com/_/odoo)
- [MCP Protocol Specification](https://modelcontextprotocol.io/)
- Gold Tier Constitution: `.specify/memory/constitution.md`
- Feature Specification: `specs/001-gold-tier-spec/spec.md`
