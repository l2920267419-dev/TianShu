# -*- coding: utf-8 -*-
"""在线商店：GitHub 上的技能仓库 + MCP 官方注册表。

只做三件事：搜、看某个仓库里有哪些技能、把选中的技能目录复制到本地。
不执行任何下载下来的代码；写盘前会校验相对路径，防止跑出目标目录。
"""
import hashlib
import http.client
import json
import os
import re
import shutil
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import OrderedDict
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

UA = "TianShu/5.4"
HOME = Path(os.environ.get("USERPROFILE", str(Path.home())))
APPDATA = Path(os.environ.get("APPDATA", str(HOME)))
LOCALAPPDATA = Path(os.environ.get("LOCALAPPDATA", str(HOME)))
WORKSPACE = LOCALAPPDATA / "Doubao" / "User Data" / "Default" / ".doubao" / "agent_mode" / "workspace"
DATA_DIR = APPDATA / "ToolMatch"
CACHE_FILE = DATA_DIR / "store_cache.json"
CACHE_TTL = 1800

CURATED = [
    # 官方
    {"repo": "anthropics/skills", "label": "Anthropic 官方技能库", "label_en": "Anthropic official",
     "group": "官方", "group_en": "Official",
     "note": "官方维护 · 文档、设计、工程", "note_en": "Official · docs, design, engineering"},
    {"repo": "vercel-labs/agent-skills", "label": "Vercel 官方", "label_en": "Vercel official",
     "group": "官方", "group_en": "Official",
     "note": "部署、React 与组合式写法", "note_en": "Deploy, React, composition patterns"},
    {"repo": "cloudflare/skills", "label": "Cloudflare 官方", "label_en": "Cloudflare official",
     "group": "官方", "group_en": "Official",
     "note": "Agents SDK、MCP 服务端", "note_en": "Agents SDK, MCP servers"},
    {"repo": "getsentry/skills", "label": "Sentry 官方", "label_en": "Sentry official",
     "group": "官方", "group_en": "Official",
     "note": "错误监控、品牌与文档规范", "note_en": "Error monitoring, brand and docs"},
    {"repo": "obsidianmd/obsidian-skills", "label": "Obsidian 官方", "label_en": "Obsidian official",
     "group": "官方", "group_en": "Official",
     "note": "笔记库相关，官方维护", "note_en": "Vault-related, officially maintained"},
    # 社区
    {"repo": "wshobson/agents", "label": "wshobson/agents", "label_en": "wshobson/agents",
     "group": "社区", "group_en": "Community",
     "note": "工程向技能集合，后端前端测试", "note_en": "Engineering set: backend, frontend, tests"},
    {"repo": "ComposioHQ/awesome-claude-skills", "label": "Awesome Claude Skills", "label_en": "Awesome Claude Skills",
     "group": "社区", "group_en": "Community",
     "note": "社区精选合集", "note_en": "Curated community collection"},
    {"repo": "obra/superpowers", "label": "Superpowers", "label_en": "Superpowers",
     "group": "社区", "group_en": "Community",
     "note": "成体系的工作方法技能", "note_en": "Structured working methods"},
    {"repo": "obra/superpowers-skills", "label": "Superpowers Skills", "label_en": "Superpowers Skills",
     "group": "社区", "group_en": "Community",
     "note": "上一项的扩展库，三十多个", "note_en": "Extended library, 30+ skills"},
    {"repo": "alirezarezvani/claude-skills", "label": "Claude Skills 大全", "label_en": "Claude Skills library",
     "group": "社区", "group_en": "Community",
     "note": "四百多个技能，覆盖产品、营销、工程", "note_en": "400+ skills across product, marketing, engineering"},
    {"repo": "coreyhaines31/marketingskills", "label": "Marketing Skills", "label_en": "Marketing Skills",
     "group": "社区", "group_en": "Community",
     "note": "营销向：文案、SEO、投放、转化", "note_en": "Copy, SEO, ads, conversion"},
    {"repo": "JimLiu/baoyu-skills", "label": "宝玉的技能集", "label_en": "Baoyu's skills",
     "group": "社区", "group_en": "Community",
     "note": "中文友好 · 写作、插图、漫画", "note_en": "Chinese-friendly: writing, images, comics"},
    {"repo": "alchaincyf/nuwa-skill", "label": "女娲 · 人格视角", "label_en": "Nuwa · personas",
     "group": "社区", "group_en": "Community",
     "note": "花叔做的角色视角技能", "note_en": "Persona viewpoints by Huashu"},
    {"repo": "mattpocock/skills", "label": "Matt Pocock", "label_en": "Matt Pocock",
     "group": "社区", "group_en": "Community",
     "note": "前端与文档写作，短小直接", "note_en": "Frontend and writing, short and direct"},
    {"repo": "OthmanAdi/planning-with-files", "label": "Planning with Files", "label_en": "Planning with Files",
     "group": "社区", "group_en": "Community",
     "note": "长任务拆解与文件化推进", "note_en": "Break long tasks into files"},
]

NOISE_DIRS = {"node_modules", "__pycache__", "dist", "build", "site-packages", "vendor"}
_GOOD_HOST = None
CUSTOM_FILE = DATA_DIR / "sources.json"
INDEX_KEY = "store_index:v4"


class StoreError(Exception):
    pass


class InstallCancelled(Exception):
    """用户取消了安装任务。"""


def _control_check(control):
    if control is not None:
        control.check()


def _control_stage(control, stage, **kw):
    if control is not None:
        control.stage(stage, **kw)


def _control_progress(control, **kw):
    if control is not None:
        control.progress(**kw)


def targets():
    return [
        {"id": "doubao", "label": "豆包 · 用户技能", "label_en": "Doubao · user skills",
         "path": str(WORKSPACE / ".user_skills")},
        {"id": "codex", "label": "Codex", "label_en": "Codex", "path": str(HOME / ".codex" / "skills")},
        {"id": "agnes", "label": "Agnes", "label_en": "Agnes", "path": str(HOME / ".agents" / "skills")},
        {"id": "dsh", "label": "DSH", "label_en": "DSH", "path": str(HOME / ".dsh" / "skills")},
    ]


# ---------------------------------------------------------------- 网络
def _request(url, accept="application/json"):
    headers = {"User-Agent": UA, "Accept": accept}
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = "Bearer " + token
    return urllib.request.Request(url, headers=headers)


def _fetch(url, timeout=25, limit=8_000_000, cancel=None):
    last = None
    for attempt in range(2):
        try:
            with urllib.request.urlopen(_request(url), timeout=timeout) as r:
                expected = 0
                try:
                    expected = int(r.headers.get("Content-Length") or 0)
                except ValueError:
                    expected = 0
                if expected > limit:
                    raise StoreError("文件超过下载上限：%s" % url)
                chunks = []
                got = 0
                deadline = time.time() + timeout * 3
                while got < limit:
                    if cancel is not None and cancel.is_set():
                        raise InstallCancelled()
                    try:
                        buf = r.read(min(65536, limit - got))
                    except http.client.IncompleteRead as e:
                        raise StoreError("下载不完整：%s" % e)
                    if not buf:
                        break
                    chunks.append(buf)
                    got += len(buf)
                    if time.time() > deadline:
                        raise StoreError("下载超时：%s" % url)
                if expected and got != expected:
                    raise StoreError("下载长度不符：%s（应为 %d，实际 %d）"
                                     % (url, expected, got))
                return b"".join(chunks)
        except InstallCancelled:
            raise
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                raise StoreError("GitHub 接口限流了（未登录每小时 60 次），等一会儿再试")
            if e.code == 404:
                raise StoreError("仓库或路径不存在")
            raise StoreError("请求失败：HTTP %d" % e.code)
        except urllib.error.URLError as e:
            last = e
            if attempt == 0:
                time.sleep(0.6)
                continue
            raise StoreError("连不上网：%s" % (getattr(e, "reason", e),))
        except (TimeoutError, http.client.HTTPException, OSError) as e:
            last = e
            if attempt == 0:
                time.sleep(0.6)
                continue
            raise StoreError("网络不稳：%s" % (e,))
    raise StoreError("网络异常：%s" % (last,))


def _json(url, timeout=25):
    raw = _fetch(url, timeout)
    try:
        return json.loads(raw.decode("utf-8", "replace"))
    except ValueError:
        raise StoreError("返回的数据不完整，稍后再试")


def _text(url, timeout=20):
    return _fetch(url, timeout, limit=400_000).decode("utf-8", "replace")


# ---------------------------------------------------------------- 缓存
_cache_box = None
_cache_mtime = None
_cache_lock = threading.RLock()


def _cache_load():
    """进程内保留一份缓存；文件变了才重新读，避免每次查询都解析整包。"""
    global _cache_box, _cache_mtime
    with _cache_lock:
        try:
            mtime = CACHE_FILE.stat().st_mtime_ns
        except OSError:
            mtime = None
        if _cache_box is not None and mtime == _cache_mtime:
            return _cache_box
        try:
            box = json.loads(CACHE_FILE.read_text(encoding="utf-8")) if mtime is not None else {}
        except Exception:
            box = {}
        _cache_box = box
        _cache_mtime = mtime
        return box


def _cache_get(key, ttl=CACHE_TTL):
    with _cache_lock:
        box = _cache_load().get(key)
        if box and time.time() - box.get("t", 0) < box.get("ttl", ttl):
            return box.get("v")
        return None


def _cache_stale(key):
    """过期也认，网络挂了就先用旧的。"""
    with _cache_lock:
        box = _cache_load().get(key)
        return box.get("v") if box else None


def _cache_write(box):
    """把缓存写回磁盘；先写临时文件再原子替换，失败时保留旧缓存。"""
    tmp = CACHE_FILE.with_name(CACHE_FILE.name + ".tmp")
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        tmp.write_text(json.dumps(box, ensure_ascii=False, separators=(",", ":")),
                       encoding="utf-8")
        os.replace(tmp, CACHE_FILE)
        return CACHE_FILE.stat().st_mtime_ns
    except Exception:
        try:
            tmp.unlink(missing_ok=True)
        except Exception:
            pass
        return None


def _cache_put(key, val, ttl=None):
    global _cache_mtime
    with _cache_lock:
        box = _cache_load()
        box[key] = {"t": time.time(), "v": val}
        if ttl:
            box[key]["ttl"] = ttl
        if len(box) > 80:
            for k in sorted(box, key=lambda x: box[x].get("t", 0))[:20]:
                box.pop(k, None)
        _cache_mtime = _cache_write(box)


def _cache_drop(key):
    global _cache_mtime
    with _cache_lock:
        box = _cache_load()
        if key in box:
            box.pop(key, None)
            _cache_mtime = _cache_write(box)


# ---------------------------------------------------------------- 解析
def _frontmatter(text):
    """只认 name / description，够展示用。"""
    if not text.lstrip().startswith("---"):
        return "", ""
    body = text.lstrip()[3:]
    end = body.find("\n---")
    block = body[:end if end > 0 else 3000]
    name, desc = "", ""
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        low = line.strip().lower()
        if low.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip("\"'")
        elif low.startswith("description:"):
            val = line.split(":", 1)[1].strip()
            if val in (">", "|", ">-", "|-", ">+", "|+"):
                i += 1
                parts = []
                while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                    if lines[i].strip():
                        parts.append(lines[i].strip())
                    i += 1
                desc = " ".join(parts)
                continue
            desc = val.strip("\"'")
        i += 1
    return name.strip(), desc.strip()


def _short(desc, n=150):
    desc = re.sub(r"\s+", " ", (desc or "")).strip()
    return desc if len(desc) <= n else desc[:n].rstrip() + "…"


# ---------------------------------------------------------------- 技能搜索
def _hit(item, query):
    """词面是否真的对得上：整串命中，或每个词都出现在仓库名/描述里。"""
    q = (query or "").strip().lower()
    if not q:
        return True
    hay = ((item.get("full_name") or "") + " " + (item.get("description") or "")).lower()
    if q in hay:
        return True
    parts = [p for p in re.split(r"\s+", q) if p]
    return bool(parts) and all(p in hay for p in parts)


_SEARCH_LOCKS = OrderedDict()
_SEARCH_LOCKS_GUARD = threading.Lock()
_SEARCH_LOCKS_MAX = 200


def _search_lock(key):
    """同一查询只让一个线程打 GitHub；最多保留 200 个 key。"""
    with _SEARCH_LOCKS_GUARD:
        lock = _SEARCH_LOCKS.pop(key, None)
        if lock is None:
            lock = threading.Lock()
        _SEARCH_LOCKS[key] = lock
        while len(_SEARCH_LOCKS) > _SEARCH_LOCKS_MAX:
            victim = None
            for old_key, old_lock in _SEARCH_LOCKS.items():
                if old_key != key and not old_lock.locked():
                    victim = old_key
                    break
            if victim is None:
                break
            _SEARCH_LOCKS.pop(victim, None)
        return lock


def search_skills(query, limit=24):
    query = (query or "").strip()
    key = "skill_search2:" + (query or "@topic")
    cached = _cache_get(key)
    if cached:
        return cached
    with _search_lock(key):
        return _search_skills_locked(query, key, limit)


def _search_skills_locked(query, key, limit):
    cached = _cache_get(key)
    if cached:
        return cached
    q = (query + " topic:claude-skill") if query else "topic:claude-skill"
    url = ("https://api.github.com/search/repositories?q=" + urllib.parse.quote(q)
           + "&sort=stars&order=desc&per_page=%d" % limit)
    try:
        data = _json(url)
    except StoreError as e:
        old = _cache_stale(key)
        if old:
            old = dict(old)
            old["offline"] = str(e)
            return old
        raise
    items = []
    for it in data.get("items", []):
        items.append({
            "repo": it.get("full_name"),
            "desc": _short(it.get("description") or "（无描述）", 160),
            "stars": it.get("stargazers_count", 0),
            "updated": (it.get("pushed_at") or "")[:10],
            "lang": it.get("language") or "",
            "url": it.get("html_url"),
            "hit": _hit(it, query),
        })
    out = {"items": items, "total": data.get("total_count", len(items)),
           "note": "按 star 排序，取前 %d 个" % limit}
    _cache_put(key, out)
    return out


# ---------------------------------------------------------------- 仓库详情
def _is_noise(path):
    """隐藏目录、依赖目录里的 SKILL.md 不算技能（.github/PULL_REQUEST_TEMPLATE 之类）。"""
    segs = path.split("/")[:-1]
    return any(s.startswith(".") or s in NOISE_DIRS for s in segs)


SKIP_SKILL_DIRS = ("template", "template-skill", "example-skill", "sample-skill")


def _skill_items(tree, repo):
    """从文件树里提取技能目录，按目录名去重，保留最短路径。"""
    paths = [x["path"] for x in tree
             if x.get("path", "").rsplit("/", 1)[-1].lower() == "skill.md"
             and not _is_noise(x["path"])]
    paths = [p for p in paths
             if (p.rsplit("/", 2)[-2] if "/" in p else "").lower() not in SKIP_SKILL_DIRS]
    seen = {}
    for p in sorted(paths, key=lambda s: (s.count("/"), len(s))):
        folder = p.rsplit("/", 2)[-2] if "/" in p else repo.split("/")[-1]
        seen.setdefault(folder, p)
    return [{"folder": f, "path": p} for f, p in seen.items()]


def _tree_jsdelivr(repo, branch):
    """GitHub 限流时改用 jsDelivr 的文件清单，不消耗 API 额度。

    jsDelivr 的 flat 清单可能落后于当前分支，且它的 hash/size 曾出现与
    CDN 实际文件不一致的情况，所以这里只取路径，不用它做完整性判断；
    完整性仍由下载后的空文件/HTML 错误页检查兜底。
    """
    for ref in (branch, "main", "master"):
        try:
            data = _json("https://data.jsdelivr.com/v1/packages/gh/%s@%s?structure=flat"
                         % (repo, urllib.parse.quote(ref)))
        except StoreError:
            continue
        files = data.get("files") or []
        if files:
            return [{"path": f.get("name", "").lstrip("/"), "type": "blob"}
                    for f in files]
    raise StoreError("读不到仓库的文件清单")


def _tree(repo, branch):
    """整棵树的路径列表，缓存 15 分钟——GitHub 未登录只有 60 次/小时。"""
    key = "tree:v3:%s@%s" % (repo, branch)
    cached = _cache_get(key, ttl=900)
    if cached is not None:
        return cached
    try:
        data = _json("https://api.github.com/repos/%s/git/trees/%s?recursive=1"
                     % (repo, urllib.parse.quote(branch)))
        items = [{"path": x.get("path", "").lstrip("/"), "type": x.get("type"),
                  "size": x.get("size") or 0, "sha": x.get("sha") or ""}
                 for x in data.get("tree", [])]
        if not items:
            raise StoreError("空仓库")
    except StoreError:
        items = _tree_jsdelivr(repo, branch)
    _cache_put(key, items)
    return items


def _repo_meta(repo, branch_hint=""):
    """仓库信息；撞上限流就退化成空壳，不影响列技能。"""
    try:
        return _json("https://api.github.com/repos/" + repo)
    except StoreError as e:
        if "限流" in str(e):
            return {"default_branch": branch_hint or "main", "stargazers_count": None,
                    "description": "", "pushed_at": "", "html_url": "https://github.com/" + repo,
                    "_degraded": True}
        raise


def _raw_text(repo, branch, path):
    """取文件原文，raw 不通就换 jsDelivr。"""
    rel = urllib.parse.quote(path)
    try:
        return _text("https://raw.githubusercontent.com/%s/%s/%s" % (repo, branch, rel))
    except Exception:
        return _text("https://cdn.jsdelivr.net/gh/%s@%s/%s" % (repo, branch, rel))


def repo_detail(repo):
    repo = (repo or "").strip().strip("/")
    if not re.fullmatch(r"[\w.\-]+/[\w.\-]+", repo):
        raise StoreError("仓库名要写成 owner/name")
    key = "repo:" + repo
    cached = _cache_get(key, ttl=900)
    if cached:
        return cached

    meta = _repo_meta(repo)
    branch = meta.get("default_branch") or "main"
    tree = _tree(repo, branch)
    paths = [x["path"] for x in _skill_items(tree, repo)]
    truncated = len(paths) > 40
    paths = paths[:40]

    def one(path):
        folder = path.rsplit("/", 2)[-2] if path.count("/") >= 1 else repo.split("/")[-1]
        try:
            name, desc = _frontmatter(_raw_text(repo, branch, path))
        except Exception:
            name, desc = "", ""
        return {"path": path, "folder": folder, "name": name or folder, "desc": _short(desc, 200)}

    with ThreadPoolExecutor(max_workers=8) as pool:
        skills = list(pool.map(one, paths))

    out = {
        "repo": repo, "branch": branch,
        "stars": None if meta.get("_degraded") else meta.get("stargazers_count", 0),
        "desc": _short(meta.get("description") or "", 240),
        "updated": (meta.get("pushed_at") or "")[:10],
        "url": meta.get("html_url"), "skills": skills, "truncated": truncated,
        "count": len(paths),
    }
    _cache_put(key, out, ttl=120 if meta.get("_degraded") else 900)
    return out


def store_index():
    """精选来源里所有 SKILL.md 的目录名单，给「店内」搜索用。"""
    sources = home()["curated"]
    repos = [s["repo"] for s in sources]
    cached = _cache_get(INDEX_KEY, ttl=21600)
    if cached and cached.get("repos") == repos:
        return cached

    def one(s):
        repo = s["repo"]
        row = {"repo": repo, "label": s.get("label") or repo,
               "label_en": s.get("label_en") or s.get("label") or repo,
               "note": s.get("note") or "", "note_en": s.get("note_en") or "",
               "group": s.get("group") or "", "group_en": s.get("group_en") or "",
               "custom": bool(s.get("custom")), "skills": [], "count": 0, "error": None}
        try:
            meta = _repo_meta(repo)
            branch = meta.get("default_branch") or "main"
            tree = _tree(repo, branch)
            row["skills"] = sorted(_skill_items(tree, repo), key=lambda x: x["folder"])
            row["count"] = len(row["skills"])
        except Exception as e:
            row["error"] = str(e)[:120]
        return row

    rows = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(one, sources))
    errors = sum(1 for r in rows if r["error"])
    if errors == len(rows):
        raise StoreError("店内技能清单读不出来，检查网络后再试")
    out = {"sources": rows, "repos": repos,
           "count": sum(r["count"] for r in rows),
           "partial": errors,
           "built_at": time.strftime("%Y-%m-%d %H:%M")}
    _cache_put(INDEX_KEY, out, ttl=600 if errors else 21600)
    return out


# ---------------------------------------------------------------- 安装前检查
_WIN_RESERVED = {"CON", "PRN", "AUX", "NUL", "CLOCK$", "CONIN$", "CONOUT$"}
_WIN_RESERVED.update("COM%d" % i for i in range(1, 10))
_WIN_RESERVED.update("LPT%d" % i for i in range(1, 10))
_BAD_PATH_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def _fmt_size(n):
    n = float(n or 0)
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return ("%.0f %s" % (n, unit)) if unit == "B" else ("%.1f %s" % (n, unit))
        n /= 1024


def _safe_rel_parts(rel):
    """把仓库里的相对路径拆成安全段；任何可能写出目录的写法都拒绝。"""
    raw = (rel or "").replace("\\", "/")
    if not raw or raw.startswith("/") or re.match(r"^[A-Za-z]:", raw):
        raise StoreError("技能里有绝对路径：%s" % (rel or "(空)"))
    parts = []
    for part in raw.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            raise StoreError("技能里有目录穿越：%s" % rel)
        if _BAD_PATH_CHARS.search(part):
            raise StoreError("技能里有非法文件名：%s" % part)
        if part.endswith((" ", ".")):
            raise StoreError("技能里有 Windows 不支持的结尾：%s" % part)
        if part.split(".", 1)[0].upper() in _WIN_RESERVED:
            raise StoreError("技能里有 Windows 保留名：%s" % part)
        parts.append(part)
    if not parts:
        raise StoreError("技能路径是空的")
    return parts


def _is_reparse(path):
    p = Path(path)
    try:
        if p.is_symlink():
            return True
        if os.name == "nt":
            attrs = getattr(p.stat(follow_symlinks=False), "st_file_attributes", 0)
            return bool(attrs & 0x400)  # FILE_ATTRIBUTE_REPARSE_POINT
    except OSError:
        return False
    return False


STAGE_PREFIX = ".tianshu-stage-"


def cleanup_stale_stages(root, max_age=3600):
    """只清理本应用创建的隐藏 stage，避免误删用户目录。"""
    root = Path(root)
    now = time.time()
    for p in root.glob(STAGE_PREFIX + "*"):
        try:
            if p.is_dir() and now - p.stat().st_mtime > max_age:
                shutil.rmtree(p, ignore_errors=True)
        except OSError:
            pass


def _ensure_writable_dir(path, label):
    p = Path(path)
    try:
        p.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise StoreError("%s不可写：%s" % (label, e))
    if not p.is_dir():
        raise StoreError("%s不是目录：%s" % (label, p))
    if _is_reparse(p):
        raise StoreError("%s是符号链接或目录联接，已拒绝写入：%s" % (label, p))
    try:
        fd, probe = tempfile.mkstemp(prefix=".tianshu-probe-", dir=str(p))
        os.close(fd)
        os.unlink(probe)
    except OSError as e:
        raise StoreError("%s不可写：%s" % (label, e))
    return p


def _check_space(target_root, cache_dir, total):
    """下载前检查磁盘；同一分区按“下载 + 写入 + 余量”，跨分区分别检查。"""
    target_root = Path(target_root)
    cache_dir = Path(cache_dir)
    need_each = int(total) + 8 * 1024 * 1024
    same_drive = target_root.drive.lower() == cache_dir.drive.lower()
    need = need_each * 2 if same_drive else need_each
    free = shutil.disk_usage(str(target_root)).free
    if free < need:
        raise StoreError("磁盘空间不足：%s 需要约 %s，当前可用 %s"
                         % (target_root.drive or target_root, _fmt_size(need), _fmt_size(free)))
    if not same_drive:
        free_cache = shutil.disk_usage(str(cache_dir)).free
        if free_cache < need_each:
            raise StoreError("缓存盘空间不足：需要约 %s，当前可用 %s"
                             % (_fmt_size(need_each), _fmt_size(free_cache)))


def validate_install(repo, path, target_id="doubao"):
    """校验安装请求，返回规范化参数；不访问网络。"""
    repo = (repo or "").strip().strip("/")
    path = (path or "").strip().lstrip("/")
    if not re.fullmatch(r"[\w.\-]+/[\w.\-]+", repo):
        raise StoreError("仓库名不对")
    if not path.lower().endswith("skill.md"):
        raise StoreError("只能装目录里的 SKILL.md")
    parts = _safe_rel_parts(path)
    if parts[-1].lower() != "skill.md":
        raise StoreError("只能装目录里的 SKILL.md")
    root = next((t for t in targets() if t["id"] == target_id), None)
    if not root:
        raise StoreError("未知的安装位置")
    path = "/".join(parts)
    base = path.rsplit("/", 1)[0] if "/" in path else ""
    folder = base.rsplit("/", 1)[-1] if base else repo.split("/")[-1]
    folder = _BAD_PATH_CHARS.sub("_", folder).strip(" .") or "skill"
    if folder.split(".", 1)[0].upper() in _WIN_RESERVED:
        raise StoreError("技能目录名是 Windows 保留名：%s" % folder)
    return {"repo": repo, "path": path, "root": root, "base": base, "folder": folder}


def _check_blob(item, data):
    """大小 + Git blob SHA-1 / 可选 SHA-256 + 错误页检查。"""
    rel = item.get("path", "")
    expected_size = int(item.get("size") or 0)
    if expected_size and len(data) != expected_size:
        raise StoreError("文件大小校验失败：%s（应为 %d，实际 %d）"
                         % (rel, expected_size, len(data)))
    if not data:
        raise StoreError("文件内容为空：%s" % rel)
    sha = (item.get("sha") or "").lower()
    if re.fullmatch(r"[0-9a-f]{40}", sha):
        h = hashlib.sha1()
        h.update(("blob %d\0" % len(data)).encode("ascii"))
        h.update(data)
        if h.hexdigest() != sha:
            raise StoreError("文件校验失败：%s" % rel)
    expected_sha256 = (item.get("sha256") or "").lower()
    if re.fullmatch(r"[0-9a-f]{64}", expected_sha256):
        if hashlib.sha256(data).hexdigest() != expected_sha256:
            raise StoreError("文件 SHA-256 校验失败：%s" % rel)
    low = rel.lower()
    if low.endswith("skill.md"):
        head = data[:512].lstrip().lower()
        if head.startswith((b"<!doctype", b"<html", b"<?xml")):
            raise StoreError("SKILL.md 下载成了网页错误页：%s" % rel)
    return hashlib.sha256(data).hexdigest()


# ---------------------------------------------------------------- 安装
def install_skill(repo, path, target_id="doubao", control=None, cache_dir=None):
    """只取选中技能目录里的文件，不拉整个仓库。

    下载先落到缓存目录，逐文件做大小、Git blob SHA-1 和 SHA-256 校验，
    全部通过后再写入临时目录并原子换到正式目录。失败/取消时缓存保留，
    重试可以复用已经下完的文件；正式目录不会出现半成品。
    """
    req = validate_install(repo, path, target_id)
    repo, path, root = req["repo"], req["path"], req["root"]
    base, folder = req["base"], req["folder"]
    _control_check(control)
    _control_stage(control, "preparing")

    meta = _repo_meta(repo, "main")
    branch = meta.get("default_branch") or "main"
    refs = [branch]
    if meta.get("_degraded"):
        # 限流时拿不到真实默认分支，常见仓库不是 main 就是 master
        for ref in ("master", "main"):
            if ref not in refs:
                refs.append(ref)
    tree = _tree(repo, branch)
    _control_check(control)

    if base:
        blobs = [x for x in tree
                 if x.get("type") == "blob"
                 and (x["path"].casefold() == base.casefold()
                      or x["path"].casefold().startswith(base.casefold() + "/"))]
    else:
        # 技能直接放在仓库根目录：只装根目录这一层，避免把整个项目搬下来
        blobs = [x for x in tree
                 if x.get("type") == "blob" and "/" not in x["path"]]
    if not blobs:
        raise StoreError("仓库里找不到这个技能目录，可能刚被删了")

    # jsDelivr 清单只有路径，没有 Git blob SHA 和大小；没有可信摘要时拒绝安装，
    # 不把“CDN 当前返回的内容”当作仓库原文。
    untrusted = [x["path"] for x in blobs
                 if "size" not in x or not x.get("sha")]
    if untrusted:
        raise StoreError(
            "GitHub 文件清单缺少大小或 SHA，无法校验下载完整性，已拒绝安装。"
            "请等 GitHub 限流恢复后重试。"
        )

    seen = {}
    base_parts = base.split("/") if base else []
    for item in blobs:
        raw = item["path"]
        raw_parts = raw.split("/")
        if base_parts and len(raw_parts) > len(base_parts) and all(
                a.casefold() == b.casefold() for a, b in zip(raw_parts, base_parts)):
            raw = "/".join(raw_parts[len(base_parts):])
        rel_parts = _safe_rel_parts(raw)
        rel = "/".join(rel_parts)
        key = rel.casefold()
        if key in seen:
            raise StoreError("技能里有大小写冲突的文件：%s / %s" % (seen[key], rel))
        seen[key] = rel
        item["_rel"] = rel

    total = sum(int(x.get("size") or 0) for x in blobs)
    if len(blobs) > 300:
        raise StoreError("这个目录有 %d 个文件，不像单个技能，先不装" % len(blobs))
    if total > 25 * 1024 * 1024:
        raise StoreError("这个技能目录超过 25MB，先不装")

    dest_root = Path(root["path"])
    dest = dest_root / folder
    if dest.exists() or dest.is_symlink():
        raise StoreError("「%s」已经在 %s 里了，先删掉旧的再装" % (folder, root["label"]))
    dest_root = _ensure_writable_dir(dest_root, "目标目录")

    own_cache = cache_dir is None
    cache = Path(cache_dir) if cache_dir else Path(tempfile.mkdtemp(prefix="tianshu-cache-"))
    cache = _ensure_writable_dir(cache, "下载缓存目录")
    _check_space(dest_root, cache, total)
    _control_stage(control, "downloading", files_total=len(blobs),
                   bytes_total=total, files_done=0, bytes_done=0)

    def _get(path):
        """取一个文件；raw 和 jsDelivr 都试，先走上次成功的那个。"""
        rel = urllib.parse.quote(path)
        last = None
        for ref in refs:
            hosts = [
                ("raw", "https://raw.githubusercontent.com/%s/%s/%s" % (repo, ref, rel)),
                ("jsd", "https://cdn.jsdelivr.net/gh/%s@%s/%s" % (repo, ref, rel)),
            ]
            if _GOOD_HOST == "jsd":
                hosts.reverse()
            for attempt in range(2):
                for name, url in hosts:
                    try:
                        _control_check(control)
                        blob = _fetch(
                            url, timeout=10, limit=32 * 1024 * 1024,
                            cancel=getattr(control, "cancel_event", None) if control else None,
                        )
                        globals()["_GOOD_HOST"] = name
                        return blob, None
                    except InstallCancelled:
                        raise
                    except StoreError as e:
                        last = e
                        if "不存在" in str(e):
                            continue
                if last and "不存在" in str(last):
                    break
                time.sleep(0.3)
        return None, last

    def grab(item):
        if control is not None:
            _control_check(control)
        rel = item["_rel"]
        cache_file = cache.joinpath(*_safe_rel_parts(rel))
        if cache_file.is_file():
            try:
                data = cache_file.read_bytes()
                _check_blob(item, data)
                return item, True
            except StoreError:
                cache_file.unlink(missing_ok=True)

        blob, err = _get(item["path"])
        if blob is not None:
            _check_blob(item, blob)
            return item, blob
        # jsDelivr 的文件清单会把名字转小写，真名可能是 FORMS.md，按大小写变体再试一次
        head, _, name = item["path"].rpartition("/")
        stem, dot, ext = name.rpartition(".")
        alts = []
        if dot:
            alts += [stem.upper() + "." + ext, stem.capitalize() + "." + ext]
        alts.append(name.upper())
        alts.append(name.lower())
        for alt in dict.fromkeys(alts):
            if alt == name:
                continue
            path2 = (head + "/" + alt) if head else alt
            blob, err = _get(path2)
            if blob is not None:
                item2 = dict(item, path=path2)
                _check_blob(item2, blob)
                return item2, blob
        if "不存在" in str(err):
            # 清单里的文件在下载时消失了，不能把缺文件的技能当成完整安装。
            raise StoreError("清单里的文件下载失败：%s" % item["path"])
        raise StoreError("下 %s 失败：%s" % (item["path"], err or "网络不通"))

    fetched = []
    pool = ThreadPoolExecutor(max_workers=6)
    futures = [pool.submit(grab, item) for item in blobs]
    pending = set(futures)
    aborted = False
    try:
        while pending:
            if control is not None:
                _control_check(control)
            done, pending = wait(pending, timeout=0.2,
                                  return_when=FIRST_COMPLETED)
            if control is not None:
                _control_check(control)
            for fut in done:
                item, data = fut.result()
                if data is True:
                    pass
                elif data is not None and item.get("path"):
                    rel = item["_rel"]
                    cache_file = cache.joinpath(*_safe_rel_parts(rel))
                    cache_file.parent.mkdir(parents=True, exist_ok=True)
                    part = cache_file.with_name(cache_file.name + ".part")
                    part.write_bytes(data)
                    os.replace(part, cache_file)
                fetched.append((item, data))
                _control_progress(
                    control,
                    files_done=len([x for x in fetched if x[0].get("path")]),
                    bytes_done=sum(int(x[0].get("size") or 0) for x in fetched),
                )
    except Exception as e:
        aborted = True
        for fut in futures:
            fut.cancel()
        if isinstance(e, (InstallCancelled, StoreError)):
            raise
        raise StoreError("下载失败：%s" % e)
    finally:
        pool.shutdown(wait=not aborted, cancel_futures=aborted)

    _control_check(control)
    _control_stage(control, "verifying")
    verified = []
    skipped = 0
    for item, _ in fetched:
        if not item.get("path") or not item.get("_rel"):
            skipped += 1
            continue
        cache_file = cache.joinpath(*_safe_rel_parts(item["_rel"]))
        if not cache_file.is_file():
            raise StoreError("下载缓存缺少文件：%s" % item["_rel"])
        data = cache_file.read_bytes()
        digest = _check_blob(item, data)
        verified.append((item, cache_file, digest))

    if not verified:
        raise StoreError("这个技能目录是空的")

    _control_stage(control, "writing")
    stage = Path(tempfile.mkdtemp(prefix=STAGE_PREFIX, dir=str(dest_root)))
    manifest = []
    try:
        for item, cache_file, digest in sorted(verified, key=lambda x: x[0]["_rel"]):
            _control_check(control)
            out = stage.joinpath(*_safe_rel_parts(item["_rel"]))
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(cache_file, out)
            manifest.append({
                "path": item["_rel"],
                "size": out.stat().st_size,
                "sha256": digest,
            })
        if dest.exists() or dest.is_symlink():
            raise StoreError("目标目录在安装过程中被创建了：%s" % folder)
        os.replace(stage, dest)
        stage = None
    finally:
        if stage is not None:
            shutil.rmtree(stage, ignore_errors=True)

    manifest_hash = hashlib.sha256(
        json.dumps(manifest, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()
    if own_cache:
        shutil.rmtree(cache, ignore_errors=True)
    _control_stage(control, "scanning")
    return {"ok": True, "name": folder, "dest": str(dest),
            "target": root["label"], "files": len(manifest), "skipped": skipped,
            "bytes": sum(x["size"] for x in manifest),
            "sha256": manifest_hash, "manifest": manifest}


# ---------------------------------------------------------------- MCP 注册表
def _mcp_config(server):
    packages = server.get("packages") or []
    remotes = server.get("remotes") or []
    if packages:
        pkg = packages[0] or {}
        ident = pkg.get("identifier") or ""
        kind = (pkg.get("registryType") or "npm").lower()
        if not ident:
            return None
        if kind in ("pypi", "python"):
            return {"command": "uvx", "args": [ident]}
        return {"command": "npx", "args": ["-y", ident]}
    if remotes:
        remote = remotes[0] or {}
        url = remote.get("url")
        if url:
            return {"type": "http", "url": url}
    return None


def mcp_search(query="", limit=30):
    query = (query or "").strip()
    key = "mcp:" + (query or "@all")
    cached = _cache_get(key)
    if cached:
        return cached
    url = "https://registry.modelcontextprotocol.io/v0/servers?limit=100"
    if query:
        url += "&search=" + urllib.parse.quote(query)
    try:
        data = _json(url)
    except StoreError as e:
        old = _cache_stale(key)
        if old:
            old = dict(old)
            old["offline"] = str(e)
            return old
        raise
    seen = set()
    items = []
    for row in data.get("servers", []):
        srv = row.get("server") or row
        name = srv.get("name") or ""
        if not name or name in seen:
            continue
        seen.add(name)
        title = srv.get("title") or name
        desc = srv.get("description") or ""
        if query and query.lower() not in (name + " " + title + " " + desc).lower():
            continue
        cfg = _mcp_config(srv)
        if not cfg:
            continue
        short = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40] or "mcp"
        items.append({
            "name": name, "title": title, "desc": _short(desc, 170),
            "version": srv.get("version") or "",
            "site": srv.get("websiteUrl") or "",
            "key": short,
            "config": json.dumps({"mcpServers": {short: cfg}}, ensure_ascii=False, indent=2),
            "mode": cfg.get("type") or cfg.get("command") or "",
        })
        if len(items) >= limit:
            break
    out = {"items": items, "total": len(items)}
    _cache_put(key, out)
    return out


def _load_custom():
    try:
        items = json.loads(CUSTOM_FILE.read_text(encoding="utf-8"))
        return [x for x in items if isinstance(x, dict) and re.fullmatch(r"[\w.\-]+/[\w.\-]+",
                                                                          str(x.get("repo", "")))]
    except Exception:
        return []


def _save_custom(items):
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        CUSTOM_FILE.write_text(json.dumps(items[-60:], ensure_ascii=False, indent=1), encoding="utf-8")
    except Exception as e:
        raise StoreError("存不下来：%s" % e)


def home():
    custom = []
    for x in _load_custom():
        y = dict(x)
        y["custom"] = True
        y.setdefault("label", y["repo"].split("/")[-1])
        y.setdefault("label_en", y["label"])
        y.setdefault("note", "自建来源")
        y.setdefault("note_en", "Custom source")
        y.setdefault("group", "我的")
        y.setdefault("group_en", "Mine")
        custom.append(y)
    return {"curated": CURATED + custom, "targets": targets()}


def add_source(repo, label=""):
    """加一个自定义来源，先确认仓库里真有 SKILL.md。"""
    repo = (repo or "").strip().strip("/").replace("https://github.com/", "").replace("http://github.com/", "")
    if not re.fullmatch(r"[\w.\-]+/[\w.\-]+", repo):
        raise StoreError("要写成 owner/repo，比如 JimLiu/baoyu-skills")
    known = [c["repo"] for c in CURATED] + [c["repo"] for c in _load_custom()]
    if any(k.lower() == repo.lower() for k in known):
        raise StoreError("「%s」已经在列表里了" % repo)

    meta = _repo_meta(repo)
    branch = meta.get("default_branch") or "main"
    try:
        tree = _tree(repo, branch)
    except StoreError as e:
        raise StoreError("来源校验失败：读不到仓库文件清单（%s）" % e)
    count = len(_skill_items(tree, repo))
    if not count:
        raise StoreError("这个仓库里没有 SKILL.md，不能当来源")

    entry = {"repo": repo, "label": (label or "").strip()[:40] or repo.split("/")[-1],
             "note": "自建来源 · %d 个技能" % count,
             "note_en": "Custom · %d skills" % count}
    items = _load_custom()
    items.append(entry)
    _save_custom(items)
    _cache_drop(INDEX_KEY)
    return dict(entry, custom=True)


def remove_source(repo):
    repo = (repo or "").strip().strip("/")
    items = _load_custom()
    left = [x for x in items if x["repo"].lower() != repo.lower()]
    if len(left) == len(items):
        raise StoreError("列表里没有这个来源")
    _save_custom(left)
    _cache_drop(INDEX_KEY)
    return {"ok": True, "repo": repo}
