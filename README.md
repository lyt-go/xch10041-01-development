# 药品冷链物流温控监管系统

冷链监管员、物流调度员和质量审核员共同监管药品冷链运输温度，追踪温控数据，核查温度偏差后按GSP规范生成质量报告。

界面使用 Vue 3 + Vite + TypeScript，服务使用 FastAPI（Python）。
两边各自独立启动，前端 dev server 已关掉自动打开页面，启动后按终端打印的地址手工打开。

## 目录结构

```text
.
├── frontend/                 Vue 3 + Vite + TypeScript 前端
│   ├── src/views/WorkbenchView.vue|tsx  全部模块共享工作台
│   ├── src/data/modules.ts              18个业务模块配置
│   ├── src/api/              统一请求封装
│   └── vite.config.ts        dev server 配置（open: false）
├── backend/                  FastAPI（Python） 后端
│   ├── app/routers/resource.py  通用查询/导出/登记/动作接口
│   ├── app/services/<key>.py    每个模块独立领域逻辑
│   ├── app/services/base.py     共享服务骨架
│   └── app/store.py          内存数据仓库与示例数据
├── .gitignore
└── docker-compose.yml
```

## 启动

### 后端

```bash
cd backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
./run.sh
```

健康检查：`curl http://127.0.0.1:8000/api/health`

### 前端

```bash
cd frontend
npm ci
npm run dev
```

前端默认监听 `http://127.0.0.1:5173/`，dev server 不会自动打开浏览器，
需要自己访问。`/api` 由 vite 代理到后端 `http://127.0.0.1:8000`。

## 业务模块

| 模块 | 目录 | 业务对象 | 主要字段 |
| --- | --- | --- | --- |
| 冷链运单 | `cold_order` | 运单档案 | 运单编号、发货方、收货方 |
| 温度监测 | `temp_monitor` | 温度记录 | 记录编号、运单编号、采集温度 |
| 温控设备 | `device_manage` | 设备档案 | 设备编号、设备型号、精度等级 |
| 冷藏车辆 | `vehicle_cold` | 车辆档案 | 车辆编号、车牌号、制冷方式 |
| GSP检查单 | `gsp_checklist` | 检查记录 | 检查编号、运单编号、检查项目 |
| 偏差报告 | `excursion_report` | 偏差记录 | 偏差编号、运单编号、偏差类型 |
| 包装验证 | `package_check` | 包装记录 | 记录编号、运单编号、包装类型 |
| 冷链路线 | `route_plan_cold` | 路线方案 | 路线编号、运单编号、途经节点 |
| 签收回执 | `sign_receipt` | 回执记录 | 回执编号、运单编号、签收人 |
| 校准计划 | `calibrate_plan` | 校准计划 | 计划编号、设备编号、校准标准 |
| 冷库管理 | `warehouse_cold` | 冷库档案 | 冷库编号、冷库名称、温度区间 |
| 运输企业 | `transport_company` | 企业档案 | 企业编号、企业名称、GSP证书 |
| 药品分类 | `drug_category` | 分类档案 | 分类编号、分类名称、温度要求 |
| 冷链应急 | `emergency_plan_cold` | 应急预案 | 预案编号、适用场景、响应措施 |
| 中转记录 | `transship_record` | 中转记录 | 记录编号、运单编号、中转节点 |
| 湿度监测 | `humidity_monitor` | 湿度记录 | 记录编号、运单编号、采集湿度 |
| 质量报告 | `quality_report` | 报告档案 | 报告编号、运单编号、温度达标率 |
| 年度审查 | `annual_inspect` | 审查记录 | 审查编号、企业编号、审查类型 |
| 开门记录 | `door_open_log` | 开门记录 | 记录编号、运单编号、开门时间 |
| 投诉记录 | `complaint_record` | 投诉档案 | 投诉编号、运单编号、投诉内容 |

## 约定

- 全部模块共享`frontend/src/views/WorkbenchView.vue|tsx`和一套资源路由。
- 各模块的校验和状态流转位于对应的服务文件中。
- 列表接口统一返回 `{ items, total, page, size }`，动作接口统一返回 `{ ok, message }`。
- 状态流转只允许在 `app/services` 里改，路由层不做业务判断。
