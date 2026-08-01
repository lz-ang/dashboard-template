import os

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>📊 数据仪表板模板 — 使用指南</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Microsoft YaHei','PingFang SC','Segoe UI',sans-serif;background:#f8f9fa;color:#2c3e50;line-height:1.8;font-size:15px}
.container{max-width:820px;margin:0 auto;padding:40px 24px}

/* cover */
.cover{background:linear-gradient(135deg,#1a2a3a 0%,#0d1b2a 100%);color:#fff;padding:60px 40px;border-radius:16px;text-align:center;margin-bottom:40px}
.cover h1{font-size:2.4rem;font-weight:700;margin-bottom:12px;color:#4fc3f7}
.cover .sub{font-size:1.1rem;color:#8899aa;margin-bottom:24px}
.cover .meta{font-size:0.85rem;color:#667788}
.cover .badge{display:inline-block;background:rgba(79,195,247,.15);color:#4fc3f7;padding:4px 14px;border-radius:12px;font-size:0.8rem;margin:0 4px}

/* content */
h2{font-size:1.5rem;color:#1a3a5a;margin:36px 0 16px;padding-bottom:8px;border-bottom:2px solid #e8ecf0}
h3{font-size:1.15rem;color:#2c5f8a;margin:24px 0 10px}
p{margin-bottom:12px;color:#444}
ul,ol{margin:8px 0 16px 20px}
li{margin-bottom:4px}

/* code */
code{background:#1a2a3a;color:#4fc3f7;padding:1px 6px;border-radius:3px;font-size:0.88em;font-family:'Cascadia Code','Fira Code','Consolas',monospace}
pre{background:#1a2a3a;color:#c8d6e5;padding:16px 20px;border-radius:8px;overflow-x:auto;margin:12px 0 20px;font-size:0.82rem;line-height:1.5}
pre .kw{color:#c792ea}
pre .str{color:#c3e88d}
pre .cmt{color:#546e7a;font-style:italic}
pre .fn{color:#82aaff}
pre .prop{color:#ffcb6b}

/* table */
table{width:100%;border-collapse:collapse;margin:16px 0 24px;font-size:0.9rem}
th{background:#1a2a3a;color:#8899aa;padding:10px 14px;text-align:left;font-weight:500;font-size:0.78rem;text-transform:uppercase;letter-spacing:.5px}
td{padding:10px 14px;border-bottom:1px solid #e8ecf0}
tr:nth-child(even) td{background:#f8f9fa}
tr:hover td{background:#eef5fa}

/* highlight box */
.tip{background:#e8f5e9;border-left:4px solid #4caf50;padding:14px 18px;border-radius:0 8px 8px 0;margin:16px 0;font-size:0.9rem}
.warn{background:#fff8e1;border-left:4px solid #ffb74d;padding:14px 18px;border-radius:0 8px 8px 0;margin:16px 0;font-size:0.9rem}
.info{background:#e3f2fd;border-left:4px solid #4fc3f7;padding:14px 18px;border-radius:0 8px 8px 0;margin:16px 0;font-size:0.9rem}

/* kpi demo */
.kpi-demo{display:flex;gap:16px;flex-wrap:wrap;margin:16px 0}
.kpi-demo .k{background:#fff;border:1px solid #e0e0e0;border-radius:10px;padding:16px 20px;flex:1;min-width:150px;box-shadow:0 1px 3px rgba(0,0,0,.04)}
.kpi-demo .k .l{font-size:0.75rem;color:#999;text-transform:uppercase}
.kpi-demo .k .v{font-size:1.4rem;font-weight:700;color:#1a3a5a}

/* footer */
.footer{margin-top:48px;padding-top:24px;border-top:1px solid #e0e0e0;text-align:center;color:#999;font-size:0.82rem}

@media(max-width:640px){.container{padding:20px 14px}.cover{padding:40px 20px}.cover h1{font-size:1.6rem}}
</style>
</head>
<body>
<div class="container">

<!-- ═══ 封面 ═══ -->
<div class="cover">
  <h1>📊 数据仪表板模板</h1>
  <div class="sub">使用指南与配置手册</div>
  <div class="meta">
    <span class="badge">v2.0</span>
    <span class="badge">零外部依赖</span>
    <span class="badge">纯 Canvas 渲染</span>
  </div>
  <div class="meta" style="margin-top:16px">2026 年 8 月 · 适用于任何数据场景</div>
</div>

<!-- ═══ 概述 ═══ -->
<h2>一、概述</h2>

<p>「数据仪表板模板」是一个<strong>零外部依赖</strong>的交互式数据看板生成器。只需编辑一个 <code>CONFIG</code> JavaScript 对象，即可自动生成包含 KPI 卡片、趋势图、分类图、对比图和明细表格的完整仪表板。</p>

<div class="kpi-demo">
  <div class="k"><div class="l">总收入</div><div class="v">¥128.5万</div></div>
  <div class="k"><div class="l">订单数</div><div class="v">1,247</div></div>
  <div class="k"><div class="l">客单价</div><div class="v">¥1,030</div></div>
  <div class="k"><div class="l">完成率</div><div class="v">87.3%</div></div>
</div>

<div class="info"><strong>核心特点：</strong><br>
✅ 无需安装任何软件或依赖库<br>
✅ 所有图表用原生 Canvas API 手绘<br>
✅ 支持暗色/亮色主题一键切换<br>
✅ 支持内嵌数据和 CSV 文件两种数据源<br>
✅ 筛选器、KPI、图表、表格全面联动</div>

<!-- ═══ 快速开始 ═══ -->
<h2>二、快速开始</h2>

<h3>2.1 打开即用</h3>
<ol>
  <li>用浏览器打开 <code>template.html</code></li>
  <li>默认加载了 200 条模拟销售数据</li>
  <li>点击筛选器、切换时间范围，所有图表实时联动</li>
</ol>

<h3>2.2 修改配置</h3>
<p>用任意文本编辑器（记事本、VS Code 等）打开 <code>template.html</code>，找到顶部的 <code>var CONFIG = {...}</code>，按需修改后保存，刷新浏览器即可。</p>

<!-- ═══ 配置详解 ═══ -->
<h2>三、CONFIG 配置详解</h2>

<h3>3.1 基本信息</h3>
<pre><span class="kw">var</span> CONFIG = {
  <span class="prop">title</span>: <span class="str">'📊 我的仪表板'</span>,   <span class="cmt">// 页面标题</span>
  <span class="prop">theme</span>: <span class="str">'dark'</span>,              <span class="cmt">// 'dark' | 'light'</span>
  <span class="prop">dataSource</span>: <span class="str">'inline'</span>,        <span class="cmt">// 'inline' | 'csv'</span>
  <span class="prop">csvFile</span>: <span class="str">'data.csv'</span>,        <span class="cmt">// CSV 文件路径</span>
}</pre>

<h3>3.2 数据源</h3>
<table>
<tr><th>模式</th><th>说明</th><th>适用场景</th></tr>
<tr><td><code>'inline'</code></td><td>CONFIG.data 数组中的内嵌数据</td><td>演示、小数据量、独立分发</td></tr>
<tr><td><code>'csv'</code></td><td>加载 CSV 文件 + 页面手动上传</td><td>大数据量、从 Excel 导出、定期更新</td></tr>
</table>

<div class="tip"><strong>💡 提示：</strong>CSV 第一行必须是列名，且列名需与 filters/kpis/charts/table 中的 <code>field</code> 保持一致。</div>

<h3>3.3 筛选器 (filters)</h3>
<pre><span class="prop">filters</span>: [
  { <span class="prop">field</span>: <span class="str">'region'</span>,   <span class="prop">label</span>: <span class="str">'区域'</span>, <span class="prop">type</span>: <span class="str">'select'</span> },
  { <span class="prop">field</span>: <span class="str">'date'</span>,     <span class="prop">label</span>: <span class="str">'日期'</span>, <span class="prop">type</span>: <span class="str">'date-range'</span> },
]</pre>

<p><code>type</code> 支持两种：<code>'select'</code>（下拉选择，自动提取唯一值）和 <code>'date-range'</code>（起止日期选择）。</p>

<h3>3.4 KPI 卡片 (kpis)</h3>
<pre><span class="prop">kpis</span>: [
  {
    <span class="prop">label</span>: <span class="str">'总收入'</span>,          <span class="cmt">// 卡片标签</span>
    <span class="prop">field</span>: <span class="str">'amount'</span>,         <span class="cmt">// 数据字段</span>
    <span class="prop">agg</span>: <span class="str">'sum'</span>,             <span class="cmt">// 聚合方式</span>
    <span class="prop">format</span>: <span class="str">'currency'</span>,     <span class="cmt">// 显示格式</span>
    <span class="prop">icon</span>: <span class="str">'💰'</span>,             <span class="cmt">// emoji 图标</span>
    <span class="prop">color</span>: <span class="str">'#4fc3f7'</span>        <span class="cmt">// 强调色（可选）</span>
  },
]</pre>

<table>
<tr><th>agg 取值</th><th>含义</th></tr>
<tr><td><code>sum</code></td><td>求和</td></tr>
<tr><td><code>count</code></td><td>计数</td></tr>
<tr><td><code>avg</code></td><td>平均值</td></tr>
<tr><td><code>max</code></td><td>最大值</td></tr>
<tr><td><code>min</code></td><td>最小值</td></tr>
<tr><td><code>ratio</code></td><td>占比（需配合 ratioMatch）</td></tr>
</table>

<h3>3.5 图表 (charts)</h3>
<p>支持五种图表类型，可自由组合，通过 <code>width</code> 控制宽度比例（1~3），自动换行。</p>

<pre><span class="prop">charts</span>: [
  { <span class="prop">type</span>: <span class="str">'line'</span>,     <span class="prop">title</span>: <span class="str">'📈 趋势'</span>,  <span class="prop">xField</span>: <span class="str">'date'</span>,     <span class="prop">yField</span>: <span class="str">'amount'</span>, <span class="prop">width</span>: <span class="str">2</span> },
  { <span class="prop">type</span>: <span class="str">'doughnut'</span>, <span class="prop">title</span>: <span class="str">'🍩 占比'</span>,  <span class="prop">field</span>: <span class="str">'category'</span>, <span class="prop">valueField</span>: <span class="str">'amount'</span>, <span class="prop">width</span>: <span class="str">1</span> },
  { <span class="prop">type</span>: <span class="str">'bar'</span>,      <span class="prop">title</span>: <span class="str">'🏙️ 对比'</span>, <span class="prop">xField</span>: <span class="str">'region'</span>,   <span class="prop">yField</span>: <span class="str">'amount'</span>, <span class="prop">width</span>: <span class="str">1</span> },
  { <span class="prop">type</span>: <span class="str">'hbar'</span>,     <span class="prop">title</span>: <span class="str">'👤 Top5'</span>, <span class="prop">xField</span>: <span class="str">'rep'</span>,      <span class="prop">yField</span>: <span class="str">'amount'</span>, <span class="prop">width</span>: <span class="str">1</span>, <span class="prop">limit</span>: <span class="str">5</span> },
  { <span class="prop">type</span>: <span class="str">'pie'</span>,      <span class="prop">title</span>: <span class="str">'🥧 饼图'</span>, <span class="prop">field</span>: <span class="str">'category'</span>, <span class="prop">valueField</span>: <span class="str">'amount'</span>, <span class="prop">width</span>: <span class="str">1</span> },
]</pre>

<table>
<tr><th>图表类型</th><th>说明</th><th>特殊参数</th></tr>
<tr><td><code>line</code></td><td>折线图（趋势）</td><td>color（线条颜色）</td></tr>
<tr><td><code>bar</code></td><td>柱状图（对比）</td><td>colors（颜色数组）</td></tr>
<tr><td><code>hbar</code></td><td>横向柱状图（排行）</td><td>limit（显示条数）</td></tr>
<tr><td><code>doughnut</code></td><td>环形图（占比）</td><td>colors（颜色数组）</td></tr>
<tr><td><code>pie</code></td><td>饼图（占比）</td><td>colors（颜色数组）</td></tr>
</table>

<h3>3.6 数据表格 (table)</h3>
<pre><span class="prop">table</span>: {
  <span class="prop">title</span>: <span class="str">'📋 数据明细'</span>,
  <span class="prop">pageSize</span>: <span class="str">10</span>,
  <span class="prop">columns</span>: [
    { <span class="prop">field</span>: <span class="str">'id'</span>,     <span class="prop">label</span>: <span class="str">'编号'</span>, <span class="prop">style</span>: <span class="str">'font-weight:500'</span> },
    { <span class="prop">field</span>: <span class="str">'amount'</span>, <span class="prop">label</span>: <span class="str">'金额'</span>, <span class="prop">format</span>: <span class="str">'currency'</span> },
    { <span class="prop">field</span>: <span class="str">'status'</span>, <span class="prop">label</span>: <span class="str">'状态'</span>, <span class="prop">format</span>: <span class="str">'badge'</span>,
      <span class="prop">badgeMap</span>: { <span class="str">'已完成'</span>: <span class="str">'completed'</span>, <span class="str">'待处理'</span>: <span class="str">'pending'</span> }
    },
  ]
}</pre>

<!-- ═══ 实战示例 ═══ -->
<h2>四、实战示例：3 分钟定制你的仪表板</h2>

<h3>场景一：项目管理看板</h3>
<p>假设你有一个包含项目数据的 CSV：<code>项目,负责人,状态,预算,进度,截止日期</code>，只需修改 CONFIG：</p>
<pre>title: <span class="str">'📋 项目管理看板'</span>,
dataSource: <span class="str">'csv'</span>,
csvFile: <span class="str">'projects.csv'</span>,
filters: [
  { field: <span class="str">'状态'</span>, label: <span class="str">'状态'</span>, type: <span class="str">'select'</span> },
  { field: <span class="str">'负责人'</span>, label: <span class="str">'负责人'</span>, type: <span class="str">'select'</span> },
],
kpis: [
  { label: <span class="str">'总预算'</span>, field: <span class="str">'预算'</span>, agg: <span class="str">'sum'</span>, format: <span class="str">'currency'</span>, icon: <span class="str">'💰'</span> },
  { label: <span class="str">'项目数'</span>, field: <span class="str">'项目'</span>, agg: <span class="str">'count'</span>, format: <span class="str">'number'</span>, icon: <span class="str">'📦'</span> },
  { label: <span class="str">'平均进度'</span>, field: <span class="str">'进度'</span>, agg: <span class="str">'avg'</span>, format: <span class="str">'percent'</span>, icon: <span class="str">'📊'</span> },
],
charts: [
  { type: <span class="str">'hbar'</span>, title: <span class="str">'👤 负责人项目数'</span>, xField: <span class="str">'负责人'</span>, yField: <span class="str">'项目'</span>, agg: <span class="str">'count'</span>, width: <span class="str">1</span> },
  { type: <span class="str">'bar'</span>,  title: <span class="str">'📊 项目预算对比'</span>, xField: <span class="str">'项目'</span>, yField: <span class="str">'预算'</span>, agg: <span class="str">'sum'</span>, width: <span class="str">2</span> },
]</pre>

<h3>场景二：系统监控面板</h3>
<pre>title: <span class="str">'🖥️ 系统资源监控'</span>,
kpis: [
  { label: <span class="str">'CPU 使用率'</span>, field: <span class="str">'cpu'</span>, agg: <span class="str">'avg'</span>, format: <span class="str">'percent'</span>, icon: <span class="str">'⚡'</span>, color: <span class="str">'#ef5350'</span> },
  { label: <span class="str">'内存使用'</span>, field: <span class="str">'memory'</span>, agg: <span class="str">'avg'</span>, format: <span class="str">'percent'</span>, icon: <span class="str">'🧠'</span>, color: <span class="str">'#ffb74d'</span> },
  { label: <span class="str">'磁盘 IO'</span>, field: <span class="str">'disk_io'</span>, agg: <span class="str">'max'</span>, format: <span class="str">'number'</span>, icon: <span class="str">'💾'</span>, color: <span class="str">'#4fc3f7'</span> },
],
charts: [
  { type: <span class="str">'line'</span>, title: <span class="str">'📈 CPU 趋势'</span>, xField: <span class="str">'time'</span>, yField: <span class="str">'cpu'</span>, agg: <span class="str">'avg'</span>, width: <span class="str">2</span> },
  { type: <span class="str">'bar'</span>,  title: <span class="str">'📊 各服务器对比'</span>, xField: <span class="str">'server'</span>, yField: <span class="str">'cpu'</span>, agg: <span class="str">'avg'</span>, width: <span class="str">1</span> },
]</pre>

<div class="warn"><strong>⚠️ 注意：</strong>CSV 模式下，<code>field</code> 必须与 CSV 的列名完全一致（包括大小写）。</div>

<!-- ═══ 技术原理 ═══ -->
<h2>五、技术原理</h2>

<p>模板引擎采用<strong>零依赖</strong>设计，所有图表完全使用浏览器原生 Canvas 2D API 绘制：</p>

<ul>
  <li><strong>折线图：</strong>数据点连线 + 渐变填充 + 自适应采样标注</li>
  <li><strong>柱状图：</strong>圆角矩形 + 数值标注 + 配色方案自动轮换</li>
  <li><strong>环形图/饼图：</strong>弧度切片 + 中心汇总 + 底部图例自适应换行</li>
  <li><strong>响应式：</strong>监听 <code>window.resize</code>，按 devicePixelRatio 高清重绘</li>
</ul>

<p>数据流：<strong>原始数据 → 筛选器过滤 → 聚合计算 → Canvas 渲染</strong>，任何筛选器变更都会触发全链路更新。</p>

<!-- ═══ 常见问题 ═══ -->
<h2>六、常见问题</h2>

<h3>Q: 页面打开是空白的？</h3>
<p>A: 检查浏览器控制台（F12）是否有报错。最常见的原因是 <code>CONFIG.data</code> 为空或字段名不匹配。</p>

<h3>Q: CSV 加载没反应？</h3>
<p>A: 确认 CSV 文件与 <code>template.html</code> 在同一目录，且 <code>csvFile</code> 路径正确。也可以直接用页面上的「📂 加载CSV」按钮手动选择文件。</p>

<h3>Q: 图表显示「数据不足」？</h3>
<p>A: 当前筛选条件下数据太少。尝试放宽筛选条件或切换时间范围。</p>

<h3>Q: 如何导出为 PDF？</h3>
<p>A: 浏览器按 <kbd>Ctrl+P</kbd> → 另存为 PDF。建议先切换到亮色主题以获得更好的打印效果。</p>

<h3>Q: 如何嵌入到其他页面？</h3>
<p>A: 模板是自包含的单个 HTML 文件，可以直接用 <code>&lt;iframe&gt;</code> 嵌入，也可以将引擎部分提取为独立的 JS 文件引用。</p>

<!-- ═══ 结尾 ═══ -->
<div class="footer">
  <p>📊 数据仪表板模板 v2.0 · 2026年8月</p>
  <p>零外部依赖 · 纯 Canvas 渲染 · 开源可自由修改</p>
</div>

</div>
</body>
</html>
"""

out = r"C:\Users\Administrator\Documents\Codex\2026-08-01\jin\dashboard-template\使用指南.html"
with open(out, 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f"OK: {len(HTML)} chars -> {out}")
