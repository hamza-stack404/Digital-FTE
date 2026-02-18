"""
Filesystem Watcher
Monitors a specified directory for file creation/modification events and creates markdown files in the vault's Inbox.
"""
import os
import time
import json
import logging
from datetime import datetime
from pathlib import Path
import yaml
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(Path.home() / "AI_Employee_Vault" / "Logs" / f"{datetime.now().strftime('%Y%m%d')}_watcher.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class FileWatcherHandler(FileSystemEventHandler):
    """Handles file system events and creates markdown files in the vault."""

    def __init__(self, vault_path, monitored_directory):
        self.vault_path = Path(vault_path)
        self.monitored_directory = Path(monitored_directory)
        self.inbox_path = self.vault_path / "Inbox"

        # Ensure inbox directory exists
        self.inbox_path.mkdir(exist_ok=True)

        # Load or initialize processed files tracking
        self.state_file = self.vault_path / "Config" / "watcher_state.json"
        self.processed_files = self._load_processed_files()

        logger.info(f"Initialized watcher for: {monitored_directory}")

    def _load_processed_files(self):
        """Load the set of already processed files."""
        try:
            if self.state_file.exists():
                with open(self.state_file, 'r') as f:
                    return set(json.load(f))
            return set()
        except Exception as e:
            logger.error(f"Error loading processed files: {e}")
            return set()

    def _save_processed_files(self):
        """Save the set of processed files."""
        try:
            self.state_file.parent.mkdir(exist_ok=True)
            with open(self.state_file, 'w') as f:
                json.dump(list(self.processed_files), f)
        except Exception as e:
            logger.error(f"Error saving processed files: {e}")

    def _create_markdown_file(self, file_path, event_type):
        """Create a markdown file in the Inbox with YAML frontmatter."""
        try:
            # Generate unique filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            filename = f"{timestamp}_filesystem_{Path(file_path).stem}.md"
            markdown_path = self.inbox_path / filename

            # Get file stats
            stat = Path(file_path).stat()

            # Create YAML frontmatter
            frontmatter = {
                "created-at": datetime.now().isoformat() + "Z",
                "source-type": "filesystem",
                "file-path": str(file_path),
                "event-type": event_type,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat() + "Z",
                "status": "new"
            }

            # Try to read file content preview (handle potential encoding issues)
            content_preview = ""
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content_preview = f.read(500)
            except Exception as e:
                logger.warning(f"Could not read content of {file_path}: {e}")
                content_preview = f"[Content could not be read: {str(e)}]"

            # Create markdown content
            content = f"""---
{yaml.dump(frontmatter, default_flow_style=False)}
---

# File Event: {event_type}

**Original Path**: {file_path}
**Size**: {stat.st_size} bytes
**Modified**: {datetime.fromtimestamp(stat.st_mtime)}

## File Content Preview

```
{content_preview}...
```

## Action Required

Review this file event and determine appropriate action.
"""

            # Write the file
            with open(markdown_path, 'w', encoding='utf-8') as f:
                f.write(content)

            logger.info(f"Created markdown file: {markdown_path}")
            return True

        except Exception as e:
            logger.error(f"Error creating markdown file for {file_path}: {e}")
            return False

    def on_created(self, event):
        """Handle file creation events."""
        try:
            if not event.is_directory and str(event.src_path).endswith(('.txt', '.pdf', '.docx', '.xlsx', '.csv')):
                file_path = event.src_path
                if file_path not in self.processed_files:
                    logger.info(f"New file detected: {file_path}")
                    success = self._create_markdown_file(file_path, "created")
                    if success:
                        self.processed_files.add(file_path)
                        self._save_processed_files()
        except Exception as e:
            logger.error(f"Error in on_created handler: {e}")

    def on_modified(self, event):
        """Handle file modification events."""
        try:
            if not event.is_directory and str(event.src_path).endswith(('.txt', '.pdf', '.docx', '.xlsx', '.csv')):
                file_path = event.src_path
                # For modified events, we might want to track differently or ignore duplicates
                # For now, we'll process all modifications
                logger.info(f"File modified: {file_path}")
                success = self._create_markdown_file(file_path, "modified")
                if success:
                    self.processed_files.add(file_path)
                    self._save_processed_files()
        except Exception as e:
            logger.error(f"Error in on_modified handler: {e}")


def main():
    """Main function to start the filesystem watcher."""
    try:
        # Load configuration
        vault_path = os.getenv("VAULT_PATH", str(Path.home() / "AI_Employee_Vault"))
        watch_directory = os.getenv("WATCH_DIRECTORY", str(Path.home() / "DigitalFTE_Monitor"))

        logger.info(f"Starting filesystem watcher...")
        logger.info(f"Monitoring: {watch_directory}")
        logger.info(f"Vault: {vault_path}")

        # Verify directories exist
        vault_path_obj = Path(vault_path)
        watch_dir_obj = Path(watch_directory)

        if not vault_path_obj.exists():
            logger.error(f"Vault path does not exist: {vault_path}")
            return

        if not watch_dir_obj.exists():
            logger.error(f"Watch directory does not exist: {watch_directory}")
            return

        # Create event handler
        event_handler = FileWatcherHandler(vault_path, watch_directory)

        # Create observer
        observer = Observer()
        observer.schedule(event_handler, watch_directory, recursive=False)

        # Start the observer
        observer.start()
        logger.info("Filesystem watcher started. Press Ctrl+C to stop.")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
            logger.info("Stopping filesystem watcher...")

        observer.join()
        logger.info("Filesystem watcher stopped.")

    except Exception as e:
        logger.error(f"Critical error in main: {e}")
        raise


if __name__ == "__main__":
    main()
