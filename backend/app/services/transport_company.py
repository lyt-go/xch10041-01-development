"""运输企业领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TransportCompanyService(BaseModuleService):
    MODULE = "transport_company"
    ENTITY = "企业档案"
    OPERATION_TERM = "审核通过"
    ACTION_HOLD = None
    LIST_FIELDS = ["企业编号", "企业名称", "GSP证书", "经营范围", "信用评级", "违规数", "登记人", "登记日期"]
    REQUIRED_FIELDS = ["企业编号", "企业名称", "GSP证书"]
    STATUS_ORDER = ["待审核", "已备案", "整改中", "已注销"]
    ACTION_RULES = {"审核通过": "已备案", "标记整改": "整改中", "注销企业": "已注销"}
    NEGATIVE_ACTIONS = []
