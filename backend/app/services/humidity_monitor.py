"""湿度监测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class HumidityMonitorService(BaseModuleService):
    MODULE = "humidity_monitor"
    ENTITY = "湿度记录"
    OPERATION_TERM = "确认正常"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "cold_order", "match_field": "运单编号", "source_field": "运单编号", "message": "运单编号在冷链运单中不存在，请先登记运单"},
        {"source": "device_manage", "match_field": "设备编号", "source_field": "设备编号", "source_required_status": ["运行中"], "message": "设备未投用或不存在，请先确认温控设备投用"},
    ]
    LIST_FIELDS = ["记录编号", "运单编号", "采集湿度", "湿度上限", "湿度下限", "采集时间", "设备编号", "备注说明"]
    REQUIRED_FIELDS = ["记录编号", "运单编号", "采集湿度"]
    STATUS_ORDER = ["已采集", "湿度正常", "湿度异常", "已处置"]
    ACTION_RULES = {"确认正常": "湿度正常", "标记异常": "湿度异常", "处置完成": "已处置"}
    NEGATIVE_ACTIONS = []
