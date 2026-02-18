"""
Test script for filesystem watcher
Creates test files to verify the watcher is working properly.
"""
import os
import time
from pathlib import Path
import tempfile

def test_filesystem_watcher():
    """Test the filesystem watcher by creating test files."""

    # Use the default monitored directory
    test_dir = Path.home() / "DigitalFTE_Monitor"

    print(f"Testing filesystem watcher in: {test_dir}")
    print("Make sure the watcher is running in another terminal...")
    print("Press Enter when watcher is started:")
    input()

    # Create a test file
    timestamp = int(time.time())
    test_file = test_dir / f"test_file_{timestamp}.txt"

    with open(test_file, 'w') as f:
        f.write(f"This is a test file created at {time.ctime()}\n")
        f.write("This should trigger the filesystem watcher.\n")
        f.write("The watcher should create a markdown file in the Inbox folder.\n")

    print(f"Created test file: {test_file}")
    print("Waiting 10 seconds for watcher to process...")
    time.sleep(10)

    # Check if a corresponding markdown file appeared in the Inbox
    vault_path = Path.home() / "AI_Employee_Vault"
    inbox_path = vault_path / "Inbox"

    markdown_files = list(inbox_path.glob(f"*filesystem*test_file_{timestamp}*.md"))

    if markdown_files:
        print(f"SUCCESS: Found markdown file in Inbox: {markdown_files[0]}")
        print("File watcher is working correctly!")

        # Show the content of the created file
        with open(markdown_files[0], 'r') as f:
            content = f.read()
            print("\nContent of created markdown file:")
            print("-" * 40)
            print(content[:500])  # First 500 chars
            print("-" * 40)
    else:
        print(f"FAILURE: No corresponding markdown file found in {inbox_path}")
        print("Available files in Inbox:")
        for f in inbox_path.iterdir():
            print(f"  - {f.name}")

    # Clean up test file
    test_file.unlink()
    print(f"\nCleaned up test file: {test_file}")

if __name__ == "__main__":
    test_filesystem_watcher()
