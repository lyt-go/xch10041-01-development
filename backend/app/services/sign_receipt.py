"""签收回执领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SignReceiptService(BaseModuleService):
    MODULE = "sign_receipt"
    ENTITY = "回执记录"
    OPERATION_TERM = "确认签收"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "package_check", "match_field": "运单编号", "source_field": "运单编号", "source_required_status": ["验证通过"], "message": "该运单包装验证未通过，无法签收"},
    ]
    LIST_FIELDS = ["回执编号", "运单编号", "签收人", "签收时间", "签收温度", "包装状态", "签收意见", "备注说明"]
    REQUIRED_FIELDS = ["回执编号", "运单编号", "签收人"]
    STATUS_ORDER = ["待签收", "已签收", "拒收", "已退回"]
    ACTION_RULES = {"确认签收": "已签收", "标记拒收": "拒收", "退回处理": "已退回"}
    NEGATIVE_ACTIONS = []
