"""年度审查领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AnnualInspectService(BaseModuleService):
    MODULE = "annual_inspect"
    ENTITY = "审查记录"
    OPERATION_TERM = "开始审查"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "transport_company", "match_field": "企业编号", "source_field": "企业编号", "message": "企业编号在运输企业中不存在，请先备案企业"},
    ]
    LIST_FIELDS = ["审查编号", "企业编号", "审查类型", "审查项", "审查结果", "不符合项", "审查人", "审查日期"]
    REQUIRED_FIELDS = ["审查编号", "企业编号", "审查类型"]
    STATUS_ORDER = ["待审查", "审查中", "审查通过", "限期整改"]
    ACTION_RULES = {"开始审查": "审查中", "审查通过": "审查通过", "限期整改": "限期整改"}
    NEGATIVE_ACTIONS = []
