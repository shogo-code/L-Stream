import base64
import os
from http.server import SimpleHTTPRequestHandler, HTTPServer

# 設定するパスワード（ここ変更）
PASSWORD = "29294545666"

# 転送量を記録するテキストファイル
LOG_FILE = "transfer_log.txt"
TRANSFER_STATS = {"bytes_sent": 0}  # 総転送量（バイト単位）

class AuthLoggingHTTPRequestHandler(SimpleHTTPRequestHandler):
    def do_AUTHHEAD(self):
        """認証ダイアログを表示"""
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Enter Password"')
        self.send_header("Content-type", "text/html")
        self.end_headers()

    def do_GET(self):
        """GETリクエストを処理（認証 + 転送量記録）"""
        auth_header = self.headers.get("Authorization")

        if auth_header is None:
            self.do_AUTHHEAD()
            self.wfile.write(b'Password required')
            return

        # Basic認証のデータをデコード
        try:
            auth_decoded = base64.b64decode(auth_header.split(" ")[1]).decode("utf-8")
            _, password = auth_decoded.split(":", 1)  # ユーザー名は無視
        except Exception:
            self.do_AUTHHEAD()
            self.wfile.write(b'Invalid authentication format')
            return

        # パスワードが正しいかチェック
        if password == PASSWORD:
            super().do_GET()  # 認証成功 → ファイルを送信
        else:
            self.do_AUTHHEAD()
            self.wfile.write(b'Invalid password')

    def copyfile(self, source, outputfile):
        """ファイル転送処理を拡張してデータ量を記録"""
        global TRANSFER_STATS

        # 1MBごとにログを更新
        chunk_size = 1024 * 1024  # 1MB
        total_bytes_sent = 0

        while True:
            chunk = source.read(chunk_size)
            if not chunk:
                break
            outputfile.write(chunk)
            total_bytes_sent += len(chunk)
            TRANSFER_STATS["bytes_sent"] += len(chunk)

            # 転送量をリアルタイムで記録
            with open(LOG_FILE, "w") as log:
                log.write(f"Total transferred: {TRANSFER_STATS['bytes_sent'] / (1024**3):.2f} GB\n")

        print(f"Transferred: {total_bytes_sent / (1024**3):.2f} GB")

# サーバー起動（ポート8000）
server_address = ("", 8000)
httpd = HTTPServer(server_address, AuthLoggingHTTPRequestHandler)

print("Server running on port 8000 with authentication and logging...")
httpd.serve_forever()
