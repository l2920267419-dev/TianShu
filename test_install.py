# -*- coding: utf-8 -*-
"""安装事务的离线验收：路径、校验、缓存复用、崩溃恢复。"""
import hashlib
import json
import os
import shutil
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import jobs
import store


def wait_until(pred, timeout=2.0, interval=0.02):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if pred():
            return True
        time.sleep(interval)
    return False


def test_truncated_download():
    """H1：Content-Length 声明 100、实际 50 时必须失败，且不落正式目录。"""
    class TruncHandler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length", "100")
            self.end_headers()
            self.wfile.write(b"x" * 50)
            self.wfile.flush()
            self.close_connection = True

        def log_message(self, *args):
            pass

    base = Path(tempfile.mkdtemp(prefix="tianshu-truncated-"))
    root = base / "target"
    root.mkdir()
    old_targets, old_meta, old_tree, old_fetch = (
        store.targets, store._repo_meta, store._tree, store._fetch)
    server = ThreadingHTTPServer(("127.0.0.1", 0), TruncHandler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    local_url = "http://127.0.0.1:%d/truncated" % server.server_address[1]
    try:
        try:
            store._fetch(local_url, timeout=2, limit=1024)
            raise AssertionError("accepted truncated HTTP response")
        except store.StoreError:
            pass
        store.targets = lambda: [{"id": "doubao", "label": "测试", "label_en": "test",
                                  "path": str(root)}]
        store._repo_meta = lambda repo, branch_hint="": {"default_branch": "main"}
        # 模拟 jsDelivr 回退清单：没有 size / sha / sha256，只能靠下载完整性兜底
        store._tree = lambda repo, branch: [{"path": "skills/x/SKILL.md", "type": "blob"}]
        store._fetch = lambda url, timeout=25, limit=8_000_000, cancel=None: old_fetch(
            local_url, timeout=2, limit=1024, cancel=cancel)
        try:
            store.install_skill("owner/repo", "skills/x/SKILL.md", "doubao",
                                cache_dir=base / "cache")
            raise AssertionError("accepted truncated download")
        except store.StoreError:
            pass
        assert not (root / "x").exists(), "truncated install left target directory"
        assert not (base / "cache" / "SKILL.md").exists(), "truncated file was cached"
    finally:
        store.targets, store._repo_meta, store._tree, store._fetch = (
            old_targets, old_meta, old_tree, old_fetch)
        server.shutdown()
        server.server_close()
        shutil.rmtree(base, ignore_errors=True)


def test_cancel_is_fast():
    """H2：慢下载取消后 1 秒内 cancelled，且 retry 能成功。"""
    base = Path(tempfile.mkdtemp(prefix="tianshu-cancel-"))
    root = base / "target"
    root.mkdir()
    data = b"---\nname: x\n---\nhello\n"
    sha1 = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    tree = [{"path": "skills/x/SKILL.md", "type": "blob", "size": len(data),
             "sha": sha1, "sha256": hashlib.sha256(data).hexdigest()}]
    old_targets, old_meta, old_tree, old_fetch = (
        store.targets, store._repo_meta, store._tree, store._fetch)
    old_data_dir, old_jobs_file, old_cache_root = jobs.DATA_DIR, jobs.JOBS_FILE, jobs.CACHE_ROOT
    fast = threading.Event()

    def fake_fetch(url, timeout=25, limit=8_000_000, cancel=None):
        if not fast.is_set():
            time.sleep(3)
        return data

    try:
        store.targets = lambda: [{"id": "doubao", "label": "测试", "label_en": "test",
                                  "path": str(root)}]
        store._repo_meta = lambda repo, branch_hint="": {"default_branch": "main"}
        store._tree = lambda repo, branch: tree
        store._fetch = fake_fetch
        jobs.DATA_DIR = base
        jobs.JOBS_FILE = base / "jobs.json"
        jobs.CACHE_ROOT = base / "jobs_cache"
        manager = jobs.JobManager(log=lambda _: None)
        jid = manager.start("owner/repo", "skills/x/SKILL.md", "doubao")
        assert wait_until(lambda: manager.get(jid)["status"] == "running", 1.0), \
            "job did not start"
        time.sleep(0.2)
        started = time.monotonic()
        manager.cancel(jid)
        assert wait_until(lambda: manager.get(jid)["status"] == "cancelled", 1.0), \
            "cancel did not reach cancelled within 1s"
        assert time.monotonic() - started < 1.0, "cancel blocked on worker shutdown"
        assert not (root / "x").exists(), "cancelled install left target directory"
        fast.set()
        nid = manager.retry(jid)
        assert wait_until(lambda: manager.get(nid)["status"] == "done", 3.0), \
            "retry did not finish"
        assert (root / "x" / "SKILL.md").read_bytes() == data
    finally:
        fast.set()
        store.targets, store._repo_meta, store._tree, store._fetch = (
            old_targets, old_meta, old_tree, old_fetch)
        jobs.DATA_DIR, jobs.JOBS_FILE, jobs.CACHE_ROOT = (
            old_data_dir, old_jobs_file, old_cache_root)
        shutil.rmtree(base, ignore_errors=True)


def test_stale_stage_cleanup():
    """中1：只删超时的 .tianshu-stage-*，保留新 stage 和用户目录。"""
    base = Path(tempfile.mkdtemp(prefix="tianshu-stage-"))
    root = base / "target"
    root.mkdir()
    old = root / (store.STAGE_PREFIX + "old")
    new = root / (store.STAGE_PREFIX + "new")
    user = root / "user-dir"
    old.mkdir(); new.mkdir(); user.mkdir()
    past = time.time() - 7200
    os.utime(old, (past, past))
    try:
        store.cleanup_stale_stages(root, max_age=3600)
        assert not old.exists()
        assert new.exists() and user.exists()
    finally:
        shutil.rmtree(base, ignore_errors=True)


def test_error_context():
    """中2：失败详情必须带阶段、仓库和路径。"""
    base = Path(tempfile.mkdtemp(prefix="tianshu-error-"))
    root = base / "target"
    root.mkdir()
    old_targets, old_install = store.targets, store.install_skill
    old_data_dir, old_jobs_file, old_cache_root = jobs.DATA_DIR, jobs.JOBS_FILE, jobs.CACHE_ROOT
    try:
        store.targets = lambda: [{"id": "doubao", "label": "测试", "label_en": "test",
                                  "path": str(root)}]
        def boom(*args, **kwargs):
            raise store.StoreError("boom")
        store.install_skill = boom
        jobs.DATA_DIR = base
        jobs.JOBS_FILE = base / "jobs.json"
        jobs.CACHE_ROOT = base / "jobs_cache"
        manager = jobs.JobManager(log=lambda _: None)
        jid = manager.start("owner/repo", "skills/x/SKILL.md", "doubao")
        assert wait_until(lambda: manager.get(jid)["status"] == "failed", 2.0)
        detail = manager.get(jid)["error_detail"] or ""
        assert '"stage"' in detail and "owner/repo" in detail and "skills/x/SKILL.md" in detail
    finally:
        store.targets, store.install_skill = old_targets, old_install
        jobs.DATA_DIR, jobs.JOBS_FILE, jobs.CACHE_ROOT = (
            old_data_dir, old_jobs_file, old_cache_root)
        shutil.rmtree(base, ignore_errors=True)


def test_search_singleflight():
    """中3：两个线程查同一关键词，只应请求 GitHub 一次。"""
    old_get, old_stale, old_put = store._cache_get, store._cache_stale, store._cache_put
    old_json = store._json
    cached = {}
    calls = []

    def fake_get(key):
        return cached.get(key)

    def fake_stale(key):
        return None

    def fake_put(key, val, ttl=None):
        cached[key] = val

    def fake_json(url, timeout=25):
        calls.append(url)
        time.sleep(0.3)
        return {"items": [{"full_name": "owner/repo", "description": "x"}],
                "total_count": 1}

    try:
        store._cache_get, store._cache_stale, store._cache_put = fake_get, fake_stale, fake_put
        store._json = fake_json
        results = []
        barrier = threading.Barrier(3)

        def worker():
            barrier.wait()
            results.append(store.search_skills("singleflight-test", limit=3))

        threads = [threading.Thread(target=worker) for _ in range(2)]
        for thread in threads:
            thread.start()
        barrier.wait()
        for thread in threads:
            thread.join(5)
        assert len(results) == 2 and len(calls) == 1, (len(results), len(calls))
        assert results[0]["items"][0]["repo"] == "owner/repo"
    finally:
        store._cache_get, store._cache_stale, store._cache_put = old_get, old_stale, old_put
        store._json = old_json




def main():
    base = Path(tempfile.mkdtemp(prefix="tianshu-install-selftest-"))
    root = base / "target"
    root.mkdir()
    try:
        # 1) Windows 路径边界
        bad = ["../x", "/abs/x", "C:/x", "a/CON.txt", "a/b.", "a/b: c"]
        for value in bad:
            try:
                store._safe_rel_parts(value)
                raise AssertionError("accepted bad path: " + value)
            except store.StoreError:
                pass
        assert store._safe_rel_parts("skills/x/SKILL.md") == ["skills", "x", "SKILL.md"]

        # 2) 大小 / Git blob / SHA-256 / 错误页
        data = b"---\nname: x\n---\nhello\n"
        sha1 = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        item = {"path": "skills/x/SKILL.md", "size": len(data), "sha": sha1,
                "sha256": hashlib.sha256(data).hexdigest()}
        store._check_blob(item, data)
        for changed in (data[:-1], data.replace(b"hello", b"HELLO")):
            try:
                store._check_blob(item, changed)
                raise AssertionError("accepted tampered file")
            except store.StoreError:
                pass
        try:
            store._check_blob({"path": "x/SKILL.md", "size": 0}, b"<!DOCTYPE html><html></html>")
            raise AssertionError("accepted html error page")
        except store.StoreError:
            pass

        # 3) 缓存命中 + 原子落盘 + 重复安装拒绝
        store.targets = lambda: [{"id": "doubao", "label": "测试", "label_en": "test",
                                  "path": str(root)}]
        store._repo_meta = lambda repo, branch_hint="": {"default_branch": "main"}
        tree = [{"path": "skills/x/SKILL.md", "type": "blob", "size": len(data),
                 "sha": sha1, "sha256": hashlib.sha256(data).hexdigest()}]
        store._tree = lambda repo, branch: tree
        cache = base / "cache"
        cache.mkdir()
        (cache / "SKILL.md").write_bytes(data)
        res = store.install_skill("owner/repo", "skills/x/SKILL.md", "doubao", cache_dir=cache)
        assert res["files"] == 1
        assert (root / "x" / "SKILL.md").read_bytes() == data
        try:
            store.install_skill("owner/repo", "skills/x/SKILL.md", "doubao", cache_dir=cache)
            raise AssertionError("duplicate install accepted")
        except store.StoreError:
            pass

        # 4) 崩溃恢复：运行中的任务重启后变成可恢复的中断任务
        jobs.DATA_DIR = base
        jobs.JOBS_FILE = base / "jobs.json"
        jobs.CACHE_ROOT = base / "jobs_cache"
        jobs.JOBS_FILE.write_text(json.dumps([{
            "id": "inst-old", "repo": "owner/repo", "path": "skills/x/SKILL.md",
            "target": "doubao", "folder": "x", "status": "running",
            "stage": "downloading", "created": 1, "updated": 1,
        }]), encoding="utf-8")
        manager = jobs.JobManager(log=lambda _: None)
        old = manager.get("inst-old")
        assert old["status"] == "interrupted"
        assert old["can_retry"] and old["can_cleanup"]

        test_truncated_download()
        test_cancel_is_fast()
        test_stale_stage_cleanup()
        test_error_context()
        test_search_singleflight()

        print("test_install: 9/9 OK")
    finally:
        shutil.rmtree(base, ignore_errors=True)


if __name__ == "__main__":
    main()
