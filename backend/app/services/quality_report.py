"""质量报告领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class QualityReportService(BaseModuleService):
    MODULE = "quality_report"
    ENTITY = "报告档案"
    OPERATION_TERM = "提交审核"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "excursion_report", "match_field": "运单编号", "source_field": "运单编号", "message": "该运单无偏差报告记录，请先登记偏差报告"},
    ]
    LIST_FIELDS = ["报告编号", "运单编号", "温度达标率", "偏差事件数", "纠偏措施", "审核结论", "编制人", "编制日期"]
    REQUIRED_FIELDS = ["报告编号", "运单编号", "温度达标率"]
    STATUS_ORDER = ["编制中", "已提交", "已审核", "已归档"]
    ACTION_RULES = {"提交审核": "已提交", "审核通过": "已审核", "归档报告": "已归档"}
    NEGATIVE_ACTIONS = []
