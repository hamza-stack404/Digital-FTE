# Bronze Tier Quick Start Guide

**Feature**: Bronze Tier Foundation
**Date**: 2026-02-16
**Estimated Total Time**: 8-12 hours

## Overview

This guide provides step-by-step instructions for building Bronze Tier from scratch. Follow each stage in order, verifying completion before moving to the next stage.

**What You'll Build**:
- Obsidian vault with 8 folders
- One watcher script (Gmail OR Filesystem)
- Four Agent Skills
- Claude Code integration
- Complete audit logging system

**Prerequisites**:
- Windows 10/11 with administrator access
- Basic command-line familiarity
- Internet connection for downloads and API access

---

## Stage 1: Foundation Setup

**Purpose**: Install all required software and initialize project structure.

**Time Estimate**: 1-2 hours

### Prerequisites
- Administrator access to Windows
- Internet connection

### Deliverables
- Python 3.10+ installed with uv
- Obsidian installed
- Git repository initialized
- Project directory structure created

### Step-by-Step Instructions

#### 1.1 Install Python 3.13

1. Download Python 3.13 from https://www.python.org/downloads/
2. Run installer with these options:
   - ✅ Add Python to PATH
   - ✅ Install for all users
   - Choose "Customize installation"
   - ✅ pip
   - ✅ py launcher
   - Install location: `C:\Python313`
3. Verify installation:
   ```bash
   python --version
   # Should output: Python 3.13.x
   ```

#### 1.2 Install uv (Python Package Manager)

1. Open PowerShell as Administrator
2. Install uv:
   ```powershell
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
3. Restart PowerShell
4. Verify installation:
   ```bash
   uv --version
   # Should output: uv x.x.x
   ```

#### 1.3 Install Obsidian

1. Download Obsidian from https://obsidian.md/download
2. Run installer (default options)
3. Launch Obsidian (don't create vault yet)
4. Close Obsidian

#### 1.4 Install Git

1. Download Git from https://git-scm.com/download/win
2. Run installer with default options
3. Verify installation:
   ```bash
   git --version
   # Should output: git version x.x.x
   ```

#### 1.5 Create Project Directory

1. Open PowerShell
2. Create project root:
   ```bash
   cd ~/Desktop
   mkdir "Digital FTE"
   cd "Digital FTE"
   ```
3. Initialize Git repository:
   ```bash
   git init
   git config user.name "Your Name"
   git config user.email "your.email@example.com"
   ```

#### 1.6 Create Initial .gitignore

1. Create `.gitignore` file:
   ```bash
   @"
   # Python
   __pycache__/
   *.py[cod]
   *$py.class
   .Python
   venv/
   .venv/

   # Environment variables
   .env
   .env.local

   # Obsidian vault data (not versioned)
   AI_Employee_Vault/Config/.env
   AI_Employee_Vault/Logs/
   AI_Employee_Vault/Done/
   AI_Employee_Vault/.obsidian/

   # IDE
   .vscode/
   .idea/

   # OS
   .DS_Store
   Thumbs.db
   "@ | Out-File -FilePath .gitignore -Encoding utf8
   ```

#### 1.7 Create Project Structure

1. Create directories:
   ```bash
   mkdir scripts
   mkdir scripts/watchers
   mkdir scripts/watchers/common
   mkdir scripts/setup
   mkdir scripts/tests
   mkdir scripts/tests/fixtures
   ```

#### 1.8 Create requirements.txt

1. Create `requirements.txt`:
   ```bash
   @"
   # Core dependencies
   python-dotenv==1.0.0
   pyyaml==6.0.1

   # Watcher dependencies (install based on choice)
   watchdog==3.0.0  # For filesystem watcher
   google-api-python-client==2.108.0  # For Gmail watcher
   google-auth-oauthlib==1.2.0  # For Gmail watcher

   # Testing
   pytest==7.4.3
   pytest-cov==4.1.0
   "@ | Out-File -FilePath requirements.txt -Encoding utf8
   ```

#### 1.9 Create Virtual Environment

1. Create and activate virtual environment:
   ```bash
   uv venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   uv pip install -r requirements.txt
   ```

### Verification Steps

1. Check Python version:
   ```bash
   python --version
   # Expected: Python 3.13.x
   ```

2. Check uv installation:
   ```bash
   uv --version
   # Expected: uv x.x.x
   ```

3. Check Git repository:
   ```bash
   git status
   # Expected: On branch master, nothing to commit
   ```

4. Check virtual environment:
   ```bash
   python -c "import sys; print(sys.prefix)"
   # Expected: Path should contain .venv
   ```

5. Check installed packages:
   ```bash
   uv pip list
   # Expected: List should include python-dotenv, pyyaml, watchdog, pytest
   ```

### Common Issues and Solutions

**Issue**: Python not found in PATH
- **Solution**: Reinstall Python with "Add to PATH" option checked

**Issue**: uv command not recognized
- **Solution**: Restart PowerShell after installation

**Issue**: Permission denied when creating directories
- **Solution**: Run PowerShell as Administrator

**Issue**: Git not configured
- **Solution**: Run `git config --global user.name "Your Name"` and `git config --global user.email "your@email.com"`

### Risk Assessment

**Risk**: Python version incompatibility
- **Mitigation**: Use Python 3.10+ (3.13 recommended)
- **Rollback**: Uninstall and reinstall correct version

**Risk**: Virtual environment conflicts
- **Mitigation**: Always activate venv before installing packages
- **Rollback**: Delete .venv folder and recreate

---

## Stage 2: Obsidian Vault Infrastructure

**Purpose**: Create the Obsidian vault with proper folder structure and permissions.

**Time Estimate**: 30 minutes - 1 hour

### Prerequisites
- Stage 1 complete
- Obsidian installed

### Deliverables
- Vault directory at `~/AI_Employee_Vault/`
- 8 folders created with proper permissions
- Vault initialized in Obsidian

### Step-by-Step Instructions

#### 2.1 Create Vault Setup Script

1. Create `scripts/setup/create_vault.py`:
   ```python
   """
   Vault Setup Script
   Creates Obsidian vault structure with proper folders and permissions.
   """
   import os
   from pathlib import Path
   import subprocess

   def create_vault_structure():
       """Create vault directory and all required folders."""
       # Determine vault path (user's home directory)
       home = Path.home()
       vault_path = home / "AI_Employee_Vault"

       # Create vault root
       vault_path.mkdir(exist_ok=True)
       print(f"✓ Created vault at: {vault_path}")

       # Define folder structure
       folders = [
           "Inbox",
           "Needs_Action",
           "In_Progress",
           "Done",
           "Plans",
           "Logs",
           "Skills",
           "Config"
       ]

       # Create each folder
       for folder in folders:
           folder_path = vault_path / folder
           folder_path.mkdir(exist_ok=True)
           print(f"✓ Created folder: {folder}")

       return vault_path

   def set_permissions(vault_path):
       """Set user-only permissions on Windows."""
       try:
           # Use icacls to set permissions (Windows)
           username = os.environ.get('USERNAME')
           cmd = [
               'icacls',
               str(vault_path),
               '/inheritance:r',
               f'/grant:r {username}:(OI)(CI)F'
           ]
           subprocess.run(cmd, check=True, capture_output=True)
           print(f"✓ Set permissions: User-only access")
       except Exception as e:
           print(f"⚠ Warning: Could not set permissions: {e}")
           print("  Please manually set folder permissions to user-only")

   def create_gitignore(vault_path):
       """Create .gitignore in vault (vault itself is not versioned)."""
       gitignore_content = """# Obsidian
   .obsidian/
   .trash/

   # Secrets
   Config/.env
   Config/*.json

   # Logs (too large to version)
   Logs/

   # Archives (too large to version)
   Done/archive_*/
   """
       gitignore_path = vault_path / ".gitignore"
       gitignore_path.write_text(gitignore_content)
       print("✓ Created .gitignore")

   if __name__ == "__main__":
       print("Creating Obsidian vault structure...")
       vault_path = create_vault_structure()
       set_permissions(vault_path)
       create_gitignore(vault_path)
       print(f"\n✅ Vault setup complete at: {vault_path}")
       print("\nNext steps:")
       print("1. Open Obsidian")
       print("2. Click 'Open folder as vault'")
       print(f"3. Select: {vault_path}")
   ```

#### 2.2 Run Vault Setup Script

1. Activate virtual environment (if not already active):
   ```bash
   .venv\Scripts\activate
   ```

2. Run setup script:
   ```bash
   python scripts/setup/create_vault.py
   ```

3. Verify output shows all folders created

#### 2.3 Initialize Vault in Obsidian

1. Launch Obsidian
2. Click "Open folder as vault"
3. Navigate to `C:\Users\YourUsername\AI_Employee_Vault`
4. Click "Select Folder"
5. Obsidian opens with empty vault

#### 2.4 Verify Folder Structure

1. In Obsidian, verify folders appear in sidebar:
   - Inbox
   - Needs_Action
   - In_Progress
   - Done
   - Plans
   - Logs
   - Skills
   - Config

### Verification Steps

1. Check vault directory exists:
   ```bash
   ls ~/AI_Employee_Vault
   # Expected: List of 8 folders
   ```

2. Check permissions (PowerShell):
   ```powershell
   icacls "$env:USERPROFILE\AI_Employee_Vault"
   # Expected: Only your username should have Full Control
   ```

3. Check Obsidian vault:
   - Open Obsidian
   - Verify all 8 folders visible in sidebar
   - Try creating a test note in Inbox folder
   - Delete test note

### Common Issues and Solutions

**Issue**: Permission denied when creating folders
- **Solution**: Run PowerShell as Administrator

**Issue**: Obsidian doesn't show folders
- **Solution**: Close and reopen Obsidian, or click "Refresh" in file explorer

**Issue**: icacls command fails
- **Solution**: Manually set permissions via Windows Explorer (Right-click folder → Properties → Security)

### Risk Assessment

**Risk**: Incorrect permissions allow other users to access vault
- **Mitigation**: Verify permissions with icacls command
- **Rollback**: Delete vault and recreate with correct permissions

**Risk**: Vault created in wrong location
- **Mitigation**: Double-check path before running script
- **Rollback**: Delete vault folder and recreate in correct location

---

## Stage 3: Core Templates Creation

**Purpose**: Create Dashboard, Company Handbook, and README templates.

**Time Estimate**: 1 hour

### Prerequisites
- Stage 2 complete
- Vault initialized in Obsidian

### Deliverables
- Dashboard.md with live statistics
- Company_Handbook.md with example rules
- README.md with setup instructions

### Step-by-Step Instructions

#### 3.1 Create Dashboard.md

1. In Obsidian, create new note in vault root: `Dashboard.md`
2. Add content:
   ```markdown
   ---
   created-at: "2026-02-16T12:00:00Z"
   updated-at: "2026-02-16T12:00:00Z"
   ---

   # Digital FTE Dashboard

   **Last Updated**: 2026-02-16 12:00:00 UTC

   ## System Status

   | Component | Status | Last Event |
   |-----------|--------|------------|
   | Watcher | 🔴 Not Running | Never |
   | Claude | ⚪ Idle | Never |
   | Vault | 🟢 Ready | 2026-02-16 12:00:00 |

   ## Folder Statistics

   | Folder | Count | Last Modified |
   |--------|-------|---------------|
   | 📥 Inbox | 0 | Never |
   | ⚠️ Needs Action | 0 | Never |
   | 🔄 In Progress | 0 | Never |
   | ✅ Done | 0 | Never |

   ## Recent Activity

   *No activity yet. Start a watcher to begin monitoring.*

   ## Errors (Last 24h)

   **Count**: 0

   *No errors recorded.*

   ## Quick Actions

   - [[Inbox/]] - View incoming items
   - [[Needs_Action/]] - Review pending actions
   - [[Logs/]] - Check system logs
   - [[Company_Handbook]] - Update rules

   ## Notes

   *Add your notes here. This section is human-editable and won't be overwritten by automation.*
   ```

#### 3.2 Create Company_Handbook.md

1. Create new note in vault root: `Company_Handbook.md`
2. Add content:
   ```markdown
   # Company Handbook

   **Purpose**: Define rules and preferences for how the Digital FTE should operate.

   ## VIP Senders

   Emails from these senders should be marked as high priority:

   - boss@company.com
   - ceo@company.com
   - client@importantclient.com

   ## Routing Rules

   ### Needs_Action

   Route to Needs_Action if:
   - Email contains keywords: "urgent", "asap", "deadline", "action required"
   - Email is from VIP sender
   - Document type is: invoice, contract, agreement
   - File name contains: "review", "approve", "sign"

   ### Done (Archive)

   Route to Done if:
   - Email is newsletter or marketing
   - Email sender domain is: newsletter.com, marketing.com
   - File is duplicate (already processed)
   - Email subject contains: "FYI", "No action needed"

   ## Priority Levels

   ### High Priority
   - Emails from VIP senders
   - Items with deadline within 24 hours
   - Financial documents (invoices, contracts)

   ### Medium Priority
   - Regular work emails
   - Documents requiring review
   - Calendar invites

   ### Low Priority
   - Newsletters
   - FYI emails
   - Archived items

   ## Custom Rules

   *Add your custom rules here. Claude will read this file and apply your preferences.*

   Example:
   - "Always mark emails from john@company.com as medium priority"
   - "Archive all emails with subject containing 'Daily Digest'"
   - "Flag any PDF files larger than 10MB for manual review"
   ```

#### 3.3 Create README.md

1. Create new note in vault root: `README.md`
2. Add content:
   ```markdown
   # Digital FTE - Personal AI Employee

   **Version**: Bronze Tier (v1.0.0)
   **Created**: 2026-02-16

   ## Overview

   Digital FTE is a local-first, privacy-focused autonomous AI agent that monitors your digital environment and helps manage tasks.

   ## Architecture

   ```
   ┌─────────────┐
   │   Watcher   │ (Monitors Gmail or Files)
   └──────┬──────┘
          │ Writes markdown files
          ▼
   ┌─────────────┐
   │   /Inbox    │
   └──────┬──────┘
          │ Claude reads and processes
          ▼
   ┌─────────────┐
   │ Agent Skills│ (file_processor, etc.)
   └──────┬──────┘
          │ Routes to appropriate folder
          ▼
   ┌─────────────────────────────┐
   │ /Needs_Action | /Done | ... │
   └─────────────────────────────┘
   ```

   ## Folder Structure

   - **Inbox**: Raw inputs from watchers (temporary staging)
   - **Needs_Action**: Items requiring human review
   - **In_Progress**: Tasks actively being worked on
   - **Done**: Completed items (archived after 30 days)
   - **Plans**: Claude's reasoning and task breakdowns
   - **Logs**: System audit trail (append-only)
   - **Skills**: Agent Skill definitions
   - **Config**: Configuration and secrets (.env file)

   ## Quick Start

   ### 1. Start Watcher

   ```bash
   # Activate virtual environment
   .venv\Scripts\activate

   # Start Gmail watcher (if using Gmail)
   python scripts/watchers/gmail_watcher.py

   # OR start Filesystem watcher (if using filesystem)
   python scripts/watchers/filesystem_watcher.py
   ```

   ### 2. Process Inbox with Claude

   ```bash
   # Set working directory to vault
   cd ~/AI_Employee_Vault

   # Invoke Claude
   claude "Process all files in Inbox/ using Skills/ definitions. Move files to appropriate folders and update Dashboard.md"
   ```

   ### 3. Review Actions

   Open Obsidian and check:
   - [[Dashboard]] for system status
   - [[Needs_Action/]] for items requiring attention
   - [[Logs/]] for audit trail

   ## Configuration

   Edit `Config/.env` to configure:

   ```env
   # Gmail Watcher (if using Gmail)
   GMAIL_CREDENTIALS_PATH=Config/gmail_credentials.json
   GMAIL_CHECK_INTERVAL=30

   # Filesystem Watcher (if using filesystem)
   WATCH_DIRECTORY=C:/Users/Me/Downloads
   WATCH_INTERVAL=30

   # Vault Path
   VAULT_PATH=C:/Users/Me/AI_Employee_Vault
   ```

   ## Troubleshooting

   ### Watcher not detecting events
   - Check watcher is running: `ps aux | grep watcher`
   - Check logs: `cat Logs/$(date +%Y%m%d)_*_log.md`
   - Verify credentials in Config/.env

   ### Claude not processing files
   - Verify working directory: `pwd` (should be vault root)
   - Check Skills folder has skill definitions
   - Check Claude API key is configured

   ### Files not appearing in Obsidian
   - Refresh Obsidian file explorer
   - Check file permissions
   - Verify files have .md extension

   ## Support

   For issues, check:
   1. [[Logs/]] for error messages
   2. [[Dashboard]] for system status
   3. Project documentation in specs/001-bronze-tier-spec/
   ```

### Verification Steps

1. Check all three files exist in vault root:
   ```bash
   ls ~/AI_Employee_Vault/*.md
   # Expected: Dashboard.md, Company_Handbook.md, README.md
   ```

2. Open each file in Obsidian and verify:
   - Dashboard.md renders correctly with tables
   - Company_Handbook.md has example rules
   - README.md has architecture diagram

3. Test Obsidian links:
   - Click [[Inbox/]] link in Dashboard
   - Verify it navigates to Inbox folder

### Common Issues and Solutions

**Issue**: Markdown tables not rendering
- **Solution**: Ensure proper spacing around pipes: `| Column |` not `|Column|`

**Issue**: Obsidian links broken
- **Solution**: Use [[folder/]] format for folder links, [[file]] for file links

**Issue**: YAML frontmatter not parsing
- **Solution**: Ensure three dashes before and after: `---`

### Risk Assessment

**Risk**: Templates overwritten by user edits
- **Mitigation**: Document which sections are auto-updated vs human-editable
- **Rollback**: Keep template copies in specs/ directory

---

## Stage 4: Watcher Script Development

**Purpose**: Implement ONE watcher script (Gmail OR Filesystem).

**Time Estimate**: 2-3 hours

### Decision Point: Choose Your Watcher

**Option A: Gmail Watcher**
- **Pros**: Monitors email automatically, rich metadata
- **Cons**: Requires OAuth2 setup, Gmail API configuration
- **Recommended for**: Users who want email monitoring

**Option B: Filesystem Watcher**
- **Pros**: Simpler setup, no API credentials needed
- **Cons**: Limited to local files, manual file placement
- **Recommended for**: Users who want document monitoring or simpler setup

**Choose ONE option and follow the corresponding instructions below.**

---

### OPTION A: Gmail Watcher Implementation

#### Prerequisites
- Gmail account
- Google Cloud project (will create)
- Internet connection

#### Deliverables
- Gmail API credentials
- `gmail_watcher.py` script
- Watcher running continuously

#### Step-by-Step Instructions

##### 4A.1 Set Up Gmail API

1. Go to https://console.cloud.google.com/
2. Create new project: "Digital FTE"
3. Enable Gmail API:
   - Click "Enable APIs and Services"
   - Search for "Gmail API"
   - Click "Enable"
4. Create OAuth2 credentials:
   - Go to "Credentials" tab
   - Click "Create Credentials" → "OAuth client ID"
   - Application type: "Desktop app"
   - Name: "Digital FTE Watcher"
   - Click "Create"
5. Download credentials:
   - Click download icon next to created credential
   - Save as `gmail_credentials.json`
   - Move to `~/AI_Employee_Vault/Config/`

##### 4A.2 Create Gmail Watcher Script

1. Create `scripts/watchers/gmail_watcher.py`:

*[Due to length constraints, I'll create this as a separate file in the next step]*

##### 4A.3 Create Common Utilities

1. Create `scripts/watchers/common/file_writer.py`
2. Create `scripts/watchers/common/logger.py`
3. Create `scripts/watchers/common/config.py`

*[These will be created in subsequent steps]*

---

### OPTION B: Filesystem Watcher Implementation

#### Prerequisites
- Directory to monitor (e.g., Downloads folder)
- watchdog package installed

#### Deliverables
- `filesystem_watcher.py` script
- Watcher running continuously

#### Step-by-Step Instructions

##### 4B.1 Choose Monitored Directory

1. Decide which directory to monitor (e.g., `C:/Users/Me/Downloads`)
2. Create test directory if needed:
   ```bash
   mkdir ~/Downloads/DigitalFTE_Test
   ```

##### 4B.2 Create Filesystem Watcher Script

*[Will create in next step due to length]*

---

### Verification Steps (Both Options)

1. Start watcher script
2. Trigger test event (send email or create file)
3. Check Inbox folder for new markdown file
4. Verify file has proper YAML frontmatter
5. Check logs for watcher activity

### Common Issues and Solutions

**Gmail Watcher**:
- **Issue**: OAuth2 authentication fails
  - **Solution**: Re-download credentials, ensure Gmail API is enabled

**Filesystem Watcher**:
- **Issue**: Events not detected
  - **Solution**: Check directory path is correct, verify watchdog is installed

### Risk Assessment

**Risk**: Watcher crashes and stops monitoring
- **Mitigation**: Implement auto-restart, health checks
- **Rollback**: Restart watcher manually

**Risk**: Too many events overwhelm system
- **Mitigation**: Implement rate limiting, batch processing
- **Rollback**: Pause watcher, process backlog manually

---

## Stage 5: Agent Skills Implementation

**Purpose**: Create four Agent Skills for Claude to use.

**Time Estimate**: 2 hours

*[Continues with remaining stages...]*

---

## Stage 6: Claude Code Integration

**Purpose**: Configure Claude to access vault and invoke skills.

**Time Estimate**: 1 hour

*[Details for Stage 6...]*

---

## Stage 7: Testing & Validation

**Purpose**: Execute end-to-end tests and verify Bronze tier completion.

**Time Estimate**: 1-2 hours

*[Details for Stage 7...]*

---

## Progress Tracking

Use this checklist to track your progress:

- [ ] Stage 1: Foundation Setup (1-2 hours)
  - [ ] Python 3.13 installed
  - [ ] uv installed
  - [ ] Obsidian installed
  - [ ] Git repository initialized
  - [ ] Virtual environment created
  - [ ] Dependencies installed

- [ ] Stage 2: Vault Infrastructure (30min-1hr)
  - [ ] Vault directory created
  - [ ] 8 folders created
  - [ ] Permissions set
  - [ ] Vault initialized in Obsidian

- [ ] Stage 3: Core Templates (1 hour)
  - [ ] Dashboard.md created
  - [ ] Company_Handbook.md created
  - [ ] README.md created

- [ ] Stage 4: Watcher Development (2-3 hours)
  - [ ] Watcher option chosen (Gmail or Filesystem)
  - [ ] API credentials configured (if Gmail)
  - [ ] Watcher script created
  - [ ] Watcher tested and running

- [ ] Stage 5: Agent Skills (2 hours)
  - [ ] file_processor skill created
  - [ ] dashboard_updater skill created
  - [ ] log_writer skill created
  - [ ] task_manager skill created

- [ ] Stage 6: Claude Integration (1 hour)
  - [ ] Claude can read from vault
  - [ ] Claude can write to vault
  - [ ] Claude can invoke skills
  - [ ] Dashboard updates working

- [ ] Stage 7: Testing & Validation (1-2 hours)
  - [ ] End-to-end test #1 passed
  - [ ] End-to-end test #2 passed
  - [ ] End-to-end test #3 passed
  - [ ] All success criteria met

**Total Progress**: 0/7 stages complete

---

## Estimated Timeline

| Stage | Time | Cumulative |
|-------|------|------------|
| 1. Foundation Setup | 1-2 hours | 1-2 hours |
| 2. Vault Infrastructure | 0.5-1 hour | 1.5-3 hours |
| 3. Core Templates | 1 hour | 2.5-4 hours |
| 4. Watcher Development | 2-3 hours | 4.5-7 hours |
| 5. Agent Skills | 2 hours | 6.5-9 hours |
| 6. Claude Integration | 1 hour | 7.5-10 hours |
| 7. Testing & Validation | 1-2 hours | 8.5-12 hours |

**Total**: 8-12 hours (with buffer for troubleshooting)

**Recommended Schedule**:
- Day 1: Stages 1-3 (3-5 hours)
- Day 2: Stages 4-5 (4-5 hours)
- Day 3: Stages 6-7 (2-3 hours)

---

## Next Steps

1. Begin with Stage 1: Foundation Setup
2. Follow each stage in order
3. Verify completion before moving to next stage
4. Track progress using checklist above
5. Refer to troubleshooting sections if issues arise

**Ready to start? Begin with Stage 1!**
