# 📝 Local Chat Messenger
コマンドラインインターフェースを使って、クライアントから送信したコマンドに応じてサーバー側でダミーデータ（名前・住所・メール等）を生成し、その結果を返すローカルクライアント・サーバープログラム。

## 💻 環境
- Raspberry pi 4
- Ubuntu
- Python 3.x
- ライブラリ：Faker

## 👨‍💻 実行方法

ライブラリをインストール後、コマンドを実行します。

### 🔄 動作概要
1. server.py を起動し、クライアントからの入力を待機
2. client.py からコマンドを送信
3. サーバーが Faker を使ってデータを生成
4. 結果をクライアントに返却

### ライブラリインストール

本プログラムでは、`Faker`ライブラリを使用します。
下記にてインストール方法を示します。

#### pipを使用する方法

```
pip install Faker
```

※Raspberryの場合下記コマンドでインストールする必要があります。

```
pip install Faker --break-system-packages
```

### 実行コマンド
別々のCLIで下記コマンドを実行してください。

```
python3 server.py
```

```
python3 client.py
```

client.pyはさらに入力を求められるので、下記に当てはまるものを入力してください。
- name
- email
- address
- text