# https_server.py
import http.server
import ssl
import os

PORT = 8080
HOST = '0.0.0.0'  # 监听所有接口
CERT_FILE = r"C:\Users\lizhaopeng\.well-known\server.pem"

if not os.path.exists(CERT_FILE):
    raise SystemExit(f"❌ 证书文件不存在: {CERT_FILE}")

# 创建 SSL 上下文（Python 3.10 完全支持）
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile=CERT_FILE)

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Strict-Transport-Security', 'max-age=63072000; includeSubDomains; preload')
        super().end_headers()

if __name__ == '__main__':
    with http.server.HTTPServer((HOST, PORT), Handler) as httpd:
        httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
        print(f"✅ HTTPS 服务器已启动: https://10.155.130.141:{PORT}")
        print("📌 在浏览器中访问时，若出现安全警告，请输入 'thisisunsafe' 绕过（Chrome）")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 服务器已停止")