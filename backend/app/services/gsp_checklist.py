"""GSP检查单领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class GspChecklistService(BaseModuleService):
    MODULE = "gsp_checklist"
    ENTITY = "检查记录"
    OPERATION_TERM = "开始检查"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "transport_company", "match_field": "运单编号", "source_field": "企业编号", "message": "企业编号在运输企业中不存在，请先备案运输企业"},
    ]
    LIST_FIELDS = ["检查编号", "运单编号", "检查项目", "检查结果", "不符合项", "整改要求", "检查人", "检查日期"]
    REQUIRED_FIELDS = ["检查编号", "运单编号", "检查项目"]
    STATUS_ORDER = ["待检查", "检查中", "检查合格", "需整改"]
    ACTION_RULES = {"开始检查": "检查中", "合格通过": "检查合格", "限期整改": "需整改"}
    NEGATIVE_ACTIONS = []
