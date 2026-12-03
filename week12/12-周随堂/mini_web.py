"""第 12 周演示 2：基于内置 http.server 的最小 Web 服务（零第三方依赖）
在 VS Code / PyCharm 中直接点击运行，然后运行 test_client.py 测试。
"""

import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"
PORT = 8000


class Handler(BaseHTTPRequestHandler):
    def send_json(self, code: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self.send_json(200, {"status": "ok", "model": "demo-avg-v1", "ready": True})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self) -> None:
        if self.path != "/predict":
            self.send_json(404, {"error": "not found"})
            return

        t0 = time.perf_counter()
        length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(length)
        req = json.loads(raw_body.decode("utf-8"))
        values = req["input"]
        score = sum(values) / len(values)
        latency_ms = round((time.perf_counter() - t0) * 1000, 2)
        self.send_json(200, {"score": round(score, 2), "latency_ms": latency_ms})


def main() -> None:
    server = HTTPServer((HOST, PORT), Handler)
    print(f"Mini Web Server running on http://{HOST}:{PORT} ...")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
