"""第 12 周配套测试脚本：一键测试 /health、正常 /predict 与异常请求（零第三方依赖）
先启动 mini_web.py（或你自己的服务），再在 VS Code / PyCharm 中直接点击运行本脚本。
"""

import json
import urllib.error
import urllib.request

BASE_URL = "http://127.0.0.1:8000"


def send_request(method: str, path: str, body: bytes | None = None) -> None:
    url = f"{BASE_URL}{path}"
    headers = {"Content-Type": "application/json"} if body is not None else {}
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    print(f"\n=== {method} {path} ===")
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            print("Status:", resp.status)
            print("Body:", resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        print("Status:", e.code)
        print("Body:", e.read().decode("utf-8", errors="replace"))
    except Exception as e:
        print("Error:", e)


def main() -> None:
    # 1. 健康检查
    send_request("GET", "/health")

    # 2. 正常推理请求
    payload = json.dumps({"input": [5.1, 3.5, 1.4, 0.2]}).encode("utf-8")
    send_request("POST", "/predict", payload)

    # 3. 404 路径测试
    send_request("GET", "/abc")

    # 4. 非法 JSON 测试（用于验证服务端错误处理与不崩溃）
    send_request("POST", "/predict", b"{bad json")


if __name__ == "__main__":
    main()
