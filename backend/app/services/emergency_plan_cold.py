"""冷链应急领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class EmergencyPlanColdService(BaseModuleService):
    MODULE = "emergency_plan_cold"
    ENTITY = "应急预案"
    OPERATION_TERM = "提交备案"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "vehicle_cold", "match_field": "备用车辆", "source_field": "车辆编号", "message": "备用车辆在冷藏车辆中不存在，请先登记车辆"},
        {"source": "warehouse_cold", "match_field": "备用冷库", "source_field": "冷库名称", "source_required_status": ["运营中"], "message": "备用冷库不存在或未运营，请先确认冷库"},
    ]
    LIST_FIELDS = ["预案编号", "适用场景", "响应措施", "备用车辆", "备用冷库", "负责人", "编制日期", "备注说明"]
    REQUIRED_FIELDS = ["预案编号", "适用场景", "响应措施"]
    STATUS_ORDER = ["编制中", "已备案", "演练中", "已启用"]
    ACTION_RULES = {"提交备案": "已备案", "开始演练": "演练中", "启用预案": "已启用"}
    NEGATIVE_ACTIONS = []
