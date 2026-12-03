# 第12周学生任务卡｜本机 Web 服务封装

## 目标与边界
在 Windows PowerShell、Python 3.10+ 上补全校验和计算，观察 HTTP 请求、响应与 JSONL 持久化。只访问本机 127.0.0.1；平方和只是教学负载，不是 AI 模型。本材料尚未在真实 Windows 电脑测试；若环境不符，请联系教师。只发放 student 文件夹，每人使用自己的副本；不要修改测试和服务骨架。

## 1. 准备和初始测试
在 PowerShell 进入自己的 student 文件夹（将路径替换成实际位置）：
```powershell
cd '你的路径\student'
py -3 --version
New-Item -ItemType Directory -Force logs | Out-Null
py -3 -m unittest -v test_student *> logs/starter-test.log
$startCode = $LASTEXITCODE
Get-Content logs/starter-test.log
"exit_code=$startCode" | Tee-Object logs/starter-exit.txt
```
确认版本 >=3.10。骨架未实现时出现 NotImplementedError、测试不通过是预期现象，不等于环境错误。若 py 不可用，安装/配置 Python 或请教师协助；不要复制教师答案。PowerShell 的管道退出状态可能不是 Python 的状态，请用下面单独执行的方式记录真实退出码：
```powershell
py -3 -m unittest -v test_student *> logs/student-test.log
$testCode = $LASTEXITCODE
Get-Content logs/student-test.log
"exit_code=$testCode" | Tee-Object logs/student-test-exit.txt
```

## 2. 完成代码（约30分钟）
只改 `student_policy.py`：
- TODO A `validate(payload)`：对象必须恰有 `values` 字段；值是 1–8 个整数、各在 -100 到 100，排除布尔值。返回新列表，其他情况抛 ValueError。
- TODO B `predict(values)`：计算平方和，`[1,2,3]` 结果为 14。
- 再运行上面的测试命令；10 项 OK 且真实退出码 0 才表示这些测试通过。记录未通过项目，不修改测试绕过。

## 3. 启动服务和发送请求（两个 PowerShell 窗口）
终端 A，在 student 目录：
```powershell
py -3 -u service.py --port 8120 --records records.jsonl
```
看到 READY 才继续；端口被占用就两个终端一致换成 8121。服务保持运行；结束时在 A 按 Ctrl+C。
终端 B，同样进入 student 目录：
```powershell
py -3 client.py --port 8120 --case health | Tee-Object logs/health.log
py -3 client.py --port 8120 --case good | Tee-Object logs/good.log
py -3 client.py --port 8120 --case bad | Tee-Object logs/bad.log
Get-Content records.jsonl
```
预期分别 HTTP 200、200（result 14）、400；无效请求不写入记录。客户端接收到预期 HTTP 400 时自身也返回 0，必须看 HTTP 状态而不是把进程退出码当作响应状态。`records.jsonl` 会追加，复跑前改用新记录文件并同时使用相同端口。勿输入隐私数据。

## 4. 报告与提交
提交 `student_policy.py`、初始及最终测试日志和退出码、三个请求日志、无敏感内容的 `records.jsonl`，以及 `REPORT.md`：说明请求→校验→计算→响应→持久化，比较成功/无效请求；写明版本、实际运行结果、失败和原因。不可提交凭证、完整环境变量、个人路径。教师参考代码与教师日志不是学生证据。
