"""健康检查与概览接口测试。"""
from __future__ import annotations


def test_health_ok(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is True
    assert data["modules"] == 20


def test_overview_returns_cards(client):
    resp = client.get("/api/overview")
    assert resp.status_code == 200
    data = resp.json()
    assert "cards" in data
    assert "modules" in data
    assert len(data["cards"]) >= 2
    assert len(data["modules"]) == 20