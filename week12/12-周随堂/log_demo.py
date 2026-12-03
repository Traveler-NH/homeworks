"""第 12 周演示 3：JSONL 追加持久化日志（零第三方依赖）
在 VS Code / PyCharm 中连续点击运行 3 次，观察 logs/inference.jsonl 的变化。
"""

import json
import os
from datetime import datetime


def main() -> None:
    os.makedirs("logs", exist_ok=True)
    log_path = os.path.join("logs", "inference.jsonl")

    record = {
        "ts": datetime.now().isoformat(timespec="seconds"),
        "path": "/predict",
        "status": 200,
        "latency_ms": 8.3,
        "output": "setosa",
    }

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"Logged 1 record to {log_path}")


if __name__ == "__main__":
    main()
