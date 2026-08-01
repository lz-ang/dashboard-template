import zipfile, os

out = r'C:\Users\Administrator\Documents\Codex\2026-08-01\jin\dashboard-template\使用指南.docx'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
CT = 'http://schemas.openxmlformats.org/package/2006/content-types'

def el(tag, attrib=None, text=None, children=None):
    a = '' if not attrib else ' ' + ' '.join(f'{k}="{v}"' for k,v in attrib.items())
    if children is None and text is None: return f'<{tag}{a}/>'
    inner = ''
    if text: inner += text.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    if children: inner += ''.join(children)
    return f'<{tag}{a}>{inner}</{tag}>'

def p(text, bold=False, size=22, color='333333', align=None, spaceAfter=120):
    rpr = []
    if bold: rpr.append(el('w:b'))
    rpr.append(el('w:sz', {'w:val': str(size)}))
    rpr.append(el('w:szCs', {'w:val': str(size)}))
    rpr.append(el('w:color', {'w:val': color}))
    rpr.append(el('w:rFonts', {'w:ascii':'Microsoft YaHei','w:hAnsi':'Microsoft YaHei','w:eastAsia':'Microsoft YaHei'}))
    pp = [el('w:spacing', {'w:after':str(spaceAfter),'w:line':'360','w:lineRule':'auto'})]
    if align: pp.append(el('w:jc', {'w:val':align}))
    run = el('w:r', children=[el('w:rPr', children=rpr), el('w:t', {'xml:space':'preserve'}, text=text)])
    return el('w:p', children=[el('w:pPr', children=pp), run])

def heading(text, level=1):
    sizes={1:40,2:32,3:26}
    colors={1:'1a3a5a',2:'2c5f8a',3:'3a6a9a'}
    return p(text, bold=True, size=sizes.get(level,26), color=colors.get(level,'333333'), spaceAfter=200)

def empty_p(n=1):
    return ''.join(el('w:p', children=[el('w:pPr', children=[el('w:spacing', {'w:after':'0','w:line':'360','w:lineRule':'auto'})])]) for _ in range(n))

# cover
cover = empty_p(6)
cover += p('数据仪表板模板', bold=True, size=56, color='4fc3f7', align='center', spaceAfter=100)
cover += p('使用指南与配置手册', size=32, color='6688aa', align='center', spaceAfter=300)
cover += p('版本 2.0 · 零外部依赖 · 纯 Canvas 渲染', size=20, color='999999', align='center', spaceAfter=60)
cover += p('2026年8月', size=20, color='999999', align='center')
cover += el('w:p', children=[el('w:pPr', children=[el('w:sectPr', children=[el('w:type', {'w:val':'nextPage'})])])])

# body
B = []
def section(title):
    B.append(heading(title))
    B.append(empty_p())

# 1
section('一、概述')
B.append(p('数据仪表板模板是一个零外部依赖的交互式数据看板生成器。只需编辑一个 CONFIG JavaScript 对象，即可自动生成包含 KPI 卡片、趋势图、分类图、对比图和明细表格的完整仪表板。'))
B.append(p('核心特点：', bold=True))
B.append(p('✅ 无需安装任何软件或依赖库'))
B.append(p('✅ 所有图表用原生 Canvas API 手绘'))
B.append(p('✅ 支持暗色/亮色主题一键切换'))
B.append(p('✅ 支持内嵌数据和 CSV 文件两种数据源'))
B.append(p('✅ 筛选器、KPI、图表、表格全面联动'))

# 2
section('二、快速开始')
B.append(heading('2.1 打开即用', 3))
B.append(p('1. 用浏览器打开 template.html'))
B.append(p('2. 默认加载了 200 条模拟销售数据'))
B.append(p('3. 点击筛选器、切换时间范围，所有图表实时联动'))
B.append(heading('2.2 修改配置', 3))
B.append(p('用任意文本编辑器（记事本、VS Code 等）打开 template.html，找到顶部的 var CONFIG = {...}，按需修改后保存，刷新浏览器即可。'))

# 3
section('三、CONFIG 配置详解')
B.append(heading('3.1 基本信息', 3))
B.append(p('title: 页面标题（支持 emoji）'))
B.append(p('theme: dark（暗色）或 light（亮色）'))
B.append(p('dataSource: inline（内嵌数据）或 csv（CSV文件）'))
B.append(heading('3.2 筛选器', 3))
B.append(p('type 支持 select（下拉）和 date-range（日期范围）。select 类型会自动从数据中提取唯一值作为选项。'))
B.append(heading('3.3 KPI 卡片', 3))
B.append(p('agg 聚合方式：sum（求和）、count（计数）、avg（平均）、max（最大）、min（最小）、ratio（占比+ratioMatch）。'))
B.append(p('format 显示格式：currency（货币¥）、number（数字逗号）、percent（百分比%）。'))
B.append(heading('3.4 图表', 3))
B.append(p('type 支持五种：line（折线）、bar（柱状）、hbar（横向柱状）、doughnut（环形）、pie（饼图）。'))
B.append(p('width: 1~3 控制宽度比例，自动换行。limit: 仅 hbar 使用，限制显示条数。'))
B.append(heading('3.5 数据表格', 3))
B.append(p('format 支持：currency、badge（需 badgeMap）、纯文本。style 可设置单元格 CSS 样式。'))

# 4
section('四、实战示例')
B.append(heading('场景一：项目管理看板', 3))
B.append(p('CSV 列：项目,负责人,状态,预算,进度,截止日期。修改 CONFIG → filters 添加状态和负责人筛选 → kpis 定义总预算/项目数/平均进度 → charts 用 hbar 展示负责人项目数，bar 展示预算对比。'))
B.append(heading('场景二：系统监控面板', 3))
B.append(p('数据列：time,server,cpu,memory,disk_io。kpis 展示 CPU/内存/磁盘 IO 均值 → charts 用 line 展示 CPU 趋势，bar 对比各服务器。'))

# 5
section('五、技术原理')
B.append(p('模板引擎采用零依赖设计，所有图表完全使用浏览器原生 Canvas 2D API 绘制，无需 Chart.js 等第三方库。'))
B.append(p('• 折线图：数据点连线 + 渐变填充 + 自适应采样标注'))
B.append(p('• 柱状图：圆角矩形 + 数值标注 + 配色自动轮换'))
B.append(p('• 环形图/饼图：弧度切片 + 中心汇总 + 图例自适应换行'))
B.append(p('• 响应式：监听窗口缩放，按 devicePixelRatio 高清重绘'))
B.append(p('数据流：原始数据 → 筛选器过滤 → 聚合计算 → Canvas 渲染。任何筛选器变更触发全链路更新。'))

# 6
section('六、常见问题')
B.append(p('Q: 页面打开是空白？', bold=True))
B.append(p('A: 检查浏览器控制台（F12）。常见原因是 CONFIG.data 为空或字段名不匹配。'))
B.append(p('Q: CSV 加载没反应？', bold=True))
B.append(p('A: 确认 CSV 文件与 template.html 同目录，或用页面上的上传按钮手动选择。'))
B.append(p('Q: 图表显示「数据不足」？', bold=True))
B.append(p('A: 当前筛选条件数据太少，放宽筛选或切换时间范围。'))
B.append(p('Q: 如何导出 PDF？', bold=True))
B.append(p('A: 浏览器 Ctrl+P → 另存为 PDF。建议先切亮色主题。'))
B.append(p('Q: 如何嵌入其他页面？', bold=True))
B.append(p('A: 模板是自包含单个 HTML 文件，可用 iframe 嵌入或将引擎提取为独立 JS。'))

# assemble
body_xml = el('w:body', children=cover + "".join(B))
doc_xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document xmlns:w="{W}" xmlns:r="{R}">\n{body_xml}\n</w:document>'

ct_xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Types xmlns="{CT}">\n  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n  <Default Extension="xml" ContentType="application/xml"/>\n  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>\n</Types>'

rels_xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="{R}">\n  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>\n</Relationships>'

drels_xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="{R}">\n</Relationships>'

with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', ct_xml)
    z.writestr('_rels/.rels', rels_xml)
    z.writestr('word/document.xml', doc_xml)
    z.writestr('word/_rels/document.xml.rels', drels_xml)

print(f'OK: {os.path.getsize(out)/1024:.1f} KB -> {out}')

