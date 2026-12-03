# 第13周学生任务卡｜串行与线程服务的小规模对比

## 目标与边界
在 Windows PowerShell、Python 3.10+ 实现吞吐量及 P95，比较本机串行与线程服务。只访问 127.0.0.1、最多20次请求及4个客户端线程，不向外网发送请求；服务以 sleep 模拟固定耗时，不是真实模型。此材料尚未在真实 Windows 电脑测试。每人使用独立 student 副本，只修改 student_metrics.py，不修改测试。

## 1. 初始测试与实现
```powershell
cd '你的路径\student'
py -3 --version
New-Item -ItemType Directory -Force logs | Out-Null
py -3 -m unittest -v test_student *> logs/starter-test.log
$startCode = $LASTEXITCODE
"exit_code=$startCode" | Tee-Object logs/starter-exit.txt
Get-Content logs/starter-test.log
```
初始 NotImplementedError 和测试失败是预期；检查版本 >=3.10。若 py 不可用请联系教师。

在 `student_metrics.py` 实现 `summarize(latencies_ms, elapsed_s, failures)`：
1. 成功延迟列表非空，各项为有限的非负数；elapsed_s 为有限的正数；failures 为非负整数；以上均排除 bool。非法输入抛 ValueError。
2. 返回 success、failures、throughput_rps（成功数/整个测试秒数）和 p95_ms。
3. P95 使用 nearest-rank：排序后取第 `ceil(0.95*n)` 个（从1开始）。例如 1..20 的 P95 是 19。
```powershell
py -3 -m unittest -v test_student *> logs/student-test.log
$testCode = $LASTEXITCODE
Get-Content logs/student-test.log
"exit_code=$testCode" | Tee-Object logs/student-test-exit.txt
```
9 项 OK 且实际退出码 0 才表示这些测试通过；失败如实记录。

## 2. 同条件比较（两个终端）
终端 A：
```powershell
py -3 -u service.py --mode serial --port 8130
```
READY 后，终端 B 进入相同 student 目录：
```powershell
py -3 bench.py --port 8130 --total 12 --concurrency 4 *> logs/serial.log
$serialCode = $LASTEXITCODE
Get-Content logs/serial.log
"exit_code=$serialCode" | Tee-Object logs/serial-exit.txt
```
回终端 A 按 Ctrl+C 停止串行服务；确认结束后启动线程服务：
```powershell
py -3 -u service.py --mode threaded --port 8130
```
终端 B 使用同样的请求数和并发：
```powershell
py -3 bench.py --port 8130 --total 12 --concurrency 4 *> logs/threaded.log
$threadCode = $LASTEXITCODE
Get-Content logs/threaded.log
"exit_code=$threadCode" | Tee-Object logs/threaded-exit.txt
```
比较成功/失败数、整个实验耗时计算的吞吐量和成功请求 P95，记录环境和限制。all requests failed 时工具退出2、无统计；不要编造数据。负载是固定 sleep，样本只有12个；线程可能较快，但不能保证结果或推广到 CPU 密集任务、真实模型及生产部署。

## 3. 提交
提交自己实现的 `student_metrics.py`、初始及最终测试日志和真实退出码、两组实验日志与退出码、`REPORT.md`。报告写运行环境、各组参数、结果、差异、异常及可推广性边界；不提交 .venv、凭证、完整环境变量或个人路径。教师样例不是学生证据。
