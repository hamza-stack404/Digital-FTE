# Claude Integration Test Plan

## Test 1: Read Files from Inbox

**Objective**: Verify Claude can read and understand files in the Inbox

**Steps**:
1. Navigate to vault: `cd "C:\Users\Noman Traders\AI_Employee_Vault"`
2. Ask Claude: "Please list all files in the Inbox/ folder and summarize their contents"
3. Expected: Claude should list files and provide brief summaries

**Success Criteria**:
- ✓ Claude can access Inbox folder
- ✓ Claude can read markdown files
- ✓ Claude understands YAML frontmatter

---

## Test 2: Use file_processor Skill

**Objective**: Verify Claude can use the file_processor skill to categorize files

**Steps**:
1. Ask Claude: "Please use the file_processor skill to categorize the test_file.md in Inbox/. Based on its content, determine if it should go to Needs_Action, Done, or In_Progress"
2. Expected: Claude should analyze the file and suggest appropriate categorization

**Success Criteria**:
- ✓ Claude references the file_processor skill
- ✓ Claude provides reasoning for categorization
- ✓ Claude suggests appropriate destination folder

---

## Test 3: Move File Between Folders

**Objective**: Verify Claude can move files between vault folders

**Steps**:
1. Ask Claude: "Please move the test_file.md from Inbox/ to Done/ since it's just a test file"
2. Expected: Claude should move the file
3. Verify in Obsidian that the file moved

**Success Criteria**:
- ✓ File disappears from Inbox
- ✓ File appears in Done
- ✓ File content is preserved

---

## Test 4: Update Dashboard

**Objective**: Verify Claude can update Dashboard.md with current statistics

**Steps**:
1. Ask Claude: "Please use the dashboard_updater skill to refresh the folder statistics in Dashboard.md. Count the files in each folder and update the table"
2. Expected: Claude should update the dashboard with current counts
3. Check Dashboard.md in Obsidian

**Success Criteria**:
- ✓ Dashboard shows updated counts
- ✓ Last Updated timestamp is current
- ✓ Table formatting is preserved

---

## Test 5: Write to Logs

**Objective**: Verify Claude can write log entries

**Steps**:
1. Ask Claude: "Please use the log_writer skill to create a log entry documenting that you successfully processed the test files. Use level='info' and component='claude'"
2. Expected: Claude should create a log file in Logs/
3. Check Logs/ folder in Obsidian

**Success Criteria**:
- ✓ Log file created with today's date
- ✓ Log entry has proper format
- ✓ Log includes timestamp and message

---

## Test 6: Create Plan File

**Objective**: Verify Claude can create structured files in Plans/

**Steps**:
1. Ask Claude: "Please create a plan file in Plans/ that outlines how to process files from the Inbox. Include steps for reading, categorizing, and routing files"
2. Expected: Claude should create a markdown file in Plans/
3. Check Plans/ folder in Obsidian

**Success Criteria**:
- ✓ Plan file created with descriptive name
- ✓ Plan has clear structure and steps
- ✓ Plan references the Agent Skills

---

## Test 7: Process Needs_Action Item

**Objective**: Verify Claude can read and respond to action items

**Steps**:
1. Ask Claude: "Please read the test_action.md file in Needs_Action/ and complete the tasks listed in it"
2. Expected: Claude should acknowledge the action item and complete the checklist
3. Check if Claude updates the file status

**Success Criteria**:
- ✓ Claude reads and understands the action item
- ✓ Claude demonstrates understanding of skills system
- ✓ Claude can update file metadata

---

## Test 8: Discover and Reference Skills

**Objective**: Verify Claude can discover available skills

**Steps**:
1. Ask Claude: "What Agent Skills are available in the Skills/ folder? Please list them and explain what each one does"
2. Expected: Claude should list all 4 skills with descriptions

**Success Criteria**:
- ✓ Claude finds all 4 skill files
- ✓ Claude reads and understands skill definitions
- ✓ Claude can explain when to use each skill

---

## Test 9: End-to-End Workflow

**Objective**: Complete workflow from file detection to processing

**Steps**:
1. Ensure watcher is running
2. Drop a sample file in DigitalFTE_Monitor
3. Wait for markdown file to appear in Inbox
4. Ask Claude: "Please process all new files in Inbox/. For each file, categorize it, move it to the appropriate folder, and update the Dashboard"
5. Verify in Obsidian

**Success Criteria**:
- ✓ Watcher detects file and creates markdown
- ✓ Claude processes the file
- ✓ File moves to correct folder
- ✓ Dashboard updates with new statistics
- ✓ Log entry created

---

## Test 10: Company Handbook Rules

**Objective**: Verify Claude follows routing rules from Company_Handbook.md

**Steps**:
1. Create a sample file with "urgent" keyword
2. Ask Claude: "Please process this file according to the rules in Company_Handbook.md"
3. Expected: Claude should route to Needs_Action based on "urgent" keyword

**Success Criteria**:
- ✓ Claude reads Company_Handbook.md
- ✓ Claude applies routing rules correctly
- ✓ File goes to Needs_Action folder

---

## Summary Checklist

After completing all tests, verify:
- [ ] Claude can read files from all vault folders
- [ ] Claude can write/create files in vault folders
- [ ] Claude can move files between folders
- [ ] Claude can use all 4 Agent Skills
- [ ] Claude follows Company Handbook rules
- [ ] Dashboard updates correctly
- [ ] Logs are created properly
- [ ] End-to-end workflow works smoothly
- [ ] Obsidian displays all changes correctly
- [ ] No errors in watcher logs
