# -*- coding: utf-8 -*-
"""v3 验收：按软件分组是否完整、匹配是否还准。"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
import main

main.refresh()

print("软件数: %d | 条目: %d | 去重: %d | 插件: %d | 排除安全类: %d"
      % (len(main._state["hosts"]), main.total_entries(), len(main._state["pool"]),
         main.total_plugins(), main._state["skipped"]))
print()

for h in main._state["hosts"]:
    dups = sum(1 for s in h["skills"] if s["dup"])
    print("  %-8s %3d 条 (重复 %d) | 插件 %d | %s"
          % (h["label"], len(h["skills"]), dups, len(h["plugins"]), h["path"]))
    for g in h["groups"]:
        print("      - %-6s %d 条   %s" % (g["label"], g["count"], g["path"]))
    for p in h["plugins"]:
        print("      * %-16s %s (%s)" % (p["name"], p["status"], p["evidence"] or "-"))
print()

CASES = [
    ("我要做个能双击运行的小工具，发给同事用，数据存本地", "app-builder"),
    ("把这个 python 脚本打包成单文件 exe", "app-builder"),
    ("这个页面太土了，帮我重新定一下配色和字体", "ui-ux-pro-max"),
    ("这个报错反复修不好，先帮我找到根因再改", "systematic-debugging"),
    ("写完帮我真跑一遍，点击和截图都给我", "webapp-testing"),
    ("帮我看看 github 上这个仓库最近的合并请求", "github-remote"),
    ("帮我做个汇报用的 PPT", "ppt"),
    ("C盘满了，帮我清理一下垃圾文件", "doubao-pc-optimizer"),
    ("把上个月的销售数据做成表格，算一下同比", "sheet"),
    ("每天九点提醒我喝水", "doubao-cron-scheduler"),
    ("给应用画一套图标和 favicon", "icon-design"),
    ("这段代码嵌套太深了，帮我理顺但别改行为", "code-simplification"),
    ("提交前帮我过一遍代码质量", "code-review-and-quality"),
    ("帮我写个合同文档，要排版规范", "word"),
    ("做个海报，活动宣传用", "doubao-creative-design"),
    ("给新手解释一下这段代码在干嘛", "code-assistant"),
]

ok = 0
for q, want in CASES:
    r = main.match_query(q)
    got = r["strong"][0]["name"] if r["strong"] else "(无)"
    src = r["strong"][0]["source"] if r["strong"] else "-"
    flag = "OK " if got == want else "XX "
    if got == want:
        ok += 1
    print("%s%-26s -> %-24s [%s]" % (flag, q[:24], got, src))
print()
print("命中 %d/%d" % (ok, len(CASES)))
