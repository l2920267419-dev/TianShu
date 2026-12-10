# -*- coding: utf-8 -*-
"""安装事务的离线验收：路径、校验、缓存复用、崩溃恢复。"""
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

import jobs
import store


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

        print("test_install: 4/4 OK")
    finally:
        shutil.rmtree(base, ignore_errors=True)


if __name__ == "__main__":
    main()
