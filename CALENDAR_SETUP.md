# Google Calendar イベント追加ツール

このプロジェクトは、Google Calendar APIを使用してイベントを追加するPythonスクリプトです。

## 必要な設定

### 1. Google Cloud Console での設定

1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. 新しいプロジェクトを作成（または既存のプロジェクトを選択）
3. **APIとサービス** → **ライブラリ** から「Google Calendar API」を検索して有効化
4. **APIとサービス** → **認証情報** から OAuth 2.0 クライアントIDを作成
   - アプリケーションの種類: デスクトップアプリ、Webアプリ、など
   - クライアントIDとクライアントシークレットをメモ

### 2. OAuth 2.0 認証

OAuth 2.0フローで認証を行い、以下の情報を取得：
- `access_token`: アクセストークン（有効期限: 約1時間）
- `refresh_token`: リフレッシュトークン（アクセストークンの更新用）

必要なスコープ:
```
https://www.googleapis.com/auth/calendar
```

### 3. 環境変数の設定

```bash
export GOOGLE_CLIENT_ID="your_client_id_here"
export GOOGLE_CLIENT_SECRET="your_client_secret_here"
export GOOGLE_REFRESH_TOKEN="your_refresh_token_here"
export GOOGLE_ACCESS_TOKEN="your_access_token_here"
```

## 使い方

### 基本的な使用方法

```bash
python3 google_calendar_manager.py
```

スクリプトは自動的に：
1. アクセストークンの有効性をチェック
2. 無効な場合はリフレッシュトークンで更新
3. カレンダーにイベントを追加

### カスタマイズ

`google_calendar_manager.py` の `main()` 関数内で、以下の変数を編集：

```python
event_summary = "ゴミを捨てる"  # イベントのタイトル
start_datetime = "2025-11-13T18:00:00+09:00"  # 開始時刻
end_datetime = "2025-11-13T19:00:00+09:00"    # 終了時刻
```

## トラブルシューティング

### 403 Forbidden エラー

**原因:**
- Google Calendar APIが有効になっていない
- アクセストークンが期限切れ
- OAuth 2.0の認証スコープが不足

**解決方法:**
1. Google Cloud ConsoleでCalendar APIが有効か確認
2. 環境変数 `GOOGLE_CLIENT_ID` と `GOOGLE_CLIENT_SECRET` が設定されているか確認
3. 新しいアクセストークンを取得

### 401 Unauthorized エラー

**原因:**
- アクセストークンが無効または期限切れ

**解決方法:**
- スクリプトは自動的にリフレッシュトークンで更新を試みます
- 手動で新しいトークンを取得する場合は、OAuth 2.0フローを再実行

## ファイル説明

- `google_calendar_manager.py`: メインスクリプト（トークンリフレッシュ機能付き）
- `add_calendar_event.py`: シンプルなイベント追加スクリプト
- `CALENDAR_SETUP.md`: このファイル（セットアップガイド）

## OAuth 2.0 トークンの取得方法

手動でトークンを取得する場合：

```bash
# アクセストークンをリフレッシュ
curl -X POST https://oauth2.googleapis.com/token \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "refresh_token=YOUR_REFRESH_TOKEN" \
  -d "grant_type=refresh_token"
```

レスポンス例：
```json
{
  "access_token": "ya29.xxx...",
  "expires_in": 3599,
  "token_type": "Bearer",
  "scope": "https://www.googleapis.com/auth/calendar"
}
```

## 依存関係

```bash
pip install requests
```

## セキュリティに関する注意

- **認証情報をコードに直接埋め込まないでください**
- 環境変数または設定ファイル（.gitignoreに追加）を使用
- アクセストークンとリフレッシュトークンは機密情報として扱う
