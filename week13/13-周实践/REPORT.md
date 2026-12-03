# 实践报告模板

- Python 版本与系统：Python 3.12.6；Windows 11。
- 操作步骤与参数：先运行初始单元测试，再在 student_metrics.py 中实现输入校验、结果计数、吞吐量与 nearest-rank P95，随后运行最终测试。仅修改该代码文件，测试与服务程序保持原样。依次执行 `service.py --mode serial --port 8130` 和 `service.py --mode threaded --port 8130`，均在输出 READY 后执行 `bench.py --port 8130 --total 12 --concurrency 4`。两组均访问 `http://127.0.0.1:8130/work`，服务每次以 `sleep(0.05)` 模拟工作。完成串行实验后停止服务，再启动线程服务；实验结束后停止服务。
- 初始测试和最终测试（含退出码）：初始执行 `-m unittest -v test_student`，运行 9 项测试，均因函数未实现而出现 NotImplementedError，结果为 `FAILED (errors=9)`，退出码为 1；证据见 [logs/starter-test.log](logs/starter-test.log) 和 [logs/starter-exit.txt](logs/starter-exit.txt)。实现后以相同命令运行，9 项测试全部通过，结果为 `OK`，退出码为 0；证据见 [logs/student-test.log](logs/student-test.log) 和 [logs/student-test-exit.txt](logs/student-test-exit.txt)。
- 实际请求 / 两组实验结果与证据文件：每组实际发送 12 次请求，客户端并发数均为 4。吞吐量按成功数除以整个测试耗时计算；P95 按成功延迟排序后第 `ceil(0.95 × 12) = 12` 项计算。本次两组均成功 12 次、失败 0 次，基准程序退出码均为 0。

  | 服务模式 | 成功数 | 失败数 | 总耗时（秒，约） | 吞吐量（请求/秒） | P95（毫秒） | 结果日志 | 退出码记录 |
  | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
  | 串行 | 12 | 0 | 0.841853 | 14.254275 | 440.110400 | [serial.log](logs/serial.log) | [serial-exit.txt](logs/serial-exit.txt) |
  | 线程 | 12 | 0 | 0.826619 | 14.516971 | 421.124300 | [threaded.log](logs/threaded.log) | [threaded-exit.txt](logs/threaded-exit.txt) |

  总耗时由日志中的成功数与未取整吞吐量反算，表中数值经四舍五入；原始统计值以日志为准。

- 遇到的问题与处理：`py -3 --version` 提示 `No installed Python found!`，退出码为 112，证据见 [logs/launcher-check.log](logs/launcher-check.log)。经确认本机已有 Python 3.12.6，后续命令均以该解释器直接执行，替代任务书中的 `py -3`。PowerShell 将单元测试写入标准错误流的内容显示为 NativeCommandError，实际成败以测试汇总及程序退出码判断。提交日志已统一为 UTF-8，移除了 PowerShell 附加的错误显示包装，并将个人绝对路径替换为文件名或脱敏标记，测试输出与退出码保持原值。
- 结论与证据边界：本次线程服务吞吐量较串行服务提高约 1.84%，P95 降低约 4.31%，两组均无请求失败。线程可在部分请求等待时处理其他请求，但本次实测差异较小，仅能说明本机本次运行结果。每组仅运行一次、样本为 12 个，nearest-rank P95 在此样本量下等于最大成功延迟，易受系统调度等波动影响；未进行重复实验，不能据此认定稳定的性能优势。负载为固定 sleep，不是真实模型推理；结论不能直接推广到 CPU 密集任务、真实模型、外网访问或生产部署。
