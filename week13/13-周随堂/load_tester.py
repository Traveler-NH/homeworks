"""第 13 周配套压测脚本（零第三方依赖）
先启动 slow_server.py / threaded_server.py 或你自己的服务，再直接点击运行本脚本。
可修改下方 CONCURRENCY 与 TOTAL_REQUESTS 进行阶梯压测（如 1 / 5 / 10）。
"""

import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = "http://127.0.0.1:8000/predict"
CONCURRENCY = 5
TOTAL_REQUESTS = 5
PAYLOAD = json.dumps({"input": [5.1, 3.5, 1.4, 0.2]}).encode("utf-8")


def send_one(_: int) -> tuple[bool, float]:
    req = urllib.request.Request(
        URL,
        data=PAYLOAD,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            _ = resp.read()
            ok = resp.status == 200
    except Exception as e:
        print("Request failed:", e)
        ok = False
    return ok, time.perf_counter() - t0


def main() -> None:
    print(f"Target: {URL} | Concurrency: {CONCURRENCY} | Total: {TOTAL_REQUESTS}")
    t_start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=CONCURRENCY) as pool:
        results = list(pool.map(send_one, range(TOTAL_REQUESTS)))
    total_time = time.perf_counter() - t_start

    ok_latencies = sorted(lat for ok, lat in results if ok)
    success = len(ok_latencies)
    qps = success / total_time if total_time > 0 else 0.0
    avg_lat = sum(ok_latencies) / success if success else 0.0
    p95_idx = max(0, int(success * 0.95) - 1) if success else 0
    p95_lat = ok_latencies[p95_idx] if success else 0.0

    print("-" * 50)
    print(f"成功率   : {success}/{TOTAL_REQUESTS} ({success / TOTAL_REQUESTS * 100:.1f}%)")
    print(f"总耗时   : {total_time:.2f} s")
    print(f"吞吐量   : {qps:.2f} req/s (QPS)")
    print(f"平均延迟 : {avg_lat:.2f} s")
    print(f"P95 延迟 : {p95_lat:.2f} s")
    print("-" * 50)


if __name__ == "__main__":
    main()
