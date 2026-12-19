# chart 决策与语义图表合同

> **围栏与字段红线（round-29 实锤事故——写错一条整图作废）**：
> 1. 围栏**一字不差**写 ` ```chart `——禁止 ` ```chart json `、` ```charts ` 等任何变体（变体块的图表检查
>    直接跳过、渲染剥除留占位「格式违规待修」，写了等于白写）；
> 2. 块内字段用**本契约**：`categories` / `series` / `data_refs`——**不是 Chart.js 的
>    `data.labels` / `datasets` / `options.scales`（预训练惯例请丢弃）**；
> 3. 事实图**禁止手写字面数字**——`data` 留空数组由台账注入，数据一律 `data_refs` 引用；
> 4. 每图写完必调 `validate_chart_block`（贴块模式传整段原文含围栏），**零错误才进正文**。

## 1. 三条停止线与计数对账

制作前先决定载体，不要为了「每章有图」而画图：

1. **证据不足**：无原始数据或可核验摘要时，不编造数值；列出数据缺口，改用文字或表格。
2. **口径不明**：时间、对象、单位或样本会实质改变结论时，自主降级为表格/文字，记录口径假设并标 `[待核实]`；自治流程中不得停下来问人。
3. **图形无增益**：只有一两个数字时用短句，逐项精确核对用表格，非实证框架用 `nonEmpiricalFramework`。

章级账单按以下口径对账：

`数值表格数 ≤ chart 围栏数 + 有效 chart-decision 决议数`

有效决议必须是可解析 JSON，`representation` 为 `table / text / nonEmpiricalFramework` 之一，主关系合法且选择理由非空。决议块在交付前自动剥除。

## 2. 每个 chart 必须有九键决策卡

使用 ` ```chart ` 代码块书写图表 JSON。除普通结构外，必须包含结论式 `title`、说明阅读增益的 `rationale`、二态 `nature` 和以下完整 `decision`：

```json
"decision": {
  "claim": "一句可检验的判断",
  "evidence_status": "sufficient",
  "representation": "chart",
  "primary_relationship": "排序",
  "alternative": "三行对比表",
  "selection_reason": "对象较多，条形排序比表格更直观",
  "semantic_boundary": "不能据此推断盈利能力或因果关系",
  "data_transforms": [],
  "uncertainty": []
}
```

九键语义：

| 键 | 合法内容 |
|---|---|
| `claim` | 本图服务的一句可检验论点 |
| `evidence_status` | `sufficient / insufficient / needs_confirmation`；后两种不得硬画事实图 |
| `representation` | chart 块固定为 `chart` |
| `primary_relationship` | 九类主关系选一，一张图只回答一个主问题 |
| `alternative` | 更简单的替代表达 |
| `selection_reason` | 为什么当前图型优于替代方案 |
| `semantic_boundary` | 本图不能支持什么推断 |
| `data_transforms` | 过滤、聚合、归一化、异常值处理；可空数组，不得静默清洗 |
| `uncertainty` | 实际、估算、预测、模拟及限制；估计/判断语义在这里表达 |

不画图时写 ` ```chart-decision ` JSON 块，沿用同一决策结构，但 `representation` 只能是 `table / text / nonEmpiricalFramework`：

````text
```chart-decision
{
  "claim": "逐项精确核对比图更能服务读者",
  "evidence_status": "insufficient",
  "representation": "table",
  "primary_relationship": "分布",
  "alternative": "省略低置信度项目",
  "selection_reason": "审计式逐项披露，表格更合适；口径假设已列入表注",
  "semantic_boundary": "不能据此推断未披露对象",
  "data_transforms": [],
  "uncertainty": ["部分口径待确认"]
}
```
````

## 3. nature 二态与主关系选型

`nature` 必填，只能使用：

- `factual`：事实图，数据来自台账；
- `illustrative`：方法论、流程、框架或常数列示意，不作真实世界数值断言。

估计、判断、预测和模拟写入 `decision.uncertainty`，不作为 nature 取值。示意图的 `selection_reason` 必须说明「示意」，图题不得承诺真实规模、份额、评分、排名等数据结论，series 名用「环节 / 节点 / 步骤」等中性名称。

**先判数据形态，再定主关系**（拿不准时按此表自上而下对照，命中即停）：

| 数据形态 | 主关系 |
|---|---|
| 每对象一个数，比大小、看规模 | 量级 |
| 名次/位次本身就是信息（对象多或名称长） | 排序 |
| 每对象相对基准（均值/目标）的正负差 | 偏离 |
| 同一指标按时间顺序的多期数值（年/季/月） | 时间变化 |
| 各部分合计构成总体，且部分 ≤5 类 | 部分与整体 |
| 两个连续指标，每对象一对值 | 相关（散点） |
| 两维类别交叉的强度矩阵（行×列×值） | 相关（热力图） |
| 看数据集中、离散、分档情况 | 分布（无图型 → 决议改表格） |
| 地理区域差异是主问题 | 空间（无图型 → 决议改表格） |
| 流程、阶段、拓扑等非定量关系 | 流向（flow/graph） |

`primary_relationship` 与图型必须匹配：

| 主关系 | 允许图型 | 无合适图型时 |
|---|---|---|
| 主关系 | 允许图型 | 无合适图型时 | 对应范例 |
|---|---|---|---|
| 偏离 | `barh` | 表格 | chart-examples §3 |
| 相关 | `scatter / heatmap` | 表格 | chart-examples §6 / §8 |
| 排序 | `bar / barh`，默认降序 | 表格 | chart-examples §2 |
| 分布 | 无直方图/箱线图 | 表格，决议说明分箱 | chart-examples §9（决议范例） |
| 时间变化 | `line / bar`（少量时期） | 表格 | chart-examples §4 |
| 部分与整体 | `pie / donut / bar` | 表格 | chart-examples §5 |
| 量级 | `bar / barh` | 表格 | chart-examples §1 |
| 空间 | 无地图类型 | 表格或文字 | chart-examples §10（决议范例） |
| 流向 | `flow / graph` | 文字 | chart-examples §7 |

选型六问（写决策卡前自问，答案落进 `claim / primary_relationship / selection_reason`）：① 本图支持哪个论点？② 读者要看哪类关系（按上上张数据形态表判）？③ 变量是类别、时间、比例还是连续值？④ 读者要精确比较还是识别总体模式？⑤ 点数和类别数是否可读（超限先归并）？⑥ 换条形/表格是否更简单？

时间变化图的横轴必须是年、季、月形态，无序类别不得连线。不得用饼图画时间变化，也不得用折线画无序类别排序。

## 4. data_refs 取数与计算

事实数值图只能引用 `data_ledger.md` 已登记 ref：

```json
"data_refs": [
  {"ledger": 3, "as": "甲公司营业收入"},
  {"ledger": 4, "as": "乙公司营业收入"}
],
"series": [{"name": "营业收入", "data": []}]
```

- `series.data` 留空数组，由机制按 `data_refs` 注入；禁止在事实图 `data` 中手写字面数字。
- 当前注入只支持**单 series**；多维对比拆成多个单系列图，不要硬塞多系列。
- 对比、格局、梯队、排名、分布类图题的 refs 数必须覆盖 categories 数，且至少两个引用。
- 图题与台账行类型必须一致：增速图取增速行，规模/数量图取规模/数量行。
- `compute` 可选：`raw` 原值（默认）、`share` 占同图引用之和的百分比、`yoy` 相邻增长率（N 个引用产生 N−1 个增速）。
- 有 `data_refs` 的图必须 `nature: "factual"`。数值型无 `data_refs` 时只能使用常数列示意并设 `illustrative`，不得把示意常数冒充真实数据。
- 同章或全书不得重复同标题 chart；确需不同视图时，标题和决策卡必须体现不同问题。

取数失败（编号未登记、数值无法解析）会被降级或阻断。无法合法取数就改用表格或定性表述，不要硬画。

## 5. 物理约束与状态编码

- 饼图/环形图最多 5 个可见扇区，长尾归并并披露阈值。
- 雷达图最多 3 个比较对象，轴数必须为 3–6。
- `bar / barh / area` 默认零基线。确需非零起点时写 `"baseline": "nonzero"` 并配 `"axis_note": "柱长轴非零起点"`；`line` 不强制零基线。
- `decision.uncertainty` 声明预测或估算时，对应 series 必须加 `"forecast": true`，渲染为虚线并标注「预测」，不得把预测当实绩。
- 缺失或不适用写「无数据 / 不适用 / 未披露」，禁止填零，禁止跨缺口连线。
- 估算与模拟必须在决策卡或图注中说明性质、依据与方法。

## 6. flow / graph 概念图

流程和关系图也使用 ` ```chart ` 块，`type` 填 `flow` 或 `graph`，不得退回其他围栏规避检查：

- 必须 `nature: "illustrative"`，不得给 `data_refs`；
- 每个 graph 节点必须自带 `x`、`y` 预设坐标；
- series 名保持中性，常数列不得与正文「领先 / 最优 / 显著差异」等差异性表述冲突；
- 仍需完整决策卡，尤其要写清 `semantic_boundary`，不得借示意图暗示真实数据结论。

## 7. 图后来源与解读

每张图/表之后必须紧跟：

```text
> 数据来源：[n]

至少两句解读，说明该图/表支撑什么判断，以及不能推出什么。
```

来源编号对应本章末「本章参考资料」条目，条目须含数据期。概念或方法框架同样要有真实来源编号，不得虚构来源。
