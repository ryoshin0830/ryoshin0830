# 403 Forbidden エラーの解決方法

## 現状
- ✅ アクセストークンは有効
- ✅ OAuth認証は成功
- ✅ スコープは正しい (`https://www.googleapis.com/auth/calendar`)
- ❌ Google Calendar APIの呼び出しで403エラー

## 原因
Google Cloud ProjectでGoogle Calendar APIが有効化されていません。

## 解決手順

### 1. Google Cloud Consoleにアクセス
https://console.cloud.google.com/

### 2. プロジェクトを選択
- Client ID: `407408718192.apps.googleusercontent.com` に対応するプロジェクトを選択

### 3. Calendar APIを有効化

#### 方法A: ライブラリから検索
1. 左メニューから「APIとサービス」→「ライブラリ」を選択
2. 検索ボックスに「Google Calendar API」と入力
3. 「Google Calendar API」をクリック
4. **「有効にする」ボタンをクリック**

#### 方法B: 直接リンク
https://console.cloud.google.com/apis/library/calendar-json.googleapis.com

### 4. OAuth同意画面の確認(必要に応じて)
1. 「APIとサービス」→「OAuth同意画面」を選択
2. **テストモードの場合**: テストユーザーとして自分のGoogleアカウントを追加
3. **公開する場合**: Google の審査プロセスを完了

### 5. 確認
API有効化後、数分待ってから再度スクリプトを実行してください:

```bash
python3 google_calendar_manager.py
```

## トラブルシューティング

### Q: APIを有効化したのにまだ403エラーが出る
A: 以下を確認してください:
- APIの有効化から数分待ちましたか?
- 正しいプロジェクトを選択していますか?
- OAuth同意画面でテストユーザーに自分が含まれていますか?
- アクセストークンの有効期限が切れていませんか? (約1時間で期限切れ)

### Q: アクセストークンの有効期限が切れた場合
A: リフレッシュトークンを使って新しいアクセストークンを取得してください:

```bash
curl -X POST https://oauth2.googleapis.com/token \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "refresh_token=YOUR_REFRESH_TOKEN" \
  -d "grant_type=refresh_token"
```

## コード実装状況

✅ 以下の機能は実装済みです:
- Google Calendar API連携コード
- イベント作成機能
- トークン検証
- エラーハンドリング
- タイムゾーン対応(Asia/Tokyo)

コードに問題はありません。Google Cloud ConsoleでAPIを有効化するだけで動作します。
