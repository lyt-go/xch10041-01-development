<template>
  <div class="app-shell">
    <aside class="app-side">
      <h1 class="app-title">药品冷链物流温控监管系统</h1>
      <nav class="nav-list">
        <RouterLink v-for="item in navItems" :key="item.path" :to="item.path" class="nav-item">
          {{ item.label }}
        </RouterLink>
      </nav>
    </aside>
    <main class="app-main">
      <header class="app-head">
        <span class="head-desc">冷链监管员、物流调度员和质量审核员共同监管药品冷链运输温度，追踪温控数据，核查温度偏差后按GSP规范生成质量报告。</span>
      </header>
      <RouterView :key="$route.path" />
    </main>
  </div>
</template>

<script setup lang="ts">
const navItems = [{ label: "运营概览", path: "/" }, { label: "冷链运单", path: "/cold_order" }, { label: "温度监测", path: "/temp_monitor" }, { label: "温控设备", path: "/device_manage" }, { label: "冷藏车辆", path: "/vehicle_cold" }, { label: "GSP检查单", path: "/gsp_checklist" }, { label: "偏差报告", path: "/excursion_report" }, { label: "包装验证", path: "/package_check" }, { label: "冷链路线", path: "/route_plan_cold" }, { label: "签收回执", path: "/sign_receipt" }, { label: "校准计划", path: "/calibrate_plan" }, { label: "冷库管理", path: "/warehouse_cold" }, { label: "运输企业", path: "/transport_company" }, { label: "药品分类", path: "/drug_category" }, { label: "冷链应急", path: "/emergency_plan_cold" }, { label: "中转记录", path: "/transship_record" }, { label: "湿度监测", path: "/humidity_monitor" }, { label: "质量报告", path: "/quality_report" }, { label: "年度审查", path: "/annual_inspect" }, { label: "开门记录", path: "/door_open_log" }, { label: "投诉记录", path: "/complaint_record" }]
</script>
