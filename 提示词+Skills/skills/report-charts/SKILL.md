---
name: report-charts
description: 为报告章节决策并制作合规的 Markdown 表格、Mermaid 与 chart 语义图表；首次选择图表载体、制作图表及修复图表账单前必须使用。
---

# 报告图表决策与制作

制作图表或决定不画图前，先阅读 [references/chart-contract.md](references/chart-contract.md)，遵守决策卡、chart DSL、`data_refs` 与二态合同。第一次写某类主关系的图之前，先到 [references/chart-examples.md](references/chart-examples.md) 找对应主关系的完整范例照格式写——范例是已通过检查器校验的合法 DSL，照抄结构就不会被拦。

## 先决策，不凑图

1. 是否画图先过三条停止线：**证据不足不画、口径不明自主降级、图形无增益就换表格或文字**。视觉设计不能补救证据不足。
2. 每章按内容需要选择载体，不强制配图。调用 `report_stats` 前完成计数对账：**数值表格数 ≤ chart 图数 + 有效 `chart-decision` 决议数**。
3. 该画图时用 ` ```chart ` 块并内嵌九键 `decision`；改用表格、文字或非实证框架时，在对应内容附近写 ` ```chart-decision ` 块说明理由。
4. 口径不明时不得停下来问人：自主转为表格或文字，在 `selection_reason` 记录口径假设，正文断言标 `[待核实]`，图注或来源行注明「口径待确认」。
5. `chart-decision` 会在交付前自动剥除，不得把它当正文内容，也不得用空块或重复块凑决议数。

## 每张图/表必须完成

- 来源行：`> 数据来源：[n]`，编号对应本章末「本章参考资料」条目，条目须含数据期。
- 解读段：至少 2 句，说明图/表支撑什么判断及其边界。
- 写完一节立即检查来源行与解读段，缺则当场补齐。

## 数据红线

- **每图写完必调 `validate_chart_block`（贴块模式，传整段原文含围栏行）——零错误才进正文**。规则与 report_stats 门禁同源：写时报错当场改，比等开账后修省十倍回合。
- 事实数值图只能引用已通过 `register_ref` 登记的 ref，用 `data_refs` 取数；`series.data` 留空数组，禁止手填真实数值。
- 当前 `data_refs` 注入只支持单 series；多系列比较拆成多个单系列图。
- `nature` 只有 `factual / illustrative`。有 `data_refs` 必须 `factual`；`flow/graph` 概念图必须 `illustrative` 且不得带 `data_refs`。
- 编号未登记、数值无法解析、关系与图型不匹配时不得硬画；按合同改用表格、文字或合规示意图。
- 缺失值不得填零或跨缺口连线；预测/估算必须显式声明并标 `forecast: true`。

## 常见翻车形态（收到图表账单时先对照这里）

| 账单关键词 | 翻车形态 | 正确写法 |
|---|---|---|
| 图文不符 | 示意常数列 + 图题带「规模/对比/份额」数据承诺词 | 改 `data_refs` 取数画 factual，或改图题去掉数据承诺 |
| 关系错配 | 饼图画时间变化；折线画无序类别 | 按选型表换图型（时间→line/bar，量级→bar/barh） |
| 预测未标注 | 决策卡 uncertainty 写了预测，series 没加 `forecast: true` | 预测段加 `forecast: true`（渲染虚线）；纯历史就删掉 uncertainty 声明 |
| 物理拒 | 饼/环形超 5 扇区；雷达超 3 对象或轴数不在 3–6 | 长尾归并披露阈值，或按检查器指路改 bar |
| 基线附注缺失 | `baseline: "nonzero"` 没写 `axis_note` | 补 `"axis_note": "柱长轴非零起点"`，或删声明回到默认零基线 |
| 取数不充分 | 对比类图题 refs 数少于 categories 数 | 每个对比对象登记一个 ref 再引用 |
| 示意带数据语义 | 示意图 series 名写「重要性权重/份额」 | series 名改中性（「环节」「占比示意」） |
