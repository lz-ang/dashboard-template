import os, json

# ─── CSS (dark + light themes) ───
CSS = r"""
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Segoe UI',system-ui,-apple-system,sans-serif;font-size:14px}
body.theme-dark{background:#0f1923;color:#e0e6ed}
body.theme-light{background:#f0f2f5;color:#2c3e50}

/* header */
.header{padding:14px 28px;display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:100}
.theme-dark .header{background:linear-gradient(135deg,#1a2a3a,#0f1923);border-bottom:1px solid #1e3a5f}
.theme-light .header{background:#fff;border-bottom:1px solid #e0e0e0;box-shadow:0 1px 4px rgba(0,0,0,.06)}
.header-right{display:flex;align-items:center;gap:12px}
.header h1{font-size:1.3rem;font-weight:600}.theme-dark .header h1{color:#4fc3f7}.theme-light .header h1{color:#1565c0}
.header .time{font-size:0.78rem}.theme-dark .header .time{color:#7b8ca3}.theme-light .header .time{color:#888}

/* theme toggle */
.theme-toggle{background:none;border:1px solid;border-radius:20px;padding:4px 10px;font-size:0.78rem;cursor:pointer}
.theme-dark .theme-toggle{border-color:#2a4a6a;color:#7b8ca3}
.theme-light .theme-toggle{border-color:#ccc;color:#888}

/* filters */
.filters{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:10px 28px}
.theme-dark .filters{background:#111d29;border-bottom:1px solid #1a3148}
.theme-light .filters{background:#fff;border-bottom:1px solid #e0e0e0}
.filters select,.filters input{font-size:0.82rem;border-radius:6px;padding:6px 10px;outline:none;cursor:pointer}
.theme-dark .filters select,.theme-dark .filters input{background:#1a2a3a;color:#c8d6e5;border:1px solid #2a4a6a}
.theme-light .filters select,.theme-light .filters input{background:#fff;color:#333;border:1px solid #ccc}
.theme-dark .filters select:hover,.theme-dark .filters input:hover{border-color:#4fc3f7}
.theme-light .filters select:hover,.theme-light .filters input:hover{border-color:#1565c0}
.filters label{font-size:0.78rem;margin-right:-2px}.theme-dark .filters label{color:#7b8ca3}.theme-light .filters label{color:#888}
.csv-upload{font-size:0.78rem;cursor:pointer}.theme-dark .csv-upload{color:#7b8ca3}.theme-light .csv-upload{color:#888}

/* buttons */
.btn{color:#fff;border:none;border-radius:6px;padding:6px 14px;font-size:0.82rem;cursor:pointer;transition:background .2s}
.theme-dark .btn{background:#1e6b9b}.theme-light .btn{background:#1565c0}
.btn:hover{opacity:.85}

/* KPI grid */
.kpi-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;padding:18px 28px}
.kpi-card{border-radius:10px;padding:18px;position:relative;overflow:hidden;cursor:pointer;transition:transform .2s,box-shadow .2s}
.theme-dark .kpi-card{background:linear-gradient(135deg,#1a2a3a,#152535);border:1px solid #1e3a5f}
.theme-light .kpi-card{background:#fff;border:1px solid #e8e8e8;box-shadow:0 1px 3px rgba(0,0,0,.05)}
.kpi-card:hover{transform:translateY(-2px)}
.theme-dark .kpi-card:hover{box-shadow:0 6px 20px rgba(0,0,0,.4)}
.theme-light .kpi-card:hover{box-shadow:0 4px 12px rgba(0,0,0,.1)}
.kpi-card .icon{position:absolute;top:14px;right:14px;width:38px;height:38px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:1.2rem}
.kpi-card .label{font-size:0.74rem;margin-bottom:5px;text-transform:uppercase;letter-spacing:.5px}
.theme-dark .kpi-card .label{color:#7b8ca3}.theme-light .kpi-card .label{color:#999}
.kpi-card .value{font-size:1.5rem;font-weight:700;margin-bottom:3px}
.kpi-card .change{font-size:0.74rem}

/* chart rows */
.chart-row{display:flex;gap:14px;padding:0 28px 18px;flex-wrap:wrap}
.chart-row .card{flex:1;min-width:300px}
.card{border-radius:10px;padding:18px}
.theme-dark .card{background:#1a2a3a;border:1px solid #1e3a5f}
.theme-light .card{background:#fff;border:1px solid #e8e8e8;box-shadow:0 1px 3px rgba(0,0,0,.04)}
.card h3{font-size:0.9rem;font-weight:600;margin-bottom:14px}
.theme-dark .card h3{color:#b0bec5}.theme-light .card h3{color:#555}
.card canvas{width:100%!important;height:280px!important;display:block}

/* table */
.table-wrap{overflow-x:auto;padding:0 28px 22px}
table{width:100%;border-collapse:collapse;font-size:0.82rem}
th{text-align:left;padding:9px 12px;font-weight:500;font-size:0.72rem;text-transform:uppercase;letter-spacing:.5px}
.theme-dark th{background:#152535;color:#7b8ca3}.theme-light th{background:#f5f5f5;color:#888}
td{padding:9px 12px}.theme-dark td{border-bottom:1px solid #1a3148}.theme-light td{border-bottom:1px solid #f0f0f0}
.theme-dark tr:hover td{background:rgba(79,195,247,.03)}.theme-light tr:hover td{background:#fafbfc}

/* status badges */
.badge{display:inline-block;padding:2px 9px;border-radius:10px;font-size:0.7rem;font-weight:500}

/* state */
.hidden{display:none!important}
#csvSection{margin-left:8px}

@media(max-width:768px){
  .chart-row .card{min-width:100%}.kpi-grid{grid-template-columns:repeat(2,1fr)}
  .header,.filters,.kpi-grid{padding-left:14px;padding-right:14px}
}
</style>
"""

# ─── JavaScript engine ───
JS = r"""
<script>
// ============================================================
//  📊 仪表板模板引擎  v2.0
//  修改下面的 CONFIG 对象即可自定义仪表板
// ============================================================

var CONFIG = {
  // ── 基本信息 ──
  title: '📊 销售数据仪表板',
  theme: 'dark',           // 'dark' | 'light'

  // ── 数据源 ──
  // dataSource: 'inline' → 使用下方 data 数组
  // dataSource: 'csv'    → 加载 CSV 文件（需搭配 data-sample.csv）
  dataSource: 'inline',
  csvFile: 'data-sample.csv',  // CSV 模式下的文件路径

  // ── 内嵌数据（dataSource: 'inline' 时使用）──
  data: (function(){
    var regions=['华东','华南','华北','西南'];
    var categories=['电子产品','服装鞋帽','食品饮料','家居用品'];
    var reps=['张伟','李娜','王磊','陈静','刘洋','赵敏','周涛','吴芳'];
    var customers=['上海科技','深圳创新','北京智造','成都卓越','杭州电商','广州贸易','南京数据','武汉光谷'];
    var statuses=['已完成','已完成','已完成','待处理','已取消'];
    function rng(s){return function(){s=(s*16807+0)%2147483647;return(s-1)/2147483646}}
    var r=rng(42),now=new Date(),orders=[];
    for(var i=0;i<200;i++){
      var d=new Date(now-r()*365*86400000);
      orders.push({
        id:'ORD-'+String(10000+i).slice(-5),
        customer:customers[Math.floor(r()*customers.length)],
        category:categories[Math.floor(r()*categories.length)],
        region:regions[Math.floor(r()*regions.length)],
        amount:Math.round((50+r()*9950)*100)/100,
        date:d.toISOString().split('T')[0],
        status:statuses[Math.floor(r()*statuses.length)],
        rep:reps[Math.floor(r()*reps.length)]
      })
    }
    return orders.sort(function(a,b){return b.date.localeCompare(a.date)})
  })(),

  // ── 筛选器定义 ──
  // type: 'select' | 'date-range'
  // 字段值会自动从数据中提取唯一值作为选项（select 类型）
  filters: [
    { field: 'region',   label: '区域',   type: 'select' },
    { field: 'category', label: '品类',   type: 'select' },
    { field: 'status',   label: '状态',   type: 'select' },
  ],

  // ── KPI 卡片 ──
  // agg: 'sum' | 'count' | 'avg' | 'max' | 'min'
  // format: 'currency' | 'number' | 'percent'
  // icon: 任意 emoji（留空 '' 则不显示图标）
  // color: CSS 颜色（可选，自动分配）
  kpis: [
    { label: '总收入',   field: 'amount', agg: 'sum',   format: 'currency', icon: '💰', color: '#4fc3f7' },
    { label: '订单数',   field: 'id',     agg: 'count',  format: 'number',   icon: '📦', color: '#81c784' },
    { label: '客单价',   field: 'amount', agg: 'avg',   format: 'currency', icon: '💎', color: '#ffb74d' },
    { label: '完成率',   field: 'status', agg: 'ratio', format: 'percent',  icon: '🚀', color: '#ce93d8', ratioMatch: '已完成' },
  ],

  // ── 图表定义 ──
  // type: 'line' | 'bar' | 'hbar' | 'doughnut' | 'pie'
  // width: 1~3（在行内占据的比例，自动换行）
  // limit: 仅 hbar 使用，限制显示条数
  // colors: 自定义配色数组（可选）
  charts: [
    { type: 'line',     title: '📈 销售趋势',      xField: 'date',     yField: 'amount', agg: 'sum',   width: 2 },
    { type: 'doughnut', title: '🍩 品类占比',      field: 'category',  valueField: 'amount', agg: 'sum', width: 1 },
    { type: 'bar',      title: '🏙️ 区域对比',      xField: 'region',   yField: 'amount', agg: 'sum',   width: 1 },
    { type: 'hbar',     title: '👤 销售 Top 5',    xField: 'rep',      yField: 'amount', agg: 'sum',   width: 1, limit: 5 },
  ],

  // ── 数据表格 ──
  // format: 'currency' | 'number' | 'badge' | 不填=纯文本
  // badgeMap: format='badge' 时，值→CSS class 的映射
  // style: 单元格内联样式
  table: {
    title: '📋 数据明细',
    pageSize: 10,
    columns: [
      { field: 'id',       label: '订单号', style: 'font-weight:500' },
      { field: 'customer', label: '客户' },
      { field: 'category', label: '品类' },
      { field: 'region',   label: '区域' },
      { field: 'amount',   label: '金额',   format: 'currency' },
      { field: 'date',     label: '日期' },
      { field: 'status',   label: '状态',   format: 'badge', badgeMap: { '已完成': 'completed', '待处理': 'pending', '已取消': 'cancelled' } },
      { field: 'rep',      label: '销售' },
    ]
  }
};

// ============================================================
//  ⚙️ 模板引擎（一般不需要修改以下代码）
// ============================================================

var D=null;       // 原始数据
var filters={};   // 当前筛选值

// 深拷贝 CONFIG.data
function cloneData(arr){return arr.map(function(r){var o={};for(var k in r)o[k]=r[k];return o})}

// 初始化
function init(){
  D = cloneData(CONFIG.data || []);
  // 初始化筛选器默认值
  (CONFIG.filters||[]).forEach(function(f){filters[f.field]='__all__'});
  // 应用主题
  document.body.className = 'theme-' + (CONFIG.theme||'dark');
  // 构建 UI
  buildHeader();
  buildFilters();
  buildKpiHTML();
  buildChartHTML();
  buildTableHTML();
  // 首次渲染
  updateAll();
  // 时钟
  setInterval(function(){document.getElementById('_clock').textContent=new Date().toLocaleString('zh-CN',{timeZone:'Asia/Shanghai'})},1000);
  document.getElementById('_clock').textContent=new Date().toLocaleString('zh-CN',{timeZone:'Asia/Shanghai'});
  // 响应式
  var rt;(window.onresize=function(){clearTimeout(rt);rt=setTimeout(updateCharts,200)});
}

// ── 构建 HTML 结构 ──
function buildHeader(){
  var h=document.createElement('div');h.className='header';
  h.innerHTML='<h1>'+CONFIG.title+'</h1><div class="header-right"><span class="time" id="_clock"></span><button class="theme-toggle" id="_themeToggle">'+(CONFIG.theme==='dark'?'☀️ 亮色':'🌙 暗色')+'</button></div>';
  document.body.appendChild(h);
  document.getElementById('_themeToggle').onclick=function(){
    CONFIG.theme=CONFIG.theme==='dark'?'light':'dark';
    document.body.className='theme-'+CONFIG.theme;
    this.textContent=CONFIG.theme==='dark'?'☀️ 亮色':'🌙 暗色';
    updateCharts();
  };
}
function buildFilters(){
  var fs=CONFIG.filters||[];if(!fs.length)return;
  var d=document.createElement('div');d.className='filters';d.id='_filters';
  var html='';
  fs.forEach(function(f){
    html+='<label>'+f.label+'</label>';
    if(f.type==='date-range'){
      html+='<input type="date" class="_filter" data-field="'+f.field+'_from"> <span style="font-size:0.75rem;margin:0 2px">至</span> <input type="date" class="_filter" data-field="'+f.field+'_to">';
    } else {
      html+='<select class="_filter" data-field="'+f.field+'"><option value="__all__">全部'+f.label+'</option></select>';
    }
  });
  // CSV 上传按钮
  if(CONFIG.dataSource==='csv'){
    html+='<span style="margin-left:auto"></span><label class="csv-upload">📂 加载CSV <input type="file" id="_csvFile" accept=".csv" style="display:none"></label><span id="_csvStatus" style="font-size:0.72rem;margin-left:4px"></span>';
  }
  html+='<button class="btn" id="_refreshBtn" style="margin-left:auto">🔄 刷新</button>';
  d.innerHTML=html;
  document.body.appendChild(d);
  // 绑定
  document.getElementById('_refreshBtn').onclick=updateAll;
  if(CONFIG.dataSource==='csv'){
    document.getElementById('_csvFile').onchange=function(e){
      var f=e.target.files[0];if(!f)return;
      var r=new FileReader();r.onload=function(ev){parseCSV(ev.target.result);updateAll()};r.readAsText(f);
    };
    // 尝试自动加载
    if(CONFIG.csvFile){loadCSVFile(CONFIG.csvFile)}
    else{document.getElementById('_csvStatus').textContent='请选择CSV文件'}
  }
  // 填充 select 选项 + 事件
  populateSelects();
  document.querySelectorAll('._filter').forEach(function(el){
    el.addEventListener('change',function(){
      var f=this.dataset.field;
      if(f.endsWith('_from')||f.endsWith('_to')){filters[f]=this.value;updateAll()}
      else{filters[f]=this.value;populateSelects();updateAll()}
    });
  });
}
function populateSelects(){
  document.querySelectorAll('._filter').forEach(function(el){
    if(el.tagName!=='SELECT')return;
    var field=el.dataset.field,cur=el.value;
    var vals={};D.forEach(function(r){if(r[field]!=null)vals[r[field]]=true});
    el.innerHTML='<option value="__all__">全部'+el.parentElement.querySelector('label').textContent+'</option>';
    Object.keys(vals).sort().forEach(function(v){el.innerHTML+='<option value="'+v+'">'+v+'</option>'});
    if(cur)el.value=cur;
  });
}
function buildKpiHTML(){
  var g=document.createElement('div');g.className='kpi-grid';g.id='_kpiGrid';document.body.appendChild(g);
}
function buildChartHTML(){
  var charts=CONFIG.charts||[];if(!charts.length)return;
  // 按 width 分行
  var rows=[],row=[],rw=0;
  charts.forEach(function(ch){
    var w=ch.width||1;
    if(rw+w>3&&row.length){rows.push(row);row=[];rw=0}
    row.push(ch);rw+=w;
  });
  if(row.length)rows.push(row);
  rows.forEach(function(r,i){
    var d=document.createElement('div');d.className='chart-row';d.id='_chartRow'+i;
    r.forEach(function(ch,j){
      var card=document.createElement('div');card.className='card';card.style.flex=ch.width||1;
      card.innerHTML='<h3>'+ch.title+'</h3><canvas id="_chart'+i+'_'+j+'"></canvas>';
      d.appendChild(card);
    });
    document.body.appendChild(d);
  });
}
function buildTableHTML(){
  var t=CONFIG.table;if(!t||!t.columns)return;
  var d=document.createElement('div');d.className='card';d.style.cssText='margin:0 28px 20px';
  var h='<h3>'+t.title+'</h3><div class="table-wrap"><table id="_dataTable"><thead><tr>';
  t.columns.forEach(function(c){h+='<th>'+c.label+'</th>'});
  h+='</tr></thead><tbody></tbody></table></div>';
  d.innerHTML=h;document.body.appendChild(d);
}

// ── 数据筛选 ──
function getFiltered(){
  var data=D;
  (CONFIG.filters||[]).forEach(function(f){
    if(f.type==='date-range'){
      var from=filters[f.field+'_from'],to=filters[f.field+'_to'];
      if(from)data=data.filter(function(r){return r[f.field]>=from});
      if(to)data=data.filter(function(r){return r[f.field]<=to});
    } else {
      var v=filters[f.field];
      if(v&&v!=='__all__')data=data.filter(function(r){return String(r[f.field])===v});
    }
  });
  return data;
}

// ── 聚合计算 ──
function aggregate(data,field,agg,extra){
  if(agg==='count')return data.length;
  if(agg==='ratio'&&extra&&extra.ratioMatch){var m=data.filter(function(r){return r[field]===extra.ratioMatch}).length;return data.length?m/data.length*100:0}
  var vals=data.map(function(r){return parseFloat(r[field])||0});
  if(agg==='sum')return vals.reduce(function(a,b){return a+b},0);
  if(agg==='avg')return vals.length?vals.reduce(function(a,b){return a+b},0)/vals.length:0;
  if(agg==='max')return vals.length?Math.max.apply(null,vals):0;
  if(agg==='min')return vals.length?Math.min.apply(null,vals):0;
  return 0;
}

// ── 格式化 ──
function fmt(val,format){
  if(format==='currency')return '¥'+Number(val).toLocaleString('zh-CN',{minimumFractionDigits:0,maximumFractionDigits:0});
  if(format==='percent')return Number(val).toFixed(1)+'%';
  if(format==='number')return Number(val).toLocaleString('zh-CN');
  return String(val);
}

// ── Canvas 工具 ──
function getCanvas(id){
  var c=document.getElementById(id);if(!c)return null;
  var dpr=window.devicePixelRatio||1;
  var rect=c.parentElement.getBoundingClientRect();
  var h=280;
  c.width=rect.width*dpr;c.height=h*dpr;c.style.width=rect.width+'px';c.style.height=h+'px';
  var ctx=c.getContext('2d');ctx.scale(dpr,dpr);ctx.W=rect.width;ctx.H=h;
  return ctx;
}
function gridColor(){return CONFIG.theme==='dark'?'#1a3148':'#e8e8e8'}
function textColor(){return CONFIG.theme==='dark'?'#7b8ca3':'#999'}
function titleColor(){return CONFIG.theme==='dark'?'#b0bec5':'#555'}
function chartBg(){return CONFIG.theme==='dark'?'#1a2a3a':'#fff'}

// ── 折线图 ──
function drawLine(ctx,labels,values,color){
  var W=ctx.W,H=ctx.H,pad={top:20,right:20,bottom:35,left:60};
  var pw=W-pad.left-pad.right,ph=H-pad.top-pad.bottom;
  if(!labels||labels.length<2){ctx.fillStyle=textColor();ctx.font='14px sans-serif';ctx.textAlign='center';ctx.fillText('数据不足',W/2,H/2);return}
  var max=Math.max.apply(null,values)||1,min=0,n=labels.length;
  ctx.strokeStyle=gridColor();ctx.lineWidth=0.5;
  for(var i=0;i<=4;i++){var y=pad.top+ph*i/4;ctx.beginPath();ctx.moveTo(pad.left,y);ctx.lineTo(W-pad.right,y);ctx.stroke();ctx.fillStyle=textColor();ctx.font='10px sans-serif';ctx.textAlign='right';ctx.fillText(Math.round(max*(4-i)/4/1000)+'k',pad.left-8,y+4)}
  ctx.strokeStyle=CONFIG.theme==='dark'?'#2a4a6a':'#ccc';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(pad.left,pad.top);ctx.lineTo(pad.left,H-pad.bottom);ctx.lineTo(W-pad.right,H-pad.bottom);ctx.stroke();
  ctx.beginPath();ctx.strokeStyle=color||'#4fc3f7';ctx.lineWidth=2;
  var step=pw/Math.max(n-1,1);
  for(var i=0;i<n;i++){var x=pad.left+step*i;var y=pad.top+ph*(1-(values[i]-min)/(max-min));if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y)}
  ctx.stroke();
  ctx.lineTo(pad.left+step*(n-1),H-pad.bottom);ctx.lineTo(pad.left,H-pad.bottom);ctx.closePath();
  var grad=ctx.createLinearGradient(0,pad.top,0,H-pad.bottom);grad.addColorStop(0,(color||'#4fc3f7')+'40');grad.addColorStop(1,(color||'#4fc3f7')+'05');ctx.fillStyle=grad;ctx.fill();
  ctx.fillStyle=textColor();ctx.font='10px sans-serif';ctx.textAlign='center';
  for(var i=0;i<n;i+=Math.max(1,Math.floor(n/8))){ctx.fillText(labels[i].slice(5)||labels[i],pad.left+step*i,H-pad.bottom+14)}
}

// ── 环形图 ──
function drawDoughnut(ctx,labels,values,colors){
  var W=ctx.W,H=ctx.H,cx=W/2,cy=H/2-10,r=Math.min(W,H)/2-45;
  var total=values.reduce(function(a,b){return a+b},0)||1;
  var defColors=['#4fc3f7','#81c784','#ffb74d','#ce93d8','#ef5350','#ab47bc','#26c6da','#78909c'];
  var start=-Math.PI/2;
  for(var i=0;i<values.length;i++){
    var slice=values[i]/total*Math.PI*2;
    ctx.beginPath();ctx.moveTo(cx,cy);ctx.arc(cx,cy,r,start,start+slice);ctx.closePath();
    ctx.fillStyle=colors[i]||defColors[i%defColors.length];ctx.fill();
    start+=slice;
  }
  ctx.beginPath();ctx.arc(cx,cy,r*0.55,0,Math.PI*2);ctx.fillStyle=chartBg();ctx.fill();
  ctx.fillStyle=CONFIG.theme==='dark'?'#e0e6ed':'#333';ctx.font='bold 15px sans-serif';ctx.textAlign='center';ctx.fillText(total.toLocaleString(),cx,cy+5);
  var lx=12,ly=H-22;
  for(var i=0;i<values.length;i++){
    ctx.fillStyle=colors[i]||defColors[i%defColors.length];ctx.fillRect(lx,ly-6,10,10);
    ctx.fillStyle=textColor();ctx.font='10px sans-serif';ctx.textAlign='left';
    var pct=(values[i]/total*100).toFixed(1)+'%',txt=labels[i]+' '+pct;
    ctx.fillText(txt,lx+14,ly+3);lx+=ctx.measureText(txt).width+24;
    if(lx>W-40){lx=12;ly-=18}
  }
}

// ── 柱状图 ──
function drawBar(ctx,labels,values,colors){
  var W=ctx.W,H=ctx.H,pad={top:15,right:20,bottom:35,left:55};
  var pw=W-pad.left-pad.right,ph=H-pad.top-pad.bottom;
  if(!labels||!labels.length){ctx.fillStyle=textColor();ctx.font='14px sans-serif';ctx.textAlign='center';ctx.fillText('无数据',W/2,H/2);return}
  var max=Math.max.apply(null,values)||1,min=0,n=labels.length;
  var defColors=['rgba(79,195,247,.7)','rgba(129,199,132,.7)','rgba(255,183,77,.7)','rgba(206,147,216,.7)','rgba(239,83,80,.7)','rgba(171,71,188,.7)'];
  ctx.strokeStyle=gridColor();ctx.lineWidth=0.5;
  for(var i=0;i<=4;i++){var y=pad.top+ph*i/4;ctx.beginPath();ctx.moveTo(pad.left,y);ctx.lineTo(W-pad.right,y);ctx.stroke();ctx.fillStyle=textColor();ctx.font='10px sans-serif';ctx.textAlign='right';ctx.fillText(Math.round(max*(4-i)/4/10000)+'w',pad.left-8,y+4)}
  var barW=pw/n*0.65,gap=pw/n*0.35;
  for(var i=0;i<n;i++){
    var bh=ph*(values[i]-min)/(max-min);if(bh<2)bh=2;
    var x=pad.left+gap/2+i*(barW+gap),y=pad.top+ph-bh;
    var c=colors[i]||defColors[i%defColors.length];
    ctx.fillStyle=c;ctx.beginPath();
    var r=3;ctx.moveTo(x+r,y);ctx.lineTo(x+barW-r,y);ctx.quadraticCurveTo(x+barW,y,x+barW,y+r);ctx.lineTo(x+barW,pad.top+ph);ctx.lineTo(x,pad.top+ph);ctx.lineTo(x,y+r);ctx.quadraticCurveTo(x,y,x+r,y);ctx.fill();
    ctx.fillStyle=CONFIG.theme==='dark'?'#c8d6e5':'#555';ctx.font='bold 10px sans-serif';ctx.textAlign='center';ctx.fillText((values[i]/10000).toFixed(1)+'w',x+barW/2,y-6);
  }
  ctx.fillStyle=textColor();ctx.font='11px sans-serif';ctx.textAlign='center';
  for(var i=0;i<n;i++){ctx.fillText(labels[i],pad.left+gap/2+i*(barW+gap)+barW/2,H-pad.bottom+14)}
  ctx.strokeStyle=CONFIG.theme==='dark'?'#2a4a6a':'#ccc';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(pad.left,pad.top);ctx.lineTo(pad.left,H-pad.bottom);ctx.lineTo(W-pad.right,H-pad.bottom);ctx.stroke();
}

// ── 横向柱状图 ──
function drawHBar(ctx,labels,values,color){
  var W=ctx.W,H=ctx.H,pad={top:10,right:65,left:55,bottom:10};
  var pw=W-pad.left-pad.right,ph=H-pad.top-pad.bottom;
  if(!labels||!labels.length){ctx.fillStyle=textColor();ctx.font='14px sans-serif';ctx.textAlign='center';ctx.fillText('无数据',W/2,H/2);return}
  var max=Math.max.apply(null,values)||1,n=labels.length;
  var barH=Math.min(34,ph/n-6);
  for(var i=0;i<n;i++){
    var bw=Math.max(8,pw*values[i]/max);
    var y=pad.top+i*(barH+6);
    ctx.fillStyle=color||'rgba(79,195,247,.6)';ctx.beginPath();var r=3;
    ctx.moveTo(pad.left+r,y);ctx.lineTo(pad.left+bw-r,y);ctx.quadraticCurveTo(pad.left+bw,y,pad.left+bw,y+r);ctx.lineTo(pad.left+bw,y+barH-r);ctx.quadraticCurveTo(pad.left+bw,y+barH,pad.left+bw-r,y+barH);ctx.lineTo(pad.left+r,y+barH);ctx.quadraticCurveTo(pad.left,y+barH,pad.left,y+barH-r);ctx.lineTo(pad.left,y+r);ctx.quadraticCurveTo(pad.left,y,pad.left+r,y);ctx.fill();
    ctx.fillStyle=CONFIG.theme==='dark'?'#c8d6e5':'#333';ctx.font='11px sans-serif';ctx.textAlign='left';ctx.fillText(labels[i],pad.left+8,y+barH/2+4);
    ctx.fillStyle=CONFIG.theme==='dark'?'#e0e6ed':'#333';ctx.font='bold 11px sans-serif';ctx.textAlign='left';ctx.fillText((values[i]/10000).toFixed(1)+'万',pad.left+bw+8,y+barH/2+4);
  }
}

// ── 饼图 ──
function drawPie(ctx,labels,values,colors){
  var W=ctx.W,H=ctx.H,cx=W/2,cy=H/2-10,r=Math.min(W,H)/2-45;
  var total=values.reduce(function(a,b){return a+b},0)||1;
  var defColors=['#4fc3f7','#81c784','#ffb74d','#ce93d8','#ef5350','#ab47bc','#26c6da','#78909c'];
  var start=-Math.PI/2;
  for(var i=0;i<values.length;i++){
    var slice=values[i]/total*Math.PI*2;
    ctx.beginPath();ctx.moveTo(cx,cy);ctx.arc(cx,cy,r,start,start+slice);ctx.closePath();
    ctx.fillStyle=colors[i]||defColors[i%defColors.length];ctx.fill();
    start+=slice;
  }
  var lx=12,ly=H-22;
  for(var i=0;i<values.length;i++){
    ctx.fillStyle=colors[i]||defColors[i%defColors.length];ctx.fillRect(lx,ly-6,10,10);
    ctx.fillStyle=textColor();ctx.font='10px sans-serif';ctx.textAlign='left';
    var txt=labels[i]+' '+(values[i]/total*100).toFixed(1)+'%';
    ctx.fillText(txt,lx+14,ly+3);lx+=ctx.measureText(txt).width+24;
    if(lx>W-40){lx=12;ly-=18}
  }
}

// ── 更新 ──
function updateAll(){
  updateKPIs();
  updateCharts();
  updateTable();
}
function updateKPIs(){
  var data=getFiltered();var kpis=CONFIG.kpis||[];var html='';
  var kpiColors=['#4fc3f7','#81c784','#ffb74d','#ce93d8','#ef5350','#ab47bc'];
  kpis.forEach(function(k,i){
    var val=aggregate(data,k.field,k.agg,{ratioMatch:k.ratioMatch});
    var fc=k.color||kpiColors[i%kpiColors.length];
    html+='<div class="kpi-card"><div class="icon" style="background:'+fc+'20;color:'+fc+'">'+(k.icon||'')+'</div>';
    html+='<div class="label">'+k.label+'</div><div class="value">'+fmt(val,k.format)+'</div></div>';
  });
  document.getElementById('_kpiGrid').innerHTML=html;
}
function updateCharts(){
  var data=getFiltered();var charts=CONFIG.charts||[];
  var chartColors=['#4fc3f7','#81c784','#ffb74d','#ce93d8','#ef5350','#ab47bc','#26c6da','#78909c'];
  // 重新查找行
  var rows=[],row=[],rw=0;
  charts.forEach(function(ch){var w=ch.width||1;if(rw+w>3&&row.length){rows.push(row);row=[];rw=0}row.push(ch);rw+=w});
  if(row.length)rows.push(row);
  rows.forEach(function(r,i){
    r.forEach(function(ch,j){
      var ctx=getCanvas('_chart'+i+'_'+j);if(!ctx)return;
      var aggData={},aggFn;
      if(ch.type==='doughnut'||ch.type==='pie'){
        data.forEach(function(d){var k=d[ch.field];aggData[k]=(aggData[k]||0)+(parseFloat(d[ch.valueField])||0)});
        var labels=Object.keys(aggData),vals=Object.values(aggData);
        if(ch.type==='doughnut')drawDoughnut(ctx,labels,vals,ch.colors||chartColors);
        else drawPie(ctx,labels,vals,ch.colors||chartColors);
      } else if(ch.type==='hbar'){
        data.forEach(function(d){var k=d[ch.xField];aggData[k]=(aggData[k]||0)+(parseFloat(d[ch.yField])||0)});
        var entries=Object.entries(aggData).sort(function(a,b){return b[1]-a[1]});
        if(ch.limit)entries=entries.slice(0,ch.limit);
        drawHBar(ctx,entries.map(function(e){return e[0]}),entries.map(function(e){return e[1]}),ch.color||chartColors[0]);
      } else if(ch.type==='bar'){
        data.forEach(function(d){var k=d[ch.xField];aggData[k]=(aggData[k]||0)+(parseFloat(d[ch.yField])||0)});
        var labels=Object.keys(aggData),vals=Object.values(aggData);
        drawBar(ctx,labels,vals,ch.colors||chartColors);
      } else if(ch.type==='line'){
        data.forEach(function(d){var k=d[ch.xField];aggData[k]=(aggData[k]||0)+(parseFloat(d[ch.yField])||0)});
        var labels=Object.keys(aggData).sort(),vals=labels.map(function(l){return aggData[l]});
        drawLine(ctx,labels,vals,ch.color||chartColors[0]);
      }
    });
  });
}
function updateTable(){
  var t=CONFIG.table;if(!t||!t.columns)return;
  var data=getFiltered();data=data.slice(0,t.pageSize||10);
  var tb=document.getElementById('_dataTable');if(!tb)return;
  var html='';
  data.forEach(function(r){
    html+='<tr>';
    t.columns.forEach(function(c){
      var v=r[c.field]!=null?String(r[c.field]):'';
      var s=c.style||'';
      if(c.format==='currency')v='¥'+Number(r[c.field]).toLocaleString('zh-CN');
      else if(c.format==='badge'&&c.badgeMap){var cls=c.badgeMap[r[c.field]]||'';v='<span class="badge '+cls+'">'+v+'</span>'}
      html+='<td style="'+s+'">'+v+'</td>';
    });
    html+='</tr>';
  });
  tb.querySelector('tbody').innerHTML=html;
}

// ── CSV 解析 ──
function parseCSV(text){
  var lines=text.trim().split(/\r?\n/);if(lines.length<2)return;
  var headers=lines[0].split(',').map(function(h){return h.trim()});
  D=[];for(var i=1;i<lines.length;i++){
    var vals=lines[i].split(',');var obj={};
    headers.forEach(function(h,j){obj[h]=vals[j]?vals[j].trim():''});
    // 尝试转换数字
    for(var k in obj){var n=parseFloat(obj[k]);if(!isNaN(n)&&String(n)===obj[k])obj[k]=n}
    D.push(obj);
  }
  document.getElementById('_csvStatus').textContent='✅ '+D.length+' 条记录';
  populateSelects();
}
function loadCSVFile(path){
  var x=new XMLHttpRequest();x.open('GET',path,true);
  x.onload=function(){if(x.status===200){parseCSV(x.responseText);updateAll()}};
  x.onerror=function(){document.getElementById('_csvStatus').textContent='⚠️ 无法加载 '+path};
  x.send();
}

// ── 启动 ──
window.addEventListener('DOMContentLoaded',init);
</script>
"""

# ─── Assemble ───
HTML = '<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<title>📊 仪表板模板</title>\n' + CSS + '\n</head>\n<body>\n' + JS + '\n</body>\n</html>'

out = r"C:\Users\Administrator\Documents\Codex\2026-08-01\jin\dashboard-template\template.html"
with open(out, 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f"OK: {len(HTML)} chars -> {out}")
