"""开门记录领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DoorOpenLogService(BaseModuleService):
    MODULE = "door_open_log"
    ENTITY = "开门记录"
    OPERATION_TERM = "确认恢复"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "temp_monitor", "match_field": "运单编号", "source_field": "运单编号", "message": "该运单无温度监测记录，无法登记开门记录"},
    ]
    LIST_FIELDS = ["记录编号", "运单编号", "开门时间", "关门时间", "开门时长", "开门原因", "记录人", "备注说明"]
    REQUIRED_FIELDS = ["记录编号", "运单编号", "开门时间"]
    STATUS_ORDER = ["已记录", "温度恢复", "温度未恢复", "已评估"]
    ACTION_RULES = {"确认恢复": "温度恢复", "标记异常": "温度未恢复", "评估完成": "已评估"}
    NEGATIVE_ACTIONS = []
