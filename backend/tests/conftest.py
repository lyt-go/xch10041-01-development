"""测试前置：替换 store 实例路径为临时数据库，实现完全测试隔离。"""
from __future__ import annotations

import json
import tempfile
import shutil
from contextlib import closing
from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def clean_db(monkeypatch):
    """每个测试用例使用独立的临时数据库。"""
    tmp = tempfile.mkdtemp(prefix="s11test_")
    db_path = Path(tmp) / "workbench.sqlite3"

    # 将模块级单例 store 的 path 指向临时文件
    from app.store import store
    store.path = db_path
    store.path.parent.mkdir(parents=True, exist_ok=True)

    # 重建表并灌入种子数据
    with closing(store.connect()) as db, db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS modules (name TEXT PRIMARY KEY, records TEXT NOT NULL)"
        )
        from app.seed import SEED_ROWS
        db.executemany(
            "INSERT OR IGNORE INTO modules VALUES (?,?)",
            [(name, json.dumps(rows, ensure_ascii=False)) for name, rows in SEED_ROWS.items()],
        )

    # 重置 ContextVar 避免跨测试的事务残留
    store.active.set(None)

    yield
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture
def client():
    from app.main import app
    from fastapi.testclient import TestClient
    with TestClient(app) as c:
        yield c


@pytest.fixture
def seed_data():
    from app.seed import SEED_ROWS
    return {k: [dict(r) for r in v] for k, v in SEED_ROWS.items()}