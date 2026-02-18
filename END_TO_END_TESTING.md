# End-to-End Testing Guide

## Overview
This guide walks you through testing the complete Digital FTE Bronze Tier system from file detection to Claude processing.

---

## Phase 1: Watcher Testing (15 minutes)

### Step 1.1: Start the Watcher

**Action**: Double-click `start_watcher.bat`

**Expected Output**:
```
Starting filesystem watcher...
Monitoring: C:\Users\Noman Traders\DigitalFTE_Monitor
Vault: C:\Users\Noman Traders\AI_Employee_Vault
Initialized watcher for: C:\Users\Noman Traders\DigitalFTE_Monitor
Filesystem watcher started. Press Ctrl+C to stop.
```

**Verification**:
- [ ] Terminal window stays open
- [ ] No error messages appear
- [ ] Watcher shows "started" message

**Troubleshooting**:
- If "ModuleNotFoundError": Run `.venv\Scripts\activate` first
- If "Path does not exist": Check vault and monitor directories exist

---

### Step 1.2: Run Basic Watcher Test

**Action**: Open a second terminal and double-click `test_watcher.bat`

**Expected Output**:
```
Testing filesystem watcher in: C:\Users\Noman Traders\DigitalFTE_Monitor
Make sure the watcher is running in another terminal...
Press Enter when watcher is started:
[Press Enter]
Created test file: C:\Users\Noman Traders\DigitalFTE_Monitor\test_file_[timestamp].txt
Waiting 10 seconds for watcher to process...
SUCCESS: Found markdown file in Inbox: [filename].md
File watcher is working correctly!
```

**Verification**:
- [ ] Test file created in DigitalFTE_Monitor
- [ ] Watcher terminal shows "New file detected" message
- [ ] Markdown file appears in Inbox
- [ ] Test script reports SUCCESS

**Check in Obsidian**:
1. Open Obsidian
2. Navigate to Inbox folder
3. You should see a new file like `20260218_HHMMSS_filesystem_test_file_[timestamp].md`
4. Open the file - it should have YAML frontmatter and file preview

---

### Step 1.3: Test with Sample Files

**Action**: Double-click `create_samples.bat`

**Expected Output**:
```
Creating sample files in: C:\Users\Noman Traders\DigitalFTE_Monitor
✓ Created: sample_email.txt
✓ Created: meeting_notes.txt
✓ Created: invoice_2026.txt
✓ Created: newsletter.txt
✅ Created 4 sample files
```

**Verification**:
- [ ] 4 files created in DigitalFTE_Monitor
- [ ] Watcher detects all 4 files (check watcher terminal)
- [ ] 4 new markdown files appear in Inbox (check Obsidian)

**Check in Obsidian Inbox**:
- [ ] sample_email.md - Should show "from boss@company.com"
- [ ] meeting_notes.md - Should show action items
- [ ] invoice_2026.md - Should show invoice details
- [ ] newsletter.md - Should show FYI content

---

## Phase 2: Claude Integration Testing (30 minutes)

### Step 2.1: Navigate to Vault

**Action**: Open a new terminal and run:
```bash
cd "C:\Users\Noman Traders\AI_Employee_Vault"
```

**Verification**:
- [ ] Terminal shows vault path
- [ ] You're in the vault directory

---

### Step 2.2: Test Claude Reading Files

**Action**: Ask Claude:
```
Please list all files currently in the Inbox/ folder and provide a brief summary of each one.
```

**Expected Response**:
Claude should list files like:
- test_file.md (test file)
- sample_email.md (urgent email from boss)
- meeting_notes.md (meeting with action items)
- invoice_2026.md (invoice for payment)
- newsletter.md (FYI newsletter)

**Verification**:
- [ ] Claude can access Inbox folder
- [ ] Claude reads file contents
- [ ] Claude understands YAML frontmatter
- [ ] Claude provides accurate summaries

---

### Step 2.3: Test file_processor Skill

**Action**: Ask Claude:
```
Please use the file_processor skill to categorize each file in the Inbox. Based on the Company_Handbook.md rules, determine which folder each file should go to (Needs_Action, Done, or In_Progress).
```

**Expected Response**:
Claude should analyze each file and suggest:
- sample_email.md → Needs_Action (urgent, from VIP sender)
- meeting_notes.md → Needs_Action (has action items)
- invoice_2026.md → Needs_Action (financial document)
- newsletter.md → Done (FYI only)
- test_file.md → Done (test file)

**Verification**:
- [ ] Claude references file_processor skill
- [ ] Claude references Company_Handbook.md rules
- [ ] Claude provides reasoning for each categorization
- [ ] Categorizations make sense

---

### Step 2.4: Test Moving Files

**Action**: Ask Claude:
```
Please move the newsletter.md and test_file.md from Inbox/ to Done/ since they don't require action.
```

**Expected Response**:
Claude should move the files.

**Verification in Obsidian**:
- [ ] newsletter.md disappeared from Inbox
- [ ] test_file.md disappeared from Inbox
- [ ] Both files now appear in Done folder
- [ ] File contents are preserved

---

### Step 2.5: Test Dashboard Update

**Action**: Ask Claude:
```
Please use the dashboard_updater skill to refresh the statistics in Dashboard.md. Count the current files in each folder and update the table.
```

**Expected Response**:
Claude should update Dashboard.md with current counts.

**Verification in Obsidian**:
1. Open Dashboard.md
2. Check "Folder Statistics" table:
   - [ ] Inbox count is updated (should be 3 after moving 2 files)
   - [ ] Done count is updated (should be 2)
   - [ ] Last Updated timestamp is current
   - [ ] Table formatting is preserved

---

### Step 2.6: Test Log Writing

**Action**: Ask Claude:
```
Please use the log_writer skill to create a log entry documenting that you successfully processed the test files. Use level='info' and component='claude'.
```

**Expected Response**:
Claude should create a log file.

**Verification in Obsidian**:
1. Navigate to Logs/ folder
2. Look for a file like `20260218_watcher.log` or `20260218_claude.log`
3. Open the file
4. Check for:
   - [ ] Timestamp
   - [ ] Log level (INFO)
   - [ ] Component (claude)
   - [ ] Message about processing files

---

### Step 2.7: Test Plan Creation

**Action**: Ask Claude:
```
Please create a plan file in Plans/ that outlines the workflow for processing files from Inbox. Include steps for reading, categorizing using Company_Handbook rules, and routing to appropriate folders.
```

**Expected Response**:
Claude should create a markdown file in Plans/.

**Verification in Obsidian**:
1. Navigate to Plans/ folder
2. Look for a new file (e.g., "inbox_processing_workflow.md")
3. Open the file
4. Check for:
   - [ ] Clear structure with steps
   - [ ] References to Agent Skills
   - [ ] References to Company_Handbook.md
   - [ ] Logical workflow description

---

### Step 2.8: Test Needs_Action Processing

**Action**: Ask Claude:
```
Please read the test_action.md file in Needs_Action/ and complete the tasks listed in it. Update the file to mark the checklist items as completed.
```

**Expected Response**:
Claude should acknowledge the action item and complete the tasks.

**Verification in Obsidian**:
1. Open Needs_Action/test_action.md
2. Check if Claude:
   - [ ] Acknowledged the action item
   - [ ] Demonstrated understanding of skills system
   - [ ] Updated checklist items (changed [ ] to [x])
   - [ ] Possibly updated status in frontmatter

---

### Step 2.9: Test Skills Discovery

**Action**: Ask Claude:
```
What Agent Skills are available in the Skills/ folder? Please list them and explain what each one does and when to use it.
```

**Expected Response**:
Claude should list all 4 skills:
1. file_processor - For categorizing, summarizing, moving files
2. dashboard_updater - For updating system statistics
3. log_writer - For creating audit log entries
4. task_manager - For managing tasks and action items

**Verification**:
- [ ] Claude finds all 4 skill files
- [ ] Claude reads skill definitions
- [ ] Claude explains purpose of each skill
- [ ] Claude provides usage examples

---

## Phase 3: End-to-End Workflow (20 minutes)

### Step 3.1: Complete Workflow Test

**Prerequisites**:
- [ ] Watcher is running (start_watcher.bat)
- [ ] Obsidian is open with vault
- [ ] Terminal is in vault directory

**Action 1**: Create a new test file manually
```bash
# In DigitalFTE_Monitor, create a file named "urgent_task.txt" with content:
From: boss@company.com
Subject: URGENT: Client Meeting Tomorrow
Please prepare the presentation for tomorrow's client meeting.
Deadline: Tomorrow 9 AM
```

**Action 2**: Wait 5-10 seconds

**Action 3**: Check Obsidian Inbox
- [ ] New markdown file appears for urgent_task.txt

**Action 4**: Ask Claude:
```
Please process all new files in Inbox/. For each file:
1. Read and analyze the content
2. Apply Company_Handbook.md routing rules
3. Move to appropriate folder
4. Update Dashboard.md with new statistics
5. Create a log entry documenting the processing
```

**Expected Workflow**:
1. Claude reads files in Inbox
2. Claude applies routing rules
3. Claude moves files to correct folders
4. Claude updates Dashboard
5. Claude creates log entry

**Final Verification in Obsidian**:
- [ ] Inbox is empty or has only unprocessed files
- [ ] urgent_task.md is in Needs_Action (urgent + from boss)
- [ ] Dashboard shows updated counts
- [ ] Logs/ has new entry about processing
- [ ] All files are in correct folders based on rules

---

## Phase 4: Validation Checklist

### System Components
- [ ] Watcher starts without errors
- [ ] Watcher detects new files (.txt, .pdf, .docx, .xlsx, .csv)
- [ ] Watcher creates markdown files in Inbox
- [ ] Watcher logs events to Logs/ folder
- [ ] Watcher prevents duplicate processing

### Vault Structure
- [ ] All 8 folders visible in Obsidian
- [ ] Dashboard.md displays correctly
- [ ] Company_Handbook.md has routing rules
- [ ] README.md has documentation
- [ ] Skills/ has 4 skill definitions

### Claude Integration
- [ ] Claude can read files from all folders
- [ ] Claude can write/create files in folders
- [ ] Claude can move files between folders
- [ ] Claude can update Dashboard.md
- [ ] Claude can create log entries
- [ ] Claude can create plan files
- [ ] Claude discovers and uses Agent Skills
- [ ] Claude follows Company_Handbook rules

### End-to-End Workflow
- [ ] File dropped in monitor directory
- [ ] Watcher detects and processes file
- [ ] Markdown appears in Inbox
- [ ] Claude processes file correctly
- [ ] File moves to correct folder
- [ ] Dashboard updates automatically
- [ ] Log entry created
- [ ] No errors in any component

### Performance
- [ ] Watcher responds within 5 seconds
- [ ] Claude processes files efficiently
- [ ] Obsidian displays changes immediately
- [ ] No memory leaks or crashes

---

## Troubleshooting Common Issues

### Watcher Issues

**Problem**: Watcher doesn't detect files
- Check watcher is running (terminal should be open)
- Verify file extension is supported (.txt, .pdf, .docx, .xlsx, .csv)
- Check monitored directory path is correct
- Look for errors in watcher terminal

**Problem**: Files not appearing in Inbox
- Check vault path is correct
- Verify Inbox folder exists
- Check file permissions
- Look for errors in watcher logs

### Claude Issues

**Problem**: Claude can't find files
- Ensure you're in vault directory (`cd "C:\Users\Noman Traders\AI_Employee_Vault"`)
- Check file paths are correct
- Verify files exist in Obsidian

**Problem**: Claude doesn't use skills
- Verify Skills/ folder has all 4 .md files
- Check YAML frontmatter is properly formatted
- Ask Claude to list available skills first

**Problem**: Dashboard not updating
- Check Dashboard.md file permissions
- Verify Claude has write access to vault
- Try asking Claude to read Dashboard first

### Obsidian Issues

**Problem**: Changes not appearing
- Refresh Obsidian (Ctrl+R)
- Close and reopen the file
- Check file explorer is showing correct folder

**Problem**: Files not syncing
- Obsidian doesn't auto-refresh by default
- Manually refresh or switch folders to see changes

---

## Success Criteria

Your Bronze Tier system is fully functional when:

✅ **Watcher**: Detects files and creates markdown in Inbox
✅ **Claude**: Reads, processes, and moves files correctly
✅ **Skills**: Claude uses all 4 Agent Skills appropriately
✅ **Rules**: Files route correctly based on Company_Handbook
✅ **Dashboard**: Updates with current statistics
✅ **Logs**: Audit trail is maintained
✅ **Obsidian**: All changes visible and organized
✅ **Workflow**: Complete end-to-end process works smoothly

---

## Next Steps After Testing

Once all tests pass:

1. **Customize Company_Handbook.md**
   - Add your actual VIP senders
   - Define your routing rules
   - Set priority levels

2. **Configure for Real Use**
   - Point WATCH_DIRECTORY to your actual folder (Downloads, Desktop, etc.)
   - Set up any additional file types
   - Adjust check intervals

3. **Create Your Workflows**
   - Define how you want Claude to process different file types
   - Create additional Agent Skills if needed
   - Set up automation schedules

4. **Monitor and Improve**
   - Review logs regularly
   - Adjust routing rules based on experience
   - Add new skills as needed

---

## Support

If you encounter issues:
1. Check watcher terminal for error messages
2. Review Logs/ folder for system logs
3. Verify all paths in configuration
4. Ensure all dependencies are installed
5. Check Obsidian vault is properly opened

The system is now ready for production use! 🎉
