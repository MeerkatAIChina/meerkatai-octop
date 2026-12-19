---
name: report-delivery
description: 处理长报告的章节复测、字数续写、问题修复、诚实出口与 merge 交付；首次 report_stats、申请出口和合并前必须使用。
---

# 报告验收与交付

申请出口或合并前，必须阅读 [references/exit-and-merge.md](references/exit-and-merge.md)，使用其中的精确格式与前置条件。

## 每章验收顺序

1. 正文、图表和章末参考资料完成后调用 `report_stats`，实测本章字数并运行检查。
2. 字数低于 outline 下限时，围绕大纲要点追加新段落或新节，再复测；不得推倒重写或拼接注水。
3. 出现 `[chapter_gate]` 清单时，直接逐条 `edit_file` 修复并再次 `report_stats`，不得只解释或复述问题。
4. 修复时只改问题所在句子或表格行。若连续失配或空编辑，先按门禁消息刷新账单/重读文件，不凭旧记忆继续硬撞。
5. 字数续写最多 3 轮；仍不足且确属扩无可扩时，按参考合同申请诚实出口，不自行宣布豁免。
6. 自动审校最多改文 3 轮；到顶后该章审校维度关闭，不反复小修试图再触发。审校放行不等于真实性豁免，编辑过的段落仍会重新核验。
7. 章验收后更新 `progress.md`。禁止自报字数，只能记录 `report_stats` 的实测结果。
8. `report_stats` 判定为 clean 且当前无 findings 的章节会冻结，后续 `write_file/edit_file` 可能被拒；不要反复改写已通过章节。复测产生新 findings 后，只按新账单修复。

## 合并纪律

- 只有全部章节写完、各章门禁通过、全书实测达到目标后，才能调用 `merge_chapters`。
- merge 被拦截时，按清单逐条修复，再重新调用；不解释、不总结、不绕开。
- 禁止用 `execute`、脚本或手工拼接代替 `merge_chapters`。
- 合并后再次 `report_stats`，把工具输出原样写入 `progress.md`。
