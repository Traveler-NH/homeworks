"""第 12 周演示 1：最小 Socket 服务端（零第三方依赖）
在 VS Code / PyCharm 中直接点击运行，然后用浏览器打开 http://127.0.0.1:8000
或在终端执行：curl.exe http://127.0.0.1:8000
"""

import socket

HOST = "0.0.0.0"
PORT = 8000


def main() -> None:
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORT))
    srv.listen(5)
    print(f"Listening on {HOST}:{PORT} ... (按 Ctrl+C 或点停止按钮退出)")

    try:
        while True:
            conn, addr = srv.accept()
            print("Connected by:", addr)
            req = conn.recv(1024).decode("utf-8", errors="ignore")
            first_line = req.splitlines()[0] if req else ""
            print("Received:", first_line)

            body = "Hello from raw Socket!"
            body_bytes = body.encode("utf-8")
            resp = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/plain; charset=utf-8\r\n"
                f"Content-Length: {len(body_bytes)}\r\n"
                "\r\n"
            ).encode("utf-8") + body_bytes
            conn.sendall(resp)
            conn.close()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        srv.close()


if __name__ == "__main__":
    main()
