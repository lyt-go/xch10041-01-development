"""校准计划领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class CalibratePlanService(BaseModuleService):
    MODULE = "calibrate_plan"
    ENTITY = "校准计划"
    OPERATION_TERM = "发布计划"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "device_manage", "match_field": "设备编号", "source_field": "设备编号", "message": "设备编号在温控设备中不存在，请先登记设备"},
    ]
    LIST_FIELDS = ["计划编号", "设备编号", "校准标准", "计划日期", "校准机构", "上次校准", "编制人", "备注说明"]
    REQUIRED_FIELDS = ["计划编号", "设备编号", "校准标准"]
    STATUS_ORDER = ["编制中", "已发布", "已校准", "校准异常"]
    ACTION_RULES = {"发布计划": "已发布", "完成校准": "已校准", "标记异常": "校准异常"}
    NEGATIVE_ACTIONS = []
