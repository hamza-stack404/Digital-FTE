"""
Helper script to create sample test files for the watcher
"""
import os
from pathlib import Path
from datetime import datetime

def create_sample_files():
    """Create various sample files to test the watcher."""

    monitor_dir = Path.home() / "DigitalFTE_Monitor"
    monitor_dir.mkdir(exist_ok=True)

    print(f"Creating sample files in: {monitor_dir}\n")

    # Sample 1: Simple text file
    sample1 = monitor_dir / "sample_email.txt"
    with open(sample1, 'w') as f:
        f.write(f"""From: boss@company.com
To: me@company.com
Subject: Urgent: Q1 Report Review Needed
Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Hi,

Please review the attached Q1 financial report by end of day tomorrow.
This is high priority and needs your immediate attention.

Key points to review:
- Revenue projections for Q2
- Budget allocation for new projects
- Cost reduction initiatives

Let me know if you have any questions.

Best regards,
Boss
""")
    print(f"✓ Created: {sample1.name}")

    # Sample 2: Meeting notes
    sample2 = monitor_dir / "meeting_notes.txt"
    with open(sample2, 'w') as f:
        f.write(f"""Meeting Notes - Project Kickoff
Date: {datetime.now().strftime('%Y-%m-%d')}

Attendees:
- John (Project Manager)
- Sarah (Developer)
- Mike (Designer)

Action Items:
1. Sarah: Set up development environment by Friday
2. Mike: Create initial mockups by next week
3. John: Schedule follow-up meeting for next Monday

Next Steps:
- Review project timeline
- Assign tasks in project management tool
- Set up communication channels
""")
    print(f"✓ Created: {sample2.name}")

    # Sample 3: Invoice
    sample3 = monitor_dir / "invoice_2026.txt"
    with open(sample3, 'w') as f:
        f.write(f"""INVOICE

Invoice #: INV-2026-001
Date: {datetime.now().strftime('%Y-%m-%d')}
Due Date: {datetime.now().strftime('%Y-%m-%d')}

Bill To:
Company Name
123 Business St
City, State 12345

Description                 Amount
---------------------------------
Consulting Services         $5,000
Software License            $1,200
Support & Maintenance       $800
---------------------------------
Total Due:                  $7,000

Payment Terms: Net 30
Please remit payment to: payments@vendor.com
""")
    print(f"✓ Created: {sample3.name}")

    # Sample 4: Newsletter (should be archived)
    sample4 = monitor_dir / "newsletter.txt"
    with open(sample4, 'w') as f:
        f.write(f"""FYI: Weekly Tech Newsletter
Date: {datetime.now().strftime('%Y-%m-%d')}

This week's highlights:
- New AI developments
- Industry trends
- Upcoming conferences

No action needed - for your information only.
""")
    print(f"✓ Created: {sample4.name}")

    print(f"\n✅ Created 4 sample files in {monitor_dir}")
    print("\nThese files will be detected by the watcher and processed into the Inbox.")
    print("Each file tests different routing scenarios:")
    print("  - sample_email.txt: High priority (from boss)")
    print("  - meeting_notes.txt: Action items (needs attention)")
    print("  - invoice_2026.txt: Financial document (needs review)")
    print("  - newsletter.txt: FYI only (should be archived)")

if __name__ == "__main__":
    create_sample_files()
