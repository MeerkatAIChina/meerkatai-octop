# chart 范例库（九类主关系一型一例）

> 本库十范例**均已通过 `validate_chart_block` 校验**（零错误形态）。照抄结构时连围栏一起照抄：
> 围栏一字不差 ` ```chart `（禁止 ` ```chart json ` 变体），字段是 `categories/series/data_refs`
> 而非 Chart.js 的 `data.datasets`。写完自己的图必调 `validate_chart_block` 自检。

**使用法**：先按 chart-contract 的「数据形态 → 主关系」表判定你的数据属于哪类，再到下表对应行找范例；拿不准时按 §1–§8 顺序扫一遍场景一句话，命中即用。分布与空间两类没有图型，直接看 §9/§10 的决议范例。

| 数据形态 | 范例 |
|---|---|
| 每对象一个数，比大小 | §1 量级 bar |
| 名次本身是信息 | §2 排序 barh |
| 相对基准的正负差 | §3 偏离 barh |
| 同指标多期时间序列 | §4 时间变化 line |
| 构成整体且 ≤5 部分 | §5 部分与整体 donut |
| 两连续指标逐对象成对 | §6 相关 scatter |
| 行×列×值矩阵 | §8 相关 heatmap |
| 流程/框架演示 | §7 流向 flow |
| 分布/地理差异 | §9 / §10 决议改表格 |

每个范例 = 场景一句话 + **可合法过闸的完整 chart DSL** + 渲染效果说明。范例已通过 `validate_chart` 校验（工程上由测试夹具钉死，范例与检查器不可能漂移）——**照范例的结构写，只换内容**：数据换成你的 `data_refs`（编号必须先用 `register_ref` 取号），图题和决策卡换成你的论点。

示例数值均为演示骨架。事实图 `series.data` 一律留空数组，由机制注入；禁止把范例里的字段名、单位、结构改掉。

## 1. 量级 → bar

场景：多个对象同一指标的规模对比（谁大谁小），对象 2–6 个、无时间维度。

```json
{
  "type": "bar",
  "title": "线上渠道贡献了主要新增用户",
  "rationale": "四类渠道新增用户规模一图可比，柱长直观呈现量级差",
  "nature": "factual",
  "decision": {
    "claim": "线上渠道贡献了主要新增用户",
    "evidence_status": "sufficient",
    "representation": "chart",
    "primary_relationship": "量级",
    "alternative": "四行两列对比表",
    "selection_reason": "四对象单指标，柱形长度编码量级差比表格更直观",
    "semantic_boundary": "仅反映新增量，不能据此推断留存或渠道质量",
    "data_transforms": [],
    "uncertainty": []
  },
  "categories": ["短视频", "电商平台", "私域社群", "品牌搜索"],
  "series": [{"name": "新增用户", "data": []}],
  "data_refs": [
    {"ledger": 3, "as": "短视频渠道新增用户"},
    {"ledger": 4, "as": "电商平台新增用户"},
    {"ledger": 5, "as": "私域社群新增用户"},
    {"ledger": 6, "as": "品牌搜索新增用户"}
  ]
}
```

渲染效果说明：柱长轴从零起点（机制保证）；单系列无图例、柱端直接标值；四根柱子按 categories 顺序排列。图后紧跟 `> 数据来源：[n]` 来源行与至少两句解读。

## 2. 排序 → barh

场景：给对象排名次（名次本身就是信息），对象名或标签较长时水平条形更易读。

```json
{
  "type": "barh",
  "title": "渠道获客效率排序：私域社群居首",
  "rationale": "水平条形自上而下的长度排序直接呈现名次",
  "nature": "factual",
  "decision": {
    "claim": "私域社群的获客效率在四类渠道中最高",
    "evidence_status": "sufficient",
    "representation": "chart",
    "primary_relationship": "排序",
    "alternative": "按效率降序的表格",
    "selection_reason": "排名是主问题，水平条形长度排序比表格扫读更快；渠道名较长横排可读",
    "semantic_boundary": "效率口径为单次获客成本倒数，不代表总获客量",
    "data_transforms": [],
    "uncertainty": []
  },
  "categories": ["私域社群", "品牌搜索", "短视频", "电商平台"],
  "series": [{"name": "获客效率", "data": []}],
  "data_refs": [
    {"ledger": 10, "as": "私域社群获客效率"},
    {"ledger": 11, "as": "品牌搜索获客效率"},
    {"ledger": 12, "as": "短视频获客效率"},
    {"ledger": 13, "as": "电商平台获客效率"}
  ]
}
```

渲染效果说明：categories 已按降序排列（写 DSL 前先排好，渲染器不会替你排序）；值轴从零起点。

## 3. 偏离 → barh

场景：每个对象相对基准的偏离（正/负），零线在中间，正右负左。

```json
{
  "type": "barh",
  "title": "四家门店相对均值偏离：A店超额完成",
  "rationale": "偏离图零线居中，正负方向一眼可辨",
  "nature": "factual",
  "decision": {
    "claim": "A 门店超额完成均值，C 门店缺口最大",
    "evidence_status": "sufficient",
    "representation": "chart",
    "primary_relationship": "偏离",
    "alternative": "偏离额表格（正值/负值列）",
    "selection_reason": "偏离方向与幅度是主问题，发散条形零线两侧直接编码正负",
    "semantic_boundary": "偏离相对当期四店均值，不能跨期比较",
    "data_transforms": ["以四店均值为基准计算偏离额"],
    "uncertainty": []
  },
  "categories": ["A店", "B店", "D店", "C店"],
  "series": [{"name": "营收偏离", "data": []}],
  "data_refs": [
    {"ledger": 20, "as": "A店营收偏离"},
    {"ledger": 21, "as": "B店营收偏离"},
    {"ledger": 22, "as": "D店营收偏离"},
    {"ledger": 23, "as": "C店营收偏离"}
  ]
}
```

渲染效果说明：台账行直接登记偏离值（负数原样登记）；条形零线两侧发散，正负一目了然。

## 4. 时间变化 → line（含预测段）

场景：同一指标随时间演变，横轴必须是年/季/月形态；有预测期时用 forecast 虚线区分。

```json
{
  "type": "line",
  "title": "营收逐年增长，2025 年为预测",
  "rationale": "折线是时间趋势的基准形态，预测段虚线防止把预测当实绩",
  "nature": "factual",
  "decision": {
    "claim": "营收保持逐年增长趋势",
    "evidence_status": "sufficient",
    "representation": "chart",
    "primary_relationship": "时间变化",
    "alternative": "年度营收表",
    "selection_reason": "三期以上的趋势看折线斜率最快；预测期虚线可区分实绩与预估",
    "semantic_boundary": "预测段基于历史增速外推，置信度随时间递减",
    "data_transforms": [],
    "uncertainty": ["2025 年为预测值（依据近三年增速外推）"]
  },
  "categories": ["2022", "2023", "2024", "2025E"],
  "series": [{"name": "营业收入", "data": [], "forecast": true}],
  "data_refs": [
    {"ledger": 30, "as": "2022年营业收入"},
    {"ledger": 31, "as": "2023年营业收入"},
    {"ledger": 32, "as": "2024年营业收入"},
    {"ledger": 33, "as": "2025年营业收入预测"}
  ]
}
```

渲染效果说明：折线平滑；声明了 uncertainty 预测，series 加 `"forecast": true` 渲染为同色虚线并标注「预测」。注意：`forecast` 是 series 级标记——若历史与预测混在同一 series，整条线虚化，务必在图注说明哪段是预测。横轴 `2025E` 等年份带 E 后缀是合法时间形态。

## 5. 部分与整体 → donut

场景：少数几个组成部分的份额构成（≤5 个可见扇区，长尾归并）。

```json
{
  "type": "donut",
  "title": "三大产品线构成营收主体",
  "rationale": "环形图直观呈现三线份额构成与占比关系",
  "nature": "factual",
  "decision": {
    "claim": "三大产品线贡献了主要营收",
    "evidence_status": "sufficient",
    "representation": "chart",
    "primary_relationship": "部分与整体",
    "alternative": "份额表（产品线/占比两列）",
    "selection_reason": "三分构成、总量固定，环形份额编码比表格更直观",
    "semantic_boundary": "占比为当期口径；小于 2% 的长尾已归并「其他」，份额结构不能外推利润结构",
    "data_transforms": ["长尾品类归并为「其他」（<2% 共 5 个）"],
    "uncertainty": []
  },
  "categories": ["家居照明", "商业照明", "电工产品", "其他"],
  "series": [{"name": "营收占比", "data": []}],
  "compute": "share",
  "data_refs": [
    {"ledger": 40, "as": "家居照明营收"},
    {"ledger": 41, "as": "商业照明营收"},
    {"ledger": 42, "as": "电工产品营收"},
    {"ledger": 43, "as": "其他长尾合计营收"}
  ]
}
```

渲染效果说明：`compute: "share"` 让机制按引用合计换算百分比（refs 不必登记百分比）；扇区超 5 个会被物理拒——长尾先归并再画。

## 6. 相关 → scatter

场景：两个连续指标之间是否相关（每对象一个点），横纵轴各一个指标。

```json
{
  "type": "scatter",
  "title": "研发投入与毛利率呈正相关",
  "rationale": "散点呈现每家公司一对指标，相关性由点云形态直接可读",
  "nature": "factual",
  "decision": {
    "claim": "研发投入强度与毛利率正相关",
    "evidence_status": "sufficient",
    "representation": "chart",
    "primary_relationship": "相关",
    "alternative": "两列对照表（研发占比/毛利率）",
    "selection_reason": "相关关系看散点云形态最快，表格看不出趋势",
    "semantic_boundary": "相关不等于因果——不能据此推断提高研发必然提升毛利率",
    "data_transforms": [],
    "uncertainty": []
  },
  "categories": ["公司"],
  "series": [{"name": "研发-毛利", "data": []}],
  "data_refs": [
    {"ledger": 50, "as": "甲公司研发占比"},
    {"ledger": 51, "as": "甲公司毛利率"},
    {"ledger": 52, "as": "乙公司研发占比"},
    {"ledger": 53, "as": "乙公司毛利率"},
    {"ledger": 54, "as": "丙公司研发占比"},
    {"ledger": 55, "as": "丙公司毛利率"}
  ]
}
```

渲染效果说明：scatter 的 data_refs 按 [x, y] 成对给出（研发占比为 x、毛利率为 y，写入顺序即配对关系）；仅支持 `compute: "raw"`；预测不能用于散点。

## 7. 流向 → flow

场景：流程/阶段/框架演示，非定量概念图，**必须** illustrative 且无 data_refs。

```json
{
  "type": "flow",
  "title": "选型五步决策流程",
  "rationale": "流程先后关系是主信息，概念图无数值断言",
  "nature": "illustrative",
  "decision": {
    "claim": "图表选型应遵循五步决策流程",
    "evidence_status": "insufficient",
    "representation": "chart",
    "primary_relationship": "流向",
    "alternative": "编号文字列表",
    "selection_reason": "先后依赖关系用流程图比列表更直观",
    "semantic_boundary": "方法论示意，不包含任何真实数据断言",
    "data_transforms": [],
    "uncertainty": []
  },
  "categories": ["识别主关系", "选图型", "准备数据", "标注状态", "检查合规"],
  "series": [{"name": "步骤", "data": [1, 1, 1, 1, 1]}]
}
```

渲染效果说明：常数列仅是占位（series 名保持中性「步骤」）；概念图不画数值刻度。graph 关系图同理，另需每个节点带 `x`/`y` 预设坐标。

## 8. 相关 → heatmap

场景：两维交叉的强度矩阵（如各公司×各维度得分），格值由台账注入。

```json
{
  "type": "heatmap",
  "title": "各渠道×季度获客强度对比",
  "rationale": "热力格颜色编码二维交叉强度，比多张柱图更紧凑",
  "nature": "factual",
  "decision": {
    "claim": "Q4 电商渠道获客强度最高",
    "evidence_status": "sufficient",
    "representation": "chart",
    "primary_relationship": "相关",
    "alternative": "渠道×季度矩阵表",
    "selection_reason": "二维交叉强度用颜色编码比数字表格扫读更快",
    "semantic_boundary": "强度为当季获客量标准化得分，跨渠道不可直接比绝对值",
    "data_transforms": ["按渠道内最大值归一化"],
    "uncertainty": []
  },
  "categories": ["Q1", "Q2", "Q3", "Q4"],
  "series": [{"name": "短视频"}, {"name": "电商平台"}, {"name": "私域社群"}],
  "heat_data": [[0, 0], [1, 0], [2, 0], [3, 0], [0, 1], [1, 1], [2, 1], [3, 1], [0, 2], [1, 2], [2, 2], [3, 2]],
  "data_refs": [
    {"ledger": 60, "as": "短视频Q1"},
    {"ledger": 61, "as": "短视频Q2"},
    {"ledger": 62, "as": "短视频Q3"},
    {"ledger": 63, "as": "短视频Q4"},
    {"ledger": 64, "as": "电商Q1"},
    {"ledger": 65, "as": "电商Q2"},
    {"ledger": 66, "as": "电商Q3"},
    {"ledger": 67, "as": "电商Q4"},
    {"ledger": 68, "as": "私域Q1"},
    {"ledger": 69, "as": "私域Q2"},
    {"ledger": 70, "as": "私域Q3"},
    {"ledger": 71, "as": "私域Q4"}
  ]
}
```

渲染效果说明：`heat_data` 只写 [x, y] 坐标对（z 值由台账按 data_refs 顺序注入，坐标数必须等于 refs 数）；仅支持 `compute: "raw"`。

## 9. 分布 → 不画图（chart-decision 决议）

场景：需要看数据分布形态（直方/箱线），当前 DSL 无对应图型——**正确动作是写决议改用表格**，不要硬画其他图型冒充。

```json
{
  "claim": "各门店客单价集中区间需要逐档披露",
  "evidence_status": "sufficient",
  "representation": "table",
  "primary_relationship": "分布",
  "alternative": "分档条形图",
  "selection_reason": "当前图表 DSL 无直方图/箱线图类型；审计式逐档披露表格更合适，分箱口径在表头注明（<100 / 100–200 / 200–400 / ≥400 元）",
  "semantic_boundary": "分档口径见表头，不能据此还原原始分布",
  "data_transforms": ["按客单价四档分箱"],
  "uncertainty": []
}
```

写法：放在对应表格附近，用 ` ```chart-decision ` 围栏块包裹这段 JSON。决议块交付前自动剥除，不进最终报告。

## 10. 空间 → 不画图（chart-decision 决议）

场景：地理分布（省份/城市份额），涉及地图数据合规约束——改用表格或文字。

```json
{
  "claim": "华南与华东合计贡献过半营收",
  "evidence_status": "sufficient",
  "representation": "table",
  "primary_relationship": "空间",
  "alternative": "分区域柱形图",
  "selection_reason": "图表 DSL 无地图类型且地图数据有合规约束；分区域营收表加占比列已能支撑区域结论，柱形不承载地理语义故不硬画",
  "semantic_boundary": "区域口径按公司披露的大区划分，与行政区划不完全对应",
  "data_transforms": [],
  "uncertainty": []
}
```

## 附：不确定时的兜底

- 拿不准主关系就选表格并写决议——「无合适图型改用表格」永远是合法出口；
- 台账行还没登记就先 `register_ref`——图不能引用未登记编号；
- 写完对照 SKILL.md「常见翻车形态」自查一遍再调 report_stats。
