"""
Browser MCP Server - Provides calendar and web automation tools for Claude Code
Implements Model Context Protocol for Google Calendar and web data fetching.

Generated: 2026-03-11
Feature: Gold Tier - Browser MCP Server
"""

import asyncio
import os
import logging
from typing import List
from mcp.server import Server
from mcp.types import Tool, TextContent
from calendar_client import CalendarClient
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables from project root
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
env_path = os.path.join(project_root, '.env.gold')
if os.path.exists(env_path):
    load_dotenv(env_path)
    logger.info(f"Loaded environment from {env_path}")
else:
    logger.warning(f"Environment file not found: {env_path}")

# Initialize MCP server and Calendar client
app = Server("browser-mcp")
calendar = CalendarClient()


@app.list_tools()
async def list_tools() -> List[Tool]:
    """List available browser and calendar tools."""
    return [
        Tool(
            name="get_calendar_availability",
            description="Get calendar availability for a date range",
            inputSchema={
                "type": "object",
                "properties": {
                    "start_date": {
                        "type": "string",
                        "description": "Start date (YYYY-MM-DD)"
                    },
                    "end_date": {
                        "type": "string",
                        "description": "End date (YYYY-MM-DD)"
                    }
                },
                "required": ["start_date", "end_date"]
            }
        ),
        Tool(
            name="get_upcoming_events",
            description="Get upcoming calendar events",
            inputSchema={
                "type": "object",
                "properties": {
                    "days_ahead": {
                        "type": "integer",
                        "description": "Number of days to look ahead (default: 7)"
                    },
                    "max_results": {
                        "type": "integer",
                        "description": "Maximum number of events (default: 10)"
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="check_time_slot_available",
            description="Check if a specific time slot is available",
            inputSchema={
                "type": "object",
                "properties": {
                    "start_time": {
                        "type": "string",
                        "description": "Start time (ISO 8601 format)"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "End time (ISO 8601 format)"
                    }
                },
                "required": ["start_time", "end_time"]
            }
        ),
        Tool(
            name="get_working_hours",
            description="Detect typical working hours from calendar patterns",
            inputSchema={
                "type": "object",
                "properties": {
                    "lookback_days": {
                        "type": "integer",
                        "description": "Days of history to analyze (default: 30)"
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="detect_vacation_periods",
            description="Detect vacation periods from calendar",
            inputSchema={
                "type": "object",
                "properties": {
                    "lookback_days": {
                        "type": "integer",
                        "description": "Days of history to analyze (default: 90)"
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="suggest_meeting_times",
            description="Suggest available meeting times",
            inputSchema={
                "type": "object",
                "properties": {
                    "duration_minutes": {
                        "type": "integer",
                        "description": "Meeting duration in minutes"
                    },
                    "days_ahead": {
                        "type": "integer",
                        "description": "Days to look ahead (default: 7)"
                    },
                    "preferred_start_hour": {
                        "type": "integer",
                        "description": "Preferred start hour (0-23, default: 9)"
                    },
                    "preferred_end_hour": {
                        "type": "integer",
                        "description": "Preferred end hour (0-23, default: 17)"
                    }
                },
                "required": ["duration_minutes"]
            }
        ),
        Tool(
            name="fetch_web_data",
            description="Fetch data from a web page",
            inputSchema={
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "URL to fetch"
                    },
                    "selector": {
                        "type": "string",
                        "description": "Optional CSS selector to extract specific content"
                    }
                },
                "required": ["url"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> List[TextContent]:
    """Handle tool calls."""
    try:
        if name == "get_calendar_availability":
            result = calendar.get_calendar_availability(
                start_date=arguments['start_date'],
                end_date=arguments['end_date']
            )

            return [TextContent(
                type="text",
                text=f"📅 Calendar Availability\n\n"
                     f"**Period**: {result['start_date']} to {result['end_date']}\n"
                     f"**Total Hours**: {result['total_hours']:.1f}h\n"
                     f"**Busy Hours**: {result['busy_hours']:.1f}h\n"
                     f"**Free Hours**: {result['free_hours']:.1f}h\n"
                     f"**Utilization**: {result['utilization']:.1f}%\n\n"
                     f"**Busy Slots**: {len(result['busy_slots'])} time blocks"
            )]

        elif name == "get_upcoming_events":
            events = calendar.get_upcoming_events(
                days_ahead=arguments.get('days_ahead', 7),
                max_results=arguments.get('max_results', 10)
            )

            if not events:
                return [TextContent(
                    type="text",
                    text="📅 No upcoming events found"
                )]

            events_text = "\n\n".join([
                f"**{event['summary']}**\n"
                f"  📅 {event['start']} → {event['end']}\n"
                f"  📍 {event['location'] or 'No location'}\n"
                f"  👥 {len(event['attendees'])} attendees"
                for event in events
            ])

            return [TextContent(
                type="text",
                text=f"📅 Upcoming Events ({len(events)} found)\n\n{events_text}"
            )]

        elif name == "check_time_slot_available":
            result = calendar.check_time_slot_available(
                start_time=arguments['start_time'],
                end_time=arguments['end_time']
            )

            if result['available']:
                return [TextContent(
                    type="text",
                    text=f"✅ Time Slot Available\n\n"
                         f"**Start**: {result['start_time']}\n"
                         f"**End**: {result['end_time']}\n\n"
                         f"No conflicts found - this time slot is free!"
                )]
            else:
                conflicts_text = "\n".join([
                    f"  - {c['start']} → {c['end']}"
                    for c in result['conflicts']
                ])
                return [TextContent(
                    type="text",
                    text=f"❌ Time Slot Busy\n\n"
                         f"**Start**: {result['start_time']}\n"
                         f"**End**: {result['end_time']}\n\n"
                         f"**Conflicts**:\n{conflicts_text}"
                )]

        elif name == "get_working_hours":
            result = calendar.get_working_hours(
                lookback_days=arguments.get('lookback_days', 30)
            )

            hours_text = "\n".join([
                f"**{day}**: {info['typical_start']} - {info['typical_end']} "
                f"({info['event_count']} events)"
                for day, info in result['working_hours'].items()
            ])

            return [TextContent(
                type="text",
                text=f"⏰ Working Hours Pattern\n\n"
                     f"**Analysis Period**: Last {result['lookback_days']} days\n\n"
                     f"{hours_text}\n\n"
                     f"💡 Based on calendar event patterns"
            )]

        elif name == "detect_vacation_periods":
            vacations = calendar.detect_vacation_periods(
                lookback_days=arguments.get('lookback_days', 90)
            )

            if not vacations:
                return [TextContent(
                    type="text",
                    text=f"🏖️ No vacation periods detected in the last {arguments.get('lookback_days', 90)} days"
                )]

            vacation_text = "\n".join([
                f"**{v['summary']}**\n"
                f"  📅 {v['start']} → {v['end']}"
                for v in vacations
            ])

            return [TextContent(
                type="text",
                text=f"🏖️ Vacation Periods Detected ({len(vacations)} found)\n\n{vacation_text}"
            )]

        elif name == "suggest_meeting_times":
            preferred_hours = (
                arguments.get('preferred_start_hour', 9),
                arguments.get('preferred_end_hour', 17)
            )

            suggestions = calendar.suggest_meeting_times(
                duration_minutes=arguments['duration_minutes'],
                days_ahead=arguments.get('days_ahead', 7),
                preferred_hours=preferred_hours
            )

            if not suggestions:
                return [TextContent(
                    type="text",
                    text=f"❌ No available time slots found for {arguments['duration_minutes']} minute meeting"
                )]

            suggestions_text = "\n".join([
                f"{i+1}. {s['start']} → {s['end']} ({s['duration_minutes']} min)"
                for i, s in enumerate(suggestions)
            ])

            return [TextContent(
                type="text",
                text=f"💡 Meeting Time Suggestions\n\n"
                     f"**Duration**: {arguments['duration_minutes']} minutes\n"
                     f"**Preferred Hours**: {preferred_hours[0]}:00 - {preferred_hours[1]}:00\n\n"
                     f"**Available Slots**:\n{suggestions_text}"
            )]

        elif name == "fetch_web_data":
            result = calendar.fetch_web_data(
                url=arguments['url'],
                selector=arguments.get('selector')
            )

            if result['success']:
                content_preview = result['content'][:500] + "..." if len(result['content']) > 500 else result['content']
                return [TextContent(
                    type="text",
                    text=f"🌐 Web Data Fetched\n\n"
                         f"**URL**: {result['url']}\n"
                         f"**Title**: {result['title']}\n"
                         f"**Selector**: {result.get('selector', 'Full page')}\n\n"
                         f"**Content Preview**:\n{content_preview}"
                )]
            else:
                return [TextContent(
                    type="text",
                    text=f"❌ Failed to fetch web data\n\n"
                         f"**URL**: {result['url']}\n"
                         f"**Error**: {result['error']}"
                )]

        else:
            return [TextContent(
                type="text",
                text=f"❌ Unknown tool: {name}"
            )]

    except Exception as e:
        logger.error(f"Error executing tool {name}: {e}", exc_info=True)
        return [TextContent(
            type="text",
            text=f"❌ Error: {str(e)}"
        )]


if __name__ == "__main__":
    import mcp.server.stdio
    logger.info("Starting Browser MCP Server...")
    mcp.server.stdio.run(app)
