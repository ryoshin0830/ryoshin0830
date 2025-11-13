# Google Calendar 連携セットアップガイド

## 概要
このプロジェクトは、Google Calendar APIを使用してカレンダーイベントを作成するPythonスクリプトを提供します。

## 実装済みファイル

### 1. `google_calendar_manager.py`
Google Calendar APIとの連携を管理するメインスクリプト

機能:
- アクセストークンの検証
- カレンダーイベントの作成
- カレンダー一覧の取得
- エラーハンドリング

### 2. `add_calendar_event.py`
シンプルなイベント追加スクリプト

## 現在の状態

### トークン検証結果
- ✅ アクセストークンは有効
- ✅ スコープ: `https://www.googleapis.com/auth/calendar`
- ✅ 有効期限: 約58分残り
- ❌ API呼び出しで403 Forbiddenエラー発生

### 403エラーの原因

403 Forbiddenエラーは、以下のいずれかの問題により発生している可能性があります:

1. **Google Cloud Console の設定不足**
   - Calendar APIが有効化されていない
   - OAuth同意画面が未設定または承認待ち

2. **OAuthクライアントの設定**
   - テストユーザーが追加されていない(テストモードの場合)
   - 本番環境への公開が未完了

3. **APIの有効化**
   - Google Calendar APIがプロジェクトで有効化されていない

## 必要な設定手順

### 1. Google Cloud Console での設定

1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. プロジェクトを選択
3. 「APIとサービス」→「ライブラリ」
4. 「Google Calendar API」を検索して有効化

### 2. OAuth同意画面の設定

1. 「APIとサービス」→「OAuth同意画面」
2. 公開ステータスを確認:
   - **テストモード**: テストユーザーとして自分のメールアドレスを追加
   - **本番モード**: Googleの審査を受けて公開

### 3. 認証情報の確認

1. 「APIとサービス」→「認証情報」
2. OAuthクライアントIDの設定を確認
3. リダイレクトURIが正しく設定されているか確認

## 使用方法

### 依存関係のインストール
```bash
pip install requests
```

### イベント作成の実行
```bash
python3 google_calendar_manager.py
```

### カスタマイズ

`google_calendar_manager.py` の `main()` 関数内で以下をカスタマイズ可能:

```python
# イベントタイトル
event_title = "ゴミ捨て"

# イベント説明
description = "今日のゴミ捨て作業"

# 開始時刻(例: 今日の13:00)
start_time = datetime(today.year, today.month, today.day, 13, 0, 0)

# 終了時刻(例: 開始から30分後)
end_time = start_time + timedelta(minutes=30)
```

## トラブルシューティング

### 403 Forbiddenエラー

1. Google Cloud ConsoleでカレンダーAPIが有効か確認
2. OAuth同意画面でテストユーザーに自分が含まれているか確認
3. 新しいアクセストークンを取得してみる
4. ブラウザでGoogleカレンダーに正常にアクセスできるか確認

### トークン期限切れ

アクセストークンは約1時間で期限切れになります。その場合は:

1. リフレッシュトークンを使用して新しいアクセストークンを取得
2. 再度OAuth認証フローを実行

## セキュリティに関する注意

- ⚠️ アクセストークンとリフレッシュトークンは機密情報です
- ⚠️ これらのトークンをGitにコミットしないでください
- ⚠️ 環境変数や設定ファイル(.gitignore対象)で管理してください

## 次のステップ

1. `.env` ファイルでトークンを管理
2. トークンの自動更新機能を追加
3. 複数のカレンダーイベント一括追加機能
4. イベント更新・削除機能の追加
