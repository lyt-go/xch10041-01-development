"""包装验证领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PackageCheckService(BaseModuleService):
    MODULE = "package_check"
    ENTITY = "包装记录"
    OPERATION_TERM = "确认通过"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "route_plan_cold", "match_field": "运单编号", "source_field": "运单编号", "message": "该运单缺少冷链路线方案，请先编制路线"},
    ]
    LIST_FIELDS = ["记录编号", "运单编号", "包装类型", "保温材料", "冰排配置", "密封检测", "检查人", "检查时间"]
    REQUIRED_FIELDS = ["记录编号", "运单编号", "包装类型"]
    STATUS_ORDER = ["待验证", "验证通过", "验证失败", "已重包装"]
    ACTION_RULES = {"确认通过": "验证通过", "标记失败": "验证失败", "重新包装": "已重包装"}
    NEGATIVE_ACTIONS = []
