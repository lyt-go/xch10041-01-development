"""统一资源接口：查询、导出、登记和动作按模块 key 分派到领域服务。"""
from __future__ import annotations

import csv
import io
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import StreamingResponse

from app.schemas import ActionPayload, ActionResult, EntryPayload, PageResult
from app.services import SERVICES, service_for
from app.store import store

router = APIRouter(prefix="/api", tags=["业务资源"])


def require_service(module: str):
    service = service_for(module)
    if service is None:
        raise HTTPException(status_code=404, detail=f"未知业务模块：{module}")
    return service


@router.get("/cross-links")
def cross_links() -> list[dict[str, Any]]:
    """返回所有跨模块业务链路的定义，供前台展示关联导航。"""
    links: list[dict[str, Any]] = []
    for mod_name, svc in SERVICES.items():
        for check in svc.CROSS_CHECKS:
            links.append({
                "source_module": mod_name,
                "source_entity": svc.ENTITY,
                "target_module": check["source"],
                "match_field": check.get("match_field"),
                "source_field": check.get("source_field", check.get("match_field")),
                "required_status": check.get("source_required_status"),
                "message": check.get("message"),
            })
    return links


@router.get("/{module}/related/{ref_module}")
def related_entries(
    module: str,
    ref_module: str,
    match_field: str = Query(..., description="关联字段名"),
    match_value: str = Query(..., description="关联字段值"),
) -> list[dict[str, Any]]:
    """按跨模块关联字段查询关联记录，供前台详情页展示关联链路。"""
    service = require_service(module)
    rows = store.rows(module)
    result = [row for row in rows if str(row.get(match_field, "")) == match_value]
    return result


@router.get("/cross-check/{module}/validate")
def validate_cross_checks(
    module: str,
    request: Request,
) -> dict[str, Any]:
    """预校验跨模块引用：传入字段值，返回校验结果。"""
    require_service(module)
    values = {key: value for key, value in request.query_params.items() if value}
    errors = {}
    for mod_name, svc in SERVICES.items():
        if mod_name == module:
            errs = svc._validate_cross_checks(values)
            if errs:
                errors[mod_name] = errs
    return {"ok": len(errors) == 0, "errors": errors}


@router.get("/{module}", response_model=PageResult[dict])
def list_entries(
    module: str,
    request: Request,
    keyword: str | None = Query(default=None),
    status: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=200),
) -> PageResult[dict]:
    service = require_service(module)
    filters = {
        key: value.strip()
        for key, value in request.query_params.items()
        if key in service.LIST_FIELDS and value.strip()
    }
    items, total = service.list_entries(
        filters=filters, keyword=keyword, status=status, page=page, size=size)
    return PageResult(items=items, total=total, page=page, size=size)


@router.get("/{module}/export")
def export_entries(
    module: str,
    request: Request,
    keyword: str | None = Query(default=None),
    status: str | None = Query(default=None),
) -> StreamingResponse:
    service = require_service(module)
    filters = {
        key: value.strip()
        for key, value in request.query_params.items()
        if key in service.LIST_FIELDS and value.strip()
    }
    items, _ = service.list_entries(
        filters=filters, keyword=keyword, status=status, page=1, size=1_000_000)
    output = io.StringIO()
    output.write("\ufeff")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["id", *service.LIST_FIELDS, "status"])
    for item in items:
        values = [item.get("id"), *(item.get(field, "") for field in service.LIST_FIELDS),
                  item.get("status", "")]
        writer.writerow([
            "'" + str(value) if str(value or "").startswith(("=", "+", "-", "@")) else value
            for value in values
        ])
    return StreamingResponse(
        iter([output.getvalue()]), media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{module}.csv"'},
    )


@router.get("/{module}/{entry_id}", response_model=dict)
def get_entry(module: str, entry_id: int) -> dict[str, Any]:
    service = require_service(module)
    entry = service.get_entry(entry_id)
    if entry is None:
        raise HTTPException(status_code=404, detail=f"{service.ENTITY} {entry_id} 不存在或已归档")
    return entry


@router.post("/{module}", response_model=ActionResult)
def create_entry(module: str, payload: EntryPayload) -> ActionResult:
    service = require_service(module)
    entry, errors = service.create_entry(payload.values)
    if errors:
        if any("不存在" in e or "未" in e or "无" in e or "缺少" in e for e in errors):
            return ActionResult(ok=False, message=f"跨模块校验未通过：{'；'.join(errors)}")
        return ActionResult(ok=False, message=f"缺少必填字段：{'、'.join(errors)}")
    return ActionResult(ok=True, message=f"{service.ENTITY}已登记", entry=entry)


@router.post("/{module}/{entry_id}/actions", response_model=ActionResult)
def run_action(module: str, entry_id: int, payload: ActionPayload) -> ActionResult:
    service = require_service(module)
    entry, message = service.run_action(entry_id, payload.action.strip())
    return ActionResult(ok=entry is not None, message=message, entry=entry)
