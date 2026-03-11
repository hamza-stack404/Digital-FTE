#!/usr/bin/env python3
"""
Silver Tier Orchestrator
Central coordinator for all watchers, approval workflow, and MCP integration.

Version: 2.0.0
Created: 2026-02-20

This orchestrator:
- Manages multiple watcher processes (filesystem, WhatsApp, LinkedIn)
- Monitors watcher health and restarts on failure
- Checks Needs_Action folder and triggers Claude processing
- Monitors approval workflow (Pending_Approval → Approved → Execute)
- Executes approved actions via MCP servers
- Provides centralized logging and health monitoring
"""

import os
import sys
import time
import json
import yaml
import signal
import subprocess
import psutil
from pathlib import Path
from datetime import datetime, timedelta, timezone
from multiprocessing import Process
import logging

# Import email sender and LinkedIn poster
sys.path.insert(0, str(Path(__file__).parent))
from email_sender import send_email_from_approval
from linkedin_poster import post_approved_linkedin

# Configuration
VAULT_PATH = Path.home() / "AI_Employee_Vault"
CONFIG_FILE = VAULT_PATH / "Config" / "orchestrator_config.yaml"
LOGS_PATH = VAULT_PATH / "Logs"
ORCHESTRATOR_LOG = LOGS_PATH / "orchestrator.log"
WATCHER_RESTARTS_LOG = LOGS_PATH / "watcher_restarts.log"

# Folders to monitor
NEEDS_ACTION_PATH = VAULT_PATH / "Needs_Action"
PENDING_APPROVAL_PATH = VAULT_PATH / "Pending_Approval"
APPROVED_PATH = VAULT_PATH / "Approved"
REJECTED_PATH = VAULT_PATH / "Rejected"
EXPIRED_PATH = REJECTED_PATH / "Expired"

# Set up logging
LOGS_PATH.mkdir(parents=True, exist_ok=True)

import sys
import io

# Configure StreamHandler with UTF-8 encoding and error handling for Windows
# Wrap stdout to handle Unicode characters that Windows console can't display
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.setLevel(logging.INFO)
stream_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))

# Configure FileHandler with UTF-8 encoding
file_handler = logging.FileHandler(ORCHESTRATOR_LOG, encoding='utf-8')
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))

logging.basicConfig(
    level=logging.INFO,
    handlers=[file_handler, stream_handler]
)
logger = logging.getLogger("orchestrator")


class WatcherProcess:
    """Represents a managed watcher process."""

    def __init__(self, name, config):
        self.name = name
        self.config = config
        self.process = None
        self.pid = None
        self.restart_count = 0
        self.last_restart = None
        self.enabled = config.get('enabled', True)
        self.script_path = VAULT_PATH / config['script_path']
        self.max_restarts = config.get('max_restarts', 3)
        self.restart_delay = config.get('restart_delay', 30)

    def start(self):
        """Start the watcher process."""
        if not self.enabled:
            logger.info(f"Watcher {self.name} is disabled, skipping")
            return False

        if not self.script_path.exists():
            logger.error(f"Watcher script not found: {self.script_path}")
            return False

        try:
            logger.info(f"Starting watcher: {self.name}")

            # Start watcher as subprocess
            self.process = subprocess.Popen(
                [sys.executable, str(self.script_path)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            self.pid = self.process.pid
            logger.info(f"[OK] Watcher {self.name} started (PID: {self.pid})")
            return True

        except Exception as e:
            logger.error(f"Failed to start watcher {self.name}: {e}")
            return False

    def is_alive(self):
        """Check if watcher process is still running."""
        if self.process is None:
            return False

        # Check if process is still running
        if self.process.poll() is not None:
            return False

        # Double-check with psutil
        try:
            proc = psutil.Process(self.pid)
            return proc.is_running()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return False

    def stop(self):
        """Stop the watcher process gracefully."""
        if self.process is None:
            return

        try:
            logger.info(f"Stopping watcher: {self.name}")

            # Try graceful shutdown first
            self.process.terminate()
            self.process.wait(timeout=10)

            logger.info(f"[OK] Watcher {self.name} stopped")

        except subprocess.TimeoutExpired:
            # Force kill if graceful shutdown fails
            logger.warning(f"Force killing watcher: {self.name}")
            self.process.kill()
            self.process.wait()

        except Exception as e:
            logger.error(f"Error stopping watcher {self.name}: {e}")

        finally:
            self.process = None
            self.pid = None

    def restart(self):
        """Restart the watcher process."""
        logger.info(f"Restarting watcher: {self.name}")

        # Stop if running
        if self.is_alive():
            self.stop()

        # Wait before restart
        time.sleep(self.restart_delay)

        # Increment restart count
        self.restart_count += 1
        self.last_restart = datetime.now()

        # Log restart
        self._log_restart()

        # Start again
        return self.start()

    def _log_restart(self):
        """Log watcher restart to dedicated log file."""
        try:
            with open(WATCHER_RESTARTS_LOG, 'a') as f:
                f.write(f"{datetime.now().isoformat()} - {self.name} - Restart #{self.restart_count}\n")
        except Exception as e:
            logger.error(f"Failed to log restart: {e}")


class Orchestrator:
    """Main orchestrator for Silver Tier."""

    def __init__(self):
        self.config = self._load_config()
        self.watchers = {}
        self.running = False
        self.check_interval = self.config['orchestrator'].get('check_interval', 60)
        self.last_dashboard_update = None

        logger.info("=" * 60)
        logger.info("Silver Tier Orchestrator v2.0.0")
        logger.info("=" * 60)
        logger.info(f"Vault: {VAULT_PATH}")
        logger.info(f"Config: {CONFIG_FILE}")

    def _load_config(self):
        """Load orchestrator configuration."""
        try:
            if not CONFIG_FILE.exists():
                logger.error(f"Configuration file not found: {CONFIG_FILE}")
                sys.exit(1)

            with open(CONFIG_FILE, 'r') as f:
                config = yaml.safe_load(f)

            logger.info(f"[OK] Configuration loaded from {CONFIG_FILE}")
            return config

        except Exception as e:
            logger.error(f"Failed to load configuration: {e}")
            sys.exit(1)

    def _initialize_watchers(self):
        """Initialize all watcher processes."""
        logger.info("Initializing watchers...")

        watcher_configs = self.config.get('watchers', {})

        for name, config in watcher_configs.items():
            self.watchers[name] = WatcherProcess(name, config)
            logger.info(f"  - {name}: {'enabled' if config.get('enabled') else 'disabled'}")

        logger.info(f"[OK] Initialized {len(self.watchers)} watcher(s)")

    def start_watchers(self):
        """Start all enabled watchers."""
        logger.info("Starting watchers...")

        for name, watcher in self.watchers.items():
            if watcher.enabled:
                watcher.start()
                time.sleep(2)  # Stagger starts

        logger.info("[OK] All enabled watchers started")

    def stop_watchers(self):
        """Stop all running watchers."""
        logger.info("Stopping all watchers...")

        for name, watcher in self.watchers.items():
            if watcher.is_alive():
                watcher.stop()

        logger.info("[OK] All watchers stopped")

    def check_watcher_health(self):
        """Check health of all watchers and restart if needed."""
        for name, watcher in self.watchers.items():
            if not watcher.enabled:
                continue

            if not watcher.is_alive():
                logger.warning(f"[WARNING]  Watcher {name} is not running")

                # Check if we've exceeded max restarts
                if watcher.restart_count >= watcher.max_restarts:
                    logger.error(f"✗ Watcher {name} exceeded max restarts ({watcher.max_restarts})")
                    logger.error(f"  Manual intervention required. Check logs for errors.")
                    # TODO: Create alert file in Needs_Action
                    continue

                # Restart the watcher
                logger.info(f"Attempting to restart watcher: {name}")
                success = watcher.restart()

                if success:
                    logger.info(f"[OK] Watcher {name} restarted successfully")
                else:
                    logger.error(f"✗ Failed to restart watcher {name}")

    def check_needs_action(self):
        """Check Needs_Action folder for files requiring Claude processing."""
        try:
            # Count files in Needs_Action
            files = list(NEEDS_ACTION_PATH.glob("*.md"))

            if not files:
                # Clean up task summary if no files
                task_summary = VAULT_PATH / "CLAUDE_TASKS_PENDING.md"
                if task_summary.exists():
                    task_summary.unlink()
                return

            logger.info(f"Found {len(files)} file(s) in Needs_Action")

            # Create task summary for Claude Code
            self._create_claude_task_summary(files)

        except Exception as e:
            logger.error(f"Error checking Needs_Action: {e}")

    def _create_claude_task_summary(self, files):
        """Create a summary file for Claude Code to process."""
        try:
            task_summary = VAULT_PATH / "CLAUDE_TASKS_PENDING.md"

            # Build summary content
            summary_lines = [
                "# 🔔 Tasks Pending for Claude Code",
                "",
                f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                f"**Files in Needs_Action**: {len(files)}",
                "",
                "---",
                "",
                "## Files Requiring Processing",
                ""
            ]

            for file_path in sorted(files, key=lambda f: f.stat().st_mtime, reverse=True):
                # Read first few lines to get context
                try:
                    with open(file_path, 'r') as f:
                        content = f.read(500)  # First 500 chars

                    # Extract title if present
                    title = file_path.stem.replace('_', ' ').title()
                    if '# ' in content:
                        title_line = [line for line in content.split('\n') if line.startswith('# ')]
                        if title_line:
                            title = title_line[0].replace('# ', '')

                    summary_lines.append(f"### {title}")
                    summary_lines.append(f"- **File**: `{file_path.name}`")
                    summary_lines.append(f"- **Modified**: {datetime.fromtimestamp(file_path.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S')}")
                    summary_lines.append("")

                except Exception as e:
                    logger.warning(f"Could not read {file_path.name}: {e}")

            summary_lines.extend([
                "---",
                "",
                "## Instructions",
                "",
                "To process these files:",
                "1. Review each file in `Needs_Action/`",
                "2. Use Agent Skills to take appropriate actions",
                "3. Move processed files to `In_Progress/` or `Done/`",
                "",
                "**Agent Skills Available**:",
                "- `email_composer.md` - Draft email responses",
                "- `approval_request_generator.md` - Generate approval requests",
                "- `multi_channel_triager.md` - Prioritize and route messages",
                "- `dashboard_updater.md` - Update Dashboard.md",
                "- `task_manager.md` - Manage tasks",
                "",
                "---",
                "",
                f"*This file is auto-generated by the orchestrator. Last updated: {datetime.now().isoformat()}*"
            ])

            # Write summary file
            with open(task_summary, 'w', encoding='utf-8') as f:
                f.write('\n'.join(summary_lines))

            logger.info(f"[OK] Created task summary: {task_summary.name}")

        except Exception as e:
            logger.error(f"Error creating task summary: {e}")

    def check_pending_approvals(self):
        """Check for expired approval requests."""
        try:
            # Get all pending approval files
            files = list(PENDING_APPROVAL_PATH.glob("*.md"))

            if not files:
                return

            logger.debug(f"Checking {len(files)} pending approval(s)")

            approval_config = self.config.get('approval', {})
            default_expiry_hours = approval_config.get('default_expiry_hours', 24)

            for file_path in files:
                # Read file to check expiry
                try:
                    with open(file_path, 'r') as f:
                        content = f.read()

                    # Extract YAML frontmatter
                    if content.startswith('---'):
                        parts = content.split('---', 2)
                        if len(parts) >= 3:
                            frontmatter = yaml.safe_load(parts[1])

                            # Check expiry
                            expires_value = frontmatter.get('expires')
                            if expires_value:
                                # YAML may auto-parse datetime strings, check type
                                if isinstance(expires_value, datetime):
                                    expires = expires_value
                                else:
                                    # Parse string format
                                    expires = datetime.fromisoformat(expires_value.replace('Z', '+00:00'))

                                now = datetime.now(timezone.utc)

                                if now > expires:
                                    logger.info(f"Approval expired: {file_path.name}")
                                    # Move to Expired folder
                                    EXPIRED_PATH.mkdir(parents=True, exist_ok=True)
                                    file_path.rename(EXPIRED_PATH / file_path.name)
                                    logger.info(f"[OK] Moved to Expired: {file_path.name}")

                except Exception as e:
                    logger.error(f"Error processing approval file {file_path.name}: {e}")

        except Exception as e:
            logger.error(f"Error checking pending approvals: {e}")

    def check_approved_actions(self):
        """Check Approved folder for actions ready to execute."""
        try:
            # Get all approved action files
            files = list(APPROVED_PATH.glob("*.md"))

            if not files:
                return

            logger.info(f"Found {len(files)} approved action(s) ready for execution")

            for file_path in files:
                try:
                    # Read file to determine action type
                    with open(file_path, 'r') as f:
                        content = f.read()

                    # Extract YAML frontmatter
                    if not content.startswith('---'):
                        logger.warning(f"Invalid format: {file_path.name}")
                        continue

                    parts = content.split('---', 2)
                    if len(parts) < 3:
                        logger.warning(f"Invalid format: {file_path.name}")
                        continue

                    frontmatter = yaml.safe_load(parts[1])
                    action_type = frontmatter.get('action')

                    logger.info(f"Processing approved action: {action_type} ({file_path.name})")

                    # Execute based on action type
                    if action_type == 'send_email':
                        # Send email
                        result = send_email_from_approval(file_path)

                        if result['success']:
                            logger.info(f"[OK] Email sent successfully: {file_path.name}")
                            # Move to Done folder (reuse Bronze tier folder)
                            done_path = VAULT_PATH / "Done"
                            done_path.mkdir(parents=True, exist_ok=True)
                            file_path.rename(done_path / file_path.name)
                            logger.info(f"[OK] Moved to Done: {file_path.name}")
                        else:
                            logger.error(f"✗ Email send failed: {result['message']}")
                            # Keep in Approved folder for retry or manual intervention

                    elif action_type == 'post_to_linkedin':
                        # Post to LinkedIn
                        result = post_approved_linkedin(file_path)

                        if result['success']:
                            logger.info(f"[OK] LinkedIn post successful: {file_path.name}")
                            # Move to Done folder
                            done_path = VAULT_PATH / "Done"
                            done_path.mkdir(parents=True, exist_ok=True)
                            file_path.rename(done_path / file_path.name)
                            logger.info(f"[OK] Moved to Done: {file_path.name}")
                        else:
                            logger.error(f"✗ LinkedIn post failed: {result.get('error', 'Unknown error')}")
                            # Keep in Approved folder for retry or manual intervention

                    else:
                        logger.warning(f"Unknown action type: {action_type}")

                except Exception as e:
                    logger.error(f"Error processing approved action {file_path.name}: {e}")

        except Exception as e:
            logger.error(f"Error checking approved actions: {e}")

        except Exception as e:
            logger.error(f"Error checking approved actions: {e}")

    def update_dashboard(self):
        """Update Dashboard.md with current system statistics."""
        try:
            dashboard_path = VAULT_PATH / "Dashboard.md"

            # Get folder statistics
            inbox_count = len(list((VAULT_PATH / "Inbox").glob("*.md")))
            needs_action_count = len(list(NEEDS_ACTION_PATH.glob("*.md")))
            in_progress_count = len(list((VAULT_PATH / "In_Progress").glob("*.md")))
            done_count = len(list((VAULT_PATH / "Done").glob("*.md")))
            pending_approval_count = len(list(PENDING_APPROVAL_PATH.glob("*.md")))
            approved_count = len(list(APPROVED_PATH.glob("*.md")))

            # Get watcher status
            watcher_status = []
            for name, watcher in self.watchers.items():
                if watcher.enabled:
                    status = "🟢 Active" if watcher.is_alive() else "🔴 Stopped"
                    watcher_status.append(f"| {name.title()} Watcher | {status} | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} |")

            # Build dashboard content
            now = datetime.now()
            dashboard_content = f"""---
created-at: "2026-02-18T00:00:00Z"
updated-at: "{now.isoformat()}Z"
---

# Digital FTE Dashboard

**Last Updated**: {now.strftime('%Y-%m-%d %H:%M:%S')} UTC

## System Status

| Component | Status | Last Event |
|-----------|--------|------------|
| Orchestrator | 🟢 Active | {now.strftime('%Y-%m-%d %H:%M:%S')} |
{chr(10).join(watcher_status)}

## Folder Statistics

| Folder          | Count | Status |
| --------------- | ----- | ------ |
| Inbox        | {inbox_count} | {"[WARNING] Needs attention" if inbox_count > 0 else "[OK] Clear"} |
| Needs Action | {needs_action_count} | {"[!] Action required" if needs_action_count > 0 else "[OK] Clear"} |
| In Progress  | {in_progress_count} | {"[~] Working" if in_progress_count > 0 else "[OK] Clear"} |
| Pending Approval | {pending_approval_count} | {"[~] Awaiting review" if pending_approval_count > 0 else "[OK] Clear"} |
| Approved     | {approved_count} | {"[+] Ready to execute" if approved_count > 0 else "[OK] Clear"} |
| Done         | {done_count} | Completed |

## Quick Actions

- [[Inbox/]] - View incoming items
- [[Needs_Action/]] - Review pending actions ({needs_action_count} items)
- [[Pending_Approval/]] - Review approval requests ({pending_approval_count} items)
- [[Approved/]] - View approved actions ({approved_count} items)
- [[Logs/]] - Check system logs
- [[Company_Handbook]] - Update rules

## Notes

*Add your notes here. This section is human-editable and won't be overwritten by automation.*
"""

            # Write dashboard
            with open(dashboard_path, 'w', encoding='utf-8') as f:
                f.write(dashboard_content)

            logger.debug(f"[OK] Dashboard updated")
            self.last_dashboard_update = now

        except Exception as e:
            logger.error(f"Error updating dashboard: {e}")

    def run(self):
        """Main orchestrator loop."""
        logger.info("=" * 60)
        logger.info("Starting Silver Tier Orchestrator")
        logger.info("=" * 60)
        logger.info(f"Check interval: {self.check_interval} seconds")
        logger.info("")

        # Initialize watchers
        self._initialize_watchers()

        # Start watchers
        self.start_watchers()

        # Set running flag
        self.running = True

        logger.info("")
        logger.info("[OK] Orchestrator started successfully")
        logger.info("Monitoring watchers and workflows... (Press Ctrl+C to stop)")
        logger.info("")

        try:
            while self.running:
                # Check watcher health
                self.check_watcher_health()

                # Check Needs_Action folder
                self.check_needs_action()

                # Check for expired approvals
                self.check_pending_approvals()

                # Check for approved actions
                self.check_approved_actions()

                # Update dashboard periodically (every 5 minutes)
                dashboard_interval = self.config.get('health', {}).get('dashboard_update_interval', 300)
                if self.last_dashboard_update is None or \
                   (datetime.now() - self.last_dashboard_update).total_seconds() >= dashboard_interval:
                    self.update_dashboard()

                # Wait for next check
                time.sleep(self.check_interval)

        except KeyboardInterrupt:
            logger.info("")
            logger.info("Orchestrator stopped by user")
        except Exception as e:
            logger.error(f"Unexpected error in orchestrator: {e}")
        finally:
            self.shutdown()

    def shutdown(self):
        """Graceful shutdown of orchestrator."""
        logger.info("=" * 60)
        logger.info("Shutting down orchestrator...")
        logger.info("=" * 60)

        self.running = False

        # Stop all watchers
        self.stop_watchers()

        logger.info("[OK] Orchestrator shutdown complete")


def main():
    """Main entry point."""
    orchestrator = Orchestrator()
    orchestrator.run()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nOrchestrator stopped by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)
