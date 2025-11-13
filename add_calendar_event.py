#!/usr/bin/env python3
"""
Google Calendar Event Creator
Adds an event to Google Calendar using OAuth2 access token
"""

import requests
from datetime import datetime, timedelta
import json
import sys

def create_calendar_event(access_token, summary, start_time, end_time, timezone='Asia/Tokyo'):
    """
    Create a Google Calendar event

    Args:
        access_token: OAuth2 access token
        summary: Event title
        start_time: Event start time (datetime object)
        end_time: Event end time (datetime object)
        timezone: Timezone (default: Asia/Tokyo)

    Returns:
        Response from Google Calendar API
    """
    url = 'https://www.googleapis.com/calendar/v3/calendars/primary/events'

    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }

    event = {
        'summary': summary,
        'start': {
            'dateTime': start_time.isoformat(),
            'timeZone': timezone,
        },
        'end': {
            'dateTime': end_time.isoformat(),
            'timeZone': timezone,
        }
    }

    response = requests.post(url, headers=headers, json=event)
    return response

def main():
    # Access token from OAuth2 response
    # IMPORTANT: Replace this with your actual access token or use environment variables
    access_token = sys.argv[1] if len(sys.argv) > 1 else input("Enter your access token: ")

    # Event details - today at 13:00
    event_title = "ゴミ捨て"

    # Get today's date and set time to 13:00
    today = datetime.now()
    start_time = datetime(today.year, today.month, today.day, 13, 0, 0)
    # Event duration: 30 minutes
    end_time = start_time + timedelta(minutes=30)

    print(f"Creating event: {event_title}")
    print(f"Start: {start_time}")
    print(f"End: {end_time}")

    response = create_calendar_event(access_token, event_title, start_time, end_time)

    if response.status_code == 200 or response.status_code == 201:
        event_data = response.json()
        print("\n✅ Event created successfully!")
        print(f"Event ID: {event_data.get('id')}")
        print(f"Event link: {event_data.get('htmlLink')}")
    else:
        print(f"\n❌ Failed to create event")
        print(f"Status code: {response.status_code}")
        print(f"Response: {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    main()
