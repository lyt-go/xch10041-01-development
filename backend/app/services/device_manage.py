"""温控设备领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DeviceManageService(BaseModuleService):
    MODULE = "device_manage"
    ENTITY = "设备档案"
    OPERATION_TERM = "确认投用"
    ACTION_HOLD = None
    CROSS_CHECKS = [
        {"source": "vehicle_cold", "match_field": "所属车辆", "source_field": "车辆编号", "message": "所属车辆在冷藏车辆中不存在，请先登记车辆"},
    ]
    LIST_FIELDS = ["设备编号", "设备型号", "精度等级", "校准日期", "电池续航", "所属车辆", "责任人", "备注说明"]
    REQUIRED_FIELDS = ["设备编号", "设备型号", "精度等级"]
    STATUS_ORDER = ["待投用", "运行中", "需校准", "已停用"]
    ACTION_RULES = {"确认投用": "运行中", "申请校准": "需校准", "停用设备": "已停用"}
    NEGATIVE_ACTIONS = ["停用设备"]
