"""
Calendar and Browser Client for Google Calendar API and Web Automation
Handles calendar queries, availability checks, and web data fetching.

Generated: 2026-03-11
Feature: Gold Tier - Browser MCP Integration
"""

import os
import logging
import pickle
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from playwright.sync_api import sync_playwright

logger = logging.getLogger(__name__)

# Google Calendar API scopes
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']


class CalendarClient:
    """
    Google Calendar API client for availability and scheduling.

    Provides methods for:
    - Calendar event queries
    - Availability checking
    - Working hours detection
    - Vacation period detection
    - Meeting time suggestions
    - Web data fetching with Playwright
    """

    def __init__(self):
        """Initialize calendar client with OAuth2 credentials."""
        # Use project root directory (2 levels up from this file)
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        self.credentials_path = os.path.join(project_root, 'google_credentials.json')
        self.token_path = os.path.join(project_root, '.google_token.pickle')
        self.creds = None
        self.service = None

        logger.info("CalendarClient initialized")

    def authenticate(self) -> bool:
        """
        Authenticate with Google Calendar API using OAuth2.

        Returns:
            bool: True if authentication successful
        """
        try:
            # Load existing token
            if os.path.exists(self.token_path):
                with open(self.token_path, 'rb') as token:
                    self.creds = pickle.load(token)

            # Refresh or create new credentials
            if not self.creds or not self.creds.valid:
                if self.creds and self.creds.expired and self.creds.refresh_token:
                    self.creds.refresh(Request())
                else:
                    if not os.path.exists(self.credentials_path):
                        raise FileNotFoundError(
                            f"Google credentials file not found: {self.credentials_path}\n"
                            "Download from Google Cloud Console and save to this path."
                        )

                    flow = InstalledAppFlow.from_client_secrets_file(
                        self.credentials_path, SCOPES
                    )
                    self.creds = flow.run_local_server(port=0)

                # Save credentials for next run
                with open(self.token_path, 'wb') as token:
                    pickle.dump(self.creds, token)

            # Build service
            self.service = build('calendar', 'v3', credentials=self.creds)
            logger.info("Google Calendar authentication successful")
            return True

        except Exception as e:
            logger.error(f"Authentication error: {e}")
            raise

    # ==================== Calendar Queries ====================

    def get_upcoming_events(
        self,
        days_ahead: int = 7,
        max_results: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Get upcoming calendar events.

        Args:
            days_ahead: Number of days to look ahead
            max_results: Maximum number of events to return

        Returns:
            list: List of event dictionaries
        """
        try:
            if not self.service:
                self.authenticate()

            now = datetime.utcnow()
            time_min = now.isoformat() + 'Z'
            time_max = (now + timedelta(days=days_ahead)).isoformat() + 'Z'

            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=time_min,
                timeMax=time_max,
                maxResults=max_results,
                singleEvents=True,
                orderBy='startTime'
            ).execute()

            events = events_result.get('items', [])

            formatted_events = []
            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                end = event['end'].get('dateTime', event['end'].get('date'))

                formatted_events.append({
                    'id': event['id'],
                    'summary': event.get('summary', 'No Title'),
                    'start': start,
                    'end': end,
                    'location': event.get('location', ''),
                    'description': event.get('description', ''),
                    'attendees': [a.get('email') for a in event.get('attendees', [])]
                })

            logger.info(f"Retrieved {len(formatted_events)} upcoming events")
            return formatted_events

        except HttpError as e:
            logger.error(f"Calendar API error: {e}")
            raise

    def get_calendar_availability(
        self,
        start_date: str,
        end_date: str
    ) -> Dict[str, Any]:
        """
        Get calendar availability for date range.

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            dict: Availability summary with busy/free slots
        """
        try:
            if not self.service:
                self.authenticate()

            # Parse dates
            start_dt = datetime.fromisoformat(start_date)
            end_dt = datetime.fromisoformat(end_date)

            # Query freebusy
            body = {
                "timeMin": start_dt.isoformat() + 'Z',
                "timeMax": end_dt.isoformat() + 'Z',
                "items": [{"id": "primary"}]
            }

            freebusy_result = self.service.freebusy().query(body=body).execute()
            busy_times = freebusy_result['calendars']['primary'].get('busy', [])

            # Calculate statistics
            total_hours = (end_dt - start_dt).total_seconds() / 3600
            busy_hours = sum([
                (datetime.fromisoformat(slot['end'].replace('Z', '')) -
                 datetime.fromisoformat(slot['start'].replace('Z', ''))).total_seconds() / 3600
                for slot in busy_times
            ])
            free_hours = total_hours - busy_hours

            result = {
                'start_date': start_date,
                'end_date': end_date,
                'total_hours': total_hours,
                'busy_hours': busy_hours,
                'free_hours': free_hours,
                'utilization': (busy_hours / total_hours * 100) if total_hours > 0 else 0,
                'busy_slots': busy_times
            }

            logger.info(f"Availability: {free_hours:.1f}h free, {busy_hours:.1f}h busy")
            return result

        except Exception as e:
            logger.error(f"Error getting availability: {e}")
            raise

    def check_time_slot_available(
        self,
        start_time: str,
        end_time: str
    ) -> Dict[str, Any]:
        """
        Check if specific time slot is available.

        Args:
            start_time: Start time (ISO 8601 format)
            end_time: End time (ISO 8601 format)

        Returns:
            dict: Availability status and conflicting events
        """
        try:
            if not self.service:
                self.authenticate()

            body = {
                "timeMin": start_time,
                "timeMax": end_time,
                "items": [{"id": "primary"}]
            }

            freebusy_result = self.service.freebusy().query(body=body).execute()
            busy_times = freebusy_result['calendars']['primary'].get('busy', [])

            is_available = len(busy_times) == 0

            result = {
                'available': is_available,
                'start_time': start_time,
                'end_time': end_time,
                'conflicts': busy_times
            }

            logger.info(f"Time slot {'available' if is_available else 'busy'}")
            return result

        except Exception as e:
            logger.error(f"Error checking time slot: {e}")
            raise

    # ==================== Pattern Detection ====================

    def get_working_hours(
        self,
        lookback_days: int = 30
    ) -> Dict[str, Any]:
        """
        Detect typical working hours from calendar patterns.

        Args:
            lookback_days: Days of history to analyze

        Returns:
            dict: Working hours pattern by day of week
        """
        try:
            if not self.service:
                self.authenticate()

            now = datetime.utcnow()
            time_min = (now - timedelta(days=lookback_days)).isoformat() + 'Z'
            time_max = now.isoformat() + 'Z'

            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=time_min,
                timeMax=time_max,
                singleEvents=True,
                orderBy='startTime'
            ).execute()

            events = events_result.get('items', [])

            # Analyze event times by day of week
            day_hours = {i: [] for i in range(7)}  # 0=Monday, 6=Sunday

            for event in events:
                start_str = event['start'].get('dateTime')
                if not start_str:
                    continue

                start_dt = datetime.fromisoformat(start_str.replace('Z', ''))
                day_of_week = start_dt.weekday()
                hour = start_dt.hour + start_dt.minute / 60

                day_hours[day_of_week].append(hour)

            # Calculate typical start/end for each day
            working_hours = {}
            day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

            for day, hours in day_hours.items():
                if hours:
                    working_hours[day_names[day]] = {
                        'typical_start': f"{int(min(hours)):02d}:00",
                        'typical_end': f"{int(max(hours)) + 1:02d}:00",
                        'event_count': len(hours)
                    }
                else:
                    working_hours[day_names[day]] = {
                        'typical_start': 'No data',
                        'typical_end': 'No data',
                        'event_count': 0
                    }

            logger.info("Working hours pattern detected")
            return {
                'lookback_days': lookback_days,
                'working_hours': working_hours
            }

        except Exception as e:
            logger.error(f"Error detecting working hours: {e}")
            raise

    def detect_vacation_periods(
        self,
        lookback_days: int = 90
    ) -> List[Dict[str, Any]]:
        """
        Detect vacation periods from calendar.

        Args:
            lookback_days: Days of history to analyze

        Returns:
            list: Detected vacation periods
        """
        try:
            if not self.service:
                self.authenticate()

            now = datetime.utcnow()
            time_min = (now - timedelta(days=lookback_days)).isoformat() + 'Z'
            time_max = now.isoformat() + 'Z'

            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=time_min,
                timeMax=time_max,
                singleEvents=True,
                orderBy='startTime'
            ).execute()

            events = events_result.get('items', [])

            # Look for vacation indicators
            vacation_keywords = ['vacation', 'holiday', 'pto', 'out of office', 'ooo', 'leave']
            vacations = []

            for event in events:
                summary = event.get('summary', '').lower()
                if any(keyword in summary for keyword in vacation_keywords):
                    start = event['start'].get('dateTime', event['start'].get('date'))
                    end = event['end'].get('dateTime', event['end'].get('date'))

                    vacations.append({
                        'summary': event.get('summary'),
                        'start': start,
                        'end': end,
                        'type': 'vacation'
                    })

            logger.info(f"Detected {len(vacations)} vacation periods")
            return vacations

        except Exception as e:
            logger.error(f"Error detecting vacations: {e}")
            raise

    def suggest_meeting_times(
        self,
        duration_minutes: int,
        days_ahead: int = 7,
        preferred_hours: Optional[tuple] = None
    ) -> List[Dict[str, str]]:
        """
        Suggest available meeting times.

        Args:
            duration_minutes: Meeting duration in minutes
            days_ahead: Days to look ahead
            preferred_hours: Tuple of (start_hour, end_hour) for preferred time range

        Returns:
            list: Suggested time slots
        """
        try:
            if not self.service:
                self.authenticate()

            if not preferred_hours:
                preferred_hours = (9, 17)  # 9 AM to 5 PM default

            now = datetime.utcnow()
            suggestions = []

            for day_offset in range(days_ahead):
                check_date = now + timedelta(days=day_offset)

                # Skip weekends
                if check_date.weekday() >= 5:
                    continue

                # Check each hour in preferred range
                for hour in range(preferred_hours[0], preferred_hours[1]):
                    start_time = check_date.replace(hour=hour, minute=0, second=0, microsecond=0)
                    end_time = start_time + timedelta(minutes=duration_minutes)

                    # Check availability
                    result = self.check_time_slot_available(
                        start_time.isoformat() + 'Z',
                        end_time.isoformat() + 'Z'
                    )

                    if result['available']:
                        suggestions.append({
                            'start': start_time.isoformat(),
                            'end': end_time.isoformat(),
                            'duration_minutes': duration_minutes
                        })

                        # Limit suggestions
                        if len(suggestions) >= 5:
                            return suggestions

            logger.info(f"Generated {len(suggestions)} meeting time suggestions")
            return suggestions

        except Exception as e:
            logger.error(f"Error suggesting meeting times: {e}")
            raise

    # ==================== Web Data Fetching ====================

    def fetch_web_data(
        self,
        url: str,
        selector: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Fetch data from web page using Playwright.

        Args:
            url: URL to fetch
            selector: Optional CSS selector to extract specific content

        Returns:
            dict: Fetched content and metadata
        """
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()

                # Navigate to URL
                page.goto(url, wait_until='networkidle')

                # Extract content
                if selector:
                    content = page.query_selector(selector)
                    text = content.inner_text() if content else None
                else:
                    text = page.content()

                title = page.title()

                browser.close()

                result = {
                    'success': True,
                    'url': url,
                    'title': title,
                    'content': text,
                    'selector': selector
                }

                logger.info(f"Fetched web data from {url}")
                return result

        except Exception as e:
            logger.error(f"Error fetching web data: {e}")
            return {
                'success': False,
                'url': url,
                'error': str(e)
            }
