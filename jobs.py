# -*- coding: utf-8 -*-
"""安装任务：持久化、取消、重试、崩溃恢复。

任务记录放在 %APPDATA%\\ToolMatch\\install_jobs.json，下载缓存放在
%APPDATA%\\ToolMatch\\install_cache。缓存按“仓库 + 技能路径 + 目标”复用，
取消或失败后重试不会从头下载已经校验过的文件。
"""
import hashlib
import json
import os
import shutil
import threading
import time
import traceback
import uuid
from pathlib import Path

import store

HOME = Path(os.environ.get("USERPROFILE", str(Path.home())))
APPDATA = Path(os.environ.get("APPDATA", str(HOME)))
DATA_DIR = APPDATA / "ToolMatch"
JOBS_FILE = DATA_DIR / "install_jobs.json"
CACHE_ROOT = DATA_DIR / "install_cache"
ACTIVE = ("queued", "running", "cancelling")


def _now():
    return time.time()


def _cache_key(repo, path, target):
    raw = ("%s\0%s\0%s" % (repo, path, target)).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:20]


class JobControl:
    def __init__(self, manager, job_id, event):
        self.manager = manager
        self.job_id = job_id
        self.cancel_event = event

    def check(self):
        if self.cancel_event.is_set():
            raise store.InstallCancelled()

    def stage(self, name, **kw):
        self.manager.update(self.job_id, stage=name, status="running", **kw)

    def progress(self, **kw):
        self.manager.progress(self.job_id, **kw)


class JobManager:
    def __init__(self, log=print, refresh=None, state_payload=None):
        self.log = log
        self.refresh = refresh
        self.state_payload = state_payload
        self.lock = threading.RLock()
        self.jobs = {}
        self.events = {}
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        CACHE_ROOT.mkdir(parents=True, exist_ok=True)
        self._load()
        self._recover()

    # ------------------------------------------------------------ 持久化
    def _load(self):
        try:
            raw = json.loads(JOBS_FILE.read_text(encoding="utf-8"))
        except Exception:
            return
        if not isinstance(raw, list):
            return
        for item in raw[-80:]:
            if not isinstance(item, dict) or not item.get("id"):
                continue
            item.pop("_event", None)
            self.jobs[item["id"]] = item

    def _save_locked(self):
        try:
            rows = []
            for item in self.jobs.values():
                row = {k: v for k, v in item.items() if not k.startswith("_")}
                row.pop("state", None)
                rows.append(row)
            rows.sort(key=lambda x: x.get("updated") or 0)
            rows = rows[-80:]
            tmp = JOBS_FILE.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
            os.replace(tmp, JOBS_FILE)
        except Exception:
            self.log("安装任务记录写入失败:\n" + traceback.format_exc())

    def _recover(self):
        with self.lock:
            try:
                for target in store.targets():
                    store.cleanup_stale_stages(target["path"])
            except Exception:
                self.log("清理安装临时目录失败:\n" + traceback.format_exc())
            for item in self.jobs.values():
                if item.get("status") in ACTIVE:
                    item.update(
                        status="interrupted", stage="interrupted", ok=False,
                        error="应用退出时安装未完成", recoverable=True,
                        updated=_now(),
                    )
                item["_event"] = threading.Event()
                self.events[item["id"]] = item["_event"]
            self._save_locked()

    # ------------------------------------------------------------ 查询
    def public(self, job):
        if not job:
            return None
        row = {k: v for k, v in job.items() if not k.startswith("_")}
        row["can_cancel"] = row.get("status") in ("queued", "running", "cancelling")
        row["can_retry"] = row.get("status") in ("failed", "cancelled", "interrupted")
        row["can_cleanup"] = row.get("status") in ("failed", "cancelled", "interrupted", "cleaned")
        return row

    def get(self, job_id):
        with self.lock:
            return self.public(self.jobs.get(job_id or ""))

    def list_jobs(self, limit=12):
        with self.lock:
            rows = [self.public(x) for x in self.jobs.values()]
        rows.sort(key=lambda x: x.get("updated") or 0, reverse=True)
        return rows[:limit]

    # ------------------------------------------------------------ 变更
    def update(self, job_id, **kw):
        with self.lock:
            job = self.jobs.get(job_id)
            if not job:
                return
            if job.get("cancel_requested") or job.get("status") in ("cancelling", "cancelled"):
                kw.pop("status", None)
            progress_keys = {"files_total", "bytes_total", "files_done", "bytes_done"}
            moved = {k: kw.pop(k) for k in list(kw) if k in progress_keys}
            if moved:
                job.setdefault("progress", {}).update(moved)
            job.update(kw)
            job["updated"] = _now()
            self._save_locked()

    def progress(self, job_id, **kw):
        with self.lock:
            job = self.jobs.get(job_id)
            if not job:
                return
            job.setdefault("progress", {}).update(kw)
            job["updated"] = _now()
            # 进度每 0.7 秒最多落盘一次，避免频繁写 JSON
            if _now() - job.get("_progress_saved", 0) >= 0.7:
                job["_progress_saved"] = _now()
                self._save_locked()

    def start(self, repo, path, target_id="doubao"):
        req = store.validate_install(repo, path, target_id)
        with self.lock:
            for old in self.jobs.values():
                if (old.get("status") in ACTIVE and old.get("repo") == req["repo"]
                        and old.get("path") == req["path"] and old.get("target") == target_id):
                    raise store.StoreError("这个技能已经有安装任务在跑")
            job_id = "inst-" + time.strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:4]
            cache = str(CACHE_ROOT / _cache_key(req["repo"], req["path"], target_id))
            job = {
                "id": job_id, "repo": req["repo"], "path": req["path"],
                "target": target_id, "folder": req["folder"],
                "status": "queued", "stage": "queued", "ok": None,
                "created": _now(), "started": None, "updated": _now(), "finished": None,
                "attempts": 1, "cache": cache, "progress": {},
                "error": None, "error_detail": None, "result": None,
                "recoverable": False, "cancel_requested": False,
            }
            self.jobs[job_id] = job
            self.events[job_id] = threading.Event()
            self._save_locked()
        threading.Thread(target=self._run, args=(job_id,), daemon=True,
                         name="tianshu-install").start()
        return job_id

    def cancel(self, job_id):
        with self.lock:
            job = self.jobs.get(job_id or "")
            if not job:
                raise store.StoreError("任务不存在")
            if job.get("status") not in ("queued", "running", "cancelling"):
                raise store.StoreError("任务已经结束，不能取消")
            event = self.events.get(job_id)
            if event:
                event.set()
            job.update(status="cancelling", stage="cancelling",
                       cancel_requested=True, updated=_now())
            self._save_locked()
        return self.get(job_id)

    def retry(self, job_id):
        with self.lock:
            old = self.jobs.get(job_id or "")
            if not old:
                raise store.StoreError("任务不存在")
            if old.get("status") in ACTIVE:
                raise store.StoreError("任务还在跑，先取消再重试")
            repo, path, target = old.get("repo"), old.get("path"), old.get("target")
        new_id = self.start(repo, path, target)
        with self.lock:
            old = self.jobs.get(job_id)
            if old:
                old.update(retried_as=new_id, status="retried", stage="retried",
                           cancel_requested=False, updated=_now())
                self._save_locked()
        return new_id

    def cleanup(self, job_id):
        with self.lock:
            job = self.jobs.get(job_id or "")
            if not job:
                raise store.StoreError("任务不存在")
            if job.get("status") in ACTIVE:
                raise store.StoreError("任务还在跑，先取消")
            cache = Path(job.get("cache") or "")
            try:
                if cache and cache.is_dir() and CACHE_ROOT in cache.resolve().parents:
                    shutil.rmtree(cache, ignore_errors=True)
            except Exception:
                pass
            job.update(status="cleaned", stage="cleaned", error=None,
                       error_detail=None, recoverable=False, updated=_now(),
                       cleaned_at=_now())
            self._save_locked()
        return self.get(job_id)

    # ------------------------------------------------------------ 执行
    def _run(self, job_id):
        with self.lock:
            job = self.jobs.get(job_id)
            if not job:
                return
            event = self.events.setdefault(job_id, threading.Event())
            if event.is_set() or job.get("status") == "cancelling":
                job.update(status="cancelled", stage="cancelled", ok=False,
                           error="已取消", recoverable=True, finished=_now(), updated=_now())
                self._save_locked()
                return
            job.update(status="running", stage="starting", started=_now(),
                       updated=_now(), error=None, error_detail=None)
            self._save_locked()
            repo, path, target = job["repo"], job["path"], job["target"]
            cache = job["cache"]

        control = JobControl(self, job_id, event)
        try:
            res = store.install_skill(repo, path, target, control=control, cache_dir=cache)
            state = None
            if self.refresh:
                self.update(job_id, stage="scanning")
                try:
                    self.refresh()
                    if self.state_payload:
                        state = self.state_payload()
                except Exception:
                    self.log("安装后扫描失败:\n" + traceback.format_exc())
            with self.lock:
                job = self.jobs.get(job_id)
                if job:
                    job.update(status="done", stage="completed", ok=True, result=res,
                               state=state, finished=_now(), updated=_now(),
                               error=None, error_detail=None, recoverable=False)
                    self._save_locked()
            cache_path = Path(cache)
            if cache_path.is_dir() and CACHE_ROOT in cache_path.resolve().parents:
                shutil.rmtree(cache_path, ignore_errors=True)
        except store.InstallCancelled:
            with self.lock:
                job = self.jobs.get(job_id)
                if job:
                    job.update(status="cancelled", stage="cancelled", ok=False,
                               error="已取消", recoverable=True,
                               finished=_now(), updated=_now())
                    self._save_locked()
        except store.StoreError as e:
            with self.lock:
                job = self.jobs.get(job_id)
                if job:
                    ctx = {"stage": job.get("stage"), "repo": job.get("repo"),
                           "path": job.get("path"), "target": job.get("target")}
                    job.update(status="failed", stage="failed", ok=False,
                               error=str(e),
                               error_detail="context=%s\n%s" % (
                                   json.dumps(ctx, ensure_ascii=False),
                                   traceback.format_exc()),
                               recoverable=True, finished=_now(), updated=_now())
                    self._save_locked()
            self.log("安装失败 [%s]: %s" % (job_id, e))
        except Exception:
            detail = traceback.format_exc()
            with self.lock:
                job = self.jobs.get(job_id)
                if job:
                    ctx = {"stage": job.get("stage"), "repo": job.get("repo"),
                           "path": job.get("path"), "target": job.get("target")}
                    job.update(status="failed", stage="failed", ok=False,
                               error="安装失败",
                               error_detail="context=%s\n%s" % (
                                   json.dumps(ctx, ensure_ascii=False), detail),
                               recoverable=True, finished=_now(), updated=_now())
                    self._save_locked()
            self.log("安装异常 [%s]:\n%s" % (job_id, detail))
