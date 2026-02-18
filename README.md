# Digital FTE - Personal AI Employee

**Version**: Bronze Tier (v1.0.0)
**Created**: 2026-02-18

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

## Quick Start

### 1. Environment Setup

```bash
# Clone or navigate to project directory
cd "Digital FTE"

# Activate virtual environment
.venv\Scripts\activate

# Set up environment variables (optional, with defaults)
export VAULT_PATH="$HOME/AI_Employee_Vault"  # Default: ~/AI_Employee_Vault
export WATCH_DIRECTORY="$HOME/DigitalFTE_Monitor"  # Default: ~/DigitalFTE_Monitor
```

### 2. Start Filesystem Watcher

```bash
# Make sure the monitored directory exists
mkdir -p "$HOME/DigitalFTE_Monitor"

# Start the filesystem watcher
python scripts/watchers/filesystem_watcher.py
```

### 3. Process Inbox with Claude

```bash
# Set working directory to vault
cd ~/AI_Employee_Vault

# Invoke Claude to process files
claude "Process all files in Inbox/ using Skills/ definitions. Move files to appropriate folders and update Dashboard.md"
```

### 4. Review Actions

Open Obsidian and check:
- [[Dashboard]] for system status
- [[Needs_Action/]] for items requiring attention
- [[Logs/]] for audit trail

## Configuration

Create a `.env` file in the project root to set environment variables:

```env
# Vault Path
VAULT_PATH=/home/user/AI_Employee_Vault

# Filesystem Watcher
WATCH_DIRECTORY=/home/user/DigitalFTE_Monitor
WATCH_INTERVAL=30
```

## Troubleshooting

### Watcher not detecting events
- Check watcher is running: Look for console output
- Check monitored directory permissions
- Verify file extensions match allowed types (.txt, .pdf, .docx, .xlsx, .csv)

### Files not appearing in Inbox
- Check that the vault directory exists
- Verify the watcher has write permissions to the Inbox folder
- Look for error messages in the console output

## Support

For issues, check:
1. Console output from the watcher for error messages
2. [[Dashboard]] in Obsidian for system status
3. Project documentation in specs/001-bronze-tier-spec/
