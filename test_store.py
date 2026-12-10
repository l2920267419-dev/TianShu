# -*- coding: utf-8 -*-
"""商店页验收：精选来源、搜索、仓库抽屉、安装、清理。"""
import sys, io, shutil, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

BASE = sys.argv[1]
ROOT = r"D:\Download\ToolMatch"
SHOT_DIR = os.path.join(ROOT, "截图")
os.makedirs(SHOT_DIR, exist_ok=True)
DEST = os.path.join(os.environ["LOCALAPPDATA"], "Doubao", "User Data", "Default", ".doubao",
                    "agent_mode", "workspace", ".user_skills")

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    page = b.new_page(viewport={"width": 1180, "height": 900})
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE)
    page.wait_for_load_state("networkidle")

    page.click('.nav button[data-tab="store"]')
    page.wait_for_selector(".source-row[data-repo]", timeout=10000)
    print("精选来源:", page.locator(".source-row[data-repo]").count())
    page.screenshot(path=os.path.join(SHOT_DIR, "商店预览.png"), full_page=False)

    page.fill("#sq", "ppt")
    page.press("#sq", "Enter")
    page.wait_for_selector(".srow", timeout=20000)
    print("PPT 结果:", page.locator(".srow").count(), "| 首条:", page.locator(".srow .nm").first.inner_text())
    page.screenshot(path=os.path.join(SHOT_DIR, "商店搜索.png"), full_page=False)

    # MCP 切换
    page.click('#seg button[data-kind="mcp"]')
    page.wait_for_timeout(3500)
    print("MCP 结果:", page.locator(".srow").count(),
          "| 首条:", page.locator(".srow .nm").first.inner_text() if page.locator(".srow").count() else "-")

    # 回到技能，打开精选仓库
    page.click('#seg button[data-kind="skill"]')
    page.fill("#sq", "")
    page.wait_for_timeout(600)
    page.click('.source-row[data-repo="anthropics/skills"]')
    page.wait_for_selector("#drawerBody .dskill", timeout=25000)
    print("抽屉技能数:", page.locator("#drawerBody .dskill").count(),
          "| 首条:", page.locator("#drawerBody .dskill .nm").first.inner_text())
    page.screenshot(path=os.path.join(SHOT_DIR, "商店仓库.png"), full_page=False)

    # 安装第一个
    btn = page.locator("#drawerBody button[data-inst]").first
    target = btn.get_attribute("data-inst")
    btn.click()
    try:
        page.wait_for_function("document.querySelector('#toast').textContent.trim().length > 0", timeout=90000)
    except Exception:
        pass
    print("安装结果提示:", page.locator("#toast").inner_text())
    installed = page.locator("#drawerBody button.btn.done").count()
    print("标记已安装:", installed)

    # 校验落盘
    name = target.split("/")[-2]
    path = os.path.join(DEST, name)
    print("目录存在:", os.path.isdir(path), "| 文件:", os.listdir(path) if os.path.isdir(path) else [])
    print("控制台错误:", errs if errs else "无")
    b.close()

    if os.path.isdir(path):
        shutil.rmtree(path, ignore_errors=True)
        print("已清理测试安装:", path)
