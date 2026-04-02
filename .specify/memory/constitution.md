<!-- SYNC IMPACT REPORT:
Version change: 2.0.0 → 3.0.0 (MAJOR - Added Platinum Tier distributed architecture)
Added sections: Platinum Tier Vision, Distributed Architecture, Cloud Deployment, Work-Zone Specialization, Vault Synchronization, Security Model, Agent Coordination, Offline Operation, Cost Management, Disaster Recovery
Modified sections: Governance (added Platinum prerequisites)
Removed sections: None
Templates requiring updates: ⚠ pending review of .specify/templates/
Follow-up TODOs: Gold Tier must demonstrate 7-day 95%+ uptime before Platinum implementation begins
-->

# Digital FTE Constitution: Gold + Platinum Tiers
<!-- Autonomous AI Employee - Gold Tier: True Autonomous Business Partner -->
<!-- Platinum Tier: Always-On Cloud + Local Executive Architecture -->

## Core Principles

### Business Intelligence Over Task Completion
Gold tier systems prioritize analysis and recommendation over simple task execution. The weekly CEO briefing serves as the crown jewel feature, with systems designed to identify patterns humans might miss, provide proactive suggestions based on data analysis, and ensure business context informs all decisions. This principle ensures our AI employee acts as a strategic partner rather than a mere task executor.

### Accounting Integrity Is Sacred
All financial transactions require explicit approval before processing. Double-entry bookkeeping must be maintained at all times, audit trails must remain immutable, and monthly reconciliation is mandatory. No automated posting occurs without human verification, and all processes must comply with established accounting standards. This principle ensures financial accuracy and regulatory compliance.

### Multi-Domain Orchestration
Personal and business contexts must be interconnected with cross-domain insights that recognize interdependencies (e.g., personal calendar affecting business availability). Systems provide unified dashboards showing the complete picture while handling context switching gracefully and respecting domain boundaries. This principle enables holistic business management.

### Social Media Brand Safety
All social media posts require explicit approval before publication (no auto-posting to production environments). Systems enforce brand voice consistency checks, optimize content for platform-specific requirements, detect crisis situations for escalation, and prioritize engagement quality over quantity. This principle protects brand reputation and maintains professional standards.

### Autonomous Task Completion
The Ralph Wiggum persistence loop enables true multi-step workflows where systems work until tasks are complete, not merely until initial prompts end. Self-verification prevents incomplete work, iterative improvement occurs on each loop, and systems exit only when success criteria are fully met. This principle delivers reliable autonomous operation.

### Production-Grade Reliability
Error recovery must be implemented at every system layer with no silent failures. Health monitoring covers all services with automatic restart capabilities using exponential backoff, graceful degradation when services become unavailable, and comprehensive monitoring with alerting. This principle ensures consistent operation in production environments.

### Enhanced Privacy and Security
Odoo databases must be encrypted at rest, social media tokens secured using industry-standard practices, and financial data must never leave the local system. MCP servers run in isolated environments, audit logs remain tamper-evident, and regular security reviews are conducted. This principle protects sensitive business information.

## Silver → Gold Transition Principles

### Stability Preservation During Expansion
All existing Silver tier functionality must remain stable during Gold tier implementation. Integration approaches must preserve existing capabilities while expanding functionality, data migration from manual to Odoo systems must maintain historical continuity, backward compatibility requirements must be met, and rollback strategies must be available if Gold tier implementation destabilizes Silver tier operations.

### Integration vs Replacement Strategy
New Gold tier components integrate with existing Silver tier systems rather than replacing them. Critical path functionality remains unchanged until Gold tier alternatives are proven, gradual migration approaches are preferred over big-bang transitions, and interoperability between old and new systems is maintained throughout the transition.

### Data Migration Philosophy
Manual accounting data transitions to Odoo with validation and verification processes. Historical records maintain integrity during migration, mapping between old and new data structures is preserved, and data loss prevention measures are implemented throughout the migration process.

## Accounting Integration Philosophy

### Self-Hosted Odoo Community Selection
Odoo Community Edition is chosen over QuickBooks/Xero for its self-hosted capabilities, open-source nature, extensibility, and local control over financial data. Self-hosted deployment provides data sovereignty, customization flexibility, and eliminates recurring subscription costs while maintaining compliance with local regulations.

### Automation Boundaries
Certain financial operations never auto-post without human oversight: vendor payments exceeding predefined thresholds, customer refunds, tax-related entries, bank reconciliations, and year-end closing entries. Human oversight remains mandatory for these critical financial operations to maintain accountability and accuracy.

### Compliance and Audit Requirements
All accounting processes must comply with applicable accounting standards (GAAP/IFRS as applicable). Immutable audit trails must be maintained for all financial transactions, regular reconciliation schedules must be enforced, and financial reporting must meet regulatory requirements for the organization's jurisdiction.

## Business Intelligence Philosophy

### Weekly CEO Briefing as North Star
The weekly CEO briefing represents the primary deliverable of the business intelligence system. This briefing includes automated financial analysis, task completion versus delay analysis, revenue trends and projections, bottleneck identification, and proactive recommendations such as subscription cancellation suggestions. The briefing must provide actionable insights that drive business decision-making.

### Actionable Recommendation Criteria
Recommendations must be specific, measurable, time-bound, and tied to business outcomes. Each recommendation includes supporting data analysis, potential impact assessment, implementation complexity evaluation, and risk-benefit analysis to ensure executives can make informed decisions.

### Signal vs Noise Balance
Systems implement intelligent filtering to surface important business signals while minimizing information overload. Priority indicators include revenue-impacting events, compliance risks, operational bottlenecks, and strategic opportunity identification. Less critical information is aggregated or summarized appropriately.

## Multi-Platform Social Media Philosophy

### Platform Expansion Justification
Adding Facebook, Instagram, and Twitter/X beyond LinkedIn enables comprehensive brand presence across all major social platforms. Each platform serves different audience segments and business objectives: LinkedIn for professional networking, Facebook for community building, Instagram for visual storytelling, and Twitter/X for real-time engagement.

### Content Strategy Balance
Systems support both content repurposing for efficiency and platform-specific unique content creation. Content adapts to platform-specific formats, audience expectations, and engagement patterns while maintaining consistent brand messaging and voice across all channels.

## Ralph Wiggum Loop Philosophy

### Continuous Iteration Problem Solving
The Ralph Wiggum loop solves complex multi-step tasks that require verification, error correction, and iterative refinement. Systems continue working until success criteria are met rather than stopping after initial attempts, enabling true autonomous operation for complex business processes.

### Infinite Loop Prevention
Resource limits and timeout strategies prevent infinite execution loops. Systems implement maximum iteration counts, cumulative timeout periods, progressive backoff strategies, and escalation protocols when success criteria cannot be achieved within reasonable resource constraints.

### Success Criteria Definition
Success criteria must be explicitly defined for each autonomous task with clear verification mechanisms. Systems implement self-checking procedures to validate completion, measure quality against defined standards, and escalate to human oversight when success cannot be confirmed.

## Error Recovery Philosophy

### Fail Safe vs Fail Fast Balance
Systems implement fail-safe behaviors for critical operations while allowing rapid failure detection for non-critical components. Circuit breakers prevent cascade failures, retry mechanisms follow exponential backoff with jitter, and graceful degradation maintains core functionality during partial system failures.

### Escalation Thresholds
Automatic retry follows defined circuit breaker thresholds with progressive escalation to human oversight. Systems monitor failure patterns, implement intelligent escalation triggers, and maintain detailed error context for effective troubleshooting and resolution.

## Gold Tier Boundaries

### In Scope for Gold Tier
- Complete Odoo ERP integration with accounting automation
- Multi-platform social media management
- Weekly CEO business intelligence briefings
- Ralph Wiggum autonomous task completion loops
- Enhanced error recovery and reliability
- Cross-domain personal/business integration

### Deferred to Platinum Tier
- Advanced AI-powered predictive analytics
- Machine learning model training for business insights
- Advanced workflow automation beyond current scope
- Integration with additional third-party platforms
- Advanced customization and white-label capabilities

### Success Criteria for Gold Completion
- Time savings of 20+ hours per week
- Accounting accuracy of 99.9%+
- Generation of 3+ actionable business insights per week
- Improved social media engagement metrics
- Enhanced revenue visibility and tracking
- Faster decision-making processes

## Cross-Domain Integration Strategy

### Personal and Business Context Interaction
Personal calendar availability affects business scheduling and task prioritization. Business meetings and commitments appear in personal context for awareness. Resource allocation considers both personal and business priorities. Notification systems respect personal time while ensuring critical business alerts are delivered appropriately.

### Privacy Boundary Management
Personal data remains segregated from business data except where explicit integration is required. Access controls maintain appropriate privacy boundaries. Data sharing between domains occurs only with explicit consent and clear business justification. Sensitive personal information never appears in business reporting without proper anonymization.

## Performance and Scalability Requirements

### Expected Load Parameters
Systems must handle 1000+ daily financial transactions, 10000+ API calls per day across all integrated platforms, terabytes of accumulated data over extended operation, and concurrent operations across multiple MCP servers without performance degradation.

### Resource Optimization
Database performance optimization includes indexing strategies, query optimization, and caching approaches. Memory management prevents leaks during extended operation. Network usage optimization reduces bandwidth consumption. CPU utilization remains efficient during peak operation periods.

## Compliance and Governance Requirements

### Accounting Standards Compliance
All financial operations comply with applicable accounting standards (GAAP/IFRS). Regular compliance audits verify adherence to standards. Documentation maintains compliance evidence. Updates to standards trigger compliance verification processes.

### Data Retention and Privacy
Data retention policies comply with applicable regulations (GDPR, CCPA, SOX). Financial record keeping meets statutory requirements. Audit trail retention exceeds minimum legal requirements. Privacy regulations compliance includes consent management and data subject rights fulfillment.

## Gold Tier Architecture Overview

### Component Interaction
Multi-MCP orchestration coordinates between Email MCP, Odoo MCP, Social Media MCP, and Browser MCP servers. Data flows from monitoring systems through processing layers to action execution. Business intelligence pipeline aggregates data from all sources for analysis. Error handling and recovery paths ensure system resilience across all components.

### Data Flow Architecture
Real-time monitoring feeds into processing queues. Data normalization occurs before storage in central repositories. Business intelligence engines analyze normalized data. Insights flow to executive dashboards and recommendation systems. Action triggers flow back to execution systems with approval workflows.

## Risk Management for Gold Tier

### Accounting Automation Risks
Financial data corruption risks are mitigated through backup and validation processes. Unauthorized transaction risks are prevented through approval workflows and access controls. Reconciliation errors are caught through automated validation and alerting systems.

### Multi-Platform Social Risks
Brand reputation damage risks are minimized through approval workflows and content review processes. Account security risks are addressed through secure token management and access controls. Platform policy violation risks are managed through compliance checking and monitoring.

### Business Intelligence Risks
Inaccurate recommendation risks are reduced through data validation and confidence scoring. Information overload risks are managed through intelligent filtering and prioritization. Decision bias risks are addressed through diverse data sources and algorithmic fairness.

### Ralph Wiggum Loop Risks
Infinite execution loop risks are prevented through timeout and resource limits. Incorrect completion verification risks are mitigated through multiple validation approaches. Resource exhaustion risks are managed through allocation limits and monitoring.

## Odoo-Specific Considerations

### Installation and Configuration
Self-hosted Odoo Community Edition installation follows security best practices. Database management includes backup, maintenance, and performance optimization. Module selection focuses on essential accounting, CRM, and inventory management capabilities. Custom module development follows Odoo standards and upgrade compatibility requirements.

### Backup and Disaster Recovery
Automated backup processes protect financial data. Recovery procedures are tested regularly. Point-in-time recovery capabilities are available for financial periods. Disaster recovery plans include system restoration and data integrity verification.

## Decision Log Requirements

### Critical Decision Categories
Odoo module selection decisions document business requirements and justification. Social platform prioritization decisions reflect marketing strategy and resource allocation. MCP server architecture decisions address performance and scalability requirements. Ralph Wiggum timeout settings balance thoroughness with efficiency. CEO briefing frequency decisions consider stakeholder needs and resource availability.

### Automation vs Manual Boundaries
Critical financial operations requiring manual approval are clearly defined. Automated processes include exception handling and escalation procedures. Approval threshold definitions adapt to business growth and risk tolerance. Verification requirements ensure automated actions meet quality standards.

## Measuring Gold Tier Success

### Quantitative Metrics
Time savings of 20+ hours per week demonstrate operational efficiency gains. Accounting accuracy of 99.9%+ confirms financial reliability. Three+ actionable business insights per week indicate valuable intelligence generation. Improved social media engagement metrics show enhanced marketing effectiveness. Revenue visibility improvements enable better business planning and forecasting.

### Qualitative Outcomes
Enhanced decision-making speed demonstrates improved business agility. Increased confidence in financial reporting confirms accounting integration success. Reduced administrative burden validates automation effectiveness. Strategic focus improvement indicates successful delegation of routine tasks.

---

# PLATINUM TIER: ALWAYS-ON CLOUD + LOCAL EXECUTIVE

## Platinum Tier Vision

### What "Always-On" Really Means
Always-on operation means the AI employee continues working 24/7 even when the local machine is offline. Email monitoring never stops, social media engagement continues, business intelligence analysis runs continuously, and draft responses are prepared at any hour. When the local machine comes online, prepared work awaits human approval and execution. This transforms the AI from a tool that works when you're working to a true business partner that works while you sleep.

### Cloud + Local Coordination Transformation
Distributed architecture enables work-zone specialization where cloud agents handle research and preparation (draft mode) while local agents handle decisions and execution (action mode). This separation creates clear security boundaries, enables continuous operation, and maintains human control over all final actions. The cloud agent becomes the tireless researcher and drafter, while the local agent remains the trusted executor with access to sensitive credentials.

### New Workflows Enabled by Platinum
Email arrives at 2 AM while laptop is closed - cloud agent triages, drafts response, and queues for approval. User opens laptop at 9 AM, reviews overnight drafts, approves with one click, and responses send immediately. Social media mentions accumulate overnight - cloud agent prepares engagement responses for morning review. Accounting reports generate continuously - cloud agent drafts invoices and expense entries for local approval and posting. Business intelligence runs on schedule regardless of local availability.

### Experience Improvement Over Gold
Gold Tier requires the local machine to be running for any work to occur. Platinum Tier eliminates this constraint - work happens continuously, and the local machine becomes the approval and execution terminal rather than the sole worker. Users return to prepared work rather than starting from scratch. No opportunities are missed due to offline periods. The AI employee truly becomes autonomous rather than dependent on local machine availability.

### Why This Complexity Is Worth It
The complexity of distributed architecture is justified by genuine 24/7 operation, elimination of missed opportunities during offline periods, clear security boundaries that protect sensitive data, graceful degradation when either agent is unavailable, and scalability for future multi-device scenarios. The alternative - cloud-only or local-only - sacrifices either security or availability. Platinum's hybrid approach provides both.

## Gold → Platinum Transition Principles

### Preserving Gold Stability During Cloud Addition
All existing Gold Tier functionality must continue operating during Platinum implementation. The local agent retains all current capabilities as the cloud agent is added incrementally. No existing workflows are disrupted during the transition. Rollback to Gold-only operation must be possible at any point. Cloud agent failures must not impact local agent operation.

### Incremental Rollout Strategy
Phase 1 deploys cloud infrastructure without agent code. Phase 2 adds cloud orchestrator with monitoring only (no actions). Phase 3 enables cloud watchers in read-only mode. Phase 4 activates draft generation without sync. Phase 5 implements vault synchronization. Phase 6 enables full cloud-to-local workflow. Each phase validates stability before proceeding to the next.

### Rollback Plan If Platinum Destabilizes Gold
If Platinum implementation causes Gold Tier instability, immediate rollback procedures include disabling cloud agent, reverting to local-only operation, preserving all local data and state, documenting failure modes for analysis, and fixing issues before retry. Gold Tier stability is never sacrificed for Platinum features.

### Data Migration to Cloud Odoo
Odoo database migrates from local Docker to cloud VM with full backup before migration, validation of migrated data integrity, parallel operation period for verification, cutover only after successful validation, and rollback capability if issues arise. Historical data maintains complete continuity throughout migration.

### Testing Strategy for Distributed System
Distributed system testing includes cloud agent isolation testing, local agent isolation testing, sync mechanism reliability testing, failure mode testing (cloud offline, local offline, sync failure), security boundary validation, and end-to-end workflow testing. The Platinum demo scenario serves as the minimum passing gate for production deployment.

## Distributed Architecture Philosophy

### Why Cloud + Local Instead of Cloud-Only
Cloud-only architecture would require storing all sensitive credentials in the cloud, creating unacceptable security risks. WhatsApp sessions, banking credentials, and payment tokens must never leave the local machine. Cloud-only also creates a single point of failure - if cloud access is lost, all operations stop. The hybrid approach maintains security while enabling always-on operation.

### Why Cloud + Local Instead of Local-Only
Local-only architecture limits operation to when the local machine is running and available. Opportunities are missed during offline periods. Business intelligence cannot run on schedule if the machine is asleep. The cloud component enables continuous operation while the local component maintains security and control.

### Advantages of Work-Zone Specialization
Clear separation between draft (cloud) and execute (local) operations prevents accidental actions, creates natural security boundaries, enables parallel work (cloud prepares while local executes), simplifies reasoning about system behavior, and maintains human control over all final actions. Each agent has a clear, focused responsibility.

### Trade-offs Accepted
Platinum accepts increased system complexity, dependency on cloud infrastructure, network connectivity requirements, synchronization latency, and operational cost in exchange for 24/7 availability, no missed opportunities, clear security boundaries, and scalable architecture. These trade-offs are justified by the business value of continuous operation.

### When Distributed Makes Sense vs Doesn't
Distributed architecture makes sense when continuous operation provides business value, when security boundaries are critical, when work can be separated into draft and execute phases, and when infrastructure costs are acceptable. It doesn't make sense for purely local workflows, when network connectivity is unreliable, when operational simplicity is paramount, or when cloud costs exceed business value.

## Cloud Provider Selection Philosophy

### Oracle Cloud Free Tier vs AWS/GCP/Azure
Oracle Cloud Free Tier provides always-free compute resources (2 AMD VMs or 4 ARM VMs) suitable for the cloud agent, making it the preferred choice for cost optimization. AWS/GCP/Azure offer more mature ecosystems but require ongoing costs. Oracle's free tier enables $0/month operation if resource limits are respected.

### Cost vs Reliability Trade-offs
Free tier resources have limitations (CPU, memory, network) that may impact performance during peak loads. Paid tiers offer better reliability, performance, and support but increase operational costs. The strategy is to start with free tier, monitor performance, and upgrade to paid tier only if business value justifies the cost.

### Free Tier Limitations and Mitigations
Oracle free tier limits include 2 AMD VMs (1 OCPU, 1GB RAM each) or 4 ARM VMs (1 OCPU, 6GB RAM each), 200GB block storage, and 10TB monthly network egress. Mitigations include efficient resource usage, aggressive caching, log rotation, and monitoring to stay within limits. Alerts trigger before approaching limits.

### Migration Strategy If Free Tier Unavailable
If Oracle free tier becomes unavailable or insufficient, migration paths include AWS EC2 t3.micro (paid), GCP e2-micro (paid), Azure B1s (paid), or alternative free tier providers. Migration procedures include infrastructure-as-code for portability, data backup and restore procedures, and DNS/configuration updates for seamless transition.

### Multi-Cloud Considerations
Multi-cloud deployment is deferred to future tiers due to complexity. Platinum focuses on single cloud provider with documented migration procedures. Infrastructure-as-code (Terraform/Ansible) enables future multi-cloud deployment if business requirements justify the additional complexity.

## Vault Sync Philosophy

### Why Git Over Syncthing or Dropbox
Git provides complete audit trail through commit history, conflict resolution mechanisms, branch-based workflows for testing, rollback capabilities, and industry-standard tooling. Syncthing and Dropbox lack audit trails, have limited conflict resolution, and don't provide the same level of control. Git's learning curve is justified by superior capabilities for this use case.

### Conflict Resolution Strategies
Conflicts are prevented through work-zone specialization (cloud writes to specific folders, local writes to others) and claim-by-move concurrency control. When conflicts occur, local agent has final authority, manual resolution is required for critical files, and automated resolution applies to logs and non-critical data. Conflict frequency is minimized through architectural design.

### Sync Frequency (Real-time vs Periodic)
Cloud agent pushes changes immediately after creating drafts or updates. Local agent pulls on startup and periodically (every 5 minutes) during operation. Push-on-change provides low latency for cloud-to-local handoffs. Periodic pull balances responsiveness with resource usage. Manual sync override is available for immediate synchronization when needed.

### What Happens When Sync Fails
Sync failures trigger alerts to both agents. Cloud agent continues drafting and queues work locally. Local agent continues executing with last-known state. Automatic retry with exponential backoff attempts to restore sync. Manual intervention is required if sync remains broken beyond threshold (1 hour). No data is lost - all changes are preserved locally until sync restores.

### Manual Sync Override Capability
Users can trigger immediate sync via command or dashboard action. Manual sync is useful for urgent approvals, troubleshooting sync issues, and verifying sync status. Manual sync bypasses periodic intervals and forces immediate push/pull operations.

## Work-Zone Security Philosophy

### Why Cloud Can Draft But Not Execute
Drafting requires read access to data and context but not execution credentials. Execution requires sensitive credentials (email passwords, social media tokens, banking access) that must never leave the local machine. This separation ensures cloud compromise cannot result in unauthorized actions - only unauthorized drafts, which require local approval before execution.

### Threat Model: Cloud Compromise Scenarios
If cloud VM is compromised, attacker gains access to read-only API keys, draft content, and logs but cannot send emails, post to social media, access banking, or execute financial transactions. Attacker can create malicious drafts, but these require local approval before execution. Local agent detects suspicious drafts through validation checks. Blast radius is limited to information disclosure, not unauthorized actions.

### Defense in Depth Strategy
Multiple security layers include cloud agent has minimal credentials (read-only where possible), local agent validates all cloud-generated drafts, approval workflow requires human review, audit trails track all actions, network segmentation isolates cloud and local environments, and regular security reviews identify vulnerabilities. No single layer failure compromises the entire system.

### Principle of Least Privilege
Each agent receives only the minimum credentials required for its responsibilities. Cloud agent has read-only API keys for monitoring, draft generation credentials (no execution), and no access to sensitive sessions or payment credentials. Local agent has full execution credentials but only for approved actions. Credentials are scoped to specific operations and regularly rotated.

### Secrets Management Architecture
Secrets never sync between cloud and local. .gitignore excludes .env files, session directories, and credential files. Cloud secrets are managed via cloud provider secret management (Oracle Vault, AWS Secrets Manager). Local secrets remain in local .env files with file system permissions. Secrets are encrypted at rest on both cloud and local systems.

## Agent Coordination Philosophy

### File-Based (Phase 1) vs A2A (Phase 2) Trade-offs
File-based coordination is simple, debuggable, auditable, and requires no additional infrastructure. A2A messaging is faster, more efficient, and enables real-time coordination but adds complexity, requires message queue infrastructure, and introduces new failure modes. Phase 1 starts with file-based for simplicity and reliability.

### Why Start With File-Based
File-based coordination leverages existing Git infrastructure, provides complete audit trail automatically, is easy to debug (just read the files), requires no new infrastructure, and has well-understood failure modes. This reduces Platinum implementation risk and enables faster deployment.

### When to Migrate to A2A
Migration to A2A is justified when file-based sync latency becomes a bottleneck (>5 minutes unacceptable), when real-time coordination is required for business value, when file-based audit trail is supplemented with message logs, and when operational complexity is acceptable. A2A remains optional - file-based is sufficient for most workflows.

### Claim-by-Move Simplicity vs Complexity
Claim-by-move provides simple concurrency control through atomic file system operations. First agent to move a file to In_Progress owns the work. No distributed locks, no coordination protocol, no race conditions. Timeout mechanism (1 hour) prevents stuck tasks. This simplicity is preferred over complex distributed locking mechanisms.

### Human Oversight Maintained
All agent coordination patterns maintain human oversight through approval workflows. Cloud agent cannot execute actions regardless of coordination mechanism. Local agent requires human approval before executing cloud-generated drafts. Audit trails track all agent interactions. Emergency stop capability allows human intervention at any point.

## Odoo Cloud Deployment Philosophy

### Why Move Odoo to Cloud
Cloud Odoo enables 24/7 accessibility for both agents, allows cloud agent to draft invoices and expenses anytime, enables local agent to post when available, provides remote access for mobile/travel scenarios, and centralizes accounting data for both agents. Local-only Odoo limits cloud agent to read-only access and prevents draft generation.

### Cloud Accessibility Benefits
Both agents can connect to Odoo simultaneously. Cloud agent reads data for business intelligence and drafts financial entries. Local agent posts approved entries and executes financial transactions. Remote access enables accounting operations from any location. Centralized deployment simplifies backup and disaster recovery.

### Draft vs Post Separation Rationale
Cloud agent can create draft invoices and expense entries but cannot post them to the ledger. Local agent reviews drafts and posts approved entries. This separation maintains accounting integrity (no unauthorized postings), provides audit trail (who drafted vs who posted), and enforces approval workflow for all financial transactions.

### Backup and Disaster Recovery
Automated daily backups to cloud storage (Oracle Object Storage, AWS S3) ensure data protection. Point-in-time recovery enables restoration to any previous state. Backup retention policy maintains 30 daily, 12 monthly, and 7 yearly backups. Disaster recovery procedures include VM restoration, database restoration, and configuration restoration with documented RTO (4 hours) and RPO (24 hours).

### Cost Considerations
Cloud Odoo deployment costs include VM compute (free tier or ~$10-20/month), storage (~$5/month for database and backups), and network egress (typically within free tier limits). Total cost target is ≤$50/month, ideally $0 on free tier. Cost monitoring and alerts prevent unexpected charges.

## Offline Operation Philosophy

### What Works When Local Offline
Cloud agent continues monitoring email and social media, drafts responses and posts, generates business intelligence reports, creates accounting drafts, and queues work for local approval. All cloud operations continue normally. Work accumulates in Pending_Approval folders for local processing when available.

### What Works When Cloud Offline
Local agent continues executing approved work, processes local vault items, maintains existing workflows, and operates in degraded mode (no new drafts from cloud). Local agent can manually create work items and execute them. Business intelligence may be delayed but local operations continue.

### What Works When Both Offline
No new work is generated or executed. Existing local state is preserved. When connectivity restores, sync catches up automatically. No data is lost - all changes are preserved locally until sync restores. This scenario is rare but handled gracefully.

### Degraded Operation Acceptable States
Acceptable degraded states include cloud offline (local continues with existing work), local offline (cloud continues drafting), sync delayed (both agents continue with eventual consistency), and partial service failures (core operations continue, non-critical features disabled). Unacceptable degraded states include data loss, unauthorized actions, and security boundary violations.

### Recovery When Connectivity Restored
Automatic sync resumes when connectivity restores. Cloud pushes accumulated drafts to vault. Local pulls pending approvals and processes them. Conflict resolution applies if both agents modified same files. Health checks verify system integrity. Alerts notify of successful recovery. No manual intervention required for normal recovery scenarios.

## Cost Management Philosophy

### Free Tier Maximization Strategies
Strategies include using Oracle Cloud free tier for compute, aggressive log rotation to minimize storage, efficient resource usage (CPU, memory), caching to reduce API calls, and monitoring to stay within limits. Free tier resources are sufficient for single-user operation with moderate load.

### Monitoring and Alerting Thresholds
Alerts trigger at 80% of free tier limits for compute, storage, and network. Cost tracking monitors actual spending vs budget ($50/month target). Resource usage trends identify optimization opportunities. Alerts provide advance warning before approaching paid tier.

### Optimization Opportunities
Optimization includes log aggregation and rotation, database query optimization, caching frequently accessed data, batch processing to reduce API calls, and resource scheduling (scale down during low-usage periods). Continuous optimization maintains free tier operation.

### When to Accept Paid Tier
Paid tier is acceptable when business value exceeds cost (e.g., $50/month saves >2 hours/month at $25/hour), when free tier limits constrain operations, when reliability requirements justify paid SLAs, and when growth requires additional resources. Cost-benefit analysis justifies paid tier decisions.

### ROI Calculation for Cloud Costs
ROI calculation includes time saved by 24/7 operation, opportunities captured that would be missed with local-only, reduced manual monitoring burden, and improved business intelligence from continuous analysis. Target ROI is 10x (e.g., $50/month cost saves $500/month in time/opportunities).

## Platinum Tier Architecture Overview

### Component Interaction (Cloud + Local)
Cloud orchestrator manages cloud watchers (email, social media monitoring). Cloud watchers create drafts and save to vault. Vault sync manager pushes changes to Git. Local agent pulls changes from Git. Local orchestrator displays pending approvals on dashboard. Human reviews and approves. Local agent executes approved actions. Results logged and synced back to cloud. Cloud Odoo accessible to both agents with role-based access control.

### Data Flow With Sync Mechanism
Monitoring data flows from external services to cloud watchers. Cloud watchers process and create drafts. Drafts saved to vault Pending_Approval folders. Git sync pushes to remote repository. Local agent pulls from remote repository. Pending approvals appear on local dashboard. Human approval triggers local execution. Execution results logged to Done folders. Git sync pushes results back to cloud. Cloud agent sees completion and updates state.

### Work-Zone Boundaries Visualization
Cloud zone includes monitoring, analysis, draft generation, and read operations. Local zone includes approval decisions, execution, sensitive credentials, and write operations. Boundary enforcement prevents cloud from executing actions and local from being required for drafts. Vault sync is the communication channel between zones.

### Security Perimeter Definition
Cloud perimeter includes cloud VM, cloud Odoo (read/draft access), read-only API keys, and draft content. Local perimeter includes local machine, execution credentials, sensitive sessions, approval authority, and write access to Odoo. Secrets never cross perimeter. Audit trails track all cross-perimeter communication.

### Agent Coordination Patterns
Pattern 1: Cloud monitors → drafts → saves to Pending_Approval → syncs → local approves → executes → logs to Done → syncs back. Pattern 2: Local creates task → saves to Needs_Action → syncs → cloud claims → processes → saves result → syncs back. Pattern 3: Scheduled task → cloud executes → saves report → syncs → local reviews.

## Risk Management for Platinum

### New Risks From Cloud Deployment
Cloud VM compromise risks are mitigated through minimal credentials, read-only access where possible, and security monitoring. Cloud provider outage risks are mitigated through degraded operation mode and local autonomy. Data exposure risks are mitigated through encryption at rest and in transit. Cost overrun risks are mitigated through monitoring and alerts.

### New Risks From Distributed Architecture
Sync failure risks are mitigated through automatic retry, manual override, and local queuing. Split-brain scenarios are prevented through work-zone specialization and claim-by-move. Coordination failures are handled through timeout and escalation. Complexity risks are mitigated through comprehensive testing and documentation.

### New Risks From Vault Synchronization
Merge conflict risks are minimized through work-zone specialization and prevented through claim-by-move. Data loss risks are mitigated through Git history and backup. Sync latency risks are acceptable (target <60 seconds) and monitored. Repository size growth is managed through log rotation and archival.

### New Risks From Cloud Odoo
Unauthorized access risks are mitigated through IP whitelist, strong authentication, and role-based access control. Data breach risks are mitigated through encryption, security monitoring, and regular audits. Availability risks are mitigated through backup, disaster recovery, and health monitoring.

### Mitigation Strategies for Each Risk
Each identified risk has documented mitigation strategy, monitoring and alerting, escalation procedures, and recovery procedures. Risk register is maintained and reviewed regularly. New risks are identified through security reviews and incident analysis.

## Monitoring and Observability

### Cloud Agent Health Monitoring
Cloud orchestrator health checks include process liveness, resource usage (CPU, memory, disk), watcher status, sync status, and Odoo connectivity. Metrics collected every minute. Alerts trigger on failures or threshold violations. Dashboard displays real-time status.

### Local Agent Health Monitoring
Local orchestrator health checks include process liveness, watcher status, vault sync status, and approval queue depth. Metrics collected every minute. Alerts trigger on failures. Dashboard displays real-time status. Health checks verify end-to-end workflow periodically.

### Sync Health Monitoring
Sync monitoring includes last successful sync timestamp, sync latency, conflict frequency, and repository size. Alerts trigger if sync fails for >5 minutes or latency exceeds 60 seconds. Manual sync capability provides troubleshooting tool.

### Odoo Uptime Monitoring
Odoo monitoring includes HTTP endpoint checks, database connectivity, response time, and error rate. Alerts trigger on downtime or degraded performance. Backup verification ensures disaster recovery capability. Health checks run every 5 minutes.

### Cost Tracking and Alerts
Cost tracking monitors cloud provider spending, resource usage vs free tier limits, and trend analysis. Alerts trigger at 80% of free tier limits or budget thresholds. Monthly cost reports provide visibility. Optimization recommendations generated automatically.

### Performance Metrics
Performance metrics include draft generation latency, approval-to-execution latency, sync latency, end-to-end workflow duration, and resource utilization. Metrics identify bottlenecks and optimization opportunities. Performance trends tracked over time.

## Disaster Recovery Planning

### Cloud VM Failure Recovery
Cloud VM failure recovery includes automated health checks detecting failure, alert notification, VM restoration from backup or recreation, configuration restoration from infrastructure-as-code, and service restoration verification. RTO target: 4 hours. Documented runbook guides recovery process.

### Local Machine Failure Recovery
Local machine failure recovery includes vault sync ensures no data loss, new machine setup from documentation, credential restoration from secure backup, orchestrator installation and configuration, and sync restoration from Git. RTO target: 8 hours. Documented runbook guides recovery process.

### Vault Corruption Recovery
Vault corruption recovery includes Git history provides point-in-time recovery, rollback to last known good state, conflict resolution if needed, and integrity verification. RPO target: 0 (no data loss due to Git). Documented procedures guide recovery.

### Odoo Data Loss Recovery
Odoo data loss recovery includes daily automated backups, point-in-time recovery capability, database restoration procedures, and data integrity verification. RPO target: 24 hours (daily backup). RTO target: 4 hours. Documented runbook guides recovery process.

### Complete System Rebuild Procedure
Complete system rebuild includes cloud VM provisioning from infrastructure-as-code, Odoo deployment and restoration, vault clone from Git, local machine setup, credential restoration, and end-to-end testing. RTO target: 1 business day. Documented runbook tested quarterly.

### RTO (Recovery Time Objective) Targets
Cloud VM failure: 4 hours. Local machine failure: 8 hours. Odoo failure: 4 hours. Complete system rebuild: 1 business day. Targets balance business needs with operational complexity.

### RPO (Recovery Point Objective) Targets
Vault data: 0 (Git provides complete history). Odoo data: 24 hours (daily backup). Configuration: 0 (infrastructure-as-code). Logs: 24 hours (acceptable loss). Targets balance data protection with operational cost.

## Decision Log Requirements (Platinum)

### Cloud Provider Choice
Decision log documents cloud provider selection (Oracle/AWS/GCP/Azure), cost-benefit analysis, free tier evaluation, migration strategy, and rationale. Decision is revisited annually or when requirements change.

### Sync Mechanism
Decision log documents sync mechanism selection (Git vs Syncthing vs Dropbox), trade-off analysis, conflict resolution strategy, and rationale. Decision is revisited if sync becomes a bottleneck.

### A2A Implementation
Decision log documents A2A implementation decision (Phase 1 file-based or Phase 2 messaging), timing rationale, infrastructure requirements, and migration plan. Decision is revisited when file-based sync latency becomes unacceptable.

### Odoo Cloud Deployment Approach
Decision log documents Odoo deployment approach (cloud vs local), migration strategy, backup strategy, and rationale. Decision is revisited if requirements change.

### Secrets Management Strategy
Decision log documents secrets management approach, cloud vs local storage decisions, rotation policy, and rationale. Decision is revisited during security reviews.

### Monitoring/Alerting Tools
Decision log documents monitoring tool selection, alerting thresholds, escalation procedures, and rationale. Decision is revisited as operational needs evolve.

### Backup Storage Location
Decision log documents backup storage selection (Oracle Object Storage, AWS S3, etc.), retention policy, cost analysis, and rationale. Decision is revisited annually.

## Measuring Platinum Success

### Cloud Uptime: 99%+ Target
Cloud agent uptime measured as percentage of time cloud orchestrator is running and healthy. Target: 99%+ (7.2 hours downtime per month maximum). Measured via health checks and logged metrics.

### Sync Latency: <60 Seconds Target
Sync latency measured as time from cloud draft creation to local availability. Target: <60 seconds for 95th percentile. Measured via timestamp comparison in logs.

### Offline Draft Generation: 100% Success
Offline draft generation measured as percentage of drafts successfully created while local is offline. Target: 100% (no drafts lost). Measured via draft count comparison.

### Approval Workflow Maintained: 100%
Approval workflow measured as percentage of actions requiring approval that received approval before execution. Target: 100% (no unauthorized actions). Measured via audit trail analysis.

### Security Breaches: 0
Security breaches measured as count of unauthorized access, data exposure, or credential compromise. Target: 0. Measured via security monitoring and incident reports.

### Secrets Leaked: 0
Secrets leaked measured as count of secrets found in Git history, cloud logs, or unauthorized locations. Target: 0. Measured via automated scanning and security audits.

### Cost: ≤$50/month (Ideally $0)
Cost measured as monthly cloud provider spending. Target: ≤$50/month, ideally $0 on free tier. Measured via cloud provider billing reports.

### Human Satisfaction With Always-On Capability
Human satisfaction measured via subjective assessment of always-on value, missed opportunity reduction, and workflow improvement. Target: High satisfaction with measurable time savings and opportunity capture.

## Platinum Tier Boundaries

### In Scope for Platinum
Cloud VM deployment and configuration, cloud orchestrator implementation, vault sync mechanism (Git-based), work-zone specialization enforcement, cloud Odoo deployment, security isolation implementation, minimum demo scenario working, and documentation and runbooks.

### Deferred to Future Tiers
A2A messaging protocol (file-based is sufficient), multi-local agents (single local + cloud is enough), mobile app for approvals, advanced analytics dashboard, multi-region deployment, auto-scaling infrastructure, and Kubernetes orchestration.

### Success Criteria for Platinum Completion
Cloud agent runs 24/7 for 1 week, email drafted while local offline, approval processed when local online, email sent successfully, full audit trail exists, no security breaches, secrets never synced, Odoo accessible from both agents, and cost ≤$50/month (ideally $0 on free tier).

## Governance

**CRITICAL PREREQUISITE**: Platinum Tier implementation is BLOCKED until Gold Tier demonstrates 7 consecutive days of 95%+ uptime with stable orchestrator, accounting watcher, and Business Intelligence operations. This stability gate ensures we build Platinum on a solid foundation.

Gold Tier constitution supersedes all previous development practices and guides implementation decisions. Amendments require formal documentation of business justification and impact assessment. All implementation work must align with these principles and undergo compliance verification. Regular reviews ensure continued relevance as business requirements evolve.

**Version**: 3.0.0 | **Ratified**: 2026-02-25 | **Last Amended**: 2026-03-17
