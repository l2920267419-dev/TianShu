# -*- coding: utf-8 -*-
"""界面模板：组合 HTML/CSS/JS，对外仍只暴露 PAGE。"""

from page_html import HTML
from page_css_base import CSS_BASE
from page_css_store import CSS_STORE
from page_js_core import JS_CORE
from page_js_app import JS_APP
from page_js_store import JS_STORE
from ui_tokens import TOKENS

# 令牌必须放在最前，页面样式只消费变量，不反向覆盖配置。
CSS = TOKENS + CSS_BASE + CSS_STORE
JS = JS_CORE + JS_APP + JS_STORE
PAGE = HTML.replace("__CSS__", CSS).replace("__JS__", JS)
