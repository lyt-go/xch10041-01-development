"""药品分类领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DrugCategoryService(BaseModuleService):
    MODULE = "drug_category"
    ENTITY = "分类档案"
    OPERATION_TERM = "确认生效"
    ACTION_HOLD = None
    LIST_FIELDS = ["分类编号", "分类名称", "温度要求", "运输要求", "特殊规定", "保质期限", "登记人", "备注说明"]
    REQUIRED_FIELDS = ["分类编号", "分类名称", "温度要求"]
    STATUS_ORDER = ["待确认", "已生效", "已更新", "已停用"]
    ACTION_RULES = {"确认生效": "已生效", "更新分类": "已更新", "标记停用": "已停用"}
    NEGATIVE_ACTIONS = []
