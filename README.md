# 天枢 TIANSHU

> 先扫描本机，再用一句话找到该用的 Skill。

天枢是一个面向 Windows 的本地 AI Skills / MCP 插件管理器。它扫描本机软件已经安装的技能和插件，用一句自然语言需求帮你定位该用哪一个，并支持从 GitHub 和官方 MCP 注册表安装新技能。

![天枢需求匹配](docs/screenshots/match.png)

## 功能

- 扫描豆包、Codex、Claude、Agnes、DSH 等软件的 Skills 和插件目录，并探测 Qoder、Trae、CodeBuddy 等兼容目录。
- 输入一句需求，返回“主用 / 可搭配 / 需要连接的插件”，并生成可直接交给 AI 的完整提示词。
- 从 GitHub 仓库和官方 MCP 注册表搜索技能与插件，支持 15 个精选来源和自定义来源。
- 安装事务化：下载缓存、逐文件大小与 Git blob 哈希校验、原子写入，支持取消、重试和中断恢复。
- 本地优先：HTTP 服务只监听 `127.0.0.1`，不收集遥测；安装技能只写文件，不执行技能代码。
- 中文 / English 界面，深色 / 浅色主题。

![商店](docs/screenshots/store.png)

![安装任务](docs/screenshots/install-job.png)

## 快速开始

### 使用预构建版本

从 [Releases](https://github.com/l2920267419-dev/TianShu/releases) 下载 Windows 单文件版本，双击运行。

目标电脑需要 Microsoft Edge WebView2 Runtime。程序数据默认写入 `%APPDATA%\ToolMatch`。

### 从源码运行

需要 Python 3.13：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

`启动.bat` 使用中文 Windows 的 `cmd` 和 `chcp 936`，文件本身是 GBK 编码；不要在编辑器里另存为 UTF-8。

## 构建

```powershell
pip install pyinstaller==6.22.3
python -m PyInstaller --noconfirm --clean --onefile --windowed --name TianShu --icon app.ico main.py
```

构建产物在 `dist\TianShu.exe`。发布时只需要这个单文件 EXE，不需要同时分发源码、`.spec`、`build` 或 `dist` 目录。

## 测试

```powershell
python test_hardening.py
python test_install.py
python test_match.py
python eval_match.py
```

`test_store.py` 和 `test_ui.py` 是 Playwright + 本机 Chrome 的界面验收脚本，其中 `test_store.py` 会写入当前用户的技能目录。运行前请先阅读脚本，并在隔离的 `LOCALAPPDATA` 环境中执行。

## 数据与隐私

- 本地服务只绑定 `127.0.0.1`，并使用每个进程独立的访问 token。
- 偏好、日志和商店缓存位于 `%APPDATA%\ToolMatch`。
- 不发送遥测数据。
- 联网请求用于 GitHub API、raw.githubusercontent、jsDelivr 和 MCP 官方注册表。
- 安装第三方技能前请自行审查内容；技能由对应的宿主软件加载，天枢不会执行技能代码。

## 已知限制

- **安装完整性**：GitHub 限流时清单会退回 jsDelivr 只做浏览；若清单没有 Git blob SHA 和文件大小，安装器会明确拒绝，不会把未校验的 CDN 内容写进技能目录。
- **取消安装**：取消只保证主流程在 1 秒内进入 `cancelled`，不等待已建立的网络线程收尾；线程可能在 socket 超时后自行结束。当前版本未实现“立即终止”。
- **超大技能库扫描**：10,000 条技能目录的本机基准约为扫描 3.7 秒、匹配 53.5 毫秒；当前不做扫描索引缓存。
- **代码签名**：当前 Release 的 EXE 未签名，Windows SmartScreen 可能显示提示。

更完整的使用说明见 [使用说明.txt](使用说明.txt)。

## 项目结构

```text
main.py             本地 HTTP 服务、扫描、匹配、窗口入口
store.py            GitHub / MCP 商店、校验和事务化安装
jobs.py             安装任务状态机
lexicon.py          匹配词表和提示词模板
page*.py            HTML / CSS / JavaScript 资源
test_*.py           回归和界面验收脚本
```

## 许可证

本项目使用 MIT License，详见 [LICENSE](LICENSE)。
