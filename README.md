# Yaython 0.0.1

Yay! を Python から扱う非公式ライブラリです。同期クライアント、機能別のサービス、イベント処理、オフライン資料検索を利用できます。Python 3.10 以上が必要です。Windows の Python 3.13 でテストしています。

## Windows デスクトップ版

[最新リリース](https://github.com/isNinose/Yaython/releases/latest) の **Assets** から `Yaython.exe` を保存し、ダブルクリックして起動します。Python のインストールは不要です。画面表示には Microsoft Edge WebView2 ランタイムを使用します。デスクトップ版には Web ログイン用のキーが組み込まれています。

作成者 ninose · [@isNinose](https://x.com/isNinose)

## Python ライブラリのインストール

```sh
python -m pip install git+https://github.com/isNinose/Yaython.git
python -m yaython.reports
```

オフライン検索には認証情報は不要です。開発時はリポジトリのルートから `python -m pip install -e .` を実行してください。

## Python ライブラリのオンライン機能

Python ライブラリには固定の認証情報を含めていません。オンライン機能には利用権限のある設定が必要です。利用する機能に応じて、起動前に環境変数 `YAYTHON_API_KEY`、`YAYTHON_WEB_API_KEY`、`YAYTHON_API_VERSION_KEY`、`YAYTHON_SIGNED_INFO_SHARED_KEY` を設定してください。未設定の場合、ログインや署名を必要とする操作が失敗することがあります。秘密情報をソースや履歴に残さないでください。

## まずオフラインで確認する

```python
from yaython import reports

print(reports.summary()["sdk"])
for op in reports.search("get_timeline", service="posts"):
    print(op.name, op.method, op.path, op.sources)
```

`python -m yaython.reports` または `yaython-report --source android --service groups` でも確認できます。23 分野、247 操作、222 パスを収録しています。[12 月 22 日版の照合結果](docs/REPORT.md)には集計方法と対象外の項目を記載しています。

## Yay クラスでログイン

メールとパスワードでログインするには `Yay(email, password)` を使います。自分の既存セッションを再開するには、次のように 2 種類のトークンを指定します。

```python
from getpass import getpass
from Yaython import Yay

email = input("メールアドレス > ").strip()
password = None  # トークン利用時にはパスワードを送信しません
access_token = getpass("アクセストークン > ")
refresh_token = getpass("リフレッシュトークン > ")

client = Yay(email, password, access_token, refresh_token)
try:
    for post in client.timeline.iter_posts(limit=5):
        print(post.id, post.text)
finally:
    client.close()
```

- `import Yaython` の場合は `Yaython.Yay(...)` と書きます。トークンは両方必要です。パスワードを渡してもトークンを優先し、失敗時に自動でパスワード認証へ切り替えません。
- トークンの確認にはチャットリクエスト件数を 1 回取得します。401 時は SDK の通常の更新処理を使います。既定は Web 発行です。アプリ発行の場合は `token_source="app"` を指定します。更新された値は接続中の `client.tokens.access` と `client.tokens.refresh` で取得できます。ファイルへの保存は行いません。トークンは画面・ログに出さないでください。
- メールはローカルでの表示名です。トークンとメールの一致は検証できません。操作対象はトークンのアカウントです。ユーザー ID は未確定のため `client.user_id` は 0 です。ユーザー ID が必要な画像アップロードなどには通常のメールログインを使ってください。

## メールとパスワードで使う

```python
from Yaython import Yay
from getpass import getpass

email = input("メールアドレス > ").strip()
password = getpass("パスワード > ")
client = Yay(email, password)
try:
    for post in client.timeline.iter_posts(limit=5):
        print(post.id, post.text)
finally:
    client.close()
```

作成時にログインします。2FA が必要な場合は `two_fa_code=code` を追加してください。保存先はメモリ内です。[実行例](examples/simple.py) のように `with Yaython.Yay(email, password) as client:` と書くと終了時に接続が閉じます。

`client.get_timeline(number=5)` は応答オブジェクトを返します。投稿一覧は `.posts` から取得できます。機能別のメソッドは下の表から `await` を外し、繰り返しには `for` を使います。同期クライアントは作成したスレッドで使用してください。

## 非同期プログラムで使う

イベント購読や、すでにイベントループが動作している環境では従来の非同期クライアントを使います。

```python
import asyncio
from getpass import getpass
from yaython import Yaython, MemorySessionStore

async def main():
    async with Yaython(session_store=MemorySessionStore()) as client:
        await client.login_with_email(
            email=input("Email: "), password=getpass("Password: "),
            two_fa_code=getpass("2FA (optional): ") or None,
        )
        async for post in client.timeline.iter_posts(limit=20):
            print(post.id, post.text)

asyncio.run(main())
```

`Yaython` と `Client` は同じクラスです。既存の `client.get_user(id=...)` や `client.users_api.get_user(id=...)` も利用できます。次の例ではログイン済みの同じ client を使います。

| 用途 | 呼び出し |
| --- | --- |
| タイムライン | `await client.timeline.feed(number=20, no_replies=True)` |
| 投稿・返信 | `await client.timeline.post(text, reply_to=post_id)`。画像は `images` に Upload を最大 9 件 |
| チャット | `await client.chat.rooms()`、`async for m in client.chat.history(room_id)`、`await client.chat.send(room_id, text)` |
| ユーザー | `await client.users.profile(user_id)`、`await client.users.search(nickname)`、`await client.users.hima()` |
| グループ | `await client.groups.mine()`、`await client.groups.search(keyword)`、`await client.groups.feed(group_id)` |
| 通話 | `await client.calls.feed()`、`await client.calls.details(call_id)`。音声接続は行いません |

`iter_posts` と `history` は ID が小さくなる方向へページをたどります。ID のない項目と重複は飛ばし、指定件数またはカーソルが進まない時点で終了します。

## イベントを受け取る

```python
from yaython import NewMessageEvent, messages_channel

@client.hooks.on(NewMessageEvent)
async def received(event):
    print("新着メッセージを受信しました")

await client.hooks.listen(messages_channel(room_id))
```

コールバックは登録順に呼び出します。例外またはキャンセル時にはストリームを閉じ、例外を呼び出し元に伝えます。`client.hooks.remove(received)` で登録を解除できます。[オフラインの実行例](examples/hooks.py) と [読み取り専用のログイン例](examples/timeline.py) も同梱しています。

## ディレクトリ構成

API 実装は `yaython/API/` にまとめました。従来の `yaython.api` と `yaython.services` のインポートも利用できます。

```text
Yaython.py             import Yaython 用の入口
yaython/
  sync.py              Yay クラス
  client.py            接続・ログイン・セッションと各サービスの起点
  API/                 23 分野の API、API クライアント、REST、応答処理
    auth.py            ログイン
    transport.py       HTTP 通信
    upload.py          ファイル送信
    services/          timeline、chat、users、groups、calls
  hooks.py             型別のイベント処理
  models/              データモデル
  retry.py             再試行
  event_stream.py      WebSocket
  reports/             版別の照合結果と検索 CLI
examples/  tests/  tools/  docs/
```

## 開発と利用上の注意

`python -m pip install -e . pytest pytest-asyncio` の後、`python -m pytest -q` でテストできます。共有モックを利用するテストでは、リポジトリの mockd をループバックで起動し、`YAYTHON_MOCK_BASE_URL` と `YAYTHON_MOCK_WS_URL` に HTTP・WS の URL を指定します。

許可のあるアカウントとサービスの利用条件の範囲で使用してください。投稿・送信は実際に反映されます。FileSessionStore を使う場合は平文ファイルを保護し、認証結果や本文をログ・配布物に含めないでください。

MIT License · Copyright (c) 2023 ekkx。上流の [LICENSE](LICENSE) を同梱しています。
