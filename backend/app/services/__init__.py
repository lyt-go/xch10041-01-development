"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.cold_order import ColdOrderService
from app.services.temp_monitor import TempMonitorService
from app.services.device_manage import DeviceManageService
from app.services.vehicle_cold import VehicleColdService
from app.services.gsp_checklist import GspChecklistService
from app.services.excursion_report import ExcursionReportService
from app.services.package_check import PackageCheckService
from app.services.route_plan_cold import RoutePlanColdService
from app.services.sign_receipt import SignReceiptService
from app.services.calibrate_plan import CalibratePlanService
from app.services.warehouse_cold import WarehouseColdService
from app.services.transport_company import TransportCompanyService
from app.services.drug_category import DrugCategoryService
from app.services.emergency_plan_cold import EmergencyPlanColdService
from app.services.transship_record import TransshipRecordService
from app.services.humidity_monitor import HumidityMonitorService
from app.services.quality_report import QualityReportService
from app.services.annual_inspect import AnnualInspectService
from app.services.door_open_log import DoorOpenLogService
from app.services.complaint_record import ComplaintRecordService

SERVICES: dict[str, BaseModuleService] = {
    "cold_order": ColdOrderService(),
    "temp_monitor": TempMonitorService(),
    "device_manage": DeviceManageService(),
    "vehicle_cold": VehicleColdService(),
    "gsp_checklist": GspChecklistService(),
    "excursion_report": ExcursionReportService(),
    "package_check": PackageCheckService(),
    "route_plan_cold": RoutePlanColdService(),
    "sign_receipt": SignReceiptService(),
    "calibrate_plan": CalibratePlanService(),
    "warehouse_cold": WarehouseColdService(),
    "transport_company": TransportCompanyService(),
    "drug_category": DrugCategoryService(),
    "emergency_plan_cold": EmergencyPlanColdService(),
    "transship_record": TransshipRecordService(),
    "humidity_monitor": HumidityMonitorService(),
    "quality_report": QualityReportService(),
    "annual_inspect": AnnualInspectService(),
    "door_open_log": DoorOpenLogService(),
    "complaint_record": ComplaintRecordService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
