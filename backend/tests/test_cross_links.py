"""跨模块链路测试：校验跨模块数据引用、创建链、API端点。"""
from __future__ import annotations


def test_create_cold_order_needs_drug_category(client):
    """创建冷链运单需要药品分类已生效。"""
    resp = client.post("/api/cold_order", json={
        "values": {
            "运单编号": "COLD-TEST-C",
            "发货方": "测试发货",
            "收货方": "测试收货",
            "药品名称": "不存在的药品",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False
    assert "药品分类" in data["message"]


def test_create_temp_monitor_needs_cold_order(client):
    """创建温度监测需要运单存在。"""
    resp = client.post("/api/temp_monitor", json={
        "values": {
            "记录编号": "TEMP-TEST-1",
            "运单编号": "COLD-9999",
            "采集温度": "5.0",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_humidity_monitor_needs_cold_order(client):
    """创建湿度监测需要运单存在。"""
    resp = client.post("/api/humidity_monitor", json={
        "values": {
            "记录编号": "HUMI-TEST-1",
            "运单编号": "COLD-9999",
            "采集湿度": "55.0",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_gsp_checklist_needs_cold_order(client):
    """创建GSP检查单需要运单存在。"""
    resp = client.post("/api/gsp_checklist", json={
        "values": {
            "检查编号": "GSP-TEST-1",
            "运单编号": "COLD-9999",
            "检查项目": "温度控制",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_excursion_report_needs_temp_abnormal(client):
    """创建偏差报告需要温度异常记录。"""
    resp = client.post("/api/excursion_report", json={
        "values": {
            "偏差编号": "EXCU-TEST-1",
            "运单编号": "TEMP-0001",
            "偏差类型": "温度偏离",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_sign_receipt_needs_package_passed(client):
    """创建签收回执需要包装验证通过。"""
    resp = client.post("/api/sign_receipt", json={
        "values": {
            "回执编号": "SIGN-TEST-1",
            "运单编号": "PACK-0001",
            "签收人": "测试签收人",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_transship_needs_warehouse(client):
    """创建中转记录需要冷库运营。"""
    resp = client.post("/api/transship_record", json={
        "values": {
            "记录编号": "TRAN-TEST-1",
            "运单编号": "COLD-0001",
            "中转节点": "不存在的冷库",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_package_check_needs_route(client):
    """创建包装验证需要路线方案。"""
    resp = client.post("/api/package_check", json={
        "values": {
            "记录编号": "PACK-TEST-1",
            "运单编号": "COLD-0001",
            "包装类型": "泡沫箱",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_door_open_needs_cold_order(client):
    """创建开门记录需要运单存在。"""
    resp = client.post("/api/door_open_log", json={
        "values": {
            "记录编号": "DOOR-TEST-1",
            "运单编号": "COLD-9999",
            "开门时间": "2026-01-01 10:00",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_create_quality_report_needs_excursion(client):
    """创建质量报告需要偏差报告存在。"""
    resp = client.post("/api/quality_report", json={
        "values": {
            "报告编号": "QUAL-TEST-1",
            "运单编号": "COLD-0001",
            "温度达标率": "95.0",
        }
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["ok"] is False


def test_cross_links_api(client):
    """跨模块链路API返回正确的链路定义。"""
    resp = client.get("/api/cross-links")
    assert resp.status_code == 200
    links = resp.json()
    assert len(links) >= 10
    # 验证每个link的结构
    for link in links:
        assert "source_module" in link
        assert "target_module" in link
        assert "match_field" in link


def test_cross_check_validate_endpoint(client):
    """跨模块校验端点正常工作。"""
    resp = client.get("/api/cross-check/temp_monitor/validate?运单编号=COLD-0001&记录编号=T-TEST-1&采集温度=5.0")
    assert resp.status_code == 200
    data = resp.json()
    assert "ok" in data


def test_related_entries_endpoint(client):
    """关联查询端点正常工作。"""
    resp = client.get("/api/temp_monitor/related/cold_order?match_field=运单编号&match_value=TEMP-0001")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)