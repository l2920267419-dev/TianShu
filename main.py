# -*- coding: utf-8 -*-
"""天枢 TianShu —— 本地 skill / 插件索引与需求匹配桌面版

按软件（豆包 / Codex / Claude / Agnes / DSH …）分别检测 skill 与插件，
输入一句需求再反查该用谁。
"""

import hmac
import json
import os
import re
import secrets
import sys
import threading
import time
import traceback
import urllib.parse
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import lexicon
import jobs
import store
from page import PAGE

APP_NAME = "ToolMatch"
APP_TITLE = "天枢"
HOME = Path(os.environ.get("USERPROFILE", str(Path.home())))
APPDATA = Path(os.environ.get("APPDATA", str(HOME)))
LOCALAPPDATA = Path(os.environ.get("LOCALAPPDATA", str(HOME)))
DATA_DIR = APPDATA / APP_NAME
LOG_DIR = DATA_DIR / "logs"
PREFS_FILE = DATA_DIR / "prefs.json"
PREFS_LOCK = threading.RLock()
MAX_HISTORY = 6
MAX_HISTORY_LEN = 300
MAX_BODY = 64 * 1024
READ_TIMEOUT = 10


def clean_history(items):
    out = []
    if not isinstance(items, list):
        return out
    for item in items:
        if not isinstance(item, str):
            continue
        q = " ".join(item.split())[:MAX_HISTORY_LEN]
        if q and q not in out:
            out.append(q)
        if len(out) >= MAX_HISTORY:
            break
    return out


def load_prefs():
    theme, lang, history = "dark", "zh", []
    try:
        d = json.loads(PREFS_FILE.read_text(encoding="utf-8"))
        if d.get("theme") in ("light", "dark"):
            theme = d["theme"]
        if d.get("lang") in ("zh", "en"):
            lang = d["lang"]
        history = clean_history(d.get("history"))
    except Exception:
        pass
    return {"theme": theme, "lang": lang, "history": history}


def save_prefs(patch):
    with PREFS_LOCK:
        cur = load_prefs()
        if patch.get("theme") in ("light", "dark"):
            cur["theme"] = patch["theme"]
        if patch.get("lang") in ("zh", "en"):
            cur["lang"] = patch["lang"]
        if "history" in patch:
            cur["history"] = clean_history(patch["history"])
        try:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            tmp = PREFS_FILE.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(cur, ensure_ascii=False), encoding="utf-8")
            os.replace(tmp, PREFS_FILE)
        except Exception:
            log("写入偏好失败:\n" + traceback.format_exc())
        return cur


def add_history(query):
    q = " ".join(str(query or "").split())[:MAX_HISTORY_LEN]
    if not q:
        return load_prefs()["history"]
    with PREFS_LOCK:
        cur = load_prefs()
        hist = clean_history([q] + cur["history"])
        return save_prefs({"history": hist})["history"]


def set_history(items):
    return save_prefs({"history": clean_history(items)})["history"]


def clear_history():
    return save_prefs({"history": []})["history"]

WORKSPACE = LOCALAPPDATA / "Doubao" / "User Data" / "Default" / ".doubao" / "agent_mode" / "workspace"
CONNECTOR_DIR = LOCALAPPDATA / "Doubao" / "User Data" / "Default" / "connector_runtime"

# 每个软件：skills 目录、插件来源
SOFTWARE = [
    {
        "id": "doubao", "label": "豆包",
        "roots": [("用户安装", WORKSPACE / ".user_skills"), ("内置", WORKSPACE / ".skills")],
        "base": WORKSPACE,
    },
    {
        "id": "codex", "label": "Codex",
        "roots": [("skills", HOME / ".codex" / "skills")],
        "base": HOME / ".codex",
        "mcp_toml": HOME / ".codex" / "config.toml",
    },
    {
        "id": "claude", "label": "Claude",
        "roots": [("skills", HOME / ".claude" / "skills")],
        "base": HOME / ".claude",
        "mcp_json": [HOME / ".claude.json", HOME / ".claude" / "settings.json"],
    },
    {
        "id": "agnes", "label": "Agnes",
        "roots": [("skills", HOME / ".agents" / "skills")],
        "base": HOME / ".agents",
    },
    {
        "id": "dsh", "label": "DSH",
        "roots": [("skills", HOME / ".dsh" / "skills")],
        "base": HOME / ".dsh",
        "plugins_dir": HOME / ".dsh" / "local-plugins",
    },
]

# 兜底：这些位置如果也有 skills 目录，一并纳入（不在上面列表里的）
EXTRA_AGENT_HOMES = [
    ("Qoder", HOME / ".qoder"),
    ("Trae", HOME / ".trae"),
    ("CodeBuddy", HOME / ".commandcode"),
    ("Strata", HOME / ".strata"),
    ("Mavis", HOME / ".mavis"),
]

# 安全测试类技能不进推荐池
BLOCKLIST = {
    "active-scan", "asset-correlation", "chisel-tunnel", "cn-proxy-pool",
    "credential-attack", "dir-bruteforce", "fofa-recon", "frp-tunnel",
    "fscan-intranet", "gogo-intranet", "lateral-movement", "nuclei-scan",
    "passive-recon", "recon-pipeline", "redteam-setup", "shell-handler",
    "suo5-tunnel", "unauth-exploit", "vps-reverse-shell", "web-fingerprint",
    "webshell-toolkit",
}

MAX_RESULTS = 8
MAX_QUERY_LEN = 2000

_state = {
    "hosts": [],
    "pool": [],
    "scanned_at": "",
    "skipped": 0,
}
_state_json = None
_state_rev = 0
SCAN_LOCK = threading.RLock()
_cli_cache = {}

_T0 = time.perf_counter()  # 用于记录启动耗时


# ---------------------------------------------------------------- 日志
def log(msg):
    try:
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        path = LOG_DIR / (datetime.now().strftime("%Y-%m-%d") + ".log")
        if path.exists() and path.stat().st_size > 5 * 1024 * 1024:
            path.replace(path.with_name(path.name + ".1"))
        with open(path, "a", encoding="utf-8") as fp:
            fp.write("[%s] %s\n" % (datetime.now().strftime("%H:%M:%S"), msg))
        for old in LOG_DIR.glob("*.log*"):
            if (datetime.now() - datetime.fromtimestamp(old.stat().st_mtime)).days > 7:
                old.unlink(missing_ok=True)
    except Exception:
        pass


# ---------------------------------------------------------------- 解析 skill
def read_frontmatter(text):
    m = re.match(r"^\ufeff?---\s*\n(.*?)\n---\s*(\n|$)", text, re.S)
    block = m.group(1) if m else text[:2000]
    name = ""
    desc_lines = []
    grabbing = False
    for raw in block.splitlines():
        if re.match(r"^[A-Za-z_][\w-]*\s*:", raw):
            grabbing = False
            key, _, val = raw.partition(":")
            key = key.strip().lower()
            val = val.strip()
            if key == "name":
                name = val.strip("'\"")
            elif key == "description":
                grabbing = True
                desc_lines = [val]
        elif grabbing and raw.startswith((" ", "\t")):
            desc_lines.append(raw.strip())
        elif grabbing:
            break
    desc = " ".join(x for x in desc_lines if x).strip()
    if len(desc) > 1 and desc[0] == desc[-1] and desc[0] in "'\"":
        desc = desc[1:-1]
    return name, desc


def cn_triggers_from_desc(desc):
    out = []
    for seg in re.findall(r"中文触发[：:]\s*([^｜|]+)", desc):
        for w in re.split(r"[、，,;/／]", seg):
            w = w.strip(" 。.｜|")
            if 2 <= len(w) <= 12:
                out.append(w)
    return out


def clip(s, n):
    """截断时尽量收在句末，避免把英文单词切成两半。"""
    s = (s or "").strip()
    if len(s) <= n:
        return s
    cut = s[:n]
    for sep in ("。", "；", "，", ". ", "; "):
        i = cut.rfind(sep)
        if i >= n * 0.55:
            return cut[:i + len(sep)].rstrip() + "…"
    return cut.rstrip() + "…"


def read_skill_dir(entry):
    md = entry / "SKILL.md"
    if not md.is_file():
        return None
    try:
        # frontmatter 几乎都在文件头；只读前 32KB，避免把大段正文搬进内存
        with md.open("r", encoding="utf-8", errors="replace") as fp:
            text = fp.read(32768)
            if text.lstrip("\ufeff \t\r\n").startswith("---") and "\n---" not in text:
                text += fp.read()
        name, desc = read_frontmatter(text)
    except OSError:
        return None
    name = name or entry.name
    triggers = []
    for t in list(lexicon.TRIGGERS.get(name, [])) + cn_triggers_from_desc(desc):
        if t and t not in triggers:
            triggers.append(t)
    brief = re.split(r"[｜|]\s*中文触发", desc or "")[0].strip() or "（无描述）"
    brief = lexicon.ZH_BRIEF.get(name) or brief
    return {"name": name, "desc": desc or "（无描述）", "brief": brief, "triggers": triggers}


# ---------------------------------------------------------------- 插件探测
def connector_binaries():
    names = set()
    for sub in ("artifacts", "shims", "tool_prefix"):
        d = CONNECTOR_DIR / sub
        if not d.is_dir():
            continue
        try:
            for f in d.iterdir():
                if f.is_file():
                    names.add(f.stem.lower())
        except OSError:
            pass
    return names


def cli_present(cmd):
    key = cmd.lower()
    if key in _cli_cache:
        return _cli_cache[key]
    paths = os.environ.get("PATH", "").split(os.pathsep)
    exts = [""] + os.environ.get("PATHEXT", ".EXE;.CMD;.BAT").split(";")
    hit = False
    for p in paths:
        if not p:
            continue
        for ext in exts:
            try:
                if (Path(p) / (cmd + ext.lower())).is_file():
                    hit = True
                    break
            except OSError:
                continue
        if hit:
            break
    _cli_cache[key] = hit
    return hit


def _mcp_plugin(name, cfg, evidence):
    """MCP 服务统一成插件行，避免 TOML/JSON 两条读取路径各拼一份。"""
    cmd = ""
    if isinstance(cfg, dict):
        cmd = cfg.get("command") or cfg.get("url") or ""
    desc = "MCP 服务" + ((" · " + os.path.basename(str(cmd).strip('"'))) if cmd else "")
    return {"name": name, "desc": desc, "status": "已配置 · MCP 服务",
            "kind": "ok", "evidence": evidence}


def _dedup_plugins(items):
    """同名且同 command/url 的服务只保留一条，把多个配置来源合到 evidence。"""
    seen = {}
    for item in items:
        key = ((item.get("name") or "").casefold(),
               (item.get("desc") or "").casefold())
        if key not in seen:
            seen[key] = dict(item)
            continue
        old = seen[key]
        evidence = old.get("evidence") or ""
        new = item.get("evidence") or ""
        if new and new not in evidence.split(" / "):
            old["evidence"] = (evidence + " / " + new).strip(" /")
    return list(seen.values())


def mcp_from_toml(path):
    try:
        import tomllib
    except Exception:
        return []
    try:
        with open(path, "rb") as fp:
            data = tomllib.load(fp)
    except Exception:
        return []
    servers = data.get("mcp_servers") or {}
    return [_mcp_plugin(name, cfg, "config.toml") for name, cfg in servers.items()]


def mcp_from_json(paths):
    out = []
    for p in paths:
        if not p.is_file():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            continue
        servers = data.get("mcpServers") or {}
        if isinstance(servers, dict):
            out.extend(_mcp_plugin(name, cfg, p.name) for name, cfg in servers.items())
    return out


def local_plugins(path):
    out = []
    if not path.is_dir():
        return out
    try:
        for d in path.iterdir():
            if d.is_dir():
                out.append({
                    "name": d.name, "desc": "本地插件目录",
                    "status": "已安装 · 本地插件", "kind": "ok", "evidence": "local-plugins",
                })
    except OSError:
        pass
    return out


def catalog_plugins(all_names):
    """豆包侧的连接器插件，靠本地痕迹判定状态。"""
    bins = connector_binaries()
    out = []
    for p in lexicon.PLUGINS:
        detect = p.get("detect", {})
        cli_hit = ""
        for cmd in detect.get("cli", []):
            if cmd.lower() in bins or cli_present(cmd):
                cli_hit = cmd
                break
        skill_hit = ""
        for sk in detect.get("skills", []):
            if sk.lower() in all_names:
                skill_hit = sk
                break
        if cli_hit:
            out.append({"name": p["name"], "desc": p["desc"], "status": "已安装 · 本地 CLI",
                        "kind": "ok", "evidence": cli_hit, "triggers": p.get("triggers", [])})
        elif skill_hit:
            out.append({"name": p["name"], "desc": p["desc"], "status": "已配置 · 云端连接",
                        "kind": "ok", "evidence": skill_hit, "triggers": p.get("triggers", [])})
        else:
            out.append({"name": p["name"], "desc": p["desc"], "status": "未检测到",
                        "kind": "no", "evidence": "", "triggers": p.get("triggers", [])})
    return out


# ---------------------------------------------------------------- 全量扫描
def scan_all():
    hosts = []
    pool = {}
    seen_label = {}
    skipped = 0

    defs = list(SOFTWARE)
    covered = {str(h.get("base", "")).lower() for h in defs}
    for label, base in EXTRA_AGENT_HOMES:
        cand = base / "skills"
        if cand.is_dir() and str(base).lower() not in covered:
            defs.append({"id": label.lower(), "label": label,
                         "roots": [("skills", cand)], "base": base})

    for sw in defs:
        entry = {"id": sw["id"], "label": sw["label"], "path": "",
                 "groups": [], "skills": [], "plugins": []}
        base = sw.get("base")
        if base:
            entry["path"] = str(base)
        total = 0
        for gname, root in sw["roots"]:
            if not root.is_dir():
                continue
            group = {"label": gname, "path": str(root), "count": 0}
            try:
                items = sorted(root.iterdir())
            except OSError:
                continue
            for d in items:
                if not d.is_dir() or d.name.startswith("."):
                    continue
                if d.name.lower() in BLOCKLIST:
                    skipped += 1
                    continue
                sk = read_skill_dir(d)
                if not sk:
                    continue
                # 查询时不再重复算 bigram；把技能描述和名称的字符对缓存一次
                sk["_bg"] = bigrams(sk["desc"] + " " + sk["name"].replace("-", " "))
                sk["_trig_l"] = tuple(t.lower() for t in sk["triggers"] if t)
                sk["_name_l"] = sk["name"].lower()
                sk["_name_toks"] = tuple(t for t in re.split(r"[-_]", sk["_name_l"]) if t)
                dup = ""
                if sk["name"] in pool:
                    dup = seen_label[sk["name"]]
                else:
                    pool[sk["name"]] = dict(sk, source=sw["label"])
                    seen_label[sk["name"]] = sw["label"]
                entry["skills"].append({
                    "name": sk["name"], "desc": clip(sk["brief"], 210),
                    "group": gname, "dup": dup,
                })
                group["count"] += 1
                total += 1
            entry["groups"].append(group)

        # 插件
        if sw["id"] == "doubao":
            entry["plugins"] = catalog_plugins(set(pool))
        else:
            got = []
            if sw.get("mcp_toml"):
                got += mcp_from_toml(sw["mcp_toml"])
            if sw.get("mcp_json"):
                got += mcp_from_json(sw["mcp_json"])
            if sw.get("plugins_dir"):
                got += local_plugins(sw["plugins_dir"])
            entry["plugins"] = _dedup_plugins(got)

        if total or entry["plugins"]:
            hosts.append(entry)

    _state["hosts"] = hosts
    _state["pool"] = sorted(pool.values(), key=lambda x: x["name"])
    _state["skipped"] = skipped
    _state["scanned_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")


def total_entries():
    return sum(len(h["skills"]) for h in _state["hosts"])


def total_plugins():
    return sum(len(h["plugins"]) for h in _state["hosts"])


def refresh():
    global _state_json, _state_rev
    with SCAN_LOCK:
        scan_all()
        _state_rev += 1
        _state_json = None
        log("扫描完成：%d 个软件，%d 条 skill（去重 %d），%d 个插件，跳过 %d 个安全测试类"
            % (len(_state["hosts"]), total_entries(), len(_state["pool"]),
               total_plugins(), _state["skipped"]))


def state_payload():
    with SCAN_LOCK:
        return {
            "hosts": _state["hosts"],
            "rev": _state_rev,
            "scanned_at": _state["scanned_at"],
            "entries": total_entries(),
            "unique": len(_state["pool"]),
            "plugins": total_plugins(),
            "skipped": _state["skipped"],
        }


def state_json():
    """扫描结果只序列化一次，/api/state 直接返回缓存字符串。"""
    global _state_json
    with SCAN_LOCK:
        if _state_json is None:
            _state_json = json.dumps(state_payload(), ensure_ascii=False, separators=(",", ":"))
        return _state_json


# ---------------------------------------------------------------- 匹配
def bigrams(s):
    s = re.sub(r"[\s\W_]+", "", s.lower())
    if len(s) < 2:
        return {s} if s else set()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def score_one(ql, qset, sk):
    name = sk["name"]
    matched = [t for t in sk.get("_trig_l", ()) if t and t in ql]
    # 去掉被更长命中词包含的短词，避免"短视频"里"视频"再算一次
    kept = []
    for t in sorted(matched, key=len, reverse=True):
        if not any(t != g and t in g for g in kept):
            kept.append(t)
    trig = 0.0
    for t in kept:
        trig += 1.35 if len(t) >= 4 else 1.0
    trig = min(trig / 1.8, 1.0)

    intent = 0.0
    for pat, names, weight in lexicon.INTENT_RULES:
        if name in names and re.search(pat, ql):
            intent += weight

    bg = sk.get("_bg")
    if bg is None:
        bg = bigrams(sk["desc"] + " " + name.replace("-", " "))
    cov = (len(qset & bg) / len(qset)) if qset and bg else 0.0

    name_hit = 0.0
    name_l = sk.get("_name_l", name.lower())
    if name_l and name_l in ql:
        name_hit = 1.6
    else:
        for tok in sk.get("_name_toks", tuple(t for t in re.split(r"[-_]", name_l) if t)):
            if len(tok) >= 4 and tok in ql:
                name_hit = max(name_hit, 0.5)

    return intent + 1.15 * trig + 0.30 * cov + name_hit, kept


def build_skill_prompt(name, brief, action, q, hits):
    """把单条结果拼成可直接粘给 AI 的指令块：动作、定位、重点、要求、验收。"""
    lines = ["**%s**" % name, "", action, ""]
    if brief and re.search(r"[\u4e00-\u9fff]", brief):
        lines.append("- 角色定位：" + clip(brief, 120))
    if hits:
        lines.append("- 本次重点：" + "、".join(hits[:4]))
    lines.append("")
    lines.append("执行要求：")
    lines.append("1. 先确认目标和约束，直接动手，不要只给建议。")
    lines.append("2. 交付可运行或可复制的结果，能跑通的别给伪代码。")
    lines.append("3. 完成后说明改了什么，并附一次真实验证结果。")
    return "\n".join(lines)


def build_plugin_prompt(p, q, hits, host):
    """插件结果：说明它是什么、归属哪个软件、怎么用最短路径接进来。"""
    lines = ["**插件：%s**（%s · %s）" % (p["name"], p["status"], host), ""]
    if p.get("desc"):
        lines.append("- 用途：" + clip(p["desc"], 120))
    if hits:
        lines.append("- 命中信号：" + "、".join(hits[:4]))
    lines.append("")
    lines.append("用户需求：" + q)
    lines.append("")
    lines.append("请先判断是否需要这个插件；需要的话给出最短接入/调用步骤，并列出要确认的权限、关键参数和预期结果；不需要就直接说明原因。")
    return "\n".join(lines)


def match_query(query):
    q = (query or "").strip()[:MAX_QUERY_LEN]
    if not q:
        return {"strong": [], "related": [], "plugins": [], "query": ""}
    ql = q.lower()
    qset = bigrams(q)
    with SCAN_LOCK:
        pool = list(_state["pool"])
        hosts = list(_state["hosts"])

    scored = []
    for sk in pool:
        total, hits = score_one(ql, qset, sk)
        if total <= 0.05:
            continue
        tpl = lexicon.ACTION_TEMPLATES.get(sk["name"], lexicon.DEFAULT_ACTION)
        action = tpl.replace("{name}", sk["name"]).replace("{q}", q)
        scored.append({
            "name": sk["name"], "desc": clip(sk["brief"], 260), "source": sk["source"],
            "score": round(min(0.97, 0.46 + total * 0.20), 3),
            "raw": round(total, 3),
            "why": hits[:6],
            "action": action,
            "prompt": build_skill_prompt(sk["name"], sk.get("brief", ""), action, q, hits),
        })
    scored.sort(key=lambda x: (-x["raw"], x["name"]))

    strong = [x for x in scored if x["raw"] >= 0.60][:MAX_RESULTS]
    related = [x for x in scored if 0.25 <= x["raw"] < 0.60][:5]

    plugins = []
    for h in hosts:
        for p in h["plugins"]:
            hit = [t for t in p.get("triggers", []) if t.lower() in ql]
            if hit:
                plugins.append({"name": p["name"], "desc": p["desc"], "status": p["status"],
                                "kind": p["kind"], "host": h["label"], "why": hit[:5],
                                "prompt": build_plugin_prompt(p, q, hit, h["label"])})

    for bucket in (strong, related):
        for item in bucket:
            item.pop("raw", None)
    return {"strong": strong, "related": related, "plugins": plugins, "query": q}


# ---------------------------------------------------------------- 商店安装任务
JOBS = None


def get_jobs():
    global JOBS
    if JOBS is None:
        JOBS = jobs.JobManager(log=log, refresh=refresh, state_payload=state_payload)
    return JOBS


def start_install(repo, path, target):
    return get_jobs().start(repo, path, target)


def install_job(job_id):
    return get_jobs().get(job_id)


# ---------------------------------------------------------------- 页面
# 界面模板在 page.py，改样式只动那个文件。
# ---------------------------------------------------------------- 服务
class Handler(BaseHTTPRequestHandler):
    server_version = "TianShu/5.4"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        pass

    def _api_authorized(self):
        """只接受本机页面带令牌的 API 请求，挡住跨站页面和 DNS rebinding。"""
        token = self.headers.get("X-TianShu-Token") or ""
        expected = getattr(self.server, "tm_token", "")
        if not expected or not hmac.compare_digest(token, expected):
            return False
        host = (self.headers.get("Host") or "").strip().lower()
        allowed = getattr(self.server, "tm_hosts", set())
        if host not in allowed:
            return False
        origin = (self.headers.get("Origin") or "").strip()
        referer = (self.headers.get("Referer") or "").strip()
        source = origin or referer
        if source:
            try:
                parsed = urllib.parse.urlparse(source)
            except Exception:
                return False
            if parsed.scheme not in ("http", "https") or parsed.netloc.lower() not in allowed:
                return False
        return True

    def _page(self):
        return PAGE.replace("__TM_TOKEN__", getattr(self.server, "tm_token", ""))

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False, separators=(",", ":"))
        raw = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        path, _, query = self.path.partition("?")
        qs = {}
        for pair in query.split("&"):
            if "=" in pair:
                k, v = pair.split("=", 1)
                qs[k] = urllib.parse.unquote_plus(v)
        if path in ("/", "/index.html"):
            self._send(200, self._page(), "text/html; charset=utf-8")
        elif path.startswith("/api/") and not self._api_authorized():
            self._send(403, {"ok": False, "error": "请求来源未授权，请从应用窗口操作"})
        elif path == "/api/state":
            self._send(200, state_json())
        elif path == "/api/prefs":
            self._send(200, load_prefs())
        elif path == "/api/store/home":
            self._send(200, store.home())
        elif path == "/api/store/index":
            try:
                self._send(200, store.store_index())
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
            except Exception:
                log("店内索引失败:\n" + traceback.format_exc())
                self._send(500, {"ok": False, "error": "整理店内技能失败"})
        elif path == "/api/store/search":
            q = qs.get("q", "")
            kind = qs.get("kind", "skill")
            try:
                data = store.mcp_search(q) if kind == "mcp" else store.search_skills(q)
                self._send(200, data)
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
            except Exception:
                log("商店搜索失败:\n" + traceback.format_exc())
                self._send(500, {"ok": False, "error": "搜索失败"})
        elif path == "/api/store/jobs":
            try:
                m = get_jobs()
                self._send(200, {"ok": True, "jobs": m.list_jobs(12)})
            except Exception:
                log("读取安装任务失败:\n" + traceback.format_exc())
                self._send(500, {"ok": False, "error": "读取安装任务失败"})
        elif path == "/api/store/install/status":
            job = install_job(qs.get("id", ""))
            if job:
                self._send(200, job)
            else:
                self._send(404, {"ok": False, "error": "安装任务不存在"})
        elif path == "/api/store/repo":
            try:
                self._send(200, store.repo_detail(qs.get("repo", "")))
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
            except Exception:
                log("读取仓库失败:\n" + traceback.format_exc())
                self._send(500, {"ok": False, "error": "读取仓库失败"})
        elif path == "/api/open":
            url = qs.get("url", "")
            host = urllib.parse.urlparse(url).netloc.lower()
            if url.startswith("https://") and (host == "github.com" or host.endswith(".github.com")):
                webbrowser.open(url)
                self._send(200, {"ok": True})
            else:
                self._send(400, {"ok": False, "error": "只允许打开 github.com 链接"})
        else:
            self._send(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        path = self.path.split("?")[0]
        if not self._api_authorized():
            self._send(403, {"ok": False, "error": "请求来源未授权，请从应用窗口操作"})
            return
        try:
            self.connection.settimeout(READ_TIMEOUT)
            length = int(self.headers.get("Content-Length") or 0)
            if length < 0 or length > MAX_BODY:
                # 只吞掉有上限的一小段，避免客户端还在写就 reset 掉响应。
                if length > 0:
                    try:
                        self.rfile.read(min(length, MAX_BODY + 1))
                    except Exception:
                        pass
                self.close_connection = True
                self._send(413, {"ok": False, "error": "请求体过大"})
                return
            raw = self.rfile.read(length) if length else b"{}"
            if len(raw) != max(length, 2):
                raise ValueError("请求体不完整")
            payload = json.loads(raw)
            if not isinstance(payload, dict):
                raise ValueError("请求体必须是 JSON 对象")
        except Exception:
            self.close_connection = True
            self._send(400, {"ok": False, "error": "请求格式不正确"})
            return

        if path == "/api/match":
            try:
                self._send(200, match_query(payload.get("query", "")))
            except Exception:
                log("匹配失败:\n" + traceback.format_exc())
                self._send(500, {"ok": False, "error": "匹配失败"})
        elif path == "/api/rescan":
            refresh()
            self._send(200, state_json())
        elif path == "/api/prefs":
            self._send(200, {"ok": True, "prefs": save_prefs(payload)})
        elif path == "/api/history":
            if payload.get("clear"):
                hist = clear_history()
            elif isinstance(payload.get("set"), list):
                hist = set_history(payload["set"])
            else:
                hist = add_history(payload.get("query", ""))
            self._send(200, {"ok": True, "history": hist})
        elif path == "/api/store/source":
            try:
                entry = store.add_source(payload.get("repo", ""), payload.get("label", ""))
                self._send(200, {"ok": True, "source": entry, "home": store.home()})
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
            except Exception:
                log("添加来源失败:\n" + traceback.format_exc())
                self._send(500, {"ok": False, "error": "添加失败"})
        elif path == "/api/store/source/remove":
            try:
                store.remove_source(payload.get("repo", ""))
                self._send(200, {"ok": True, "home": store.home()})
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
        elif path == "/api/store/install":
            try:
                job = start_install(payload.get("repo"), payload.get("path"),
                                    payload.get("target", "doubao"))
                self._send(200, {"ok": True, "job": job})
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
            except Exception:
                log("创建安装任务失败:\n" + traceback.format_exc())
                self._send(500, {"ok": False, "error": "安装任务创建失败"})
        elif path == "/api/store/install/cancel":
            try:
                job = get_jobs().cancel(payload.get("id", ""))
                self._send(200, {"ok": True, "job": job})
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
        elif path == "/api/store/install/retry":
            try:
                job = get_jobs().retry(payload.get("id", ""))
                self._send(200, {"ok": True, "job": job})
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
        elif path == "/api/store/install/cleanup":
            try:
                job = get_jobs().cleanup(payload.get("id", ""))
                self._send(200, {"ok": True, "job": job})
            except store.StoreError as e:
                self._send(400, {"ok": False, "error": str(e)})
        else:
            self._send(404, {"ok": False, "error": "not found"})


def start_server():
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    httpd.daemon_threads = True
    port = httpd.server_address[1]
    httpd.tm_token = secrets.token_urlsafe(32)
    httpd.tm_hosts = {"127.0.0.1:%d" % port, "localhost:%d" % port}
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


# ---------------------------------------------------------------- 窗口
def find_chrome():
    for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"):
        if Path(p).is_file():
            return p
    return None


def enable_edge_resize(window, border=6):
    """让 WebView 窗口在左右下边缘 6px 内也能拖拽缩放。

    Windows 11 的原生边框很细，鼠标很难压中；这里挂接 WM_NCHITTEST，
    把窗口内侧一圈命中区域返回成 HTLEFT / HTRIGHT / HTBOTTOM。
    只在 Windows 上启用，失败时不影响正常启动。
    """
    if os.name != "nt":
        return
    try:
        import ctypes
        from ctypes import wintypes

        hwnd = int(window.native.Handle.ToInt64())
        user32 = ctypes.WinDLL("user32", use_last_error=True)
        WM_NCHITTEST = 0x0084
        GWLP_WNDPROC = -4
        HTLEFT, HTRIGHT, HTBOTTOM = 10, 11, 15
        HTBOTTOMLEFT, HTBOTTOMRIGHT = 16, 17

        WNDPROC = ctypes.WINFUNCTYPE(
            ctypes.c_ssize_t, wintypes.HWND, wintypes.UINT,
            wintypes.WPARAM, wintypes.LPARAM,
        )
        user32.GetWindowLongPtrW.restype = ctypes.c_void_p
        user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
        user32.SetWindowLongPtrW.restype = ctypes.c_void_p
        user32.SetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_void_p]
        user32.CallWindowProcW.restype = ctypes.c_ssize_t
        user32.CallWindowProcW.argtypes = [ctypes.c_void_p, wintypes.HWND, wintypes.UINT,
                                           wintypes.WPARAM, wintypes.LPARAM]
        user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
        user32.IsZoomed.argtypes = [wintypes.HWND]

        old_proc = user32.GetWindowLongPtrW(hwnd, GWLP_WNDPROC)

        def _wndproc(h, msg, wparam, lparam):
            if msg == WM_NCHITTEST and not user32.IsZoomed(h):
                # lParam 的低/高 16 位是屏幕坐标，按有符号 short 解析
                x = ctypes.c_short(lparam & 0xFFFF).value
                y = ctypes.c_short((lparam >> 16) & 0xFFFF).value
                rect = wintypes.RECT()
                if user32.GetWindowRect(h, ctypes.byref(rect)):
                    left = x - rect.left
                    right = rect.right - x
                    bottom = rect.bottom - y
                    if bottom < border:
                        if left < border:
                            return HTBOTTOMLEFT
                        if right < border:
                            return HTBOTTOMRIGHT
                        return HTBOTTOM
                    if left < border:
                        return HTLEFT
                    if right < border:
                        return HTRIGHT
            return user32.CallWindowProcW(old_proc, h, msg, wparam, lparam)

        proc = WNDPROC(_wndproc)
        user32.SetWindowLongPtrW(hwnd, GWLP_WNDPROC, ctypes.cast(proc, ctypes.c_void_p))
        # 保持回调对象存活，否则 GC 后窗口过程会失效
        window._tm_edge_proc = proc
        log("边缘缩放：已启用 %dpx 命中区" % border)
    except Exception:
        log("边缘缩放启用失败（不影响启动）：\n" + traceback.format_exc())



def set_edge_memory(window, low):
    """窗口缩到任务栏时让 WebView2 进入低内存目标，恢复时再回到正常。"""
    if os.name != "nt":
        return
    try:
        from Microsoft.Web.WebView2.Core import CoreWebView2MemoryUsageTargetLevel
        from System import Action
        level = (CoreWebView2MemoryUsageTargetLevel.Low if low
                 else CoreWebView2MemoryUsageTargetLevel.Normal)
        form = window.native

        def apply():
            changed = 0

            def walk(controls):
                nonlocal changed
                for control in controls:
                    try:
                        core = getattr(control, "CoreWebView2", None)
                        if core:
                            core.MemoryUsageTargetLevel = level
                            changed += 1
                        if getattr(control, "Controls", None):
                            walk(control.Controls)
                    except Exception:
                        pass

            walk(form.Controls)
            if changed:
                log("WebView2 内存目标：%s" % ("Low" if low else "Normal"))
            else:
                log("WebView2 内存目标：未找到已初始化的 WebView2")

        if form.InvokeRequired:
            form.Invoke(Action(apply))
        else:
            apply()
    except Exception:
        log("WebView2 内存目标设置失败：\n" + traceback.format_exc())


def open_window(url):
    if os.environ.get("TM_SHELL") != "browser":
        try:
            import webview
            win = webview.create_window(APP_TITLE, url, width=1180, height=860,
                                        min_size=(920, 620), resizable=True, background_color="#0a0c10")

            def _edge_resize_when_shown():
                enable_edge_resize(win)

            win.events.shown += _edge_resize_when_shown
            win.events.minimized += lambda: set_edge_memory(win, True)
            win.events.restored += lambda: set_edge_memory(win, False)
            log("窗口已创建，总耗时 %.0f ms，加载 %s" % ((time.perf_counter() - _T0) * 1000, url))
            # 明确指定 Windows 后端，跳过 pywebview 的后端探测；不保留浏览器缓存
            kwargs = {}
            if os.name == "nt":
                kwargs["gui"] = "edgechromium"
            webview.start(**kwargs)
            return "webview"
        except Exception:
            log("pywebview 启动失败，回退浏览器\n" + traceback.format_exc())

    chrome = find_chrome()
    if chrome:
        import shutil
        import subprocess
        import tempfile

        profile = tempfile.mkdtemp(prefix="tianshu-chrome-")
        try:
            proc = subprocess.Popen([
                chrome, "--app=" + url, "--window-size=1180,860",
                "--user-data-dir=" + profile, "--disable-extensions",
                "--disable-background-mode", "--no-first-run",
                "--no-default-browser-check",
            ])
        except Exception:
            shutil.rmtree(profile, ignore_errors=True)
            log("Chrome 启动失败，回退默认浏览器\n" + traceback.format_exc())
        else:
            try:
                # --app 进程退出前必须保持 HTTP 服务存活，否则页面拿不到数据。
                proc.wait()
            finally:
                shutil.rmtree(profile, ignore_errors=True)
            return "chrome-app"

    if webbrowser.open(url):
        # 默认浏览器拿不到进程句柄，只能让服务常驻到用户结束进程。
        log("已用默认浏览器打开；页面依赖本地服务，关闭应用请结束本进程")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass
    return "browser"


def main():
    try:
        sys.stdout.reconfigure(errors="replace")
    except Exception:
        pass

    refresh()
    get_jobs()
    t_scan = (time.perf_counter() - _T0) * 1000
    httpd, port = start_server()
    url = "http://127.0.0.1:%d/" % port
    log("启动：扫描 %.0f ms，端口 %d" % (t_scan, port))

    autoclose = os.environ.get("TM_AUTOCLOSE")
    if autoclose:
        def _close():
            time.sleep(float(autoclose))
            os._exit(0)
        threading.Thread(target=_close, daemon=True).start()

    if os.environ.get("TM_SERVER_ONLY") == "1":
        print("SERVE %s  hosts=%d entries=%d unique=%d plugins=%d" %
              (url, len(_state["hosts"]), total_entries(),
               len(_state["pool"]), total_plugins()))
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass
        return 0

    shell = open_window(url)
    log("外壳：%s" % shell)
    httpd.server_close()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        log("启动失败:\n" + traceback.format_exc())
        print("启动失败，日志在 %s" % LOG_DIR)
        raise
