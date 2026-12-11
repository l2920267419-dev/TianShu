# 天枢 v5.4.0

Windows 本地 AI Skills / MCP 插件扫描、需求匹配与事务化安装工具。

## 本版重点

- 安装事务化：下载缓存、逐文件大小与 Git blob 校验、原子写入、取消/重试/恢复。
- 本地 API 加固：token、Host/Origin/Referer 检查、64 KB 请求体限制和 10 秒读取超时。
- Chrome 回退：`--app` 窗口关闭后正确退出本地服务。
- 商店清单：jsDelivr 仅用于浏览；缺少可信 SHA 和文件大小时明确拒绝安装。
- 匹配提示词优化与 MCP 插件去重。
- 新增 8 条安全加固回归测试，保留 GBK + `chcp 936` 启动脚本。

## 交付物

- `TianShu-v5.4.0-win-x64.exe`
- `SHA256SUMS.txt`

未签名构建的 SHA-256：

```text
F4DC0CC547B6C185C2EC3536C69510A37244AD50EA85E872D67563B9135E0570
```

## 验证边界

- 源码回归：`test_hardening.py 8/8`、`test_install.py 9/9`、`test_match.py 16/16`、`eval_match.py 35/35`。
- EXE 验收使用真实 Windows GUI：扫描、需求匹配、隔离目录商店安装、正常退出。
- GitHub 限流场景使用源码级可控 429 响应验证，不依赖线上触发。
- EXE 安装验收写入隔离临时目录，未写入真实用户技能目录。

## 已知限制

- 目标电脑需要 Microsoft Edge WebView2 Runtime。
- 当前 EXE 未签名，Windows SmartScreen 可能提示。
- 取消安装不等待已建立的网络线程立即结束。
- jsDelivr 清单只用于浏览，不能作为完整性来源。

完整说明见 [README.md](README.md) 和 [使用说明.txt](使用说明.txt)。
