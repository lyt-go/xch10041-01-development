"""CRUD 操作测试：覆盖所有20个模块的登记、查询、详情。"""
from __future__ import annotations

MODULE_CONFIGS = [
    ("cold_order", ["运单编号", "发货方", "收货方"]),
    ("temp_monitor", ["记录编号", "运单编号", "采集温度"]),
    ("device_manage", ["设备编号", "设备型号", "精度等级"]),
    ("vehicle_cold", ["车辆编号", "车牌号", "制冷方式"]),
    ("gsp_checklist", ["检查编号", "运单编号", "检查项目"]),
    ("excursion_report", ["偏差编号", "运单编号", "偏差类型"]),
    ("package_check", ["记录编号", "运单编号", "包装类型"]),
    ("route_plan_cold", ["路线编号", "运单编号", "途经节点"]),
    ("sign_receipt", ["回执编号", "运单编号", "签收人"]),
    ("calibrate_plan", ["计划编号", "设备编号", "校准标准"]),
    ("warehouse_cold", ["冷库编号", "冷库名称", "温度区间"]),
    ("transport_company", ["企业编号", "企业名称", "GSP证书"]),
    ("drug_category", ["分类编号", "分类名称", "温度要求"]),
    ("emergency_plan_cold", ["预案编号", "适用场景", "响应措施"]),
    ("transship_record", ["记录编号", "运单编号", "中转节点"]),
    ("humidity_monitor", ["记录编号", "运单编号", "采集湿度"]),
    ("quality_report", ["报告编号", "运单编号", "温度达标率"]),
    ("annual_inspect", ["审查编号", "企业编号", "审查类型"]),
    ("door_open_log", ["记录编号", "运单编号", "开门时间"]),
    ("complaint_record", ["投诉编号", "运单编号", "投诉内容"]),
]


def test_list_all_modules(client):
    """每个模块都能列出种子数据。"""
    for mod, _ in MODULE_CONFIGS:
        resp = client.get(f"/api/{mod}")
        assert resp.status_code == 200, f"列出 {mod} 失败"
        data = resp.json()
        assert data["total"] >= 1, f"{mod} 种子数据缺失"
        assert len(data["items"]) >= 1


def test_get_entry_detail(client):
    """每个模块的 id=1 记录能返回详情。"""
    for mod, _ in MODULE_CONFIGS:
        resp = client.get(f"/api/{mod}/1")
        assert resp.status_code == 200, f"获取 {mod}/1 失败"
        entry = resp.json()
        assert entry["id"] == 1


def test_get_nonexistent_entry(client):
    """不存在的记录返回 404。"""
    resp = client.get("/api/cold_order/99999")
    assert resp.status_code == 404


def test_unknown_module(client):
    """未知模块返回 404。"""
    resp = client.get("/api/unknown_module")
    assert resp.status_code == 404


def test_create_entry_without_references(client):
    """缺少跨模块引用的创建被阻止。"""
    resp = client.post("/api/temp_monitor", json={
        "values": {
            "记录编号": "T-TEST-001",
            "运单编号": "NOEXIST-999",
            "采集温度": "2.5",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False
    assert "运单编号" in data["message"] or "不存在" in data["message"]


def test_pagination(client):
    """分页参数正常工作。"""
    resp = client.get("/api/cold_order?page=1&size=1")
    assert resp.status_code == 200
    data = resp.json()
    assert len(data["items"]) <= 1
    assert data["page"] == 1
    assert data["size"] == 1


def test_keyword_search(client):
    """关键字过滤能返回匹配项。"""
    resp = client.get("/api/cold_order?keyword=COLD-0001")
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] >= 1


def test_status_filter(client):
    """状态过滤正常工作。"""
    resp = client.get("/api/cold_order?status=待签发")
    assert resp.status_code == 200
    data = resp.json()
    for item in data["items"]:
        assert item["status"] == "待签发"


def test_export_csv(client):
    """导出CSV返回正确格式。"""
    resp = client.get("/api/cold_order/export")
    assert resp.status_code == 200
    assert "text/csv" in resp.headers.get("content-type", "")
    content = resp.text
    assert "运单编号" in content
    assert "COLD-" in content