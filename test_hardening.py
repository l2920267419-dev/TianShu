# -*- coding: utf-8 -*-
"""v5.4 加固回归：本地 API、完整性、缓存、任务恢复与浏览器回退。"""
import hashlib
import os
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

import jobs
import main
import store


def _cleanup(base):
    shutil.rmtree(base, ignore_errors=True)


def test_api_token_and_body_limit():
    httpd, port = main.start_server()
    base = "http://127.0.0.1:%d" % port
    try:
        html = urllib.request.urlopen(base + "/", timeout=5).read().decode("utf-8")
        token = html.split('name="tm-token" content="', 1)[1].split('"', 1)[0]
        assert token
        req = urllib.request.Request(
            base + "/api/match", data=b'{"query":"test"}',
            headers={"Content-Type": "application/json"}, method="POST")
        try:
            urllib.request.urlopen(req, timeout=5)
            raise AssertionError("accepted request without token")
        except urllib.error.HTTPError as e:
            assert e.code == 403
        req = urllib.request.Request(
            base + "/api/match", data=b'{"query":"test"}',
            headers={"Content-Type": "application/json",
                     "X-TianShu-Token": token}, method="POST")
        with urllib.request.urlopen(req, timeout=5) as r:
            assert r.status == 200
        req = urllib.request.Request(
            base + "/api/prefs", data=b"x" * (main.MAX_BODY + 1),
            headers={"Content-Type": "application/json",
                     "X-TianShu-Token": token}, method="POST")
        try:
            urllib.request.urlopen(req, timeout=5)
            raise AssertionError("accepted oversized body")
        except urllib.error.HTTPError as e:
            assert e.code == 413
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_untrusted_tree_is_rejected():
    base = Path(tempfile.mkdtemp(prefix="tianshu-untrusted-"))
    root = base / "target"
    root.mkdir()
    old = (store.targets, store._repo_meta, store._tree)
    try:
        store.targets = lambda: [{"id": "doubao", "label": "测试", "label_en": "test",
                                  "path": str(root)}]
        store._repo_meta = lambda repo, branch_hint="": {
            "default_branch": "main", "_degraded": True}
        store._tree = lambda repo, branch: [
            {"path": "skills/x/SKILL.md", "type": "blob"}]
        try:
            store.install_skill("owner/repo", "skills/x/SKILL.md", "doubao",
                                cache_dir=base / "cache")
            raise AssertionError("accepted tree without SHA/size")
        except store.StoreError as e:
            assert "完整性" in str(e)
        assert not (root / "x").exists()
    finally:
        store.targets, store._repo_meta, store._tree = old
        _cleanup(base)


def test_source_failure_is_not_saved():
    base = Path(tempfile.mkdtemp(prefix="tianshu-source-"))
    old = (store.DATA_DIR, store.CUSTOM_FILE, store._repo_meta, store._tree)
    try:
        store.DATA_DIR = base
        store.CUSTOM_FILE = base / "custom_sources.json"
        store._repo_meta = lambda repo, branch_hint="": {"default_branch": "main"}

        def fail(repo, branch):
            raise store.StoreError("network down")

        store._tree = fail
        try:
            store.add_source("owner/repo", "x")
            raise AssertionError("saved source after network failure")
        except store.StoreError as e:
            assert "校验失败" in str(e)
        assert not store.CUSTOM_FILE.exists()
    finally:
        store.DATA_DIR, store.CUSTOM_FILE, store._repo_meta, store._tree = old
        _cleanup(base)


def test_cache_atomic_on_replace_failure():
    base = Path(tempfile.mkdtemp(prefix="tianshu-cache-"))
    old = (store.DATA_DIR, store.CACHE_FILE, store.os.replace)
    try:
        store.DATA_DIR = base
        store.CACHE_FILE = base / "store_cache.json"
        store.CACHE_FILE.write_text('{"old":1}', encoding="utf-8")

        def fail(src, dst):
            raise OSError("simulated crash")

        store.os.replace = fail
        assert store._cache_write({"new": 2}) is None
        assert store.CACHE_FILE.read_text(encoding="utf-8") == '{"old":1}'
        assert not (base / "store_cache.json.tmp").exists()
    finally:
        store.DATA_DIR, store.CACHE_FILE, store.os.replace = old
        _cleanup(base)


def test_corrupt_jobs_are_quarantined():
    base = Path(tempfile.mkdtemp(prefix="tianshu-jobs-"))
    old = (jobs.DATA_DIR, jobs.JOBS_FILE, jobs.CACHE_ROOT)
    try:
        jobs.DATA_DIR = base
        jobs.JOBS_FILE = base / "install_jobs.json"
        jobs.CACHE_ROOT = base / "cache"
        jobs.JOBS_FILE.write_text("{broken", encoding="utf-8")
        logs = []
        manager = jobs.JobManager(log=lambda text: logs.append(text))
        assert manager.list_jobs(5) == []
        assert list(base.glob("install_jobs.json.broken-*"))
        assert logs
    finally:
        jobs.DATA_DIR, jobs.JOBS_FILE, jobs.CACHE_ROOT = old
        _cleanup(base)


def test_chrome_fallback_keeps_service_alive():
    old = (main.find_chrome, subprocess.Popen)
    old_shell = os.environ.get("TM_SHELL")

    class FakeProc:
        def wait(self):
            time.sleep(0.6)
            return 0

    try:
        os.environ["TM_SHELL"] = "browser"
        main.find_chrome = lambda: r"C:\fake\chrome.exe"
        subprocess.Popen = lambda *args, **kwargs: FakeProc()
        started = time.monotonic()
        assert main.open_window("http://127.0.0.1:1/") == "chrome-app"
        assert time.monotonic() - started >= 0.5
    finally:
        main.find_chrome, subprocess.Popen = old
        if old_shell is None:
            os.environ.pop("TM_SHELL", None)
        else:
            os.environ["TM_SHELL"] = old_shell


def test_missing_file_fails_install():
    base = Path(tempfile.mkdtemp(prefix="tianshu-missing-"))
    root = base / "target"
    root.mkdir()
    data = b"---\nname: x\n---\nhello\n"
    sha = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    tree = [
        {"path": "skills/x/SKILL.md", "type": "blob", "size": len(data), "sha": sha},
        {"path": "skills/x/extra.md", "type": "blob", "size": 3, "sha": "0" * 40},
    ]
    old = (store.targets, store._repo_meta, store._tree, store._fetch)
    try:
        store.targets = lambda: [{"id": "doubao", "label": "测试", "label_en": "test",
                                  "path": str(root)}]
        store._repo_meta = lambda repo, branch_hint="": {"default_branch": "main"}
        store._tree = lambda repo, branch: tree

        def fake_fetch(url, **kwargs):
            if "extra.md" in url:
                raise store.StoreError("仓库或路径不存在")
            return data

        store._fetch = fake_fetch
        try:
            store.install_skill("owner/repo", "skills/x/SKILL.md", "doubao",
                                cache_dir=base / "cache")
            raise AssertionError("accepted install with missing listed file")
        except store.StoreError:
            pass
        assert not (root / "x").exists()
    finally:
        store.targets, store._repo_meta, store._tree, store._fetch = old
        _cleanup(base)


def test_plugin_dedup_merges_evidence():
    one = {"name": "same", "desc": "MCP 服务 · x", "status": "ok",
           "kind": "ok", "evidence": "config.toml"}
    two = dict(one, evidence=".claude.json")
    rows = main._dedup_plugins([one, two])
    assert len(rows) == 1
    assert rows[0]["evidence"] == "config.toml / .claude.json"


def main_test():
    tests = [
        test_api_token_and_body_limit,
        test_untrusted_tree_is_rejected,
        test_source_failure_is_not_saved,
        test_cache_atomic_on_replace_failure,
        test_corrupt_jobs_are_quarantined,
        test_chrome_fallback_keeps_service_alive,
        test_missing_file_fails_install,
        test_plugin_dedup_merges_evidence,
    ]
    for test in tests:
        test()
        print("OK", test.__name__)
    print("test_hardening: %d/%d OK" % (len(tests), len(tests)))


if __name__ == "__main__":
    main_test()
