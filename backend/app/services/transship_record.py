"""中转记录领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TransshipRecordService(BaseModuleService):
    MODULE = "transship_record"
    ENTITY = "中转记录"
    OPERATION_TERM = "确认正常"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "warehouse_cold", "match_field": "中转节点", "source_field": "冷库名称", "source_required_status": ["运营中"], "message": "中转冷库不存在或未运营，请先确认冷库"},
    ]
    LIST_FIELDS = ["记录编号", "运单编号", "中转节点", "到达温度", "中转时长", "操作人", "操作时间", "备注说明"]
    REQUIRED_FIELDS = ["记录编号", "运单编号", "中转节点"]
    STATUS_ORDER = ["已记录", "温度正常", "温度偏离", "已纠正"]
    ACTION_RULES = {"确认正常": "温度正常", "标记偏离": "温度偏离", "纠正完成": "已纠正"}
    NEGATIVE_ACTIONS = []
