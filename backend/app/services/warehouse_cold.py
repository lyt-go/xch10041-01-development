"""冷库管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class WarehouseColdService(BaseModuleService):
    MODULE = "warehouse_cold"
    ENTITY = "冷库档案"
    OPERATION_TERM = "确认运营"
    ACTION_HOLD = None
    LIST_FIELDS = ["冷库编号", "冷库名称", "温度区间", "库容面积", "制冷方式", "所属企业", "负责人", "备注说明"]
    REQUIRED_FIELDS = ["冷库编号", "冷库名称", "温度区间"]
    STATUS_ORDER = ["待确认", "运营中", "维护中", "已停用"]
    ACTION_RULES = {"确认运营": "运营中", "安排维护": "维护中", "停用冷库": "已停用"}
    NEGATIVE_ACTIONS = ["停用冷库"]
