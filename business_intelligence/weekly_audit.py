"""
Weekly Audit Script - Orchestrates Business Intelligence data collection and analysis
Runs weekly to generate CEO briefing.

Generated: 2026-03-11
Feature: Gold Tier - Business Intelligence Engine
"""

import os
import sys
import logging
from datetime import datetime
from pathlib import Path

# Add business_intelligence to path
sys.path.insert(0, str(Path(__file__).parent))

from data_collector import DataCollector
from analyzer import Analyzer
from briefing_generator import BriefingGenerator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.expanduser('~/AI_Employee_Vault/Logs/weekly_audit.log')),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def run_weekly_audit(vault_path: str, days: int = 7) -> bool:
    """
    Run complete weekly audit and generate briefing.

    Args:
        vault_path: Path to AI Employee Vault
        days: Number of days to analyze (default: 7)

    Returns:
        bool: Success status
    """
    try:
        logger.info("=" * 80)
        logger.info("STARTING WEEKLY BUSINESS AUDIT")
        logger.info("=" * 80)
        logger.info(f"Vault Path: {vault_path}")
        logger.info(f"Analysis Period: {days} days")
        logger.info(f"Timestamp: {datetime.now().isoformat()}")

        # Step 1: Data Collection
        logger.info("\n[1/3] Collecting data from all sources...")
        collector = DataCollector(vault_path)
        dataset = collector.collect_all_data(days=days)

        if not dataset:
            logger.error("Data collection failed - no dataset returned")
            return False

        logger.info(f"✓ Data collection complete")
        logger.info(f"  - Financial data: {len(dataset.get('financial', {}))} metrics")
        logger.info(f"  - Social media data: {len(dataset.get('social_media', {}))} platforms")
        logger.info(f"  - Calendar data: {len(dataset.get('calendar', {}))} metrics")
        logger.info(f"  - Email data: {len(dataset.get('email', {}))} metrics")
        logger.info(f"  - Task data: {len(dataset.get('tasks', {}))} metrics")
        logger.info(f"  - System health: {len(dataset.get('system_health', {}))} components")

        # Step 2: Analysis
        logger.info("\n[2/3] Analyzing data and generating insights...")
        analyzer = Analyzer(vault_path)
        results = analyzer.analyze_all(dataset)

        if not results:
            logger.error("Analysis failed - no results returned")
            return False

        overall_score = results.get('overall_score', 0)
        overall_grade = results.get('overall_grade', 'N/A')

        logger.info(f"✓ Analysis complete")
        logger.info(f"  - Overall Score: {overall_score:.1f}/100")
        logger.info(f"  - Overall Grade: {overall_grade}")
        logger.info(f"  - Financial Health: {results.get('analyses', {}).get('financial', {}).get('health_status', 'Unknown')}")
        logger.info(f"  - Social Performance: {results.get('analyses', {}).get('social_media', {}).get('performance', 'Unknown')}")
        logger.info(f"  - Time Productivity: {results.get('analyses', {}).get('time_utilization', {}).get('productivity', 'Unknown')}")
        logger.info(f"  - Operational Efficiency: {results.get('analyses', {}).get('operational', {}).get('efficiency', 'Unknown')}")

        # Step 3: Briefing Generation
        logger.info("\n[3/3] Generating CEO briefing...")
        generator = BriefingGenerator(vault_path)
        briefing_path = generator.generate_and_save(results)

        logger.info(f"✓ Briefing generated and saved")
        logger.info(f"  - File: {briefing_path}")
        logger.info(f"  - Size: {briefing_path.stat().st_size} bytes")

        # Summary
        logger.info("\n" + "=" * 80)
        logger.info("WEEKLY AUDIT COMPLETE")
        logger.info("=" * 80)
        logger.info(f"Status: SUCCESS")
        logger.info(f"Overall Score: {overall_score:.1f}/100 (Grade: {overall_grade})")
        logger.info(f"Briefing: {briefing_path}")
        logger.info(f"Next Audit: {(datetime.now().timestamp() + 7*24*60*60)}")
        logger.info("=" * 80)

        return True

    except Exception as e:
        logger.error(f"\n{'='*80}")
        logger.error(f"WEEKLY AUDIT FAILED")
        logger.error(f"{'='*80}")
        logger.error(f"Error: {e}", exc_info=True)
        logger.error(f"{'='*80}")
        return False


def main():
    """Main entry point for weekly audit."""
    import argparse

    parser = argparse.ArgumentParser(description='Run weekly business intelligence audit')
    parser.add_argument(
        '--vault-path',
        default=os.path.expanduser('~/AI_Employee_Vault'),
        help='Path to AI Employee Vault (default: ~/AI_Employee_Vault)'
    )
    parser.add_argument(
        '--days',
        type=int,
        default=7,
        help='Number of days to analyze (default: 7)'
    )
    parser.add_argument(
        '--test',
        action='store_true',
        help='Run in test mode with sample data'
    )

    args = parser.parse_args()

    # Verify vault path exists
    vault_path = Path(args.vault_path)
    if not vault_path.exists():
        logger.error(f"Vault path does not exist: {vault_path}")
        logger.error("Please create the vault directory or specify correct path with --vault-path")
        sys.exit(1)

    # Run audit
    success = run_weekly_audit(str(vault_path), days=args.days)

    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
