"""冷链路线领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RoutePlanColdService(BaseModuleService):
    MODULE = "route_plan_cold"
    ENTITY = "路线方案"
    OPERATION_TERM = "提交审核"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "vehicle_cold", "match_field": "运单编号", "source_field": "车辆编号", "message": "车辆编号在冷藏车辆中不存在，请先登记车辆"},
    ]
    LIST_FIELDS = ["路线编号", "运单编号", "途经节点", "预计时长", "备选路线", "应急联系人", "编制人", "编制日期"]
    REQUIRED_FIELDS = ["路线编号", "运单编号", "途经节点"]
    STATUS_ORDER = ["编制中", "已提交", "已确认", "已变更"]
    ACTION_RULES = {"提交审核": "已提交", "确认路线": "已确认", "变更路线": "已变更"}
    NEGATIVE_ACTIONS = []
