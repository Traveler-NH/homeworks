"""第 13 周演示 1：单线程慢服务（模拟 1.5 秒 AI 模型推理）
在 VS Code / PyCharm 中直接点击运行，再用 load_tester.py 发起 5 并发压测。
"""

import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"
PORT = 8000


class SlowHandler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        _ = self.rfile.read(length)
        time.sleep(1.5)  # 模拟一次耗时的模型推理
        body = json.dumps({"ok": True, "mode": "single-thread"}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    server = HTTPServer((HOST, PORT), SlowHandler)
    print(f"Single-thread Slow Server running on http://{HOST}:{PORT} ...")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
