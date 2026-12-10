# 本地 AI 问答助⼿
## 我的环境
- 操作系统：Windows
- Python：3.12.16
- 虚拟环境：Anaconda（环境名 week14）
- 上游：Ollama qwen2.5:0.5b

## 启动⽅式
1. 启动上游（⼆选⼀）：
   - Ollama：确认 `ollama list` 中有 `qwen2.5:0.5b`
   - 或：`python mock_llm.py`
2. 启动⽹关：
   - `python -m uvicorn gateway:app --host 127.0.0.1 --port 8000`

## 测试命令
- 本机健康检查：`curl.exe -s http://127.0.0.1:8000/health`
- 本机问答：`curl.exe -s -X POST http://127.0.0.1:8000/ask -H "Content-Type: application/json" --data-binary 
"@ask.json"`。本次问答联调使用 Ollama 的 `qwen2.5:0.5b`（截图 1）。

## 10 并发压测对⽐（同⼀ /ask，改 MAX_CONCURRENCY）
| 轮次 | MAX_CONCURRENCY | 成功数 | 平均单次耗时 (s) | 总耗时 (s) |
| --- | --- | --- | --- | --- |
| 第 1 轮 | 1 | 10/ 10 | 4.54 | 8.24 |
| 第 2 轮 | 4 | 10/ 10 | 1.56 | 2.55 |

⼀句话解释：单次等待约 0.8 秒；上限 4 时等待重叠，总耗时更短。这是 Mock 等待，不是真实模型推理提速。

## 遇到的⼀个问题及解决过程
- 问题：Ollama 服务已经启动，但在 PowerShell 中直接用 `curl` 调用 Ollama 接口时请求失败，改用 `upstream_check.py` 发送请求也没有成功。
- 解决：检查 Ollama 后发现 `qwen2.5:0.5b` 模型还未启动。在Ollama中和`qwen2.5:0.5b`进行一次对话后，成功启动该模型，通过本机 `/ask` 接口验证，成功收到模型回复。

## 自检清单

- [x] Anaconda 的 `week14` 环境使用 Python 3.12.16。
- [x] `fastapi`、`uvicorn`、`httpx` 和 `requests` 均可正常导入。
- [x] 上游 `POST http://127.0.0.1:11434/api/generate` 返回包含 `response` 字段的 JSON。
- [x] 网关监听 `127.0.0.1:8000`。
- [x] 本机 `GET /health` 返回 `"status":"ok"`。
- [x] 本机 `POST /ask` 调用成功，截图 1 已注明使用 Ollama。
- [x] 第 1 轮设置 `MAX_CONCURRENCY = 1`，使用 `bench.py` 对 `/ask` 发出 10 个并发请求，已记录结果。
- [x] 第 2 轮设置 `MAX_CONCURRENCY = 4`，重启网关后用 `bench.py` 对同一 `/ask` 接口完成 10 并发复测，已记录结果并保存截图 2。
- [x] README 已记录启动方式、测试命令和两轮压测对比。
