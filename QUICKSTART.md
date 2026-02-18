# Quick Start Guide

## Prerequisites
- ✅ Python 3.14.2 installed
- ✅ Virtual environment created
- ✅ Dependencies installed
- ✅ Obsidian installed and vault opened
- ✅ All vault folders visible in Obsidian

## Step 1: Start the Filesystem Watcher

Open a terminal and run:

```bash
# Navigate to project directory
cd "C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE"

# Activate virtual environment
.venv\Scripts\activate

# Start the watcher
python scripts/watchers/filesystem_watcher.py
```

You should see output like:
```
Starting filesystem watcher...
Monitoring: C:\Users\Noman Traders\DigitalFTE_Monitor
Vault: C:\Users\Noman Traders\AI_Employee_Vault
Filesystem watcher started. Press Ctrl+C to stop.
```

## Step 2: Test the Watcher

Open a second terminal and run:

```bash
# Navigate to project directory
cd "C:\Users\Noman Traders\OneDrive\Desktop\Digital FTE"

# Activate virtual environment
.venv\Scripts\activate

# Run the test script
python scripts/watchers/test_watcher.py
```

This will:
1. Create a test file in the monitored directory
2. Wait for the watcher to process it
3. Verify a markdown file appears in the Inbox
4. Show you the created file content

## Step 3: Process Files with Claude

Navigate to the vault directory:

```bash
cd "C:\Users\Noman Traders\AI_Employee_Vault"
```

Then ask Claude to process files:

```bash
claude "Please read the test file in Inbox/ and use the file_processor skill to categorize it appropriately. Then update Dashboard.md with the current statistics."
```

## Step 4: Verify in Obsidian

Open Obsidian and check:
1. **Inbox/** - Should have the test file from the watcher
2. **Dashboard.md** - Should show updated statistics
3. **Logs/** - Should have log entries from the watcher
4. **Skills/** - Should have all 4 skill definitions

## Step 5: End-to-End Test

1. Drop a real file (e.g., a .txt file) into `C:\Users\Noman Traders\DigitalFTE_Monitor`
2. Watch the watcher console - you should see it detect the file
3. Check Obsidian Inbox - a markdown file should appear
4. Ask Claude to process it
5. Verify the file moves to the appropriate folder
6. Check Dashboard for updates

## Troubleshooting

### Watcher not detecting files
- Ensure the watcher is running (check terminal output)
- Verify the monitored directory path is correct
- Check file extensions (.txt, .pdf, .docx, .xlsx, .csv only)

### Files not appearing in Inbox
- Check watcher console for errors
- Verify vault path is correct
- Check file permissions

### Claude can't find skills
- Ensure you're in the vault directory when running Claude
- Verify Skills folder has all 4 .md files
- Check YAML frontmatter is properly formatted

## What's Working

✅ Filesystem watcher monitors directory
✅ Creates markdown files in Inbox with metadata
✅ Logs all events to vault Logs folder
✅ Prevents duplicate processing
✅ Agent Skills defined and ready for Claude
✅ Dashboard template ready for updates
✅ Obsidian vault fully configured

## Next: Manual Testing

The system is now ready for manual testing with Claude to verify the complete workflow.
