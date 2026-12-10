# -*- coding: utf-8 -*-
"""匹配评测：口语化说法，允许多个可接受答案。"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
import main

main.refresh()

# (需求原话, 可接受的首选集合)
CASES = [
    ("我想弄个能算房贷的小页面", {"app-builder", "html"}),
    ("我这段 js 报错了看不懂", {"systematic-debugging"}),
    ("帮我把这个网页改得高级点", {"frontend-design", "ui-ux-pro-max"}),
    ("excel 里这几列怎么合并", {"sheet"}),
    ("帮我把会议录音整理成纪要", {"doubao-record", "word", "lark-meeting"}),
    ("明天上午十点提醒我开会", {"doubao-cron-scheduler"}),
    ("这个项目的 readme 帮我写一下", {"word", "code-assistant"}),
    ("帮我把这张图背景去掉", {"byted-mediakit-image"}),
    ("视频太长了帮我剪短", {"jianying-create", "doubao-creative-video"}),
    ("写个 python 脚本批量重命名文件", {"app-builder", "code-assistant"}),
    ("帮我看下这段 sql 为什么慢", {"performance-optimization"}),
    ("这个按钮点了没反应", {"systematic-debugging", "webapp-testing"}),
    ("给我做个个人主页", {"html", "app-builder"}),
    ("把这份 pdf 转成文字", {"pdf"}),
    ("帮我把这个 xlsx 汇总一下", {"sheet"}),
    ("群里发个通知说明天放假", {"lark-im"}),
    ("查下我明天有什么会", {"lark-calendar"}),
    ("帮我订个能坐十个人的会议室", {"lark-calendar"}),
    ("看看这个仓库有多少 star", {"github-remote"}),
    ("把这个项目推到我自己的 gitlab", {"gitlab"}),
    ("帮我把桌面整理一下", {"doubao-pc-optimizer"}),
    ("电脑开机很慢怎么弄", {"doubao-pc-optimizer"}),
    ("帮我画个猫咪的插画", {"doubao-creative-design", "seedream-55"}),
    ("做个短视频封面", {"doubao-creative-design", "seedream-55"}),
    ("这个接口返回 500 了", {"systematic-debugging"}),
    ("优化一下这个函数的性能", {"performance-optimization", "code-assistant"}),
    ("帮我把代码拆成多个文件", {"code-assistant"}),
    ("这个设计稿实现成网页", {"ui-ux-pro-max", "html", "app-builder"}),
    ("给我解释下这个报错栈", {"code-assistant", "systematic-debugging"}),
    ("帮我写个每天自动备份的脚本", {"doubao-cron-scheduler", "app-builder"}),
    ("我想做个记账 app，手机上用", {"app-builder"}),
    ("帮我把这段代码加注释", {"code-assistant"}),
    ("这个页面在手机上错位了", {"ui-ux-pro-max", "webapp-testing"}),
    ("帮我把这张表格做成图表", {"sheet"}),
    ("我想给公司做个宣传片", {"doubao-creative-video"}),
]

ok = 0
miss = []
for q, want in CASES:
    r = main.match_query(q)
    got = r["strong"][0]["name"] if r["strong"] else "(无)"
    if got in want:
        ok += 1
    else:
        alt = ", ".join(x["name"] for x in r["strong"][:3]) or (", ".join(x["name"] for x in r["related"][:2]) or "无")
        miss.append((q, want, got, alt))

print("命中 %d/%d  准确率 %.1f%%" % (ok, len(CASES), ok * 100.0 / len(CASES)))
print()
if miss:
    print("未命中：")
    for q, want, got, alt in miss:
        print("  Q: %s" % q)
        print("     期望: %-38s 实得: %-24s 候选: %s"
              % ("/".join(sorted(want)), got, alt))
