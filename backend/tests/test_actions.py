"""动作执行测试：状态流转、异常标记、边界情况。"""
from __future__ import annotations


def test_action_basic_flow(client):
    """基础动作使条目状态流转。"""
    resp = client.post("/api/cold_order/1/actions", json={"action": "签发运单"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is True
    assert "签发运单" in data["message"]

    # 验证状态变化
    detail = client.get("/api/cold_order/1")
    assert detail.json()["status"] == "运输中"


def test_invalid_action(client):
    """无效动作返回失败。"""
    resp = client.post("/api/cold_order/1/actions", json={"action": "无效动作"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_action_on_nonexistent_entry(client):
    """对不存在的条目执行动作返回失败。"""
    resp = client.post("/api/cold_order/99999/actions", json={"action": "签发运单"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_all_modules_have_actions(client, seed_data):
    """每个模块至少有一个可执行的动作。"""
    from app.services import SERVICES
    for mod_name, svc in SERVICES.items():
        assert len(svc.ACTION_RULES) >= 2, f"{mod_name} 缺少动作定义"
        assert len(svc.STATUS_ORDER) >= 3, f"{mod_name} 状态链过短"


def test_negative_action_sets_abnormal(client):
    """异常动作设置 abnormal 标记。"""
    # 该模块 NEGATIVE_ACTIONS 需先标记异常
    # 先投用设备, 再停用
    client.post("/api/device_manage/1/actions", json={"action": "确认投用"})
    resp = client.post("/api/device_manage/1/actions", json={"action": "停用设备"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is True
    detail = client.get("/api/device_manage/1")
    assert detail.json()["abnormal"] is True


def test_temp_monitor_normal_flow(client):
    """温度监测: 确认正常->标记异常->处置完成的流转。"""
    # 确认正常
    resp = client.post("/api/temp_monitor/1/actions", json={"action": "确认正常"})
    assert resp.status_code == 200
    assert resp.json()["ok"] is True
    detail = client.get("/api/temp_monitor/1")
    assert detail.json()["status"] == "温度正常"

    # 标记异常
    resp = client.post("/api/temp_monitor/1/actions", json={"action": "标记异常"})
    assert resp.status_code == 200
    assert resp.json()["ok"] is True
    detail = client.get("/api/temp_monitor/1")
    assert detail.json()["status"] == "温度异常"

    # 处置完成
    resp = client.post("/api/temp_monitor/1/actions", json={"action": "处置完成"})
    assert resp.status_code == 200
    assert resp.json()["ok"] is True
    detail = client.get("/api/temp_monitor/1")
    assert detail.json()["status"] == "已处置"


def test_full_workflow_gsp(client):
    """GSP检查单完整流程。"""
    ck = client.post("/api/gsp_checklist/1/actions", json={"action": "开始检查"})
    assert ck.json()["ok"]
    ck = client.post("/api/gsp_checklist/1/actions", json={"action": "合格通过"})
    assert ck.json()["ok"]
    detail = client.get("/api/gsp_checklist/1")
    assert detail.json()["status"] == "检查合格"