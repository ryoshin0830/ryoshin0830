#!/usr/bin/env python3
"""
Google Calendar API - イベント追加スクリプト
"""

import requests
import json
import os
from datetime import datetime

def add_calendar_event(access_token, summary, start_time, end_time, timezone="Asia/Tokyo"):
    """
    Google Calendarにイベントを追加する

    Args:
        access_token: OAuth 2.0 アクセストークン
        summary: イベントのタイトル
        start_time: 開始時刻 (ISO 8601形式)
        end_time: 終了時刻 (ISO 8601形式)
        timezone: タイムゾーン
    """
    url = "https://www.googleapis.com/calendar/v3/calendars/primary/events"

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    event = {
        "summary": summary,
        "start": {
            "dateTime": start_time,
            "timeZone": timezone
        },
        "end": {
            "dateTime": end_time,
            "timeZone": timezone
        }
    }

    response = requests.post(url, headers=headers, json=event)

    if response.status_code == 200:
        print("✓ イベントが正常に追加されました")
        event_data = response.json()
        print(f"イベントID: {event_data.get('id')}")
        print(f"イベント名: {event_data.get('summary')}")
        print(f"開始時刻: {event_data.get('start', {}).get('dateTime')}")
        return event_data
    else:
        print(f"✗ エラーが発生しました: {response.status_code}")
        print(f"レスポンス: {response.text}")
        return None

if __name__ == "__main__":
    # アクセストークンを環境変数から取得
    # 使用方法: export GOOGLE_ACCESS_TOKEN="your_token_here"
    ACCESS_TOKEN = os.getenv("GOOGLE_ACCESS_TOKEN")

    if not ACCESS_TOKEN:
        print("✗ エラー: 環境変数 GOOGLE_ACCESS_TOKEN が設定されていません")
        print("使用方法: export GOOGLE_ACCESS_TOKEN='your_token_here'")
        exit(1)

    # イベント情報
    event_summary = "ゴミを捨てる"
    start_datetime = "2025-11-13T18:00:00+09:00"
    end_datetime = "2025-11-13T19:00:00+09:00"  # 1時間のイベントとして設定

    print(f"イベントを追加中: {event_summary}")
    print(f"開始時刻: {start_datetime}")

    add_calendar_event(ACCESS_TOKEN, event_summary, start_datetime, end_datetime)
