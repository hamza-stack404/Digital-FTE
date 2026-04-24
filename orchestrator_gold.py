"""
Gold Tier Orchestrator Extension
Extends Silver Tier orchestrator to manage Gold Tier watchers.

Generated: 2026-03-11
Feature: Gold Tier - Orchestrator Extension
"""

import os
import sys
import time
import logging
import subprocess
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any

# Configure logging with UTF-8 encoding for Windows compatibility
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.expanduser('~/AI_Employee_Vault/Logs/orchestrator_gold.log'), encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class GoldTierOrchestrator:
    """
    Orchestrates Gold Tier watchers and services.

    Manages:
    - Accounting watcher
    - Facebook watcher
    - Instagram watcher
    - Business Intelligence weekly audit
    - MCP servers (Odoo, Social Media, Browser)
    """

    def __init__(self, vault_path: str):
        """Initialize Gold Tier orchestrator."""
        self.vault_path = Path(vault_path)
        self.project_root = Path(__file__).parent

        # Watcher configurations
        self.watchers = {
            'accounting': {
                'script': self.project_root / 'watchers' / 'accounting_watcher.py',
                'process': None,
                'restart_count': 0,
                'last_restart': None
            },
            'facebook': {
                'script': self.project_root / 'watchers' / 'facebook_watcher.py',
                'process': None,
                'restart_count': 0,
                'last_restart': None
            },
            'instagram': {
                'script': self.project_root / 'watchers' / 'instagram_watcher.py',
                'process': None,
                'restart_count': 0,
                'last_restart': None
            }
        }

        # MCP server configurations
        self.mcp_servers = {
            'odoo': {
                'script': self.project_root / 'mcp_servers' / 'odoo_mcp' / 'server.py',
                'process': None,
                'restart_count': 0
            },
            'social': {
                'script': self.project_root / 'mcp_servers' / 'social_mcp' / 'server.py',
                'process': None,
                'restart_count': 0
            },
            'browser': {
                'script': self.project_root / 'mcp_servers' / 'browser_mcp' / 'server.py',
                'process': None,
                'restart_count': 0
            }
        }

        # Business Intelligence schedule
        self.bi_last_run = None
        self.bi_interval = 7 * 24 * 60 * 60  # 7 days in seconds

        logger.info(f"GoldTierOrchestrator initialized for {vault_path}")

    def start_watcher(self, watcher_name: str) -> bool:
        """
        Start a watcher process.

        Args:
            watcher_name: Name of watcher to start

        Returns:
            bool: Success status
        """
        try:
            watcher = self.watchers.get(watcher_name)
            if not watcher:
                logger.error(f"Unknown watcher: {watcher_name}")
                return False

            script_path = watcher['script']
            if not script_path.exists():
                logger.error(f"Watcher script not found: {script_path}")
                return False

            # Start watcher process
            logger.info(f"Starting {watcher_name} watcher...")

            # Create log files for watcher output
            logs_dir = self.project_root / 'Logs'
            logs_dir.mkdir(exist_ok=True)

            log_file = logs_dir / f'{watcher_name}_watcher.log'
            with open(log_file, 'a', encoding='utf-8') as log_f:
                process = subprocess.Popen(
                    [sys.executable, str(script_path), str(self.vault_path)],
                    stdout=log_f,
                    stderr=subprocess.STDOUT,
                    text=True
                )

            watcher['process'] = process
            watcher['last_restart'] = datetime.now()
            watcher['restart_count'] += 1

            logger.info(f"[OK] {watcher_name} watcher started (PID: {process.pid})")
            return True

        except Exception as e:
            logger.error(f"Error starting {watcher_name} watcher: {e}")
            return False

    def stop_watcher(self, watcher_name: str) -> bool:
        """
        Stop a watcher process.

        Args:
            watcher_name: Name of watcher to stop

        Returns:
            bool: Success status
        """
        try:
            watcher = self.watchers.get(watcher_name)
            if not watcher or not watcher['process']:
                return False

            logger.info(f"Stopping {watcher_name} watcher...")
            watcher['process'].terminate()
            watcher['process'].wait(timeout=10)
            watcher['process'] = None

            logger.info(f"[OK] {watcher_name} watcher stopped")
            return True

        except Exception as e:
            logger.error(f"Error stopping {watcher_name} watcher: {e}")
            return False

    def check_watcher_health(self, watcher_name: str) -> bool:
        """
        Check if watcher is running and healthy.

        Args:
            watcher_name: Name of watcher to check

        Returns:
            bool: True if healthy, False otherwise
        """
        try:
            watcher = self.watchers.get(watcher_name)
            if not watcher or not watcher['process']:
                return False

            # Check if process is still running
            if watcher['process'].poll() is not None:
                logger.warning(f"{watcher_name} watcher process has terminated")
                return False

            return True

        except Exception as e:
            logger.error(f"Error checking {watcher_name} health: {e}")
            return False

    def restart_watcher(self, watcher_name: str) -> bool:
        """
        Restart a watcher.

        Args:
            watcher_name: Name of watcher to restart

        Returns:
            bool: Success status
        """
        logger.info(f"Restarting {watcher_name} watcher...")
        self.stop_watcher(watcher_name)
        time.sleep(2)
        return self.start_watcher(watcher_name)

    def start_all_watchers(self):
        """Start all Gold Tier watchers."""
        logger.info("Starting all Gold Tier watchers...")

        # Check for social media credentials
        env_file = Path(__file__).parent / '.env.gold'
        skip_social = False

        if env_file.exists():
            with open(env_file, 'r') as f:
                env_content = f.read()
                if 'YOUR_FACEBOOK_PAGE_ACCESS_TOKEN_HERE' in env_content or 'YOUR_INSTAGRAM_BUSINESS_ACCOUNT_ID_HERE' in env_content:
                    skip_social = True
                    logger.warning("Social media credentials not configured - skipping Facebook and Instagram watchers")

        for watcher_name in self.watchers.keys():
            # Skip social media watchers if credentials missing
            if skip_social and watcher_name in ['facebook', 'instagram']:
                logger.info(f"Skipping {watcher_name} watcher (credentials not configured)")
                continue

            self.start_watcher(watcher_name)
            time.sleep(1)  # Stagger starts

        logger.info("All available watchers started")

    def stop_all_watchers(self):
        """Stop all Gold Tier watchers."""
        logger.info("Stopping all Gold Tier watchers...")

        for watcher_name in self.watchers.keys():
            self.stop_watcher(watcher_name)

        logger.info("All Gold Tier watchers stopped")

    def check_all_watchers(self):
        """Check health of all watchers and restart if needed."""
        # Check for social media credentials
        env_file = Path(__file__).parent / '.env.gold'
        skip_social = False

        if env_file.exists():
            with open(env_file, 'r') as f:
                env_content = f.read()
                if 'YOUR_FACEBOOK_PAGE_ACCESS_TOKEN_HERE' in env_content or 'YOUR_INSTAGRAM_BUSINESS_ACCOUNT_ID_HERE' in env_content:
                    skip_social = True

        for watcher_name in self.watchers.keys():
            # Skip social media watchers if credentials missing
            if skip_social and watcher_name in ['facebook', 'instagram']:
                continue

            if not self.check_watcher_health(watcher_name):
                logger.warning(f"{watcher_name} watcher is unhealthy, restarting...")
                self.restart_watcher(watcher_name)

    def run_business_intelligence(self) -> bool:
        """
        Run weekly business intelligence audit.

        Returns:
            bool: Success status
        """
        try:
            logger.info("Running Business Intelligence weekly audit...")

            bi_script = self.project_root / 'business_intelligence' / 'weekly_audit.py'
            if not bi_script.exists():
                logger.error(f"BI script not found: {bi_script}")
                return False

            # Run weekly audit
            result = subprocess.run(
                [sys.executable, str(bi_script), '--vault-path', str(self.vault_path)],
                capture_output=True,
                text=True,
                timeout=600  # 10 minute timeout
            )

            if result.returncode == 0:
                logger.info("[OK] Business Intelligence audit completed successfully")
                self.bi_last_run = datetime.now()
                return True
            else:
                logger.error(f"Business Intelligence audit failed: {result.stderr}")
                return False

        except Exception as e:
            logger.error(f"Error running Business Intelligence: {e}")
            return False

    def check_bi_schedule(self):
        """Check if Business Intelligence audit should run."""
        if not self.bi_last_run:
            # First run
            logger.info("First BI run, executing now...")
            self.run_business_intelligence()
            return

        # Check if 7 days have passed
        time_since_last = (datetime.now() - self.bi_last_run).total_seconds()
        if time_since_last >= self.bi_interval:
            logger.info("Weekly BI audit due, executing now...")
            self.run_business_intelligence()

    def get_status(self) -> Dict[str, Any]:
        """
        Get status of all Gold Tier components.

        Returns:
            dict: Status information
        """
        status = {
            'timestamp': datetime.now().isoformat(),
            'watchers': {},
            'business_intelligence': {
                'last_run': self.bi_last_run.isoformat() if self.bi_last_run else None,
                'next_run': (self.bi_last_run + timedelta(seconds=self.bi_interval)).isoformat() if self.bi_last_run else 'Pending'
            }
        }

        for watcher_name, watcher in self.watchers.items():
            status['watchers'][watcher_name] = {
                'running': self.check_watcher_health(watcher_name),
                'pid': watcher['process'].pid if watcher['process'] else None,
                'restart_count': watcher['restart_count'],
                'last_restart': watcher['last_restart'].isoformat() if watcher['last_restart'] else None
            }

        return status

    def run(self, check_interval: int = 60):
        """
        Run orchestrator main loop.

        Args:
            check_interval: Seconds between health checks (default: 60)
        """
        logger.info("=" * 80)
        logger.info("GOLD TIER ORCHESTRATOR STARTING")
        logger.info("=" * 80)

        try:
            # Start all watchers
            self.start_all_watchers()

            # Main loop
            logger.info(f"Entering main loop (check interval: {check_interval}s)")

            while True:
                try:
                    # Check watcher health
                    self.check_all_watchers()

                    # Check BI schedule
                    self.check_bi_schedule()

                    # Sleep until next check
                    time.sleep(check_interval)

                except KeyboardInterrupt:
                    logger.info("Keyboard interrupt received, shutting down...")
                    break
                except Exception as e:
                    logger.error(f"Error in main loop: {e}")
                    time.sleep(check_interval)

        finally:
            # Cleanup
            logger.info("Shutting down Gold Tier orchestrator...")
            self.stop_all_watchers()
            logger.info("Gold Tier orchestrator stopped")


def main():
    """Main entry point."""
    import argparse
    from datetime import timedelta

    parser = argparse.ArgumentParser(description='Gold Tier Orchestrator')
    parser.add_argument(
        '--vault-path',
        default=os.path.expanduser('~/AI_Employee_Vault'),
        help='Path to AI Employee Vault'
    )
    parser.add_argument(
        '--check-interval',
        type=int,
        default=60,
        help='Health check interval in seconds (default: 60)'
    )
    parser.add_argument(
        '--status',
        action='store_true',
        help='Show status and exit'
    )

    args = parser.parse_args()

    # Initialize orchestrator
    orchestrator = GoldTierOrchestrator(args.vault_path)

    if args.status:
        # Show status and exit
        status = orchestrator.get_status()
        print("\n" + "=" * 80)
        print("GOLD TIER STATUS")
        print("=" * 80)
        print(f"\nTimestamp: {status['timestamp']}")
        print("\nWatchers:")
        for name, info in status['watchers'].items():
            status_icon = "[OK]" if info['running'] else "[--]"
            print(f"  {status_icon} {name}: {'Running' if info['running'] else 'Stopped'} (PID: {info['pid']}, Restarts: {info['restart_count']})")
        print("\nBusiness Intelligence:")
        print(f"  Last Run: {status['business_intelligence']['last_run']}")
        print(f"  Next Run: {status['business_intelligence']['next_run']}")
        print("=" * 80 + "\n")
        sys.exit(0)

    # Run orchestrator
    orchestrator.run(check_interval=args.check_interval)


if __name__ == "__main__":
    main()
