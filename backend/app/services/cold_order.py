"""冷链运单领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ColdOrderService(BaseModuleService):
    MODULE = "cold_order"
    ENTITY = "运单档案"
    OPERATION_TERM = "签发运单"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "drug_category", "match_field": "药品名称", "source_field": "分类名称", "source_required_status": ["已生效"], "message": "药品分类未生效或不存在，请先确认药品分类"},
    ]
    LIST_FIELDS = ["运单编号", "发货方", "收货方", "药品名称", "温度要求", "运输方式", "状态", "备注说明"]
    REQUIRED_FIELDS = ["运单编号", "发货方", "收货方"]
    STATUS_ORDER = ["待签发", "运输中", "已签收", "已完结"]
    ACTION_RULES = {"签发运单": "运输中", "开始运输": "已签收", "确认签收": "已完结"}
    NEGATIVE_ACTIONS = []
