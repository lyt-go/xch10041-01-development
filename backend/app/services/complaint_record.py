"""投诉记录领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ComplaintRecordService(BaseModuleService):
    MODULE = "complaint_record"
    ENTITY = "投诉档案"
    OPERATION_TERM = "开始调查"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
    ]
    LIST_FIELDS = ["投诉编号", "运单编号", "投诉内容", "投诉人", "调查结果", "处理结果", "受理人", "受理时间"]
    REQUIRED_FIELDS = ["投诉编号", "运单编号", "投诉内容"]
    STATUS_ORDER = ["已受理", "调查中", "已处理", "已关闭"]
    ACTION_RULES = {"开始调查": "调查中", "处理完成": "已处理", "关闭投诉": "已关闭"}
    NEGATIVE_ACTIONS = []
