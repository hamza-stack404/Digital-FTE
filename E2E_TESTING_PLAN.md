# End-to-End Testing Plan: Silver Tier

**Date**: 2026-02-20
**Purpose**: Validate complete workflow from file detection to execution
**Duration**: ~1 hour

---

## Test Scenario

**Workflow**: File → Filesystem Watcher → Inbox → Needs_Action → Approval → Execution → Done

**Components Tested**:
1. Filesystem watcher (Bronze Tier)
2. Orchestrator monitoring
3. Dashboard updates
4. Task summary generation
5. Approval workflow
6. Email execution
7. File movement through folders

---

## Test Cases

### TEST-E2E-1: Complete Email Workflow
**Objective**: Test full workflow from file creation to email execution

**Steps**:
1. Create test file in monitored directory (~/DigitalFTE_Monitor/)
2. Wait for filesystem watcher to detect and create markdown in Inbox/
3. Manually move to Needs_Action/ (simulating Claude processing)
4. Verify CLAUDE_TASKS_PENDING.md is generated
5. Create approval request in Pending_Approval/
6. Wait for orchestrator to check (not expired)
7. Manually move to Approved/
8. Wait for orchestrator to execute email action
9. Verify file moved to Done/
10. Verify email audit log updated
11. Verify dashboard shows updated counts

**Expected Results**:
- ✅ File detected by watcher within 30 seconds
- ✅ Markdown created in Inbox/ with proper frontmatter
- ✅ Task summary generated when file in Needs_Action/
- ✅ Approval not expired during test
- ✅ Email executed (dry-run mode)
- ✅ File moved to Done/
- ✅ Audit log contains entry
- ✅ Dashboard shows correct counts

**Pass Criteria**: All steps complete without errors

---

### TEST-E2E-2: Approval Expiry Workflow
**Objective**: Test approval expiry detection and handling

**Steps**:
1. Create approval request with past expiry date
2. Place in Pending_Approval/
3. Wait for orchestrator check cycle
4. Verify file moved to Rejected/Expired/
5. Verify dashboard shows updated counts

**Expected Results**:
- ✅ Expired approval detected within 60 seconds
- ✅ File moved to Rejected/Expired/
- ✅ Dashboard updated

**Pass Criteria**: Expired approval moved correctly

---

### TEST-E2E-3: Dashboard Updates
**Objective**: Test dashboard updates throughout workflow

**Steps**:
1. Note initial dashboard state
2. Add files to various folders
3. Wait for dashboard update (5 minutes or force update)
4. Verify counts are accurate
5. Verify watcher status is correct

**Expected Results**:
- ✅ Dashboard shows accurate folder counts
- ✅ Dashboard shows watcher status
- ✅ Dashboard updates periodically

**Pass Criteria**: Dashboard reflects actual system state

---

### TEST-E2E-4: Task Summary Generation
**Objective**: Test task summary creation and deletion

**Steps**:
1. Ensure Needs_Action/ is empty
2. Verify CLAUDE_TASKS_PENDING.md does not exist
3. Add file to Needs_Action/
4. Wait for orchestrator check
5. Verify CLAUDE_TASKS_PENDING.md created
6. Remove file from Needs_Action/
7. Wait for orchestrator check
8. Verify CLAUDE_TASKS_PENDING.md deleted

**Expected Results**:
- ✅ Summary created when files exist
- ✅ Summary deleted when folder empty
- ✅ Summary contains correct file list

**Pass Criteria**: Summary lifecycle works correctly

---

### TEST-E2E-5: Orchestrator Stability
**Objective**: Test orchestrator runs continuously without errors

**Steps**:
1. Start orchestrator
2. Let run for 5+ check cycles (5+ minutes)
3. Monitor logs for errors
4. Verify all checks execute
5. Verify no crashes or hangs

**Expected Results**:
- ✅ Orchestrator runs continuously
- ✅ All checks execute on schedule
- ✅ No errors or crashes
- ✅ Logs show normal operation

**Pass Criteria**: Orchestrator stable for 5+ minutes

---

## Test Execution Order

1. **TEST-E2E-5**: Start orchestrator (runs in background during other tests)
2. **TEST-E2E-4**: Test task summary (quick, 2 minutes)
3. **TEST-E2E-2**: Test approval expiry (quick, 2 minutes)
4. **TEST-E2E-3**: Test dashboard updates (5 minutes)
5. **TEST-E2E-1**: Test complete email workflow (10 minutes)
6. **TEST-E2E-5**: Verify orchestrator stability (check logs)

**Total Time**: ~20 minutes

---

## Success Criteria

**All tests must pass**:
- ✅ Complete workflow works end-to-end
- ✅ Approval expiry detection works
- ✅ Dashboard updates correctly
- ✅ Task summaries generate/delete correctly
- ✅ Orchestrator runs stably

**If any test fails**:
- Document the failure
- Fix the issue
- Re-run the test
- Update completion report

---

## Test Environment

**System**: Windows 10
**Python**: 3.14
**Orchestrator**: v2.0.0
**Vault**: ~/AI_Employee_Vault
**Monitor**: ~/DigitalFTE_Monitor

**Configuration**:
- Email dry-run: true
- Check interval: 60 seconds
- Dashboard update: 300 seconds (5 minutes)

---

## Post-Test Actions

1. Clean up test files
2. Document results
3. Create test report
4. Commit test documentation
5. Decide on next stage

---

**Test Execution Begins**: 2026-02-20 19:55:00
