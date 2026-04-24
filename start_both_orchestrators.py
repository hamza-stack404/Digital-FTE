"""
Start both Gold and Silver orchestrators in separate processes.
This keeps them running continuously on Windows.
"""
import subprocess
import sys
import time
from pathlib import Path

def start_orchestrator(name, script_path):
    """Start an orchestrator in a new console window."""
    try:
        # Start in new console window that stays open
        if sys.platform == 'win32':
            subprocess.Popen(
                ['python', str(script_path)],
                creationflags=subprocess.CREATE_NEW_CONSOLE,
                cwd=script_path.parent
            )
        else:
            subprocess.Popen(
                ['python', str(script_path)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        print(f"[OK] Started {name} orchestrator")
        return True
    except Exception as e:
        print(f"[FAIL] Failed to start {name}: {e}")
        return False

def main():
    print("=" * 60)
    print("DIGITAL FTE - STARTING ORCHESTRATORS")
    print("=" * 60)
    print()

    project_root = Path(__file__).parent

    # Start Gold Tier orchestrator
    gold_script = project_root / 'orchestrator_gold.py'
    if gold_script.exists():
        start_orchestrator("Gold Tier", gold_script)
        time.sleep(2)
    else:
        print(f"✗ Gold orchestrator not found: {gold_script}")

    # Start Silver Tier orchestrator
    silver_script = project_root / 'scripts' / 'orchestrator.py'
    if silver_script.exists():
        start_orchestrator("Silver Tier", silver_script)
        time.sleep(2)
    else:
        print(f"✗ Silver orchestrator not found: {silver_script}")

    print()
    print("=" * 60)
    print("ORCHESTRATORS STARTED")
    print("=" * 60)
    print()
    print("Two new console windows should have opened.")
    print("Keep those windows open - they show live activity.")
    print()
    print("To verify they're running:")
    print("  python system_health_check.py")
    print()
    print("To stop them:")
    print("  Close the console windows or press Ctrl+C in each")
    print()

if __name__ == '__main__':
    main()
