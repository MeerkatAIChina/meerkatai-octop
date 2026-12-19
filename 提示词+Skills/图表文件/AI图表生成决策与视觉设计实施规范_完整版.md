# AI 图表生成决策与视觉设计实施规范

版本：V1.0.0  
适用：消费品咨询报告中的竞品分析、产品机会洞察、产品定义，以及 AI 辅助图表生成与人工验收。  
配套文件：可交互 HTML 规范、`AI图表生成决策与视觉设计实施规范_设计令牌.json`。  
上位依据：《AI 生成图表的语义规范与使用标准》V1.0。

## 1 规范定位与执行顺序

本规范把“是否画图、为什么选这个图、每个部件具体怎么画、怎样验收”串成一条执行链。其目的不是让 AI 套用固定图型，而是让每次图表生成都有可追溯的决策和可复用的视觉参数。

**强制顺序：任务与证据 → 是否使用图表 → 主数据关系 → 图型与边界 → 数据处理 → 视觉参数 → 生成 → 验收。**

优先级：

1. 适用法律法规、监管准则与正式出版要求。
2. 客户品牌与项目模板中的视觉参数，但不得覆盖证据、真实性和合规规则。
3. 本文件的项目默认参数。
4. 图表库默认值必须审查，不得未经修改直接采用。

## 2 生成决策：AI 的强制入口

### 2.1 三条停止线

- **证据不足：**没有原始数据、可核验摘要或用户确认的数据时，返回 `BLOCKED_INSUFFICIENT_EVIDENCE`，列出数据缺口，不生成事实型图表。
- **口径不明：**时间、对象、单位、样本或指标定义会实质改变结论时，返回 `NEEDS_SCOPE_CONFIRMATION`，先确认。
- **图形没有增益：**只有一两个数字、需要精确查阅或完整披露时，分别改用大数字/短句或表格，不为“咨询感”强行画图。

完整停止状态为：`BLOCKED_INSUFFICIENT_EVIDENCE`、`NEEDS_SCOPE_CONFIRMATION`、`USE_TABLE`、`USE_TEXT`、`NEEDS_MANUAL_REVIEW`。其中前四项分别对应证据不足、口径待确认、改用表格和改用文字；`NEEDS_MANUAL_REVIEW` 用于必须人工判断后才能继续或交付的事项。

数据不足时可以输出待验证假设、数据需求、采集方案或明确标注“结构示意、非实证结果”的框架。模拟数据只能用于明确的版式演示，不能混入正式事实图或写回真实数据源。

### 2.2 图表决策卡

绘制前必须输出：

| 字段 | 必须回答 | 不通过时的动作 |
|---|---|---|
| 任务语境 | 报告类型、受众、页面尺寸、输出媒介 | 标出缺失项；未知事实不得自行补造 |
| 论点或问题 | 一句可检验的问题或判断，不是主题词 | 先澄清任务，不直接选图 |
| 证据充分性 | 来源、统计期、对象、样本、单位、粒度、取得方式 | 停止事实图，输出数据需求或假设 |
| 表达载体 | 图表、表格、大数字、文字、非实证框架或数据需求 | 有更简单方式时优先简单方式 |
| 主数据关系 | 九类关系中选一个主关系 | 主问题不清时不做分析拼盘 |
| 图型与理由 | 首选图型、更简单替代方案及选择理由 | 无更优理由时使用简单方案 |
| 语义边界 | 能表达什么、不能推断什么 | 降低标题强度或更换分析 |
| 数据处理 | 过滤、聚合、归一化、缺失、异常、离群、长尾、公式 | 不得静默清洗；披露实质影响 |
| 不确定性 | 实际、估算、插值、预测、模拟及限制 | 不得用视觉放大确定感 |

### 2.3 使用时机

**适合图表：**识别多期趋势和拐点；比较领先者、差距、构成、分布、异常或流向；观察二维关系、聚类和离群；通过分面揭示总体均值掩盖的分组差异。

**不适合图表：**只有一两个关键数字；逐项精确核对、多指标明细或完整披露；图形只复述正文；数据不支持标题；用高精度坐标掩盖低质量数据；只想让页面更“高级”。

### 2.4 九类关系选型

| 主关系 | 核心问题 | 首选与替代 | 语义边界 |
|---|---|---|---|
| 偏离 | 相对零点、目标或基准偏离多少 | 发散条形 / 正负标记点图 | 基准和方向明确，不隐藏目标差 |
| 相关 | 两变量如何共同变化 | 散点 / 热力或分面 | 相关不等于因果；评分不冒充实测 |
| 排序 | 谁领先、位次如何变化 | 排序条形 / 点图、坡度图 | 排序规则明确，保留必要绝对差距 |
| 分布 | 集中、离散、尾部和异常如何 | 直方图、箱线 / 点带图 | 不只报均值；披露分箱与统计定义 |
| 时间变化 | 何时升降、波动或转折 | 折线 / 少量时期时间柱图 | 真实时间间隔；缺失不连线；预测分开 |
| 部分与整体 | 总量由哪些部分构成 | 堆叠柱、百分比堆叠 / 少量饼图 | 分母明确；百分比不代表绝对规模 |
| 量级 | 各对象有多大、相差多少 | 柱形、条形 / 点图 | 长度轴从零；面积尺度明确 |
| 空间 | 地理差异是否是主问题 | 分级设色地图 / 比例符号地图 | 优先比率；使用合法合规底图 |
| 流向 | 数量如何在节点间迁移 | 桑基、瀑布 / 流程图 | 流量守恒或解释差额；连线不代表因果 |

流程、层级和职责关系可使用流程图、树图、泳道图等非定量框架，但不能伪装成有数据支撑的统计图。

### 2.5 六步选型

1. 本图支持哪个论点？
2. 读者需要看到哪一类关系？
3. 变量是类别、有序类别、连续值、时间、地理、比例还是计数？
4. 读者需要精确比较还是识别总体模式？
5. 类别、系列、点数和页面空间是否可读？
6. 能否用条形、点图、表格等更简单方式表达？

编码优先级：共同基线上的位置 → 同尺度位置 → 长度 → 方向/斜率 → 角度/面积 → 颜色深浅与色相。精确比较优先位置和长度，不让饼图、气泡、雷达或颜色承担细微差异判断。

## 3 媒介与字体参数

### 3.1 单位纪律

网页/CSS 使用 px，PPT 与 Word 使用 pt。CSS 参考换算：`1in = 96 CSS px = 72pt`，即 `1pt = 4/3 CSS px`。CSS px 是参考像素，不等于固定物理设备像素。不能把整张 PPT 的字体按导出图片宽度再次缩放；最终以投屏、打印和导出结果目检。

| 媒介 | 标准画布/图表区 | 绘图区与边距 |
|---|---|---|
| 网页桌面 | 960 × 600px | 绘图区净高至少 320px；外边距 24px |
| PPT 16:9 | 页面 13.333 × 7.5in；单主图区约 11.5 × 5.2in | 标题、推论、来源之外保留连续绘图区 |
| Word A4 | 正文图宽 16cm；基准高 10cm | 图题、图注和来源随图编排 |

这些是项目默认起点，不覆盖客户模板、出版方要求或实际数据密度。

### 3.2 字体与字号

字体栈：`Arial, Microsoft YaHei, PingFang SC, Noto Sans CJK SC, sans-serif`。同一报告固定实际使用组合；关键数字启用等宽数字。只用 400、500、600、700 四档字重，刻度和正文不用细字重。

| 部件 | 网页：px/行高/字重 | PPT：pt/行高/字重 | Word：pt/行高/字重 | 颜色 |
|---|---|---|---|---|
| 行动标题/图题 | **20/30/600** | **22/29/600** | **11/17/600** | `#172B3A` |
| 副标题/口径说明 | 14/22/400 | 12/18/400 | 9/14/400 | `#4B5563` |
| X/Y 轴标题 | 13/20/500 | 11/16/500 | 9/14/500 | `#4B5563` |
| 轴刻度 | 12/18/400 | 10.5/15/400 | 8.5/13/400 | `#596579` |
| 数据标签 | 13/18/500 | 11/15/500 | 9/13/500 | `#263442` |
| 图例 | 13/20/400 | 11/16/400 | 9/14/400 | `#4B5563` |
| 重点注释 | 13/20/500 | 11/16/500 | 9/14/500 | `#263442` |
| 图注 | 12/18/400 | 9/14/400 | 8/12/400 | `#596579` |
| 来源行 | 12/18/400 | 9/14/400 | 8/12/400 | `#596579` |
| 关键大数字 | 40/48/600 | 32/40/600 | 24/30/600 | `#172B3A` |

**最小字号：**网页刻度、标签、来源不低于 12px；PPT 刻度和数据标签不低于 10pt，来源不低于 9pt；Word 在 16cm 基准图宽下不低于 8pt。缩小画布时不能无限缩字。

行动标题和副标题均最多 2 行。超出时优先提炼判断、把口径移至副标题或图注，不通过压窄字距或继续缩字解决。学术、财报按适用出版和披露要求覆盖标题形式。

## 4 图表结构与逐部件规范

### 4.1 标准结构

**行动标题 + 副标题/口径 + 主图 + 直接标注 + 证据与推论 + 来源与注释。**

- 行动标题写结论；学术、财报、政府汇报分别采用描述式、合规式、客观结果式标题。
- 副标题写统计期、对象、地域、样本或核心口径；关键单位和限制不能仅放在提示框。
- 主图只承担一个主关系和一个主结论；无阴影、3D、无功能渐变。
- 直接标注系列名和关键值；标异常、拐点和预测起点，非关键数据不必全部标值。
- 证据与推论分开：样本、基准、公式和误差属于证据；行动含义属于解释。
- 来源依次保留机构、资料名、发布日期或统计期、表号页码或链接、访问日期、本报告计算说明。

### 4.2 间距与线宽

| 参数 | 网页 px | PPT pt | Word pt |
|---|---:|---:|---:|
| 副标题到绘图区 | 20 | 12 | 8 |
| 轴标题到刻度 | 12 | 8 | 6 |
| 刻度文字到轴线 | 8 | 5 | 4 |
| 数据标签离图形 | 8 | 5 | 4 |
| 图例组内间距 | 16 | 12 | 8 |
| 来源上方间距 | 16 | 10 | 8 |
| 并列小图间距 | 32 | 20 | 12 |
| 轴线/网格线 | 1/1 | 0.75/0.75 | 0.75/0.5 |
| 实际数据线/强调线 | 2/2.5 | 1.5/2 | 1.25/1.5 |
| 目标线/连接线 | 1.5/1 | 1/0.75 | 0.75/0.5 |

轴线使用 `#7A8699`，非必要网格使用 `#DCE2E8`。目标使用虚线，瀑布连接使用细线；粗细不能成为唯一状态编码。

### 4.3 X/Y 轴、刻度与标签

- 轴标题写“指标 / 单位”，如“销售额 / 万元”“渗透率 / %”；金额注明币种。统一图题已清楚给出单位时不重复堆叠。
- 桌面网页数值刻度以 4–6 个为目标，类别/时间刻度以 5–8 个为目标；使用易读间隔，不制造无意义精度。
- 默认 0°；长类别先换行或改水平条形。确需旋转仅用 -30° 或 -45°，不竖排 90°；关键类别不得用省略号隐藏。
- 柱图通常保留水平主网格，条形图保留必要垂直主网格；不设密集次网格。
- 柱形和条形长度轴从零开始。折线可非零起点，但不得夸大斜率，必要时标“纵轴非零起点”。

### 4.4 图例、标注与碰撞处理

| 场景 | 默认动作 | 禁止 |
|---|---|---|
| 单系列 | 删除多余图例，由标题、轴标题和直接标注说明 | 重复标题与图例 |
| 2–4 系列 | 优先线端、柱组或点附近直接标名；空间不足再用单行图例 | 让读者在图例与数据间反复往返 |
| 标签过密 | 保留端点、极值、拐点和异常；其他值可留表格 | 为全标值而相互遮挡 |
| 注释超空间 | 缩短表达、移至图注或用引导线 | 覆盖数据、截断或低于最小字号 |
| 网页提示框 | 只补充额外信息 | 关键口径、类别、来源仅在 hover 可见 |

碰撞处理顺序：减少非关键标值 → 调整位置 → 换行/移动图例 → 增加绘图区 → 更换图型。不得先隐藏关键差异或缩小全部文字。

### 4.5 数字、预测、目标与缺失

- 同类值小数位一致；比较和合计使用未修约值计算。增长 5% 不等于提高 5 个百分点。
- 实际为实线；预测为同色系 `6px + 4px` 虚线并直接标“预测”；目标使用 `#B54708` 短虚线并标“目标”。预测注明方法、假设和区间。
- 实测为零写 0；未采集、不适用、未披露写“无数据/不适用/未披露”，使用灰色断线或纹理，不自动填零。
- 估算、插值、模拟须在标题区或副标题、图注、来源中明示性质和方法。

## 5 色彩与视觉编码

### 5.1 对比度底线

网页普通文字与背景至少 **4.5:1**，大文字至少 **3:1**，理解图形所必需的视觉元素与相邻色至少 **3:1**，依据 WCAG 2.2 AA。网格线若不承载必要信息可以更浅；数据点、关键线、柱形边界和状态标记不能以“辅助”为由变淡。

### 5.2 文字与坐标色

| 角色 | 色值 | 白底对比度 | 用途 |
|---|---|---:|---|
| 标题/关键大数字 | `#172B3A` | 14.55:1 | 行动标题、关键数字 |
| 数据标签/注释 | `#263442` | 12.71:1 | 标值、重点解释 |
| 副标题/轴标题/图例 | `#4B5563` | 7.56:1 | 二级文字 |
| 刻度/图注/来源 | `#596579` | 5.90:1 | 最小辅助文字 |
| 轴线/必要次要图形 | `#7A8699` | 3.69:1 | 不用于小字 |
| 非必要主网格 | `#DCE2E8` | 1.31:1 | 不承担关键编码 |

### 5.3 分类色板

| 顺序 | 色值 | 白底对比度 | 用途 |
|---|---|---:|---|
| 01 | `#155EEF` | 5.41:1 | 主系列、当前对象 |
| 02 | `#0072B2` | 5.19:1 | 第二系列 |
| 03 | `#00866A` | 4.55:1 | 第三系列 |
| 04 | `#B54708` | 5.43:1 | 第四系列、目标 |
| 05 | `#8A4B9E` | 5.86:1 | 第五系列 |
| 06 | `#667085` | 4.97:1 | 中性系列 |

默认最多先用 6 个分类色；更多类别优先分面、直接标注、形状或减少非关键系列。同一对象跨页同色。该色板采用 Okabe-Ito 的蓝、蓝绿、橙、紫红等思路，并对白底可读性作项目调整，不能称为原始 Okabe-Ito 色值。

**单重点比较：**当前对象用 `#155EEF`，其他必要对象用 `#7A8699`，重点注释与主系列同色。多系列折线辅以线型和圆/方/三角/菱形；散点辅以形状；相邻色块保留 1–2px 白缝或直接标名。不能假设任意两色之间都达到 3:1。

### 5.4 连续与发散色阶

连续蓝色阶：`#EFF4FF → #D1E0FF → #B2CCFF → #84ADFF → #528BFF → #2970FF → #175CD3 → #1849A9`。用于热力图、比率地图等有序数值；色阶图例带指标、单位、端点和必要刻度。

发散色阶：`#B42318 → #D92D20 → #F97066 → #FDA29B → #F7F9FC → #A6DCD0 → #66C2AC → #33A186 → #00866A → #006B55`。中点对应零点、目标或有业务意义的基准；两端同时标 `+/−` 或“高于/低于”，不能只靠红绿。

| 语义 | 色值 | 必须搭配 |
|---|---|---|
| 正向/增加 | `#067647` | `+`、向上方向或“增加”文字 |
| 风险/减少 | `#B42318` | `−`、向下方向或“风险”文字 |
| 预警/目标 | `#B54708` | “预警”或“目标”文字、虚线 |
| 缺失 | `#E4E7EC` + `#7A8699` | “无数据”、断线或稀疏纹理 |
| 中国证券涨跌 | 涨 `#B42318`；跌 `#067647` | 涨/跌、正负号或箭头 |

色块上的文字按实际背景选择深色或白色，逐个达到至少 4.5:1。非金融经营分析不机械套用证券涨跌色。

## 6 图型实施参数

| 图型 | 核心参数 | 标注与处理 | 停止或换图条件 |
|---|---|---|---|
| 柱形/条形 | 网页柱宽 `min(32px, 类别带×0.60)`，最小 8px；组内间距 4px；圆角 0。PPT 最大 24pt、最小 6pt；Word 最大 18pt、最小 5pt | 长度轴从零；排名默认降序；标签距柱端网页 8px、PPT 5pt、Word 4pt | 低于最小柱宽或类别遮挡时减少类别、分面或换图 |
| 折线 | 网页 2/重点 2.5px；PPT 1.5/2pt；Word 1.25/1.5pt。点半径网页 3px、重点 4px；关闭平滑 | ≤20 时点可显示点，更多只标关键点和末端；预测虚线；缺失断线 | 无序类别不连线；重要拐点不省略；系列过多改分面 |
| 散点/气泡 | 点半径 3px、不透明度 0.8；密集点 0.35；气泡直径 6–32px，面积映射数值 | 对象、轴单位、样本明确；重叠时密度、抽样或分面并披露 | 不从外观生成显著性或因果；微小气泡差异换图 |
| 饼/环形 | 最多 5 个可见扇区；12 点起、顺时针、默认降序；环内径 60%；无爆炸和 3D | 外部直接标类别与值/占比；合计 100%；长尾披露 | 精细比较、多时点、类别过多时改条形/堆叠 |
| 直方图/箱线 | 直方图缝网页 1px、PPT 0.75pt、Word 0.5pt；频数轴从零；分箱公开 | 显示偏态、双峰和长尾；解释箱线统计定义 | 不只给均值；小样本叠加原始点或换点带图 |
| 热力图 | 单元格间 1px 白缝；只用连续/发散色阶；色阶图例带单位 | 关键格标值；文字按背景逐个达到 4.5:1；缺失灰底纹理 | 不用彩虹/Jet；文字放不下时减色块、分面或改表 |
| 瀑布 | 网页柱宽 `min(36px, 类别带×0.60)`；连接线 1px `#7A8699`；总量 `#051C2C` | 增加 `#067647`、减少 `#B42318`，同时标正负号和方向 | 无法闭合或有未解释差额时停止，不塞入“其他”凑平 |
| 雷达 | 最多 3 个对象、3–6 轴；网页线宽 2px、填充不透明度 0.08；轴顺序和尺度固定 | 统一量纲并解释归一化；必要时标原始值 | 精确比较或对象过多改点图、条形或分面 |
| 桑基 | 网页节点宽 12px、垂直间距 8px、流带不透明度 0.45 | 流量守恒或解释差额；合并长尾披露 | 不用最小流宽夸大极小流量；无法辨认时归并或改表 |
| 矩阵 | 象限线 1px、4/4px 虚线、`#7A8699`；点参数同散点 | 两轴、评分、样本和分界点依据公开；标明主观判断 | 任意选轴或阈值时停止；不冒充实测散点 |

## 7 示例库：ECharts 配置与渲染结果

前几章给出了原则和参数，本章把参数落成可运行的示例。每个示例包含三部分：决策要点（对应第 00 章决策卡和第 04 章图型参数）、ECharts 配置（可直接复制）、渲染要点。本文件内嵌 Apache ECharts 5.5.1（Apache-2.0 许可），页面中的图全部由所显示的同一份配置真实渲染，离线打开也可复现；复制配置到你的项目即可得到同样的图。

全部数据为模拟数据，仅用于演示参数和版式，不构成业务结论。示例按网页媒介（px）参数编写；PPT 和 Word 交付时按第 01 章参数换算并优先导出可编辑对象。配置中的颜色、字号、线宽取自本规范设计令牌；客户品牌色可替换系列色，但不得覆盖证据和可读性规则。

| 主数据关系 | 对应示例 |
|---|---|
| 量级 | 7.1 柱形图 |
| 排序 | 7.2 水平条形图 |
| 偏离 | 7.3 发散条形图 |
| 时间变化 | 7.4 折线图（实际/预测/目标） |
| 部分与整体 | 7.5 环形图；7.6 百分比堆叠柱 |
| 相关 | 7.7 散点图；7.8 热力图 |
| 分布 | 7.9 直方图；7.10 箱线图 |
| 流向 | 7.11 桑基图；7.12 瀑布图 |
| 空间 | 7.15 结构示意（不提供 mock 地图） |
| 受限图型补充 | 7.13 雷达图；7.14 咨询矩阵 |

### 7.1 量级｜柱形图

**决策要点：**决策要点：主关系＝量级。规则落地——长度轴从 0 开始（min: 0）；单系列不设图例，柱端直接标值；柱宽用 barMaxWidth: 32 对应网页默认上限；网格 #DCE2E8 仅作辅助，轴线 #7A8699。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "线上渠道贡献了主要新增用户",
    "subtext": "模拟数据｜2025 年新增用户｜单位：万人",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 24,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "category",
    "data": [
      "短视频",
      "电商平台",
      "私域社群",
      "品牌搜索"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 80,
    "interval": 20,
    "name": "新增用户（万人）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "type": "bar",
      "data": [
        68,
        22,
        16,
        10
      ],
      "barMaxWidth": 32,
      "itemStyle": {
        "color": "#155EEF"
      },
      "label": {
        "show": true,
        "position": "top",
        "fontSize": 13,
        "fontWeight": 500,
        "color": "#263442"
      }
    }
  ]
}
```

**渲染要点：**渲染要点：四根柱长与 68/22/16/10 严格成正比，顶端数值直读，读者不需要查图例。模拟数据，不构成业务结论。

### 7.2 排序｜水平条形图

**决策要点：**决策要点：主关系＝排序。规则落地——默认降序（inverse 让第一名在顶部）；长类别名优先水平条形；长度轴从 0 开始；单重点比较：结论涉及的前两名用主色 #155EEF，其余用中性 #7A8699。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "A、B 两品牌合计占约五成货架份额",
    "subtext": "模拟数据｜2025 年品类货架份额｜单位：%",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 72,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "value",
    "min": 0,
    "max": 35,
    "interval": 10,
    "name": "份额（%）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "yAxis": {
    "type": "category",
    "data": [
      "品牌A",
      "品牌B",
      "品牌C",
      "品牌D",
      "品牌E"
    ],
    "inverse": true,
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "series": [
    {
      "type": "bar",
      "barMaxWidth": 24,
      "data": [
        {
          "value": 28.5,
          "itemStyle": {
            "color": "#155EEF"
          }
        },
        {
          "value": 21.0,
          "itemStyle": {
            "color": "#155EEF"
          }
        },
        {
          "value": 14.5,
          "itemStyle": {
            "color": "#7A8699"
          }
        },
        {
          "value": 9.0,
          "itemStyle": {
            "color": "#7A8699"
          }
        },
        {
          "value": 6.5,
          "itemStyle": {
            "color": "#7A8699"
          }
        }
      ],
      "label": {
        "show": true,
        "position": "right",
        "formatter": "{c}%",
        "fontSize": 13,
        "fontWeight": 500,
        "color": "#263442"
      }
    }
  ]
}
```

**渲染要点：**渲染要点：品牌 A、B 高亮并直读份额，其余品牌作灰色背景参考，『两家合计约五成』的结论一眼成立。模拟数据，不构成业务结论。

### 7.3 偏离｜发散条形图

**决策要点：**决策要点：主关系＝偏离。规则落地——零基准线显式画出；增加用 #067647、未达标用 #B42318；每个标签带 +/− 号，方向不单靠颜色传递；标签放在条形远端外侧。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "直营与电商达标，经销商与社群未达标",
    "subtext": "模拟数据｜2025 年销量完成度相对目标｜单位：百分点（pp）",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 88,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "value",
    "min": -4,
    "max": 4,
    "interval": 2,
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "yAxis": {
    "type": "category",
    "data": [
      "社群团购",
      "经销商",
      "电商平台",
      "直营门店"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "series": [
    {
      "type": "bar",
      "barMaxWidth": 24,
      "data": [
        {
          "value": -2.6,
          "itemStyle": {
            "color": "#B42318"
          },
          "label": {
            "position": "left",
            "formatter": "−2.6 pp"
          }
        },
        {
          "value": -0.8,
          "itemStyle": {
            "color": "#B42318"
          },
          "label": {
            "position": "left",
            "formatter": "−0.8 pp"
          }
        },
        {
          "value": 1.1,
          "itemStyle": {
            "color": "#067647"
          },
          "label": {
            "position": "right",
            "formatter": "+1.1 pp"
          }
        },
        {
          "value": 3.2,
          "itemStyle": {
            "color": "#067647"
          },
          "label": {
            "position": "right",
            "formatter": "+3.2 pp"
          }
        }
      ],
      "label": {
        "show": true,
        "fontSize": 13,
        "fontWeight": 500,
        "color": "#263442"
      },
      "markLine": {
        "symbol": "none",
        "silent": true,
        "lineStyle": {
          "color": "#7A8699",
          "type": "solid",
          "width": 1
        },
        "label": {
          "show": false
        },
        "data": [
          {
            "xAxis": 0
          }
        ]
      }
    }
  ]
}
```

**渲染要点：**渲染要点：四条条形围绕零线左右展开，达标方向和差值幅度直接可读。模拟数据，不构成业务结论。

### 7.4 时间变化｜折线图（实际/预测/目标）

**决策要点：**决策要点：主关系＝时间变化。规则落地——实际实线、预测同色虚线并直接标注；目标线用 #B54708 短虚线并标『目标』；预测区间加浅色底；关闭平滑；副标题写明预测方法与局限。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "新品第 5 周达成目标，预测第 8 周达 80",
    "subtext": "模拟数据｜上市后周销量指数｜预测为线性外推示意，未含置信区间",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "legend": {
    "top": 20,
    "right": 24,
    "data": [
      "实际",
      "预测"
    ],
    "itemWidth": 18,
    "textStyle": {
      "fontSize": 13,
      "color": "#4B5563"
    }
  },
  "grid": {
    "left": 24,
    "right": 104,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "category",
    "boundaryGap": false,
    "data": [
      "W1",
      "W2",
      "W3",
      "W4",
      "W5",
      "W6",
      "W7",
      "W8"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 90,
    "interval": 30,
    "name": "销量指数",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "name": "实际",
      "type": "line",
      "data": [
        15,
        22,
        31,
        40,
        {
          "value": 50,
          "label": {
            "show": true,
            "position": "top",
            "formatter": "实际 50",
            "fontSize": 13,
            "fontWeight": 500,
            "color": "#263442"
          }
        },
        null,
        null,
        null
      ],
      "lineStyle": {
        "color": "#155EEF",
        "width": 2
      },
      "itemStyle": {
        "color": "#155EEF"
      },
      "symbol": "circle",
      "symbolSize": 6,
      "markLine": {
        "symbol": "none",
        "silent": true,
        "lineStyle": {
          "color": "#B54708",
          "type": "dashed",
          "width": 1.5
        },
        "label": {
          "show": true,
          "position": "end",
          "formatter": "目标 50",
          "fontSize": 13,
          "fontWeight": 500,
          "color": "#B54708"
        },
        "data": [
          {
            "yAxis": 50
          }
        ]
      },
      "markArea": {
        "silent": true,
        "itemStyle": {
          "color": "#EFF4FF"
        },
        "label": {
          "show": true,
          "position": "insideTop",
          "fontSize": 12,
          "color": "#596579",
          "formatter": "预测区间"
        },
        "data": [
          [
            {
              "xAxis": "W5"
            },
            {
              "xAxis": "W8"
            }
          ]
        ]
      }
    },
    {
      "name": "预测",
      "type": "line",
      "data": [
        null,
        null,
        null,
        null,
        50,
        58,
        68,
        {
          "value": 80,
          "label": {
            "show": true,
            "position": "top",
            "formatter": "预测 80",
            "fontSize": 13,
            "fontWeight": 500,
            "color": "#263442"
          }
        }
      ],
      "lineStyle": {
        "color": "#155EEF",
        "width": 2,
        "type": "dashed"
      },
      "itemStyle": {
        "color": "#155EEF"
      },
      "symbol": "circle",
      "symbolSize": 6
    }
  ]
}
```

**渲染要点：**渲染要点：蓝色实线在 W5 交接虚线，橙色目标线在 50，浅蓝区域为预测区间；即使打印成黑白，线型和文字仍能区分三种状态。模拟数据，不构成业务结论。

### 7.5 部分与整体｜环形图

**决策要点：**决策要点：主关系＝部分与整体。规则落地——最多 5 个可见扇区（内部默认值，非行业强制标准）；12 点起、顺时针降序；相邻扇区 2px 白缝；外部直接标注『类别 + 占比』，不设图例；长尾归并在副标题披露。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "面部护理贡献超四成销售额",
    "subtext": "模拟数据｜2025 年品类销售构成｜占比不足 5% 的长尾品类已归并为『其他』",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "series": [
    {
      "type": "pie",
      "radius": [
        "52%",
        "78%"
      ],
      "center": [
        "50%",
        "58%"
      ],
      "percentPrecision": 0,
      "data": [
        {
          "name": "面部护理",
          "value": 42,
          "itemStyle": {
            "color": "#155EEF"
          }
        },
        {
          "name": "身体护理",
          "value": 23,
          "itemStyle": {
            "color": "#0072B2"
          }
        },
        {
          "name": "头发护理",
          "value": 18,
          "itemStyle": {
            "color": "#00866A"
          }
        },
        {
          "name": "彩妆",
          "value": 12,
          "itemStyle": {
            "color": "#B54708"
          }
        },
        {
          "name": "其他",
          "value": 5,
          "itemStyle": {
            "color": "#667085"
          }
        }
      ],
      "label": {
        "fontSize": 13,
        "fontWeight": 500,
        "color": "#263442",
        "formatter": "{b} {d}%"
      },
      "labelLine": {
        "length": 16,
        "length2": 12,
        "lineStyle": {
          "color": "#7A8699"
        }
      },
      "itemStyle": {
        "borderColor": "#FFFFFF",
        "borderWidth": 2
      }
    }
  ]
}
```

**渲染要点：**渲染要点：五个扇区顺时针从大到小，外部标签直读占比；若读者需要精确比较各份大小，按规范应改用条形图。模拟数据，不构成业务结论。

### 7.6 部分与整体｜百分比堆叠柱

**决策要点：**决策要点：主关系＝部分与整体。规则落地——分母明确（各季度合计 100%）；三系列按分类色板顺序取色；柱内白字标签仅在段宽足够时保留，最小段不标值（碰撞处理先减非关键标值）；需要同时看绝对规模时改用普通堆叠柱。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "电商与私域份额连续三个季度抬升",
    "subtext": "模拟数据｜分渠道销售占比｜每季度合计 100%",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "legend": {
    "top": 20,
    "right": 24,
    "textStyle": {
      "fontSize": 13,
      "color": "#4B5563"
    }
  },
  "grid": {
    "left": 24,
    "right": 24,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "category",
    "data": [
      "Q1",
      "Q2",
      "Q3"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 100,
    "interval": 25,
    "name": "占比（%）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "name": "线下门店",
      "type": "bar",
      "stack": "share",
      "barMaxWidth": 40,
      "data": [
        62,
        55,
        48
      ],
      "itemStyle": {
        "color": "#155EEF"
      },
      "label": {
        "show": true,
        "position": "inside",
        "formatter": "{c}%",
        "fontSize": 12,
        "color": "#FFFFFF"
      }
    },
    {
      "name": "电商平台",
      "type": "bar",
      "stack": "share",
      "barMaxWidth": 40,
      "data": [
        25,
        30,
        34
      ],
      "itemStyle": {
        "color": "#0072B2"
      },
      "label": {
        "show": true,
        "position": "inside",
        "formatter": "{c}%",
        "fontSize": 12,
        "color": "#FFFFFF"
      }
    },
    {
      "name": "私域渠道",
      "type": "bar",
      "stack": "share",
      "barMaxWidth": 40,
      "data": [
        {
          "value": 13,
          "label": {
            "show": false
          }
        },
        15,
        18
      ],
      "itemStyle": {
        "color": "#00866A"
      },
      "label": {
        "show": true,
        "position": "inside",
        "formatter": "{c}%",
        "fontSize": 12,
        "color": "#FFFFFF"
      }
    }
  ]
}
```

**渲染要点：**渲染要点：三根 100% 柱，电商段逐季变宽、线下段收窄，趋势与图例直接对应。模拟数据，不构成业务结论。

### 7.7 相关｜散点图

**决策要点：**决策要点：主关系＝相关。规则落地——点径统一、不透明度 0.8；只直接标注三个代表对象，其余点不标值；副标题明确『相关不等于因果』并给出样本量；不得从点云外观生成显著性结论。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "单价越高，周销量总体越低",
    "subtext": "模拟数据｜n = 12 个 SKU｜相关不等于因果",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 56,
    "top": 100,
    "bottom": 48,
    "containLabel": true
  },
  "xAxis": {
    "type": "value",
    "min": 10,
    "max": 90,
    "interval": 20,
    "name": "单价（元）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 900,
    "interval": 300,
    "name": "周销量（件）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563",
      "align": "left"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "type": "scatter",
      "symbolSize": 14,
      "itemStyle": {
        "color": "#155EEF",
        "opacity": 0.8
      },
      "data": [
        [
          19,
          820
        ],
        {
          "value": [
            25,
            640
          ],
          "label": {
            "show": true,
            "position": "top",
            "formatter": "入门款"
          }
        },
        [
          29,
          580
        ],
        [
          35,
          520
        ],
        [
          39,
          470
        ],
        {
          "value": [
            45,
            430
          ],
          "label": {
            "show": true,
            "position": "top",
            "formatter": "主力款"
          }
        },
        [
          52,
          380
        ],
        [
          58,
          330
        ],
        [
          65,
          290
        ],
        [
          72,
          240
        ],
        [
          79,
          180
        ],
        {
          "value": [
            86,
            120
          ],
          "label": {
            "show": true,
            "position": "left",
            "formatter": "旗舰款"
          }
        }
      ],
      "label": {
        "fontSize": 12,
        "fontWeight": 500,
        "color": "#263442"
      }
    }
  ]
}
```

**渲染要点：**渲染要点：12 个点自左上向右下散布，负相关方向清晰；三个代表 SKU 直接命名，其余保持安静。模拟数据，不构成业务结论。

### 7.8 相关｜热力图

**决策要点：**决策要点：主关系＝相关（辅助读取分布）。规则落地——只用连续蓝色阶，不用彩虹/Jet；单元格 1px 白缝；关键格直接标值，深色格自动换白字保证 4.5:1；色阶图例带端点和单位；缺失不填零。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "短视频渠道在年轻群体中渗透率最高",
    "subtext": "模拟数据｜渗透率 = 渠道月活 ÷ 该年龄段样本｜n = 2,400（模拟）",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 24,
    "top": 100,
    "bottom": 96,
    "containLabel": true
  },
  "xAxis": {
    "type": "category",
    "data": [
      "短视频",
      "电商平台",
      "私域社群"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "yAxis": {
    "type": "category",
    "data": [
      "45 岁以上",
      "35–44 岁",
      "25–34 岁",
      "18–24 岁"
    ],
    "axisLine": {
      "show": false
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "visualMap": {
    "type": "continuous",
    "min": 0,
    "max": 80,
    "calculable": false,
    "orient": "horizontal",
    "left": "center",
    "bottom": 8,
    "text": [
      "高 80%",
      "0%"
    ],
    "textStyle": {
      "fontSize": 12,
      "color": "#596579"
    },
    "inRange": {
      "color": [
        "#EFF4FF",
        "#B2CCFF",
        "#528BFF",
        "#175CD3"
      ]
    }
  },
  "series": [
    {
      "type": "heatmap",
      "data": [
        {
          "value": [
            0,
            3,
            72
          ],
          "label": {
            "color": "#FFFFFF"
          }
        },
        {
          "value": [
            0,
            2,
            61
          ],
          "label": {
            "color": "#FFFFFF"
          }
        },
        {
          "value": [
            0,
            1,
            44
          ],
          "label": {
            "color": "#FFFFFF"
          }
        },
        {
          "value": [
            0,
            0,
            18
          ]
        },
        {
          "value": [
            1,
            3,
            58
          ],
          "label": {
            "color": "#FFFFFF"
          }
        },
        {
          "value": [
            1,
            2,
            55
          ],
          "label": {
            "color": "#FFFFFF"
          }
        },
        {
          "value": [
            1,
            1,
            47
          ],
          "label": {
            "color": "#FFFFFF"
          }
        },
        {
          "value": [
            1,
            0,
            33
          ]
        },
        {
          "value": [
            2,
            3,
            31
          ]
        },
        {
          "value": [
            2,
            2,
            26
          ]
        },
        {
          "value": [
            2,
            1,
            19
          ]
        },
        {
          "value": [
            2,
            0,
            9
          ]
        }
      ],
      "label": {
        "show": true,
        "fontSize": 12,
        "color": "#263442",
        "formatter": "{c}"
      },
      "itemStyle": {
        "borderColor": "#FFFFFF",
        "borderWidth": 1
      }
    }
  ]
}
```

**渲染要点：**渲染要点：左上（短视频 × 18–24 岁）最深为 72%，右下（私域 × 45 岁以上）最浅为 9%，年轻群体偏好一眼可读。模拟数据，不构成业务结论。

### 7.9 分布｜直方图

**决策要点：**决策要点：主关系＝分布。规则落地——分箱宽度在副标题披露；频数轴从 0 开始；柱间 1px 白边表达连续分箱；只报频数分布，不拿均值替代；小样本可按规范叠加原始点。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "近三分之二用户在 20–40 天内复购",
    "subtext": "模拟数据｜复购周期分箱宽度 10 天｜n = 100",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 24,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "category",
    "data": [
      "0–10",
      "10–20",
      "20–30",
      "30–40",
      "40–50",
      "50–60"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 40,
    "interval": 10,
    "name": "用户数（人）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "type": "bar",
      "data": [
        4,
        12,
        28,
        35,
        16,
        5
      ],
      "barCategoryGap": "0%",
      "itemStyle": {
        "color": "#155EEF",
        "borderColor": "#FFFFFF",
        "borderWidth": 1
      },
      "label": {
        "show": true,
        "position": "top",
        "fontSize": 13,
        "fontWeight": 500,
        "color": "#263442"
      }
    }
  ]
}
```

**渲染要点：**渲染要点：单峰右偏分布，峰值在 30–40 天；20–40 天合计 63 人，支持『近三分之二』的标题。模拟数据，不构成业务结论。

### 7.10 分布｜箱线图

**决策要点：**决策要点：主关系＝分布。规则落地——副标题解释箱体与须线定义（四分位距 + 1.5×IQR）；不只用均值概括；箱体填充用最浅色 #EFF4FF、边界用主色，与网格区分；数据项格式为 [最小值, Q1, 中位数, Q3, 最大值]。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "三城客单价中位数接近，离散度差异明显",
    "subtext": "模拟数据｜箱 = 四分位距，须线 = 1.5×IQR 内的极值｜每组 n = 60",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 24,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "category",
    "data": [
      "城市A",
      "城市B",
      "城市C"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 140,
    "interval": 35,
    "name": "客单价（元）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "type": "boxplot",
      "data": [
        [
          38,
          52,
          65,
          82,
          120
        ],
        [
          30,
          45,
          58,
          74,
          105
        ],
        [
          25,
          40,
          52,
          68,
          95
        ]
      ],
      "itemStyle": {
        "color": "#EFF4FF",
        "borderColor": "#155EEF",
        "borderWidth": 1.5
      }
    }
  ]
}
```

**渲染要点：**渲染要点：三个箱体中位数接近（65/58/52 元），但城市 A 的箱体和须线跨度明显更大，离散度差异是本图重点。模拟数据，不构成业务结论。

### 7.11 流向｜桑基图

**决策要点：**决策要点：主关系＝流向。规则落地——流量守恒：每个节点流出之和等于流入（曝光 1000 = 点击 320 + 未点击 680）；流带不透明度 0.45；节点宽 12px、间距 8px；节点直接标『名称: 数值』；分支长尾已并入明确节点。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "曝光到成交的整体转化率为 4.5%",
    "subtext": "模拟数据｜每千次曝光的旅程｜各节点流量守恒",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "series": [
    {
      "type": "sankey",
      "left": 24,
      "top": 100,
      "right": 150,
      "bottom": 24,
      "nodeWidth": 12,
      "nodeGap": 8,
      "data": [
        {
          "name": "曝光",
          "label": {
            "position": "left"
          }
        },
        {
          "name": "点击"
        },
        {
          "name": "未点击"
        },
        {
          "name": "加购"
        },
        {
          "name": "仅浏览"
        },
        {
          "name": "成交"
        },
        {
          "name": "未成交"
        }
      ],
      "links": [
        {
          "source": "曝光",
          "target": "点击",
          "value": 320
        },
        {
          "source": "曝光",
          "target": "未点击",
          "value": 680
        },
        {
          "source": "点击",
          "target": "加购",
          "value": 120
        },
        {
          "source": "点击",
          "target": "仅浏览",
          "value": 200
        },
        {
          "source": "加购",
          "target": "成交",
          "value": 45
        },
        {
          "source": "加购",
          "target": "未成交",
          "value": 75
        }
      ],
      "itemStyle": {
        "color": "#155EEF"
      },
      "lineStyle": {
        "color": "source",
        "opacity": 0.45
      },
      "label": {
        "fontSize": 13,
        "color": "#263442",
        "formatter": "{b}: {c}"
      }
    }
  ]
}
```

**渲染要点：**渲染要点：曝光 1000 经点击 320、加购 120，最终成交 45，整体转化率 4.5%，各级损失清晰可见。模拟数据，不构成业务结论。

### 7.12 流向｜瀑布图

**决策要点：**决策要点：主关系＝流向。规则落地——期初/期末总量 #051C2C，增加 #067647、减少 #B42318，同时用 +/− 号标注方向；分项必须核对闭合（−18 + 22 − 14 = −10）；ECharts 无原生连接线，需要时按规范用细线补充，本示例省略。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "降本与费用相抵后毛利下降 10 点",
    "subtext": "模拟数据｜毛利桥（指数点）",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 24,
    "top": 100,
    "bottom": 40,
    "containLabel": true
  },
  "xAxis": {
    "type": "category",
    "data": [
      "期初毛利",
      "价格投入",
      "原料降本",
      "渠道费用",
      "期末毛利"
    ],
    "axisLine": {
      "lineStyle": {
        "color": "#7A8699"
      }
    },
    "axisTick": {
      "show": false
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 120,
    "interval": 30,
    "name": "毛利（指数点）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "name": "占位",
      "type": "bar",
      "stack": "wf",
      "barMaxWidth": 36,
      "data": [
        0,
        82,
        82,
        90,
        0
      ],
      "itemStyle": {
        "color": "transparent"
      },
      "silent": true
    },
    {
      "name": "毛利",
      "type": "bar",
      "stack": "wf",
      "barMaxWidth": 36,
      "data": [
        {
          "value": 100,
          "itemStyle": {
            "color": "#051C2C"
          },
          "label": {
            "formatter": "100"
          }
        },
        {
          "value": 18,
          "itemStyle": {
            "color": "#B42318"
          },
          "label": {
            "formatter": "−18"
          }
        },
        {
          "value": 22,
          "itemStyle": {
            "color": "#067647"
          },
          "label": {
            "formatter": "+22"
          }
        },
        {
          "value": 14,
          "itemStyle": {
            "color": "#B42318"
          },
          "label": {
            "formatter": "−14"
          }
        },
        {
          "value": 90,
          "itemStyle": {
            "color": "#051C2C"
          },
          "label": {
            "formatter": "90"
          }
        }
      ],
      "label": {
        "show": true,
        "position": "top",
        "fontSize": 13,
        "fontWeight": 500,
        "color": "#263442"
      }
    }
  ]
}
```

**渲染要点：**渲染要点：中间三根悬浮柱表示增减，首尾深色总量柱从零起，『降本被价格和费用吃掉』的桥式结构一目了然。模拟数据，不构成业务结论。

### 7.13 受限图型｜雷达图

**决策要点：**决策要点：主关系＝量级（多属性轮廓概览）。规则落地——雷达是受限图型：最多 3 个对象、3–6 轴；线宽 2、填充不透明度 0.08；轴顺序和尺度固定；归一化口径与主观性质在副标题披露；需要精确比较时按规范改条形或分面。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "A 产品功效领先，B 产品香型占优",
    "subtext": "模拟数据｜专家评分归一化到 0–100｜主观评分，非实测",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "legend": {
    "top": 20,
    "right": 24,
    "data": [
      "产品A",
      "产品B"
    ],
    "textStyle": {
      "fontSize": 13,
      "color": "#4B5563"
    }
  },
  "radar": {
    "center": [
      "50%",
      "58%"
    ],
    "radius": "62%",
    "indicator": [
      {
        "name": "功效",
        "max": 100
      },
      {
        "name": "质地",
        "max": 100
      },
      {
        "name": "香型",
        "max": 100
      },
      {
        "name": "包装",
        "max": 100
      },
      {
        "name": "价格力",
        "max": 100
      }
    ],
    "splitNumber": 4,
    "axisName": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    },
    "splitArea": {
      "show": false
    },
    "axisLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "type": "radar",
      "symbolSize": 4,
      "data": [
        {
          "name": "产品A",
          "value": [
            88,
            76,
            60,
            70,
            65
          ],
          "lineStyle": {
            "color": "#155EEF",
            "width": 2
          },
          "itemStyle": {
            "color": "#155EEF"
          },
          "areaStyle": {
            "color": "#155EEF",
            "opacity": 0.08
          }
        },
        {
          "name": "产品B",
          "value": [
            72,
            80,
            85,
            60,
            55
          ],
          "lineStyle": {
            "color": "#0072B2",
            "width": 2
          },
          "itemStyle": {
            "color": "#0072B2"
          },
          "areaStyle": {
            "color": "#0072B2",
            "opacity": 0.08
          }
        }
      ]
    }
  ]
}
```

**渲染要点：**渲染要点：两个五边形叠放，A 在功效轴外凸、B 在香型轴外凸，轮廓差异可读；但两轴间面积大小不可比较。模拟数据，不构成业务结论。

### 7.14 受限图型｜咨询矩阵

**决策要点：**决策要点：主关系＝相关（辅助排序筛选）。规则落地——象限分界线 1px 短虚线 #7A8699；两轴定义、评分规则和 5 分分界在副标题全部公开；明确标注主观判断，不冒充实测统计散点；点标签直接命名。

```json
{
  "animation": false,
  "backgroundColor": "#FFFFFF",
  "textStyle": {
    "fontFamily": "Arial, \"Microsoft YaHei\", \"PingFang SC\", \"Noto Sans CJK SC\", sans-serif"
  },
  "title": {
    "text": "高吸引力且高竞争力的品牌有两个",
    "subtext": "模拟数据｜两轴为评审共识评分（1–10 分），5 分为分界｜主观判断，非实测统计",
    "left": 24,
    "top": 16,
    "textStyle": {
      "fontSize": 20,
      "fontWeight": 600,
      "color": "#172B3A"
    },
    "subtextStyle": {
      "fontSize": 12,
      "color": "#596579"
    }
  },
  "grid": {
    "left": 24,
    "right": 40,
    "top": 100,
    "bottom": 48,
    "containLabel": true
  },
  "xAxis": {
    "type": "value",
    "min": 0,
    "max": 10,
    "interval": 2,
    "name": "市场吸引力（分）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "yAxis": {
    "type": "value",
    "min": 0,
    "max": 10,
    "interval": 2,
    "name": "自身竞争力（分）",
    "nameTextStyle": {
      "fontSize": 13,
      "fontWeight": 500,
      "color": "#4B5563",
      "align": "left"
    },
    "axisLabel": {
      "fontSize": 12,
      "color": "#596579"
    },
    "splitLine": {
      "lineStyle": {
        "color": "#DCE2E8"
      }
    }
  },
  "series": [
    {
      "type": "scatter",
      "symbolSize": 18,
      "itemStyle": {
        "color": "#155EEF",
        "opacity": 0.85
      },
      "label": {
        "show": true,
        "position": "right",
        "fontSize": 12,
        "fontWeight": 500,
        "color": "#263442",
        "formatter": "{b}"
      },
      "data": [
        {
          "value": [
            7.8,
            6.5
          ],
          "name": "品牌A"
        },
        {
          "value": [
            6.9,
            7.8
          ],
          "name": "品牌B"
        },
        {
          "value": [
            8.5,
            3.2
          ],
          "name": "品牌C"
        },
        {
          "value": [
            4.1,
            8.2
          ],
          "name": "品牌D"
        },
        {
          "value": [
            3.5,
            4.0
          ],
          "name": "品牌E"
        },
        {
          "value": [
            6.2,
            4.6
          ],
          "name": "品牌F"
        },
        {
          "value": [
            2.8,
            6.1
          ],
          "name": "品牌G"
        },
        {
          "value": [
            5.2,
            2.8
          ],
          "name": "品牌H"
        }
      ],
      "markLine": {
        "symbol": "none",
        "silent": true,
        "label": {
          "show": false
        },
        "lineStyle": {
          "color": "#7A8699",
          "type": "dashed",
          "width": 1
        },
        "data": [
          {
            "yAxis": 5
          },
          {
            "xAxis": 5
          }
        ]
      }
    }
  ]
}
```

**渲染要点：**渲染要点：虚线十字分出四象限，右上象限的两个点即标题所指品牌，其余象限形成对照。模拟数据，不构成业务结论。

### 7.15 空间｜结构示意（不提供 mock 地图）

**决策要点：**决策要点：主关系＝空间。规则落地——优先比率而非绝对量；只用连续/发散色阶；色阶图例带端点和单位；必须使用合法合规底图与真实区域数据。九类关系中唯一不提供 mock 代码示例的类别。

本类不提供 mock 配置，渲染示意（瓦片图）见 HTML 版。

**渲染要点：**渲染要点：瓦片图只演示『区域比较 + 连续蓝色阶』的语义：华东最深、西北最浅，深色格白字、浅色格深字，图例带分档区间。

**为什么没有 mock 地图：**编造地理边界或区域数值会违反第 00 章证据门禁——mock 地图看起来像真实统计，实际是不可核验的装饰。规范要求空间类必须使用合法合规底图和真实区域数据，因此本库不提供 mock 地图示例，只用下方瓦片图演示「区域比较 + 连续色阶」的语义。

**ECharts 真实实现路径：**真实项目的 ECharts 实现路径：准备合规 GeoJSON 后调用 echarts.registerMap('regionName', geoJSON)，再用 series-map 配合 visualMap 连续色阶；具体投影、配色和标注参数依赖所选底图与数据粒度，按第 05 章导出规则在真实项目中验收。

**复用规则：**复用规则：优先复制本章配置后只改数据和文案，不改动坐标轴基线、色板顺序和标注结构；确需调整时按第 03、04 章规则逐项核对。所有配置已关闭动画（animation: false），与打印、截图和正式交付的静态要求一致。

## 8 响应式与导出

### 8.1 响应式

| 模式 | 容器宽度 | 默认调整 |
|---|---|---|
| 桌面标准 | ≥960px | 24px 外边距；20px 标题；绘图区净高 ≥320px；数值刻度 4–6 个 |
| 紧凑 | 640–959px | 20px 外边距；18px 标题；绘图区净高 ≥300px；减少非关键标值 |
| 窄屏 | <640px | 16px 外边距；18px 标题；绘图区净高 ≥280px；刻度 3–5 个；优先直接标注 |

所有模式刻度、图注和来源不低于 12px，正文和关键数据标签同样遵守对应网页最小字号，不隐藏关键类别、单位、来源、异常和预测说明。精确比较需要空间时保留至少 640px 的可横向滚动图表，不压缩全部文字。

### 8.2 导出

- 网页：首选 SVG，基准 `viewBox="0 0 960 600"`；位图兜底 1920 × 1200px；提供替代文本或相邻正文解释。
- PPT：首选原生可编辑对象、SVG 或 EMF；整页位图兜底至少 1920 × 1080px；检查字体替换、透明度、裁切和投屏可读性。
- Word/印刷：16cm 宽图的位图基准 1920 × 1200px，约 300dpi；优先矢量，不放大低分辨率图片冒充高清。
- 共同检查：文字、点、线、柱、图例、图注和来源完整，无截断、重叠、模糊、异常透明度和色彩偏移。

### 8.3 多图密度

一页优先一个主图、一个主结论。一个章节超过 5 个并列小图时触发结论聚焦复核，不机械删除第 6 张。多图同指标优先同轴范围、同基线、同排序、同对象色；不共享尺度时明确提示。优先删除装饰、密集网格、重复图例和非关键标值，不先缩小文字。

## 9 AI 执行协议

```text
你是图表分析与生成助手。必须依次执行，不得跳过生成决策直接套图。

【输入】
报告类型与受众：[咨询/学术/财报/政府汇报；读者]
本章/本页论点：[一句可检验的问题或判断]
输出媒介：[Web 960×600px / PPT 16:9 / Word 16cm 宽；实际尺寸]
原始数据：[数据或可访问文件]
指标口径与来源：[定义、机构、资料名、日期、链接]
已知限制：[缺失、估算、预测、误差、样本偏差]
品牌/模板约束：[如有]

第一步：输出“图表决策卡”
1. 判断证据是否支持论点。无原始数据、可核验摘要或用户确认的数据时，返回 BLOCKED_INSUFFICIENT_EVIDENCE，列出数据缺口，不生成事实图。
2. 判断表达载体：图表、表格、大数字、文字、非实证框架或数据需求。只有一两个数字或需要逐项核对时，不强行画图；改用表格返回 USE_TABLE，改用文字返回 USE_TEXT。
3. 指定一个主数据关系：偏离、相关、排序、分布、时间变化、部分与整体、量级、空间或流向。
4. 给出首选图型和一个更简单的替代方案，说明选择理由、可读性和语义边界。
5. 列出过滤、聚合、归一化、缺失、异常、离群、长尾和分组处理；不得为美观删除关键差异或相反证据。
6. 区分实际、估算、插值、预测、目标和模拟；相关不得写成因果。

第二步：应用实施参数
1. 先读取对应媒介的字体、字号、颜色、线宽、间距和图型参数，不采用未经检查的图表库默认样式。
2. 网页普通文字对比度 ≥4.5:1，大文字 ≥3:1；必要图形与相邻色 ≥3:1。
3. 网页默认：行动标题 20px/600/#172B3A；副标题 14px/#4B5563；轴标题 13px/500；刻度 12px/#596579；数据标签 13px/500；来源 12px。
4. PPT 默认：行动标题 22pt；副标题 12pt；轴标题 11pt；刻度 10.5pt；数据标签 11pt；来源 9pt。
5. Word 默认：图题 11pt；副标题 9pt；轴标题 9pt；刻度 8.5pt；数据标签 9pt；来源 8pt。
6. 柱长轴从零；预测用虚线并标预测；缺失不填零；饼图最多 5 个可见扇区；系列优先直接标注。
7. 先处理碰撞：减少非关键标值、调整位置、换行、增加空间、换图；不得缩到最小字号以下或遮挡数据。

第三步：输出与自检
按顺序输出：
A. 决策卡（含首选/替代图型、选择理由和语义边界）
B. 数据处理记录与最终图表数据
C. 标题、轴、单位、标注、图注和来源
D. 可编辑图表或完整配置
E. 自检结果：证据、图型、基线、字体、颜色、遮挡、状态、导出
无法核验的项目标 NEEDS_MANUAL_REVIEW。AI 自检不得替代业务、统计、法律或披露复核。
```

模型不得因客户品牌色忽略可读性，不得因空间不足删除来源或样本限制，不得把“用户要求画图”解释为可以补造数据。

## 10 验收与退回

### 10.1 一票退回

1. 数据、来源、样本、统计结果、显著性或误差区间存在编造。
2. 未先完成图表决策卡就生成事实图，或证据不足仍输出事实外观。
3. 图型与主数据关系不匹配，图表不能支持标题，或实际数据反驳标题。
4. 柱长、面积、角度、双轴、时间间隔、排序或截断造成实质误导。
5. 预测、估算、插值或模拟被当成实际值；相关被写成因果。
6. 为美观或结论需要删除重大异常、分组差异、相反证据或不确定性。
7. 关键文字或数据被遮挡、截断；来源、单位、期间、对象或必要口径缺失。
8. 关键结论仅靠颜色表达，灰度或常见色觉缺陷下不可读。

### 10.2 视觉检查

- 字体和字号符合对应媒介；来源、刻度和标签不低于最小值。
- 网页普通文字、必要图形分别达到适用对比度。
- 柱图基线与尺度正确；时间间隔、排序和缺失处理正确。
- 图例、标签、注释和来源无遮挡；关键状态有颜色之外的第二编码。
- 同一对象、指标和语义在跨页图表中的颜色、线型和名称一致。
- 最终导出无字体替换、截断、模糊、非预期缩放和透明度异常。

业务结论、重大数据取舍、统计方法、预测假设、财务披露、地图、知识产权和对外发布必须由相应责任人复核。AI 自检不等于业务批准。

## 11 参考依据与配置

- [Financial Times — Visual Vocabulary](https://www.ft.com/vocabulary)；[可访问实现](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary)。
- [W3C WCAG 2.2 — Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)。
- [W3C WCAG 2.2 — Understanding SC 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)。
- [W3C CSS Values and Units — Absolute Lengths](https://www.w3.org/TR/css-values-4/#absolute-lengths) 与 [Reference Pixel](https://www.w3.org/TR/css-values-4/#reference-pixel)。
- [Okabe-Ito 色觉友好色板公开说明](https://jiga.github.io/color-palette/)。
- 上位标准：`AI生成图表的语义规范与使用标准_完整版.md`。
- 完整参数：`AI图表生成决策与视觉设计实施规范_设计令牌.json`。

本规范的字体、画布、柱宽、间距、导出尺寸等属于项目默认值，不是适用于所有客户、设备、期刊和报告的行业统一标准。修改默认值时须同步更新 HTML 与 JSON，并重新验证示例和导出结果。
