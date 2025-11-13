#!/usr/bin/env python3
"""
Google Calendar Manager
Manages Google Calendar authentication and event creation
"""

import requests
from datetime import datetime, timedelta
import json
import sys

class GoogleCalendarManager:
    def __init__(self, access_token, refresh_token=None):
        self.access_token = access_token
        self.refresh_token = refresh_token
        self.base_url = 'https://www.googleapis.com/calendar/v3'

    def verify_token(self):
        """Verify that the access token is valid"""
        url = 'https://www.googleapis.com/oauth2/v1/tokeninfo'
        params = {'access_token': self.access_token}
        response = requests.get(url, params=params)
        return response

    def create_event(self, summary, start_time, end_time, description=None, timezone='Asia/Tokyo'):
        """
        Create a Google Calendar event

        Args:
            summary: Event title
            start_time: Event start time (datetime object)
            end_time: Event end time (datetime object)
            description: Event description (optional)
            timezone: Timezone (default: Asia/Tokyo)

        Returns:
            Response from Google Calendar API
        """
        url = f'{self.base_url}/calendars/primary/events'

        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

        # Format datetime with timezone offset for Japan (UTC+9)
        event = {
            'summary': summary,
            'start': {
                'dateTime': start_time.strftime('%Y-%m-%dT%H:%M:%S+09:00'),
                'timeZone': timezone,
            },
            'end': {
                'dateTime': end_time.strftime('%Y-%m-%dT%H:%M:%S+09:00'),
                'timeZone': timezone,
            }
        }

        if description:
            event['description'] = description

        print(f"Making request to: {url}")
        print(f"Headers: {json.dumps({k: v if k != 'Authorization' else 'Bearer ...' for k, v in headers.items()}, indent=2)}")
        print(f"Event data: {json.dumps(event, indent=2, ensure_ascii=False)}")

        response = requests.post(url, headers=headers, json=event)
        return response

    def list_calendars(self):
        """List all accessible calendars"""
        url = f'{self.base_url}/users/me/calendarList'
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Accept': 'application/json'
        }
        response = requests.get(url, headers=headers)
        return response

def main():
    # Tokens from OAuth2 response
    # IMPORTANT: Do not hardcode tokens in production code!
    # Use environment variables or secure credential storage instead.
    if len(sys.argv) > 2:
        access_token = sys.argv[1]
        refresh_token = sys.argv[2]
    else:
        print("Usage: python3 google_calendar_manager.py <access_token> <refresh_token>")
        print("Or set as environment variables: GOOGLE_ACCESS_TOKEN and GOOGLE_REFRESH_TOKEN")
        import os
        access_token = os.environ.get('GOOGLE_ACCESS_TOKEN') or input("Enter access token: ")
        refresh_token = os.environ.get('GOOGLE_REFRESH_TOKEN', '')

    manager = GoogleCalendarManager(access_token, refresh_token)

    # First, verify the token
    print("=== Verifying Access Token ===")
    token_info = manager.verify_token()
    print(f"Token verification status: {token_info.status_code}")
    if token_info.status_code == 200:
        print(f"Token info: {json.dumps(token_info.json(), indent=2)}")
    else:
        print(f"Token verification failed: {token_info.text}")
        print("\nTrying to list calendars anyway...")

    # List calendars to check permissions
    print("\n=== Listing Calendars ===")
    calendars = manager.list_calendars()
    print(f"Calendar list status: {calendars.status_code}")
    if calendars.status_code == 200:
        print(f"Calendars: {json.dumps(calendars.json(), indent=2)}")
    else:
        print(f"Calendar list failed: {calendars.text[:500]}")

    # Event details - today at 13:00
    event_title = "ゴミ捨て"
    description = "今日のゴミ捨て作業"

    # Get today's date and set time to 13:00
    today = datetime.now()
    start_time = datetime(today.year, today.month, today.day, 13, 0, 0)
    # Event duration: 30 minutes
    end_time = start_time + timedelta(minutes=30)

    print(f"\n=== Creating Event ===")
    print(f"Title: {event_title}")
    print(f"Start: {start_time}")
    print(f"End: {end_time}")
    print()

    response = manager.create_event(event_title, start_time, end_time, description)

    print(f"\nResponse status: {response.status_code}")
    if response.status_code == 200 or response.status_code == 201:
        event_data = response.json()
        print("\n✅ Event created successfully!")
        print(f"Event ID: {event_data.get('id')}")
        print(f"Event link: {event_data.get('htmlLink')}")
    else:
        print(f"\n❌ Failed to create event")
        print(f"Response: {response.text[:1000]}")
        sys.exit(1)

if __name__ == "__main__":
    main()
