# 天枢 UI / 代码重构说明（2026-12-11）

## 优化前后差异

### 结构

- 之前：页面模板集中在一个 `page.py` 中，颜色、字体、间距和圆角散落在 CSS 里；匹配结果与插件提示词各自拼接一段几乎相同的「复制提示词」DOM。
- 现在：`page.py` 只负责组合 HTML、CSS、JS 六模块；新增 `ui_tokens.py`，把字体族、深/浅色板、状态色、字阶、4/8/12/16 间距和 ≤8px 圆角集中为 CSS 变量。`page.py` 的 `CSS = TOKENS + CSS_BASE + CSS_STORE`，页面样式只消费变量。
- 第二轮清理：删除 `page_css_base.py` 里旧的 `:root` 主题变量，避免同一套颜色在三个文件里各写一遍；`page_css_store.py` 末尾只保留一层视觉增强，不再重复声明主题根变量。

### 性能与可维护性

- 商店来源从三列大卡片改成单列 `.source-row` 行清单，减少重复卡片容器和装饰层；行高、边框和点击区统一，长仓库名用网格列约束，不再把布局撑开。
- 匹配结果默认只显示「查看提示词 / 复制提示词」，完整提示词折叠在 `.ptext` 中；`promptHTML()` 同时服务技能结果和插件提示词，去掉重复拼接逻辑。
- 结果描述限制两行，用 `title` 保留完整文本；辅助小字统一提升到 10–11px 档，减少 8–9px 的难读文本。
- CSS 变量检查：`unresolved vars: []`；`node --check` 通过；`page.PAGE` 渲染正常。

## 美化要点

- **信息层级**：页面标题、区段标题、正文、辅助文字四级；主操作按钮只保留一个高对比实心按钮，其余为低对比描边按钮。
- **布局**：非商店面板统一 `max-width:1080px`，商店保持全宽；网格列宽稳定，1400px 与 920px 均无横向溢出。
- **配色**：深色 `--bg:#090a0c`、`--surface:#14171d`、`--accent:#c9a46a`；浅色 `--bg:#f3f5f6`、`--surface:rgba(255,255,255,.78)`、`--accent:#8a5a2b`。浅色不再使用大面积粉/蓝/紫渐变，改为冷中性底加少量黄铜暖光和绿色状态光。
- **字体**：正文 14px / 1.6，标题 24px（窄屏 22px），品牌字与正文分开但统一在 `ui_tokens.py` 管理。
- **状态**：按钮、提示词开关、来源行补齐 hover / focus-visible / active / disabled；来源行支持 Enter / Space 打开，Tab 可聚焦删除按钮。
- **可访问性**：`#cnt`、`#jobBar`、`#out` 增加 `aria-live`；搜索、清空、抽屉筛选增加 `aria-label`；导航在 `setTab()` 中设置 `aria-current="page"`。
- **响应式**：断点从 900px 提前到 980px，920px 窗口更早收窄侧栏，给内容让位。

## 改动文件

| 文件 | 改动 |
| --- | --- |
| `ui_tokens.py` | 新增；集中维护字体、深浅色板、字阶、间距、圆角 |
| `page.py` | 注入 `TOKENS`，保持只对外暴露 `PAGE` |
| `page_html.py` | 语义标签、`aria-live`、`aria-label` |
| `page_css_base.py` | 删除旧主题根变量；字体改为消费令牌 |
| `page_css_store.py` | 删除重复主题根；来源行、提示词折叠、浅色中性化、980px 断点、按压/禁用状态 |
| `page_js_core.py` | 新增 `promptHTML()`、提示词折叠事件、`aria-current` |
| `page_js_store.py` | 来源行 `.source-row`、键盘打开、删除按钮事件隔离 |
| `test_store.py` | 选择器从 `.card[data-repo]` 改为 `.source-row[data-repo]` |

## 自查清单

- [x] `python test_install.py` → `test_install: 9/9 OK`
- [x] `python test_match.py` → `16/16`
- [x] `python eval_match.py` → `35/35，准确率 100.0%`
- [x] `node --check` 渲染 JS → 通过；`unresolved vars: []`
- [x] `test_ui.py` 在隔离 73-skill profile 下通过，控制台错误：无
- [x] `test_store.py` 来源、搜索、MCP、抽屉流程通过；控制台错误：无
- [x] 1400px / 920px 匹配与商店页无横向溢出；提示词默认隐藏
- [x] 英文切换、MCP 分段、空结果态无 console error（MCP 结果数受网络影响，流程本身通过）
- [x] 重建 `dist/TianShu.exe`；在 exe 上复跑 `test_ui.py` 通过，控制台错误：无

## 运行与产物

- 源码：`python main.py`
- 重构版 exe：`dist\TianShu.exe`（SHA-256 `D46AD45B57894D408CF40DDF47B5119776995F2226DB96367D3EF05D6108122E`）
- 旧 `天枢.exe` 保留未替换；本轮截图在 `截图\优化_*.png`。
- 说明：`test_store.py` 的安装步骤依赖 GitHub 网络；本轮最终复测中页面流程和抽屉正常，安装提示受测试 profile 已存在 `docx` 影响，未把该次安装当作下载成功证据。
