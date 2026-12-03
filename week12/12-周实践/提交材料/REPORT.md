# 实践报告模板

- Python版本与系统：Python 3.12.6；Windows（系统版本10.0.26200.0）；PowerShell 5.1。

- 操作步骤与参数：补全输入校验和平方和计算，运行 `-m unittest -v test_student`。启动服务，参数为 `--port 8121 --records records-task3.jsonl`；依次运行客户端health、good、bad三种请求。记录文件提交为records.jsonl。

- 初始测试和最终测试（含退出码）：初始测试10项，2项通过、1项失败、7项出错，退出码1；最终测试10项全部通过，退出码0。证据为logs中的测试日志和退出码文件；初始日志已被后续复跑覆盖，现存starter文件记录的是10项通过、退出码0。

- 实际请求 / 两组实验结果与证据文件：health返回HTTP 200、status为ok；成功组输入 [1,2,3]，返回HTTP 200、result为14，写入一条记录；无效组输入 [true,2]，返回HTTP 400、error为invalid request，记录内容不变。证据为logs/health.log、logs/good.log、logs/bad.log和records.jsonl。

- 遇到的问题与处理：在错误目录运行导致测试模块无法导入，改在项目根目录执行；函数未实现导致初始测试失败，补全后通过。8120端口请求未写入指定的新文件，改用8121端口复核成功。

- 结论与证据边界：请求经JSON解析和输入校验后计算平方和；成功结果先追加至JSONL，再返回HTTP 200；无效输入返回HTTP 400，不写入记录。HTTP状态与客户端退出码含义不同。本次验证限于本机测试及上述请求，平方和为教学计算，不是AI模型。
