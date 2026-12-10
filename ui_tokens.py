# -*- coding: utf-8 -*-
"""UI 设计令牌：颜色、字体、间距、圆角只在这里维护。

页面 CSS 只消费 CSS 变量，不再散落硬编码色值；换肤或做发布渠道定制时
只需要改这个模块，页面模板与交互脚本不用动。
"""

# 字体族：优先系统中文字体，避免因缺字体回退到不一致的字形。
FONTS = {
    "ui": '"Noto Sans SC","Segoe UI Variable Text","Segoe UI","Microsoft YaHei UI","Microsoft YaHei",system-ui,sans-serif',
    "display": '"Noto Sans SC","Segoe UI Variable Display","Segoe UI","Microsoft YaHei UI",system-ui,sans-serif',
    "brand": '"Noto Serif SC","Noto Sans SC","Songti SC",Georgia,serif',
    "mono": '"Cascadia Mono","SFMono-Regular",Consolas,monospace',
}

# 4/8/12/16 的基础节奏；圆角上限 8px，避免界面过度“卡片化”。
SPACE = {"1": "4px", "2": "8px", "3": "12px", "4": "16px", "5": "24px", "6": "32px", "8": "48px", "9": "64px"}
RADIUS = {"sm": "4px", "md": "6px", "lg": "8px"}

# 深色是主体验；浅色使用冷中性底，不再铺大面积粉蓝渐变。
THEMES = {
    "dark": {
        "bg": "#090a0c",
        "rail": "#0e1014",
        "surface": "#14171d",
        "surface2": "#191d24",
        "sheet": "#11141a",
        "well": "#0b0d11",
        "ink": "#f3f1ea",
        "ink2": "#d8d3c7",
        "sub": "#a39d91",
        "faint": "#8b8579",
        "line": "rgba(255,255,255,.08)",
        "line2": "rgba(255,255,255,.16)",
        "hover": "#1a1f27",
        "accent": "#c9a46a",
        "accent-soft": "rgba(201,164,106,.13)",
        "on-accent": "#1a140c",
        "ok": "#8fc2a2",
        "warn": "#d8a66a",
        "shadow": "0 1px 0 rgba(255,255,255,.035) inset,0 18px 44px rgba(0,0,0,.26)",
        "card-shadow": "0 14px 34px rgba(0,0,0,.16)",
        "grain": "rgba(255,255,255,.032)",
        "rail-top": "#12151a",
        "rail-bottom": "#090b0e",
        "rail-hover": "rgba(255,255,255,.04)",
        "rail-line": "rgba(255,255,255,.025)",
        "rail-on": "rgba(255,255,255,.015)",
        "rail-glow": "rgba(201,164,106,.12)",
        "halo": "rgba(201,164,106,.09)",
        "halo2": "rgba(255,255,255,.035)",
        "sk1": "rgba(255,255,255,.07)",
        "sk2": "rgba(255,255,255,.16)",
        "scroll": "rgba(255,255,255,.14)",
    },
    "light": {
        "bg": "#f3f5f6",
        "rail": "rgba(255,255,255,.72)",
        "surface": "rgba(255,255,255,.78)",
        "surface2": "rgba(255,255,255,.55)",
        "sheet": "rgba(255,255,255,.74)",
        "well": "rgba(255,255,255,.50)",
        "ink": "#17202b",
        "ink2": "#354356",
        "sub": "#526071",
        "faint": "#657181",
        "line": "rgba(23,32,43,.12)",
        "line2": "rgba(23,32,43,.22)",
        "hover": "rgba(255,255,255,.62)",
        "accent": "#8a5a2b",
        "accent-soft": "rgba(138,90,43,.10)",
        "on-accent": "#fffaf2",
        "ok": "#2f6b4f",
        "warn": "#8a5a2b",
        "shadow": "0 18px 44px rgba(38,50,66,.10),inset 0 1px 0 rgba(255,255,255,.92)",
        "card-shadow": "0 12px 30px rgba(38,50,66,.08),inset 0 1px 0 rgba(255,255,255,.92)",
        "grain": "rgba(38,50,66,.018)",
        "rail-top": "rgba(255,255,255,.82)",
        "rail-bottom": "rgba(255,255,255,.56)",
        "rail-hover": "rgba(255,255,255,.64)",
        "rail-line": "rgba(23,32,43,.06)",
        "rail-on": "rgba(255,255,255,.32)",
        "rail-glow": "rgba(138,90,43,.08)",
        "halo": "rgba(138,90,43,.08)",
        "halo2": "rgba(47,107,79,.05)",
        "sk1": "rgba(38,50,66,.08)",
        "sk2": "rgba(38,50,66,.14)",
        "scroll": "rgba(38,50,66,.22)",
    },
}


def _decls(values):
    return ";".join("--%s:%s" % (k, v) for k, v in values.items())


def build_tokens():
    shared = {
        "font-ui": FONTS["ui"],
        "font-display": FONTS["display"],
        "font-brand": FONTS["brand"],
        "font-mono": FONTS["mono"],
        "fs-body": "14px",
        "fs-display": "24px",
        "fs-sm": "12.5px",
        "fs-xs": "11px",
        **{"sp-%s" % k: v for k, v in SPACE.items()},
        **{"r-%s" % k: v for k, v in RADIUS.items()},
    }
    dark = dict(shared)
    dark.update(THEMES["dark"])
    light = dict(shared)
    light.update(THEMES["light"])
    return (
        ":root{%s}\n" % _decls(dark)
        + ':root[data-theme="light"]{%s}\n' % _decls(light)
    )


TOKENS = build_tokens()
