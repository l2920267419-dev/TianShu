# -*- coding: utf-8 -*-
"""匹配词典：关键词、意图规则、指令模板、插件清单。

只放数据，不放逻辑。改这里就能调准匹配效果，不用动 main.py。
"""

# ---------- 手动关键词 ----------
# 命中即加分；4 字及以上的词权重更高（更具体）。
TRIGGERS = {
    # 做软件
    "app-builder": [
        "做个软件", "做软件", "小工具", "工具", "应用", "程序", "客户端", "桌面软件",
        "网站", "后台", "服务端", "脚手架", "打包", "安装包", "可执行", "单文件",
        "exe", "tauri", "electron", "pyinstaller", "双击就能用", "给同事用", "开发一个",
        "搭建", "从零做", "能用起来", "个人主页", "小页面", "页面", "脚本", "记账",
        "计算器", "批量", "重命名", "手机应用", "做个网站",
    ],
    # 写代码
    "code-assistant": [
        "写代码", "改代码", "实现功能", "加个功能", "改需求", "修bug", "修复",
        "重构", "补测试", "跨文件", "依赖", "报错", "代码", "实现", "接口",
        "解释", "讲讲", "这段代码", "什么意思", "干嘛的", "注释", "readme",
        "拆成", "拆成多个", "函数", "命名", "脚本", "加注释",
    ],
    "code-review-and-quality": [
        "评审", "review", "代码质量", "合并前", "提交前", "审查", "diff",
        "pull request", "pr", "把关", "有没有问题",
    ],
    "code-simplification": [
        "简化", "太乱", "可读性", "复杂度", "嵌套", "看不懂", "理顺", "精简", "太绕",
    ],
    "systematic-debugging": [
        "排查", "根因", "定位问题", "闪退", "跑不起来", "起不来", "崩溃",
        "反复修不好", "测试失败", "行为异常", "查问题", "没反应", "点了没反应",
        "报错栈", "异常栈", "500", "打不开", "报错了", "找不到原因",
    ],
    "test-driven-development": ["写测试", "tdd", "单元测试", "先写测试", "覆盖率"],
    "verification-before-completion": [
        "验证", "证据", "跑一遍", "确认真的", "别吹", "完成之前", "验收证据",
    ],
    "performance-optimization": [
        "性能", "太慢", "卡顿", "帧率", "加载慢", "首屏", "优化速度", "慢接口",
        "为什么慢", "sql 慢", "慢查询", "响应慢", "很慢", "优化一下", "提速",
    ],
    # 界面
    "ui-ux-pro-max": [
        "界面", "配色", "字体", "风格", "设计规范", "可访问性", "主题色",
        "暗色模式", "组件样式", "排版", "交互", "ui", "ux", "错位", "手机上",
        "响应式", "适配", "布局",
    ],
    "frontend-design": [
        "太土", "模板感", "好看", "视觉方向", "美化", "辨识度", "重设计",
        "没质感", "像模板", "高级点", "改得高级", "丑", "土",
    ],
    "ui-design": [
        "设计系统", "设计令牌", "原型", "高保真", "组件库", "信息架构",
        "栅格", "深色主题", "设计规范文档",
    ],
    "icon-design": ["图标", "icon", "favicon", "应用图标", "线性图标", "图标集"],
    "iconfever": ["app图标", "图标方案", "桌面图标", "站点图标"],
    # 验收
    "webapp-testing": [
        "验收", "测一下", "点一遍", "真跑", "浏览器测试", "截图", "前端验证",
        "能不能用", "自动化点击", "playwright",
    ],
    # 文档办公
    "html": ["网页", "单页", "静态页面", "h5", "活动页", "落地页", "html", "小页面"],
    "word": [
        "word", "文档", "公文", "合同", "报告", "排版", "纪要", "方案书",
        "说明书", "协议", "整理成文",
    ],
    "ppt": ["ppt", "幻灯片", "演示", "汇报", "路演", "课件"],
    "sheet": [
        "excel", "表格", "csv", "数据表", "透视", "统计", "对账", "台账",
        "xlsx", "汇总", "图表", "列合并", "合并单元格", "公式",
    ],
    "pdf": ["pdf", "合并pdf", "拆分", "扫描件", "表单填写", "提取文字", "转成文字"],
    "lark-doc": ["飞书文档", "在线文档", "wiki", "云文档"],
    "lark-base": ["多维表格", "业务台账", "表单收集", "仪表盘"],
    "lark-im": ["发消息", "群聊", "飞书消息", "通知到群", "群里", "发通知", "群里发"],
    "lark-mail": ["邮件", "发邮件", "收件箱", "起草邮件"],
    "lark-calendar": [
        "日程", "日历", "约会议", "会议室", "忙闲", "有什么会", "开会", "约时间",
    ],
    "lark-task": ["待办", "任务分配", "任务清单"],
    "lark-meeting": ["会议记录", "会议纪要", "妙记", "逐字稿"],
    "lark-drive": ["云盘", "上传文件", "下载文件", "文件夹权限"],
    "lark-approval": ["审批", "报销", "请假", "流程审批"],
    "lark-okr": ["okr", "目标对齐", "关键结果"],
    "lark-contact": ["通讯录", "找人", "查部门", "邮箱地址"],
    # 创作
    "doubao-creative-design": [
        "海报", "长图", "详情页", "画册", "封面", "banner", "品牌视觉", "宣传图",
        "插画", "主图", "配图",
    ],
    "doubao-creative-video": [
        "视频", "宣传片", "广告片", "口播", "短视频", "成片", "tvc", "短片",
    ],
    "doubao-creative-drama": ["短剧", "微电影", "剧情片", "动画短片", "分镜"],
    "seedream-55": ["生图", "出图", "seedream", "文生图", "画个", "画一张"],
    "seedance-25": ["视频生成", "seedance", "文生视频", "图生视频"],
    "short-video-qa": ["短视频怎么做", "拍摄脚本", "带货视频"],
    "byted-mediakit-image": [
        "去背景", "背景去掉", "抠图", "去水印", "图片处理", "文字识别", "画质",
    ],
    # 系统与自动化
    "doubao-pc-optimizer": [
        "清理", "磁盘", "c盘", "空间不足", "开机慢", "垃圾文件", "电脑卡",
        "瘦身", "释放空间", "桌面整理", "整理桌面", "电脑慢", "开机很慢",
    ],
    "computer-operator": [
        "操作电脑", "帮我点", "打开软件", "桌面自动化", "鼠标键盘", "接管电脑",
    ],
    "browser-operator": ["浏览器", "网页操作", "打开网页", "登录网站"],
    "doubao-record": ["录音", "转写", "录音转文字", "现场记录", "会议录音", "录音整理"],
    "doubao-cron-scheduler": [
        "定时", "每天", "每周", "每月", "提醒我", "自动运行", "定时任务", "cron",
        "自动备份", "每天自动",
    ],
    "doubao-map-moa": ["地图", "路线", "导航", "附近", "多远", "怎么走", "地铁"],
    "doubao-enterprise-search": ["企业知识库", "内部资料", "公司文档", "内部搜索"],
    "github-remote": ["github", "开源项目", "仓库", "pull request", "issue", "star", "fork"],
    "gitlab": ["gitlab", "自建仓库", "merge request", "推到我"],
    # skill 工程
    "skill-creator-for-work": ["做skill", "写skill", "新建skill", "skill规范", "技能"],
    "skill-forge": ["审计skill", "修skill", "skill不触发", "skill太大"],
    "skill-updater": ["更新skill", "改skill", "升级skill"],
    "ollama-qwen3-vl": ["本地模型", "ollama", "识图", "看图说话"],
    "winforms-expert": ["winforms", "窗体程序", ".net桌面"],
    "analyzing-dotnet-performance": ["dotnet", ".net性能", "c#性能"],
}

# ---------- 每个 skill 的指令模板 ----------
# {q} 会被替换成用户的需求原文。
ACTION_TEMPLATES = {
    "app-builder": "用 app-builder 把这个做出来，交付能直接启动的版本：{q}",
    "code-assistant": "用 code-assistant 直接改代码，改完告诉我动了哪些文件：{q}",
    "code-review-and-quality": "用 code-review-and-quality 过一遍，按严重程度列问题：{q}",
    "systematic-debugging": "先查根因再动手，别猜着修：{q}",
    "code-simplification": "用 code-simplification 简化，行为不能变：{q}",
    "verification-before-completion": "说完成之前先跑一遍，把输出贴出来：{q}",
    "performance-optimization": "先定位瓶颈再改，把优化前后的数据给我：{q}",
    "ui-ux-pro-max": "界面风格按 ui-ux-pro-max 来，先给方案再动手：{q}",
    "frontend-design": "用 frontend-design 重新定视觉方向，去掉模板感：{q}",
    "ui-design": "用 ui-design 出设计令牌 + 高保真原型：{q}",
    "icon-design": "用 icon-design 画图标并导出多尺寸：{q}",
    "webapp-testing": "写完用 webapp-testing 真跑一遍，截图给我：{q}",
}
DEFAULT_ACTION = "用 {name} 处理这件事：{q}"

# ---------- 意图规则 ----------
# (正则, 命中的 skill, 加分)
INTENT_RULES = [
    (r"(做|搭|开发|写|弄|搞|整|想要?)(一)?(个|下)?[^，。]{0,12}"
     r"(软件|工具|程序|应用|网站|后台|系统|客户端|小软件|app|页面|主页)", ["app-builder"], 1.35),
    (r"(打包|生成|做成|转成)[^，。]{0,8}(exe|安装包|可执行|单文件)", ["app-builder"], 1.20),
    (r"(报错|异常|闪退|崩溃|跑不起|起不来|打不开|没反应|500|找不到原因)",
     ["systematic-debugging"], 1.20),
    (r"(提交|合并|合入|上线)(前)?[^，。]{0,8}(代码|改动|分支|pr|版本)",
     ["code-review-and-quality"], 1.05),
    (r"(配色|字体|主题|视觉|太土|不好看|没质感|美化|设计稿|高级|丑)",
     ["ui-ux-pro-max"], 0.85),
    (r"(高级点|改得高级|去模板|模板感|重做视觉)", ["frontend-design"], 1.10),
    (r"(图标|favicon|logo)", ["icon-design"], 1.00),
    (r"(截图|点一遍|验收|测一下|能不能用|真跑|跑一遍)", ["webapp-testing"], 0.90),
    (r"(做|生成|画|出|来一?张)[^，。]{0,6}(图|海报|封面|插画|长图|主图)",
     ["doubao-creative-design"], 1.00),
    (r"(剪|做|生成|拍)[^，。]{0,8}(视频|短片|片子|成片|宣传片)", ["doubao-creative-video"], 0.90),
    (r"(剪短|剪一下|剪辑|去水词)", ["jianying-create"], 1.00),
    (r"(表格|excel|xlsx|csv|对账|统计|汇总|图表|透视)", ["sheet"], 1.05),
    (r"(ppt|幻灯片|汇报|演示|路演)", ["ppt"], 1.05),
    (r"(文档|报告|方案|合同|公文|说明书|纪要)", ["word"], 0.90),
    (r"(定时|每天|每周|每月|提醒|自动跑|自动备份)", ["doubao-cron-scheduler"], 1.30),
    (r"(清理|磁盘|c盘|开机慢|垃圾|瘦身|空间不足|桌面整理|电脑很?慢)",
     ["doubao-pc-optimizer"], 1.15),
    (r"(会议室|有什么会|开会|日程|约时间)", ["lark-calendar"], 1.15),
    (r"(群里|发通知|通知一下|群聊)", ["lark-im"], 1.15),
    (r"(去背景|抠图|去水印|背景去掉|图片处理)", ["byted-mediakit-image"], 1.30),
    (r"(sql|接口|查询|响应)[^，。]{0,8}(慢|优化|性能|卡)", ["performance-optimization"], 1.15),
    (r"(skill|技能)[^，。]{0,6}(创建|写|做|审计|修)", ["skill-creator-for-work"], 0.90),
    (r"(嵌套|太乱|理顺|简化|精简|可读性|太绕)", ["code-simplification"], 0.95),
    (r"(解释|讲讲|说说|干嘛|什么意思|这段代码|加注释|readme)",
     ["code-assistant"], 0.85),
]

# ---------- 中文一句话 ----------
# 很多 skill 的 description 是英文，直接显示对中文用户没意义。
# 这里给常见条目补一句中文；没覆盖到的保留原描述。
ZH_BRIEF = {
    "code-review-and-quality": "合并前按多个维度审一遍，问题按严重程度列出来",
    "code-simplification": "不改行为的前提下简化代码，去掉多余嵌套和绕的写法",
    "frontend-design": "先定视觉方向，避免模板感，给出有辨识度的界面方案",
    "systematic-debugging": "先定位根因再动手，拒绝猜着修",
    "test-driven-development": "先写失败用例再实现，按 TDD 推进",
    "verification-before-completion": "说完成之前先跑一遍，拿真实输出当证据",
    "performance-optimization": "定位前后端与数据库瓶颈，给优化前后的数据对比",
    "ui-ux-pro-max": "界面与交互设计库，配色、字体、组件规范都能查",
    "ui-design": "出设计令牌和高保真原型，覆盖深浅色与可访问性",
    "webapp-testing": "用 Playwright 真点一遍并截图，验证前端行为",
    "icon-design": "画 UI 图标并导出多尺寸，含 favicon",
    "iconfever": "从产品定位出发做 App / 站点图标方案",
    "github-remote": "在 GitHub 上查仓库、看 PR、搜代码、处理 Issue",
    "gitlab": "管理 GitLab 项目、代码、Issue 和合并请求",
    "h3-pe": "给 MiniMax H3 / 海螺视频模型写或修提示词",
    "image-qwen": "给 Qwen Image 2.1 写文生图提示词",
    "qwen-image-pe": "给 Qwen Image 2.1 写文生图提示词",
    "krea2-pe": "给 Krea 2 写图像提示词",
    "sd25-pe": "给 Seedance 2.5 优化提示词与参考素材",
    "z-image-pe": "给 Z-Image 写文生图提示词",
    "agnes-pe": "给 Agnes 图像/视频模型写提示词",
    "ollama-qwen3-vl": "本地 Ollama 跑 Qwen3-VL，做识图与截图问答",
    "skill-forge": "审计并修复 Skill 包结构",
    "skill-updater": "更新已有的 Skill，保留原结构",
    "skill-creator-for-work": "按规范创建一个新 Skill",
    "browser-operator": "操作内置浏览器：打开页面、点击、读内容",
    "computer-operator": "操作桌面应用：窗口、点击、输入",
    "analyzing-dotnet-performance": "扫 .NET 代码里的性能反模式",
    "winforms-expert": "写或改 Windows Forms 桌面程序",
    "short-video-qa": "短视频全流程问答：脚本、生成、剪辑",
}

# 插件不是靠触发词命中的，是"什么时候我该去连它"。
# detect 决定状态：cli 有本地二进制算"已安装"，只有 skill 配置算"已配置"。
# ---------- 插件 ----------
PLUGINS = [
    {
        "name": "GitHub",
        "desc": "查仓库、看 PR、搜代码、读 Issue",
        "triggers": ["github", "仓库", "开源", "pull request", "pr", "issue",
                     "代码搜索", "fork", "commit", "分支", "star"],
        "detect": {"skills": ["github-remote"], "cli": []},
    },
    {
        "name": "GitLab",
        "desc": "自建 GitLab 的项目、MR、Issue",
        "triggers": ["gitlab", "自建仓库", "merge request", "内网 git"],
        "detect": {"skills": ["gitlab"], "cli": []},
    },
    {
        "name": "地图",
        "desc": "地点、路线、公交、导航",
        "triggers": ["地图", "路线", "导航", "附近", "多远", "怎么走", "地铁", "公交"],
        "detect": {"skills": ["doubao-map-moa"], "cli": []},
    },
    {
        "name": "即梦 dreamina",
        "desc": "图片、视频、音频创作与画布管理",
        "triggers": ["即梦", "dreamina", "画布", "生成图片", "生成视频"],
        "detect": {"skills": ["dreamina-canvas-cli"], "cli": ["dreamina-canvas"]},
    },
    {
        "name": "剪映 jianying",
        "desc": "多轨道剪辑、口播去水词、成片导出",
        "triggers": ["剪映", "capcut", "剪辑", "去水词", "字幕对齐", "草稿"],
        "detect": {"skills": ["jianying-create"], "cli": ["jianying"]},
    },
    {
        "name": "即梦短剧",
        "desc": "剧本→角色→分镜→成片的短剧生产",
        "triggers": ["短剧", "漫剧", "分镜", "剧本", "角色设定"],
        "detect": {"skills": ["jimeng-drama"], "cli": ["jimeng-novel"]},
    },
    {
        "name": "飞书 lark-cli",
        "desc": "文档、云盘、消息、日历、审批、邮箱",
        "triggers": ["飞书", "lark", "云文档", "云盘", "审批", "飞书消息"],
        "detect": {"skills": ["lark-im", "lark-doc"], "cli": ["lark-cli"]},
    },
]
