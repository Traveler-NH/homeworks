"""第 13 周演示 2：多线程并发服务（仅将 HTTPServer 替换为 ThreadingHTTPServer）
先停止 slow_server.py，再点击运行本文件，最后用 load_tester.py 对比压测结果。
"""

import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "0.0.0.0"
PORT = 8000


class ThreadedHandler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        _ = self.rfile.read(length)
        time.sleep(1.5)  # 同样模拟 1.5 秒模型推理
        body = json.dumps({"ok": True, "mode": "multi-thread"}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), ThreadedHandler)
    print(f"Multi-thread Server running on http://{HOST}:{PORT} ...")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
