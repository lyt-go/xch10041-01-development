"""偏差报告领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ExcursionReportService(BaseModuleService):
    MODULE = "excursion_report"
    ENTITY = "偏差记录"
    OPERATION_TERM = "开始分析"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "temp_monitor", "match_field": "运单编号", "source_field": "运单编号", "source_required_status": ["温度异常"], "message": "该运单无温度异常记录，无法登记偏差报告"},
    ]
    LIST_FIELDS = ["偏差编号", "运单编号", "偏差类型", "偏差时长", "偏差幅度", "原因分析", "报告人", "报告时间"]
    REQUIRED_FIELDS = ["偏差编号", "运单编号", "偏差类型"]
    STATUS_ORDER = ["已登记", "分析中", "已评估", "已关闭"]
    ACTION_RULES = {"开始分析": "分析中", "提交评估": "已评估", "关闭偏差": "已关闭"}
    NEGATIVE_ACTIONS = []
