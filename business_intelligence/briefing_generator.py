"""
Briefing Generator - Creates executive briefing from analysis results
Generates markdown CEO briefing with insights and recommendations.

Generated: 2026-03-11
Feature: Gold Tier - Business Intelligence Engine
"""

import os
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BriefingGenerator:
    """
    Generates executive briefings from analysis results.

    Output Format:
    - Executive summary
    - Key metrics dashboard
    - Detailed analysis by area
    - Top insights and recommendations
    - Action items
    """

    def __init__(self, vault_path: str):
        """Initialize briefing generator."""
        self.vault_path = Path(vault_path)
        self.briefings_path = self.vault_path / "Briefings"
        self.briefings_path.mkdir(parents=True, exist_ok=True)

        logger.info("BriefingGenerator initialized")

    def format_executive_summary(self, results: Dict[str, Any]) -> str:
        """
        Format executive summary section.

        Args:
            results: Analysis results

        Returns:
            str: Formatted executive summary
        """
        overall_score = results.get('overall_score', 0)
        overall_grade = results.get('overall_grade', 'N/A')
        period = results.get('period', 7)

        end_date = datetime.now()
        start_date = end_date - timedelta(days=period)

        summary = f"""# Weekly Business Briefing

**Period**: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')} ({period} days)
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M')}
**Overall Health Score**: {overall_score:.1f}/100 (Grade: {overall_grade})

---

## Executive Summary

"""

        # Determine overall status message
        if overall_score >= 90:
            summary += "🟢 **Excellent Performance** - Business is performing exceptionally well across all areas.\n\n"
        elif overall_score >= 80:
            summary += "🟢 **Strong Performance** - Business is performing well with minor areas for improvement.\n\n"
        elif overall_score >= 70:
            summary += "🟡 **Good Performance** - Business is on track with some areas requiring attention.\n\n"
        elif overall_score >= 60:
            summary += "🟡 **Fair Performance** - Business needs improvement in several key areas.\n\n"
        else:
            summary += "🔴 **Needs Attention** - Business requires immediate action in multiple critical areas.\n\n"

        return summary

    def format_metrics_dashboard(self, results: Dict[str, Any]) -> str:
        """
        Format key metrics dashboard.

        Args:
            results: Analysis results

        Returns:
            str: Formatted metrics dashboard
        """
        analyses = results.get('analyses', {})

        financial = analyses.get('financial', {}).get('metrics', {})
        social = analyses.get('social_media', {}).get('metrics', {})
        time_util = analyses.get('time_utilization', {}).get('metrics', {})
        operational = analyses.get('operational', {}).get('metrics', {})

        dashboard = """## Key Metrics Dashboard

### Financial
| Metric | Value |
|--------|-------|
| Revenue | ${:,.2f} |
| Expenses | ${:,.2f} |
| Net Income | ${:,.2f} |
| Profit Margin | {:.1f}% |

### Social Media
| Metric | Value |
|--------|-------|
| Total Engagement | {:,} |
| Posts Published | {} |
| Avg Engagement/Post | {:.1f} |
| Response Rate (1h) | N/A |

### Time Utilization
| Metric | Value |
|--------|-------|
| Meeting Hours | {:.1f}h |
| Free Hours | {:.1f}h |
| Utilization Rate | {:.1f}% |
| Task Completion | {:.0%} |

### Operational
| Metric | Value |
|--------|-------|
| System Uptime | {:.1f}% |
| Errors (24h) | {} |
| Email Response Time | {:.0f} min |
| Response Rate (1h) | {:.0f}% |

---

""".format(
            financial.get('total_revenue', 0),
            financial.get('total_expenses', 0),
            financial.get('net_income', 0),
            financial.get('profit_margin', 0),
            social.get('total_engagement', 0),
            social.get('total_posts', 0),
            social.get('avg_engagement_per_post', 0),
            time_util.get('meeting_hours', 0),
            time_util.get('free_hours', 0),
            time_util.get('utilization_rate', 0),
            time_util.get('task_completion_rate', 0),
            operational.get('system_uptime', 0),
            operational.get('errors_24h', 0),
            operational.get('email_response_time', 0),
            operational.get('response_rate_1h', 0)
        )

        return dashboard

    def format_detailed_analysis(self, results: Dict[str, Any]) -> str:
        """
        Format detailed analysis by area.

        Args:
            results: Analysis results

        Returns:
            str: Formatted detailed analysis
        """
        analyses = results.get('analyses', {})

        detailed = "## Detailed Analysis\n\n"

        # Financial Analysis
        financial = analyses.get('financial', {})
        detailed += f"""### 💰 Financial Health: {financial.get('health_status', 'Unknown').title()}

"""
        if financial.get('insights'):
            detailed += "**Key Insights:**\n"
            for insight in financial.get('insights', []):
                detailed += f"- {insight}\n"
            detailed += "\n"

        # Social Media Analysis
        social = analyses.get('social_media', {})
        detailed += f"""### 📱 Social Media Performance: {social.get('performance', 'Unknown').title()}

"""
        if social.get('insights'):
            detailed += "**Key Insights:**\n"
            for insight in social.get('insights', []):
                detailed += f"- {insight}\n"
            detailed += "\n"

        # Time Utilization Analysis
        time_util = analyses.get('time_utilization', {})
        detailed += f"""### ⏰ Time Utilization: {time_util.get('productivity', 'Unknown').title()}

"""
        if time_util.get('insights'):
            detailed += "**Key Insights:**\n"
            for insight in time_util.get('insights', []):
                detailed += f"- {insight}\n"
            detailed += "\n"

        # Operational Efficiency Analysis
        operational = analyses.get('operational', {})
        detailed += f"""### ⚙️ Operational Efficiency: {operational.get('efficiency', 'Unknown').title()}

"""
        if operational.get('insights'):
            detailed += "**Key Insights:**\n"
            for insight in operational.get('insights', []):
                detailed += f"- {insight}\n"
            detailed += "\n"

        detailed += "---\n\n"
        return detailed

    def format_recommendations(self, results: Dict[str, Any]) -> str:
        """
        Format top recommendations.

        Args:
            results: Analysis results

        Returns:
            str: Formatted recommendations
        """
        analyses = results.get('analyses', {})

        # Collect all recommendations
        all_recommendations = []

        for area_name, analysis in analyses.items():
            recommendations = analysis.get('recommendations', [])
            for rec in recommendations:
                all_recommendations.append({
                    'area': area_name.replace('_', ' ').title(),
                    'recommendation': rec
                })

        if not all_recommendations:
            return "## Recommendations\n\nNo specific recommendations at this time. Continue current operations.\n\n---\n\n"

        recommendations_text = "## 🎯 Top Recommendations\n\n"

        # Prioritize recommendations (in production, use ML or rules)
        for i, rec in enumerate(all_recommendations[:5], 1):
            recommendations_text += f"{i}. **{rec['area']}**: {rec['recommendation']}\n"

        recommendations_text += "\n---\n\n"
        return recommendations_text

    def format_action_items(self, results: Dict[str, Any]) -> str:
        """
        Format action items section.

        Args:
            results: Analysis results

        Returns:
            str: Formatted action items
        """
        analyses = results.get('analyses', {})

        action_items = "## ✅ Action Items\n\n"

        # Generate action items from recommendations
        financial = analyses.get('financial', {})
        if financial.get('health_status') in ['poor', 'fair']:
            action_items += "- [ ] Review financial performance and implement cost reduction measures\n"

        social = analyses.get('social_media', {})
        if social.get('performance') in ['poor', 'fair']:
            action_items += "- [ ] Develop improved social media content strategy\n"

        time_util = analyses.get('time_utilization', {})
        if time_util.get('productivity') in ['poor', 'fair']:
            action_items += "- [ ] Optimize calendar and reduce meeting load\n"

        operational = analyses.get('operational', {})
        if operational.get('efficiency') in ['poor', 'fair']:
            action_items += "- [ ] Address system stability and error issues\n"

        # Always include review action
        action_items += "- [ ] Review this briefing and provide feedback\n"

        action_items += "\n---\n\n"
        return action_items

    def format_footer(self) -> str:
        """
        Format briefing footer.

        Returns:
            str: Formatted footer
        """
        footer = """## Notes

This briefing was automatically generated by the Business Intelligence Engine.

**Data Sources:**
- Odoo (Financial data)
- Facebook & Instagram (Social media metrics)
- Google Calendar (Time utilization)
- Email logs (Communication metrics)
- Task tracking (Productivity metrics)

**Next Briefing**: {next_date}

---

*Generated by Digital FTE - Gold Tier Business Intelligence*
""".format(next_date=(datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d'))

        return footer

    def generate_briefing(self, results: Dict[str, Any]) -> str:
        """
        Generate complete briefing document.

        Args:
            results: Analysis results

        Returns:
            str: Complete briefing markdown
        """
        try:
            logger.info("Generating briefing document")

            briefing = ""
            briefing += self.format_executive_summary(results)
            briefing += self.format_metrics_dashboard(results)
            briefing += self.format_detailed_analysis(results)
            briefing += self.format_recommendations(results)
            briefing += self.format_action_items(results)
            briefing += self.format_footer()

            logger.info("Briefing document generated")
            return briefing

        except Exception as e:
            logger.error(f"Error generating briefing: {e}")
            return "# Error\n\nFailed to generate briefing."

    def save_briefing(self, briefing: str) -> Path:
        """
        Save briefing to file.

        Args:
            briefing: Briefing markdown content

        Returns:
            Path: Path to saved briefing file
        """
        try:
            filename = f"{datetime.now().strftime('%Y-%m-%d')}_Weekly_Briefing.md"
            filepath = self.briefings_path / filename

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(briefing)

            logger.info(f"Briefing saved to {filepath}")
            return filepath

        except Exception as e:
            logger.error(f"Error saving briefing: {e}")
            raise

    def generate_and_save(self, results: Dict[str, Any]) -> Path:
        """
        Generate and save briefing in one step.

        Args:
            results: Analysis results

        Returns:
            Path: Path to saved briefing file
        """
        briefing = self.generate_briefing(results)
        filepath = self.save_briefing(briefing)
        return filepath


if __name__ == "__main__":
    from data_collector import DataCollector
    from analyzer import Analyzer

    vault_path = os.path.expanduser("~/AI_Employee_Vault")

    # Collect data
    collector = DataCollector(vault_path)
    dataset = collector.collect_all_data(days=7)

    # Analyze
    analyzer = Analyzer(vault_path)
    results = analyzer.analyze_all(dataset)

    # Generate briefing
    generator = BriefingGenerator(vault_path)
    filepath = generator.generate_and_save(results)

    print(f"Briefing generated: {filepath}")
