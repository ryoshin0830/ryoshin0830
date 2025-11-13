#!/usr/bin/env python3
"""
Google Calendar API - イベント管理スクリプト
トークンリフレッシュとイベント追加機能
"""

import requests
import json
import sys
import os

class GoogleCalendarManager:
    def __init__(self, client_id=None, client_secret=None, refresh_token=None, access_token=None):
        self.client_id = client_id or os.getenv("GOOGLE_CLIENT_ID")
        self.client_secret = client_secret or os.getenv("GOOGLE_CLIENT_SECRET")
        self.refresh_token = refresh_token or os.getenv("GOOGLE_REFRESH_TOKEN")
        self.access_token = access_token or os.getenv("GOOGLE_ACCESS_TOKEN")

    def refresh_access_token(self):
        """リフレッシュトークンを使用して新しいアクセストークンを取得"""
        if not self.client_id or not self.client_secret or not self.refresh_token:
            print("✗ エラー: client_id, client_secret, refresh_token が必要です")
            return None

        url = "https://oauth2.googleapis.com/token"
        data = {
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "refresh_token": self.refresh_token,
            "grant_type": "refresh_token"
        }

        try:
            response = requests.post(url, data=data)
            if response.status_code == 200:
                token_data = response.json()
                self.access_token = token_data.get("access_token")
                print("✓ 新しいアクセストークンを取得しました")
                print(f"有効期限: {token_data.get('expires_in')}秒")
                return self.access_token
            else:
                print(f"✗ トークンリフレッシュエラー: {response.status_code}")
                print(f"レスポンス: {response.text}")
                return None
        except Exception as e:
            print(f"✗ 例外が発生しました: {e}")
            return None

    def add_event(self, summary, start_time, end_time, timezone="Asia/Tokyo", description=None):
        """
        Google Calendarにイベントを追加

        Args:
            summary: イベントのタイトル
            start_time: 開始時刻 (ISO 8601形式)
            end_time: 終了時刻 (ISO 8601形式)
            timezone: タイムゾーン
            description: イベントの説明（オプション）
        """
        if not self.access_token:
            print("✗ エラー: アクセストークンがありません")
            return None

        url = "https://www.googleapis.com/calendar/v3/calendars/primary/events"

        headers = {
            "Authorization": f"Bearer {self.access_token}",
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

        if description:
            event["description"] = description

        try:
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

                # 401エラーの場合、トークンをリフレッシュして再試行
                if response.status_code == 401 or response.status_code == 403:
                    print("\nアクセストークンが無効です。リフレッシュを試みます...")
                    if self.refresh_access_token():
                        print("再度イベント追加を試みます...")
                        return self.add_event(summary, start_time, end_time, timezone, description)
                return None
        except Exception as e:
            print(f"✗ 例外が発生しました: {e}")
            return None

def main():
    # 設定（環境変数から読み込み）
    # セキュリティのため、すべての認証情報は環境変数から読み込みます

    # 使用方法:
    # export GOOGLE_CLIENT_ID="your_client_id"
    # export GOOGLE_CLIENT_SECRET="your_client_secret"
    # export GOOGLE_REFRESH_TOKEN="your_refresh_token"
    # export GOOGLE_ACCESS_TOKEN="your_access_token"

    CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
    CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
    REFRESH_TOKEN = os.getenv("GOOGLE_REFRESH_TOKEN")
    ACCESS_TOKEN = os.getenv("GOOGLE_ACCESS_TOKEN")

    # 最低限ACCESS_TOKENまたはREFRESH_TOKENが必要
    if not ACCESS_TOKEN and not REFRESH_TOKEN:
        print("✗ エラー: GOOGLE_ACCESS_TOKEN または GOOGLE_REFRESH_TOKEN が必要です")
        print("\n環境変数を設定してください:")
        print("  export GOOGLE_ACCESS_TOKEN='your_access_token'")
        print("または")
        print("  export GOOGLE_REFRESH_TOKEN='your_refresh_token'")
        print("  export GOOGLE_CLIENT_ID='your_client_id'")
        print("  export GOOGLE_CLIENT_SECRET='your_client_secret'")
        sys.exit(1)

    manager = GoogleCalendarManager(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        refresh_token=REFRESH_TOKEN,
        access_token=ACCESS_TOKEN
    )

    # イベント情報
    event_summary = "ゴミを捨てる"
    start_datetime = "2025-11-13T18:00:00+09:00"
    end_datetime = "2025-11-13T19:00:00+09:00"

    print(f"イベントを追加中: {event_summary}")
    print(f"開始時刻: {start_datetime}")
    print(f"終了時刻: {end_datetime}\n")

    # イベントを追加（必要に応じて自動的にトークンをリフレッシュ）
    manager.add_event(event_summary, start_datetime, end_datetime)

if __name__ == "__main__":
    main()
