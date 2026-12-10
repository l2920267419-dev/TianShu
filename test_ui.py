# -*- coding: utf-8 -*-
"""v3 界面验收：三个页签 + 软件切换 + 搜索。"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:54101/"
SHOT_DIR = r"D:\Download\ToolMatch\截图"
os.makedirs(SHOT_DIR, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    page = b.new_page(viewport={"width": 1180, "height": 940})
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))

    page.goto(BASE)
    page.wait_for_load_state("networkidle")
    print("徽标:", page.inner_text("#cnt"))
    print("软件切换:", " | ".join(page.locator("#switches .chip").all_inner_texts()))

    # 技能页
    page.click('.nav button[data-tab="list"]')
    page.wait_for_timeout(700)
    hosts = page.locator("#hosts .host")
    print("分组数:", hosts.count())
    for i in range(hosts.count()):
        h = hosts.nth(i)
        title = h.locator(".host-h .t").inner_text()
        cnt = h.locator(".host-h .n").first.inner_text()
        print("   ", title, cnt)
    page.screenshot(path=os.path.join(SHOT_DIR, "清单预览.png"), full_page=False)

    # 切到 Codex
    page.click('#switches .chip[data-sw="codex"]')
    page.wait_for_timeout(400)
    print("切 Codex 后分组:", page.locator("#hosts .host").count(),
          "| 首条:", page.locator("#hosts .item .nm").first.inner_text())
    page.click('#switches .chip[data-sw=""]')
    page.wait_for_timeout(300)

    # 搜索
    page.fill("#lq", "app-builder")
    page.wait_for_timeout(300)
    print("搜 app-builder 条目:", page.locator("#hosts .item").count())
    page.fill("#lq", "")
    page.wait_for_timeout(200)

    # 插件页
    page.click('.nav button[data-tab="plug"]')
    page.wait_for_timeout(500)
    ph = page.locator("#phosts .host")
    print("插件分组数:", ph.count())
    for i in range(ph.count()):
        h = ph.nth(i)
        print("   ", h.locator(".host-h .t").inner_text(),
              h.locator(".host-h .n").inner_text())
        for j in range(h.locator(".plug").count()):
            pl = h.locator(".plug").nth(j)
            print("      -", pl.locator(".nm").inner_text(),
                  "|", pl.locator(".st").inner_text(),
                  "|", (pl.locator(".ev").inner_text() if pl.locator(".ev").count() else "-"))
    page.screenshot(path=os.path.join(SHOT_DIR, "插件预览.png"), full_page=True)

    # 匹配页
    page.click('.nav button[data-tab="match"]')
    page.fill("#q", "帮我做个桌面软件，能双击运行，界面要好看，做完帮我验一遍")
    page.click("#go")
    page.wait_for_selector(".row", timeout=8000)
    print("匹配:", page.locator(".row .nm").all_inner_texts())
    print("来源标注:", page.locator(".row .src").all_inner_texts())
    print("完整指令按钮:", page.locator(".copyall").count())

    # Enter 直接提交
    page.fill("#q", "C盘满了帮我清理垃圾")
    page.press("#q", "Enter")
    page.wait_for_timeout(900)
    print("Enter 提交后首条:", page.locator(".row .nm").first.inner_text())

    # 历史
    print("历史条数:", page.locator("#hist button").count())

    # 兜底：无关需求应给明确空状态，而不是崩
    page.fill("#q", "帮我看看这个星期的天气怎么样")
    page.press("#q", "Enter")
    page.wait_for_timeout(900)
    h2 = page.locator(".sect-h h2")
    empty = page.locator("#out .empty")
    print("无关需求渲染:", h2.first.inner_text() if h2.count() else ("空状态: " + empty.first.inner_text()[:18]))

    # 回到主用例截图
    page.fill("#q", "帮我做个桌面软件，能双击运行，界面要好看，做完帮我验一遍")
    page.press("#q", "Enter")
    page.wait_for_timeout(900)
    page.screenshot(path=os.path.join(SHOT_DIR, "界面预览.png"), full_page=True)

    print("控制台错误:", errs if errs else "无")
    b.close()

