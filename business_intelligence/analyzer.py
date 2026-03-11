"""
Analyzer - Analyzes collected data and generates insights
Produces actionable recommendations for business decisions.

Generated: 2026-03-11
Feature: Gold Tier - Business Intelligence Engine
"""

import os
import json
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class Analyzer:
    """
    Analyzes business data and generates insights.

    Analysis Areas:
    - Financial health and trends
    - Social media performance
    - Time utilization and productivity
    - Operational efficiency
    - Goal progress tracking
    """

    def __init__(self, vault_path: str):
        """Initialize analyzer."""
        self.vault_path = Path(vault_path)
        self.business_goals_path = self.vault_path / "Business_Goals"

        logger.info("Analyzer initialized")

    def load_business_goals(self) -> Dict[str, Any]:
        """
        Load business goals and KPIs.

        Returns:
            dict: Business goals and targets
        """
        try:
            goals_file = self.business_goals_path / "Business_Goals.md"
            kpis_file = self.business_goals_path / "KPIs.md"

            goals = {
                'revenue_target': 10000.0,  # Monthly
                'expense_target': 3000.0,   # Monthly
                'social_engagement_target': 1000,  # Weekly
                'response_time_target': 60,  # Minutes
                'task_completion_target': 0.90  # 90%
            }

            # In production, parse actual goals from files
            if goals_file.exists():
                # Parse goals
                pass

            logger.info("Loaded business goals")
            return goals

        except Exception as e:
            logger.error(f"Error loading business goals: {e}")
            return {}

    def analyze_financial_health(self, data: Dict[str, Any], goals: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze financial health and trends.

        Args:
            data: Financial data
            goals: Business goals

        Returns:
            dict: Financial analysis and insights
        """
        try:
            financial = data.get('financial', {})
            revenue = financial.get('revenue', {})
            expenses = financial.get('expenses', {})
            cash_flow = financial.get('cash_flow', {})

            # Calculate metrics
            total_revenue = revenue.get('total', 0.0)
            total_expenses = expenses.get('total', 0.0)
            net_income = total_revenue - total_expenses
            profit_margin = (net_income / total_revenue * 100) if total_revenue > 0 else 0

            # Compare to goals
            revenue_target = goals.get('revenue_target', 0)
            expense_target = goals.get('expense_target', 0)

            revenue_vs_target = (total_revenue / revenue_target * 100) if revenue_target > 0 else 0
            expense_vs_target = (total_expenses / expense_target * 100) if expense_target > 0 else 0

            # Determine health status
            if revenue_vs_target >= 100 and expense_vs_target <= 100:
                health_status = 'excellent'
            elif revenue_vs_target >= 80 and expense_vs_target <= 120:
                health_status = 'good'
            elif revenue_vs_target >= 60:
                health_status = 'fair'
            else:
                health_status = 'poor'

            analysis = {
                'health_status': health_status,
                'metrics': {
                    'total_revenue': total_revenue,
                    'total_expenses': total_expenses,
                    'net_income': net_income,
                    'profit_margin': profit_margin
                },
                'vs_goals': {
                    'revenue_achievement': revenue_vs_target,
                    'expense_control': expense_vs_target
                },
                'insights': [],
                'recommendations': []
            }

            # Generate insights
            if revenue_vs_target < 80:
                analysis['insights'].append(f"Revenue is {revenue_vs_target:.0f}% of target - below expectations")
                analysis['recommendations'].append("Focus on revenue-generating activities and client acquisition")

            if expense_vs_target > 120:
                analysis['insights'].append(f"Expenses are {expense_vs_target:.0f}% of target - over budget")
                analysis['recommendations'].append("Review and reduce non-essential expenses")

            if profit_margin < 20:
                analysis['insights'].append(f"Profit margin is {profit_margin:.1f}% - relatively low")
                analysis['recommendations'].append("Improve pricing or reduce costs to increase margins")

            outstanding = financial.get('outstanding', {})
            if outstanding.get('total_amount', 0) > total_revenue * 0.3:
                analysis['insights'].append("High outstanding receivables - cash flow risk")
                analysis['recommendations'].append("Prioritize collections and follow up on overdue invoices")

            logger.info(f"Financial health analysis complete: {health_status}")
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing financial health: {e}")
            return {}

    def analyze_social_media_performance(self, data: Dict[str, Any], goals: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze social media performance.

        Args:
            data: Social media data
            goals: Business goals

        Returns:
            dict: Social media analysis
        """
        try:
            social = data.get('social_media', {})
            facebook = social.get('facebook', {})
            instagram = social.get('instagram', {})

            # Calculate combined metrics
            total_engagement = facebook.get('total_engagement', 0) + instagram.get('total_engagement', 0)
            total_posts = facebook.get('posts', 0) + instagram.get('posts', 0)
            avg_engagement_per_post = total_engagement / total_posts if total_posts > 0 else 0

            # Compare to goals
            engagement_target = goals.get('social_engagement_target', 0)
            engagement_vs_target = (total_engagement / engagement_target * 100) if engagement_target > 0 else 0

            # Determine performance
            if engagement_vs_target >= 100:
                performance = 'excellent'
            elif engagement_vs_target >= 80:
                performance = 'good'
            elif engagement_vs_target >= 60:
                performance = 'fair'
            else:
                performance = 'poor'

            analysis = {
                'performance': performance,
                'metrics': {
                    'total_engagement': total_engagement,
                    'total_posts': total_posts,
                    'avg_engagement_per_post': avg_engagement_per_post,
                    'facebook_engagement_rate': facebook.get('engagement_rate', 0),
                    'instagram_engagement_rate': instagram.get('engagement_rate', 0)
                },
                'vs_goals': {
                    'engagement_achievement': engagement_vs_target
                },
                'insights': [],
                'recommendations': []
            }

            # Generate insights
            if total_posts == 0:
                analysis['insights'].append("No social media posts this period")
                analysis['recommendations'].append("Establish consistent posting schedule (3-5 posts per week)")

            if engagement_vs_target < 80:
                analysis['insights'].append(f"Engagement is {engagement_vs_target:.0f}% of target")
                analysis['recommendations'].append("Improve content quality and posting times based on audience activity")

            if instagram.get('engagement_rate', 0) > facebook.get('engagement_rate', 0) * 1.5:
                analysis['insights'].append("Instagram significantly outperforms Facebook")
                analysis['recommendations'].append("Allocate more resources to Instagram content creation")

            response_time = social.get('response_times', {}).get('average_minutes', 0)
            if response_time > 120:
                analysis['insights'].append(f"Average response time is {response_time:.0f} minutes - slow")
                analysis['recommendations'].append("Improve response times to under 60 minutes for better engagement")

            logger.info(f"Social media analysis complete: {performance}")
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing social media: {e}")
            return {}

    def analyze_time_utilization(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze time utilization and productivity.

        Args:
            data: Calendar and task data

        Returns:
            dict: Time utilization analysis
        """
        try:
            calendar = data.get('calendar', {})
            tasks = data.get('tasks', {})

            utilization = calendar.get('time_utilization', {})
            meeting_hours = utilization.get('meeting_hours', 0)
            free_hours = utilization.get('free_hours', 0)
            utilization_rate = utilization.get('utilization_rate', 0)

            task_completion_rate = tasks.get('tasks', {}).get('completion_rate', 0)

            # Determine productivity level
            if utilization_rate >= 60 and utilization_rate <= 80 and task_completion_rate >= 0.8:
                productivity = 'optimal'
            elif utilization_rate >= 40 and task_completion_rate >= 0.6:
                productivity = 'good'
            elif utilization_rate >= 20:
                productivity = 'fair'
            else:
                productivity = 'poor'

            analysis = {
                'productivity': productivity,
                'metrics': {
                    'meeting_hours': meeting_hours,
                    'free_hours': free_hours,
                    'utilization_rate': utilization_rate,
                    'task_completion_rate': task_completion_rate
                },
                'insights': [],
                'recommendations': []
            }

            # Generate insights
            if utilization_rate > 80:
                analysis['insights'].append(f"Calendar utilization is {utilization_rate:.0f}% - overbooked")
                analysis['recommendations'].append("Block focus time and reduce meeting load")

            if utilization_rate < 40:
                analysis['insights'].append(f"Calendar utilization is {utilization_rate:.0f}% - underutilized")
                analysis['recommendations'].append("Schedule more client meetings or business development activities")

            if task_completion_rate < 0.7:
                analysis['insights'].append(f"Task completion rate is {task_completion_rate:.0%} - below target")
                analysis['recommendations'].append("Review task prioritization and eliminate blockers")

            avg_meeting_duration = calendar.get('meetings', {}).get('average_duration_minutes', 0)
            if avg_meeting_duration > 60:
                analysis['insights'].append(f"Average meeting duration is {avg_meeting_duration:.0f} minutes - long")
                analysis['recommendations'].append("Aim for shorter, more focused meetings (30-45 minutes)")

            logger.info(f"Time utilization analysis complete: {productivity}")
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing time utilization: {e}")
            return {}

    def analyze_operational_efficiency(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze operational efficiency.

        Args:
            data: System health and email data

        Returns:
            dict: Operational efficiency analysis
        """
        try:
            system_health = data.get('system_health', {})
            email = data.get('email', {})

            uptime = system_health.get('uptime', {}).get('percentage', 0)
            errors = system_health.get('errors', {}).get('last_24h', 0)

            email_response_time = email.get('response_times', {}).get('average_minutes', 0)
            emails_within_1h = email.get('response_times', {}).get('within_1_hour', 0)
            total_emails = email.get('volume', {}).get('received', 1)
            response_rate_1h = (emails_within_1h / total_emails * 100) if total_emails > 0 else 0

            # Determine efficiency
            if uptime >= 95 and errors < 5 and response_rate_1h >= 80:
                efficiency = 'excellent'
            elif uptime >= 90 and errors < 10 and response_rate_1h >= 60:
                efficiency = 'good'
            elif uptime >= 80:
                efficiency = 'fair'
            else:
                efficiency = 'poor'

            analysis = {
                'efficiency': efficiency,
                'metrics': {
                    'system_uptime': uptime,
                    'errors_24h': errors,
                    'email_response_time': email_response_time,
                    'response_rate_1h': response_rate_1h
                },
                'insights': [],
                'recommendations': []
            }

            # Generate insights
            if uptime < 95:
                analysis['insights'].append(f"System uptime is {uptime:.1f}% - below target")
                analysis['recommendations'].append("Investigate and resolve system stability issues")

            if errors > 10:
                analysis['insights'].append(f"{errors} errors in last 24 hours - high error rate")
                analysis['recommendations'].append("Review error logs and implement fixes for recurring issues")

            if response_rate_1h < 70:
                analysis['insights'].append(f"Only {response_rate_1h:.0f}% of emails responded within 1 hour")
                analysis['recommendations'].append("Improve email monitoring and response automation")

            logger.info(f"Operational efficiency analysis complete: {efficiency}")
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing operational efficiency: {e}")
            return {}

    def generate_overall_score(self, analyses: Dict[str, Dict[str, Any]]) -> Tuple[float, str]:
        """
        Generate overall business health score.

        Args:
            analyses: All analysis results

        Returns:
            tuple: (score 0-100, grade A-F)
        """
        try:
            # Weight different areas
            weights = {
                'financial': 0.40,
                'social_media': 0.20,
                'time_utilization': 0.20,
                'operational': 0.20
            }

            # Status to score mapping
            status_scores = {
                'excellent': 100,
                'optimal': 100,
                'good': 80,
                'fair': 60,
                'poor': 40
            }

            # Calculate weighted score
            total_score = 0
            for area, weight in weights.items():
                analysis = analyses.get(area, {})
                status = analysis.get('health_status') or analysis.get('performance') or analysis.get('productivity') or analysis.get('efficiency', 'fair')
                score = status_scores.get(status, 60)
                total_score += score * weight

            # Determine grade
            if total_score >= 90:
                grade = 'A'
            elif total_score >= 80:
                grade = 'B'
            elif total_score >= 70:
                grade = 'C'
            elif total_score >= 60:
                grade = 'D'
            else:
                grade = 'F'

            logger.info(f"Overall score: {total_score:.1f} (Grade: {grade})")
            return total_score, grade

        except Exception as e:
            logger.error(f"Error generating overall score: {e}")
            return 0.0, 'F'

    def analyze_all(self, dataset: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform complete analysis on dataset.

        Args:
            dataset: Complete data from collector

        Returns:
            dict: Complete analysis results
        """
        try:
            logger.info("Starting comprehensive analysis")

            # Load business goals
            goals = self.load_business_goals()

            # Perform all analyses
            analyses = {
                'financial': self.analyze_financial_health(dataset, goals),
                'social_media': self.analyze_social_media_performance(dataset, goals),
                'time_utilization': self.analyze_time_utilization(dataset),
                'operational': self.analyze_operational_efficiency(dataset)
            }

            # Generate overall score
            overall_score, grade = self.generate_overall_score(analyses)

            # Compile results
            results = {
                'analysis_timestamp': datetime.now().isoformat(),
                'period': dataset.get('period_days', 7),
                'overall_score': overall_score,
                'overall_grade': grade,
                'analyses': analyses,
                'business_goals': goals
            }

            logger.info("Comprehensive analysis complete")
            return results

        except Exception as e:
            logger.error(f"Error in comprehensive analysis: {e}")
            return {}


if __name__ == "__main__":
    from data_collector import DataCollector

    vault_path = os.path.expanduser("~/AI_Employee_Vault")

    # Collect data
    collector = DataCollector(vault_path)
    dataset = collector.collect_all_data(days=7)

    # Analyze
    analyzer = Analyzer(vault_path)
    results = analyzer.analyze_all(dataset)

    print(f"Overall Score: {results.get('overall_score', 0):.1f}")
    print(f"Overall Grade: {results.get('overall_grade', 'N/A')}")
