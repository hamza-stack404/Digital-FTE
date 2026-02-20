# Silver Tier Testing Plan: Stages 1-4 Validation

**Date**: 2026-02-20
**Purpose**: Validate Stages 1-4 implementation before continuing to Stage 5
**Approach**: Incremental testing from simplest to most complex

---

## Testing Philosophy

**Start Simple**: Test Bronze tier components first, then add Silver complexity
**Incremental**: Test one component at a time
**Document**: Record results for each test
**Fix Before Proceeding**: Don't move forward if tests fail

---

## Test Suite

### Phase 1: Infrastructure Validation (5 minutes)

**Objective**: Verify all folders, configs, and dependencies are in place

#### TEST-1.1: Vault Structure
```bash
# Check all Silver Tier folders exist
ls -la ~/AI_Employee_Vault/

# Expected folders:
# - Pending_Approval/
# - Approved/
# - Rejected/
# - Rejected/Expired/
# - watchers/
# - scheduled/
```

**Pass Criteria**: All folders exist

#### TEST-1.2: Configuration Files
```bash
# Check config files exist
ls -la ~/AI_Employee_Vault/Config/

# Expected files:
# - orchestrator_config.yaml
# - approval_thresholds.yaml
# - watcher_state.json (Bronze)
```

**Pass Criteria**: All config files exist and are readable

#### TEST-1.3: Dependencies
```bash
# Check Python packages
python -c "import playwright; print('Playwright:', playwright.__version__)"
python -c "import bs4; print('BeautifulSoup4: OK')"
python -c "import schedule; print('Schedule: OK')"
python -c "import psutil; print('Psutil: OK')"
```

**Pass Criteria**: All imports succeed

#### TEST-1.4: Session Directories
```bash
# Check session directories exist (outside vault)
ls -la ~ | grep session

# Expected:
# - whatsapp_session/
# - linkedin_session/
```

**Pass Criteria**: Both directories exist

---

### Phase 2: Bronze Tier Verification (10 minutes)

**Objective**: Ensure Bronze tier still works (no regressions)

#### TEST-2.1: Filesystem Watcher (Standalone)
```bash
# Start Bronze filesystem watcher
cd ~/AI_Employee_Vault/watchers
python filesystem_watcher.py

# In another terminal:
# Create a test file in monitored directory
echo "Test content" > ~/DigitalFTE_Monitor/test.txt

# Wait 30 seconds

# Check Inbox for new markdown file
ls -la ~/AI_Employee_Vault/Inbox/
```

**Pass Criteria**:
- Watcher starts without errors
- Detects new file within 30 seconds
- Creates markdown file in Inbox/
- Markdown file has proper YAML frontmatter
- Watcher logs activity

**Stop watcher**: Press Ctrl+C

#### TEST-2.2: Agent Skills
```bash
# Verify all Agent Skills exist
ls -la ~/AI_Employee_Vault/Skills/

# Expected (9 total):
# Bronze (5): file_processor, dashboard_updater, log_writer, task_manager, README
# Silver (4): approval_request_generator, linkedin_content_generator, email_composer, multi_channel_triager
```

**Pass Criteria**: All 9 skill files exist

---

### Phase 3: Orchestrator Basic Testing (15 minutes)

**Objective**: Test orchestrator with single watcher (filesystem)

#### TEST-3.1: Orchestrator Configuration
```bash
# Verify orchestrator can load config
cd "/c/Users/Noman Traders/OneDrive/Desktop/Digital FTE"
python -c "
import yaml
from pathlib import Path
config_file = Path.home() / 'AI_Employee_Vault' / 'Config' / 'orchestrator_config.yaml'
with open(config_file) as f:
    config = yaml.safe_load(f)
print('Config loaded successfully')
print(f\"Watchers: {list(config['watchers'].keys())}\")
"
```

**Pass Criteria**: Config loads without errors, shows 3 watchers

#### TEST-3.2: Orchestrator Startup (Filesystem Only)
```bash
# Temporarily disable WhatsApp and LinkedIn watchers
# Edit ~/AI_Employee_Vault/Config/orchestrator_config.yaml
# Set whatsapp.enabled: false
# Set linkedin.enabled: false

# Start orchestrator
python scripts/orchestrator.py

# Expected output:
# - "Silver Tier Orchestrator v2.0.0"
# - "Initialized 3 watcher(s)"
# - "Starting watchers..."
# - "Watcher filesystem started (PID: XXXX)"
# - "Watcher whatsapp: disabled"
# - "Watcher linkedin: disabled"
# - "Orchestrator started successfully"
```

**Pass Criteria**:
- Orchestrator starts without errors
- Filesystem watcher starts
- WhatsApp and LinkedIn show as disabled
- Main loop begins

**Keep orchestrator running for next tests**

#### TEST-3.3: Watcher Health Monitoring
```bash
# In another terminal, find filesystem watcher PID
ps aux | grep filesystem_watcher

# Kill the watcher process
kill <PID>

# Wait 60 seconds (orchestrator check interval)

# Check orchestrator logs
tail -f ~/AI_Employee_Vault/Logs/orchestrator.log

# Expected:
# - "Watcher filesystem is not running"
# - "Attempting to restart watcher: filesystem"
# - Wait 30 seconds
# - "Watcher filesystem restarted successfully"
```

**Pass Criteria**:
- Orchestrator detects watcher failure within 60 seconds
- Waits 30 seconds before restart
- Successfully restarts watcher
- Logs restart event

#### TEST-3.4: Max Restart Limit
```bash
# Kill filesystem watcher 3 times in a row
# (Wait for restart between each kill)

# After 3rd kill, check logs

# Expected:
# - First 2 kills: Watcher restarts
# - Third kill: "Watcher filesystem exceeded max restarts (3)"
# - Watcher NOT restarted
```

**Pass Criteria**:
- First 2 restarts succeed
- Third restart blocked
- Error logged

#### TEST-3.5: Graceful Shutdown
```bash
# Press Ctrl+C in orchestrator terminal

# Expected:
# - "Shutting down orchestrator..."
# - "Stopping all watchers..."
# - "Watcher filesystem stopped"
# - "Orchestrator shutdown complete"
# - Process exits cleanly
```

**Pass Criteria**:
- Orchestrator catches Ctrl+C
- Stops all watchers gracefully
- Exits cleanly

---

### Phase 4: Approval Workflow Testing (10 minutes)

**Objective**: Test approval expiry checking

#### TEST-4.1: Create Test Approval (Expired)
```bash
# Create a test approval file with past expiry
cat > ~/AI_Employee_Vault/Pending_Approval/TEST_EXPIRED.md << 'EOF'
---
type: test
action: test_action
created: 2026-02-20T10:00:00Z
expires: 2026-02-19T10:00:00Z
priority: low
risk_level: low
---

# Test Approval (Expired)

This is a test approval that should be automatically expired.
EOF

# Verify file created
ls -la ~/AI_Employee_Vault/Pending_Approval/
```

#### TEST-4.2: Start Orchestrator and Check Expiry
```bash
# Start orchestrator (with all watchers disabled for simplicity)
python scripts/orchestrator.py

# Wait 60 seconds (check interval)

# Check if file moved to Expired
ls -la ~/AI_Employee_Vault/Rejected/Expired/

# Check orchestrator logs
tail ~/AI_Employee_Vault/Logs/orchestrator.log
```

**Pass Criteria**:
- Orchestrator detects expired approval
- Moves file to Rejected/Expired/
- Logs: "Approval expired: TEST_EXPIRED.md"

#### TEST-4.3: Create Test Approval (Valid)
```bash
# Create approval with future expiry
cat > ~/AI_Employee_Vault/Pending_Approval/TEST_VALID.md << 'EOF'
---
type: test
action: test_action
created: 2026-02-20T10:00:00Z
expires: 2026-02-21T10:00:00Z
priority: low
risk_level: low
---

# Test Approval (Valid)

This approval should NOT expire.
EOF

# Wait 60 seconds

# Verify file still in Pending_Approval
ls -la ~/AI_Employee_Vault/Pending_Approval/
```

**Pass Criteria**:
- File remains in Pending_Approval/
- Not moved to Expired/

**Cleanup**: Stop orchestrator, delete test files

---

### Phase 5: Logging Verification (5 minutes)

**Objective**: Verify all logging is working

#### TEST-5.1: Check Log Files
```bash
# Check orchestrator log exists and has content
ls -lh ~/AI_Employee_Vault/Logs/orchestrator.log
tail -20 ~/AI_Employee_Vault/Logs/orchestrator.log

# Check watcher restarts log
ls -lh ~/AI_Employee_Vault/Logs/watcher_restarts.log
cat ~/AI_Employee_Vault/Logs/watcher_restarts.log

# Check filesystem watcher log
ls -lh ~/AI_Employee_Vault/Logs/*_watcher.log
```

**Pass Criteria**:
- All log files exist
- Logs contain timestamped entries
- Logs are readable and formatted correctly

---

## Test Results Template

```markdown
# Test Results: Silver Tier Stages 1-4

**Date**: YYYY-MM-DD
**Tester**: [Your Name]

## Phase 1: Infrastructure Validation
- [ ] TEST-1.1: Vault Structure - PASS/FAIL
- [ ] TEST-1.2: Configuration Files - PASS/FAIL
- [ ] TEST-1.3: Dependencies - PASS/FAIL
- [ ] TEST-1.4: Session Directories - PASS/FAIL

## Phase 2: Bronze Tier Verification
- [ ] TEST-2.1: Filesystem Watcher - PASS/FAIL
- [ ] TEST-2.2: Agent Skills - PASS/FAIL

## Phase 3: Orchestrator Basic Testing
- [ ] TEST-3.1: Configuration Loading - PASS/FAIL
- [ ] TEST-3.2: Orchestrator Startup - PASS/FAIL
- [ ] TEST-3.3: Health Monitoring - PASS/FAIL
- [ ] TEST-3.4: Max Restart Limit - PASS/FAIL
- [ ] TEST-3.5: Graceful Shutdown - PASS/FAIL

## Phase 4: Approval Workflow Testing
- [ ] TEST-4.1: Create Test Approval - PASS/FAIL
- [ ] TEST-4.2: Expiry Detection - PASS/FAIL
- [ ] TEST-4.3: Valid Approval - PASS/FAIL

## Phase 5: Logging Verification
- [ ] TEST-5.1: Log Files - PASS/FAIL

## Issues Found
[List any issues discovered during testing]

## Overall Status
- [ ] All tests passed - Ready for Stage 5
- [ ] Some tests failed - Fixes needed
```

---

## Next Steps After Testing

### If All Tests Pass ✅
1. Document test results
2. Commit any fixes made during testing
3. Proceed to Stage 5: MCP Server Integration

### If Tests Fail ❌
1. Document failures
2. Analyze root causes
3. Fix issues
4. Re-run failed tests
5. Only proceed when all tests pass

---

## Optional: WhatsApp/LinkedIn Watcher Testing

**Only attempt if**:
- All Phase 1-5 tests pass
- You're ready to scan QR codes / login
- You have time for interactive testing

**WhatsApp Testing**:
1. Run whatsapp_session_setup.py
2. Scan QR code
3. Start whatsapp_watcher.py
4. Send test message with keyword
5. Verify markdown file created

**LinkedIn Testing**:
1. Run linkedin_session_setup.py
2. Login with credentials (handle 2FA)
3. Start linkedin_watcher.py
4. Wait 10-15 minutes
5. Check for activity detection

---

**Estimated Total Time**: 45-60 minutes for Phases 1-5
**Recommended**: Complete Phases 1-5 first, then decide on optional testing
