"""冷藏车辆领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class VehicleColdService(BaseModuleService):
    MODULE = "vehicle_cold"
    ENTITY = "车辆档案"
    OPERATION_TERM = "确认运营"
    ACTION_HOLD = None
    LIST_FIELDS = ["车辆编号", "车牌号", "制冷方式", "温度范围", "车厢容积", "所属企业", "责任人", "备注说明"]
    REQUIRED_FIELDS = ["车辆编号", "车牌号", "制冷方式"]
    STATUS_ORDER = ["待确认", "运营中", "维修中", "已停运"]
    ACTION_RULES = {"确认运营": "运营中", "标记维修": "维修中", "停运车辆": "已停运"}
    NEGATIVE_ACTIONS = []
