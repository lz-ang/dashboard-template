# 📊 仪表板模板引擎 v2.0

零外部依赖的交互式数据仪表板模板。**只需编辑一个 `CONFIG` 对象**，即可生成完整的仪表板。

## 快速开始

1. 用浏览器打开 `template.html`
2. 编辑文件顶部的 `CONFIG` 对象
3. 刷新页面即可看到效果

## 文件说明

```
dashboard-template/
├── template.html      ← 核心模板（包含 CONFIG + 引擎）
├── data-sample.csv    ← CSV 示例数据
└── README.md          ← 本文档
```

## CONFIG 配置结构

```javascript
var CONFIG = {
  title: '📊 我的仪表板',   // 标题
  theme: 'dark',            // 'dark' | 'light'

  dataSource: 'inline',     // 'inline' | 'csv'
  csvFile: 'data.csv',      // CSV 文件路径

  data: [...],              // 内嵌数据（对象数组）

  filters: [...],           // 筛选器定义
  kpis: [...],              // KPI 卡片
  charts: [...],            // 图表
  table: {...}              // 数据表格
}
```

---

### dataSource - 数据源

| 值 | 说明 |
|---|------|
| `'inline'` | 使用 CONFIG.data 中的内嵌数据 |
| `'csv'` | 加载 CSV 文件 + 支持手动上传 |

CSV 模式下会在筛选栏显示「📂 加载CSV」按钮。

---

### filters - 筛选器

```javascript
filters: [
  { field: 'region',   label: '区域', type: 'select' },
  { field: 'date',     label: '日期', type: 'date-range' },
]
```

| 字段 | 说明 |
|------|------|
| `field` | 数据中的字段名 |
| `label` | 显示的标签 |
| `type` | `'select'`（下拉）或 `'date-range'`（日期范围） |

---

### kpis - KPI 卡片

```javascript
kpis: [
  { label: '总收入', field: 'amount', agg: 'sum', format: 'currency', icon: '💰', color: '#4fc3f7' },
  { label: '订单数', field: 'id',     agg: 'count', format: 'number',  icon: '📦' },
  { label: '完成率', field: 'status', agg: 'ratio', format: 'percent', icon: '🚀', ratioMatch: '已完成' },
]
```

| 字段 | 说明 |
|------|------|
| `label` | 卡片标题 |
| `field` | 聚合字段 |
| `agg` | `sum` / `count` / `avg` / `max` / `min` / `ratio` |
| `format` | `currency` / `number` / `percent` |
| `icon` | 任意 emoji（可选） |
| `color` | 图标色（可选，自动分配） |
| `ratioMatch` | agg='ratio' 时，匹配的值 |

---

### charts - 图表

```javascript
charts: [
  { type: 'line',     title: '趋势',  xField: 'date',   yField: 'amount', agg: 'sum', width: 2 },
  { type: 'doughnut', title: '占比',  field: 'category', valueField: 'amount', agg: 'sum', width: 1 },
  { type: 'bar',      title: '对比',  xField: 'region', yField: 'amount', agg: 'sum', width: 1 },
  { type: 'hbar',     title: '排行',  xField: 'rep',    yField: 'amount', agg: 'sum', width: 1, limit: 5 },
  { type: 'pie',      title: '饼图',  field: 'category', valueField: 'amount', agg: 'sum', width: 1 },
]
```

| 字段 | 说明 |
|------|------|
| `type` | `line` / `bar` / `hbar` / `doughnut` / `pie` |
| `width` | 1~3，该图表在行内的宽度比例 |
| `limit` | 仅 `hbar`，限制显示条数 |
| `colors` | 自定义颜色数组（可选） |
| `color` | `line`/`hbar` 的单色（可选） |

---

### table - 数据表格

```javascript
table: {
  title: '数据明细',
  pageSize: 10,
  columns: [
    { field: 'id',       label: '编号',   style: 'font-weight:500' },
    { field: 'amount',   label: '金额',   format: 'currency' },
    { field: 'status',   label: '状态',   format: 'badge', badgeMap: { '完成': 'completed', '待定': 'pending' } },
  ]
}
```

| 字段 | 说明 |
|------|------|
| `format` | `currency` / `number` / `badge` / 不填 |
| `badgeMap` | `format='badge'` 时必需，值→CSS 类名 |
| `style` | 单元格 CSS 样式（可选） |

---

## 主题切换

页面右上角有 ☀️/🌙 按钮，一键切换暗色/亮色主题。

## 自定义 CSV 数据

1. 将 `dataSource` 改为 `'csv'`
2. 设置 `csvFile` 为你的 CSV 文件路径
3. CSV 第一行必须是列名（与 `filters`/`kpis`/`charts` 的 `field` 对应）
4. 也可以直接在页面上点击「📂 加载CSV」选择文件

## 工作原理

1. 读取 `CONFIG` → 自动构建页面结构
2. 用户操作筛选器 → 过滤数据
3. 用 Canvas API 绘制所有图表（无需任何第三方库）
4. 所有图表、KPI、表格随筛选联动更新
