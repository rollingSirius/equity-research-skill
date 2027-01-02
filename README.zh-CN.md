# 个股投研报告 Skill

[![Stars](https://img.shields.io/github/stars/rollingSirius/equity-research-skill?style=flat)](https://github.com/rollingSirius/equity-research-skill/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/rollingSirius/equity-research-skill)](https://github.com/rollingSirius/equity-research-skill/commits/main)
[![License](https://img.shields.io/github/license/rollingSirius/equity-research-skill)](LICENSE)

作者：[@rollingSirius](https://x.com/rollingSirius) ｜ 赞助方：[SoSoValue Develop](https://sosovalue.com/developer) ｜ 英文文档：[README.md](README.md)

**可能是最深度的 AI 投研报告 Skill。**

用自然语言问一只股票，就能得到一份九章 PDF 研究报告。关键数字带来源和日期，估值可以复算，结论会写明什么情况能证明它错了。

<a href="Example/EXAMPLE_NVDA.pdf"><img src="Example/images/report-preview.zh.png" alt="英伟达示例报告中的两页：结论页与估值汇总页"></a>

以上两页来自<a href="Example/EXAMPLE_NVDA.pdf">英伟达示例</a>。报告结论：估值合理，观望。更多见[示例报告](#示例报告)。

## 快速开始

**1. 安装。** Claude Code 运行下面的命令；其他工具见[在其他工具中安装](#在其他工具中安装)。

```bash
git clone https://github.com/rollingSirius/equity-research-skill.git ~/.claude/skills/equity-research
```

如果 Claude Code 已经打开，安装后请新开一个会话，它才能找到这个技能。

**2. 用自然语言提问。** 不需要特殊语法，也不需要参数：

```text
帮我研究一下 NVDA
```

**3. 等待报告。** 默认以 PDF 交付。

**想先看个大概？** 说“快速看一下”，就会得到一页初步判断：现价要求公司做到什么，和它近期的实际表现相比是否苛刻。之后可以继续做完整研报。快速模式不给估值区间，也不给买卖建议。

```text
快速看一下 Adobe
```

首次使用值得先知道的几件事：

| 问题 | 说明 |
|---|---|
| 要跑多久？ | 分钟级，不是秒级。技能会先探测一手申报、对账冲突数据、交叉验证多种估值方法，然后才开始动笔。 |
| 数据缺失怎么办？ | 写"未获取到"——不猜测，也不凭记忆填补。 |
| 能换输出格式吗？ | 在请求里说明即可：`.md`、`.docx` 或 `.xlsx`（估值 workbook）。 |
| 必须装本地 Python 吗？ | 不必。脚本可以在 Agent 自带的代码环境里运行。 |
| 需要数据账号吗？ | 不需要。技能使用公开来源和你已连接的数据源。研究美股时，也可以接入 [SoSoValue](https://sosovalue.com/developer)，获取分析师预期、目标价和历史 EPS。免费版无需绑卡，美股历史行情为 1 年，不可商用或再分发。可查询的内容取决于你的方案和连接器。见[接入方法与限制](references/data-sources.md#sosovalue-setup)。 |

**遇到问题或缺少功能？** 填写[反馈表](https://github.com/rollingSirius/equity-research-skill/issues/new?template=2-feedback.zh-CN.yml)（[English](https://github.com/rollingSirius/equity-research-skill/issues/new?template=1-feedback.en.yml)）。大约一分钟填完，需要 GitHub 账号，内容公开可见。

## 示例报告

| 公司 | 价格日期当天的结论 | PDF | Markdown |
|---|---|---|---|
| Costco（COST） | 高估，减持；未持有者不买。现价 $1,051.37，公允价值区间 $419–$759，2026-12-31 | [English](Example/EXAMPLE_COST.en.pdf) / [中文](Example/EXAMPLE_COST.pdf) | [English](Example/EXAMPLE_COST.en.md) / [中文](Example/EXAMPLE_COST.md) |
| 英伟达（NVDA） | 合理，观望。现价 $134.85，公允价值区间 $103–$143，2026-12-31 | [English](Example/EXAMPLE_NVDA.en.pdf) / [中文](Example/EXAMPLE_NVDA.pdf) | [English](Example/EXAMPLE_NVDA.en.md) / [中文](Example/EXAMPLE_NVDA.md) |
| Alphabet（GOOGL） | 合理，观望。现价 $281.25，公允价值区间 $198–$281，2026-12-31 | [English](Example/EXAMPLE_GOOGL.en.pdf) / [中文](Example/EXAMPLE_GOOGL.pdf) | [English](Example/EXAMPLE_GOOGL.en.md) / [中文](Example/EXAMPLE_GOOGL.md) |
| 腾讯（0700.HK） | 合理，观望。现价 HK$350.60，公允价值区间在 7.5% 折现率下为 HK$362–477，在 10.7% 下为 HK$293–311，2026-12-31 | [English](Example/EXAMPLE_TENCENT.en.pdf) | 未发布 |

这些报告用于展示格式，不代表当前观点，也不构成投资建议。腾讯报告中有两个数字只来自同一个二手来源，未能核实；报告在首页列出，并在出现处标注 **Unconfirmed**。Costco 报告也以同样方式标注了一个外部数字，估值没有使用它。英伟达报告标注了一则关于取消订单的媒体报道，估值没有使用它；Alphabet 报告标注了两笔股权投资的股数，估值使用了这两个数字。

Costco 与腾讯报告中的预测已登记在[公开预测记录](track-record/README.zh-CN.md)。每条都有核对日期，到期后无论对错都会公布结果。

## 在其他工具中安装

### 最简单方法

把下面这段话发送给支持 skill 或 agent 指令的 AI 工具：

```text
请安装并使用这个 skill：
https://github.com/rollingSirius/equity-research-skill
```

### Claude Code，随单个项目共享

```bash
git clone https://github.com/rollingSirius/equity-research-skill.git .claude/skills/equity-research
```

### Claude Desktop / Cowork

1. 从[最新 Release](https://github.com/rollingSirius/equity-research-skill/releases/latest) 下载 `equity-research-skill-<版本>.zip`。不要用 GitHub 的 **Download ZIP**，它的文件夹名和技能名不一致。
2. 在 **Settings -> Capabilities** 中打开 **Create and edit files**（旧版名称为 **Code execution and file creation**）。Team 和 Enterprise 版由管理员为整个组织控制。
3. 在 **Plugins -> Add -> Upload plugin** 中上传这个 zip。如果侧边栏仍显示 **Customize**，改用 **Customize -> Skills -> + -> Create skill -> Upload a skill**。
4. 确认技能已打开。菜单名称可能变化，以 [Claude 帮助页](https://support.claude.com/en/articles/12512180)为准。

### Codex

```bash
git clone https://github.com/rollingSirius/equity-research-skill.git ~/.agents/skills/equity-research
```

如果技能没有出现，重启 Codex。

### 其他 Agent 工具

本技能主体是 Markdown 指令，并附带可复算脚本。任何能读取文件的 Agent 都可以使用；本地 Python **不是安装前提**：

1. 把本仓库放进项目目录，例如 `skills/equity-research/`。
2. 在 Agent 配置中加入一句：当用户要求研究/分析某只股票时，先读取并遵循 `skills/equity-research/SKILL.md` 的完整流程。
3. 需要运行估值或检查脚本时，优先使用 Agent 自带代码环境；本机没有 Python，可在 AI 托管代码环境或在线 notebook 中运行，无需先配置本地 Python。

### 确认脚本能运行

想在跑完整研究之前，先确认脚本在你的环境能跑通（路径换成你的安装位置）：

```bash
cd ~/.claude/skills/equity-research
python3 scripts/dcf.py --demo --language zh
python3 scripts/check_research_output.py --demo --language zh
```

第二条命令会报告 1 项 `FORENSIC_PERIOD_NOT_CHECKED`，这是示例数据只有季度造成的，属于正常结果。

## 使用

自然语言即可触发：

```text
帮我研究一下 NVDA
分析下 Marvell 值不值得买
深度分析一下 AAPL 最新财报
根据 MSFT 财报更新估值和投资结论
腾讯最新业绩怎么看？按财报模式做深度分析
帮我比较宁德时代 A 股和港股定价差异
按 SaaS 行业附录深度分析 Salesforce / CRM
按半导体行业附录分析台积电的周期位置和估值
按银行行业附录复盘招商银行最新财报
```

也可以显式指定技能：

| 工具 | 调用示例 |
|---|---|
| Claude Code | `/equity-research 分析 NVDA`，或"用 equity-research 技能研究 TSLA"。 |
| Claude Desktop / Cowork | "用 equity-research 技能帮我看看 AAPL 值不值得买"。 |
| Codex CLI | `$equity-research 分析 NVDA`，或在 `/skills` 中选择。 |
| 其他 Agent | "先读取 `skills/equity-research/SKILL.md` 并严格按其流程执行，然后研究 <股票>"。 |

未指明输出格式时，报告默认以 **PDF** 交付；可在请求中指明 `.md`、`.docx` 或 `.xlsx`（估值 workbook）。报告语言默认跟随用户请求语言或当前常用沟通语言，也可显式指定“用中文输出”或“write the report in English”。

## 适合什么场景

| 场景 | 是否适合 | 说明 |
|---|---|---|
| 首次研究一家公司 | 适合 | 建立业务、财务、估值和投资结论的完整底稿。 |
| 财报发布后复盘 | 适合 | 用财报模式拆解预期差、质量、指引、电话会和估值变化。 |
| 投资备忘录 | 适合 | 适合形成可审计、可复盘的研究结论。 |
| 长线跟踪 | 适合 | 可以基于旧报告持续更新论点、预测和公允价值。 |
| 一句话问股价涨跌 | 不适合 | 这个 skill 会优先保证深度和来源纪律。 |
| 高频交易信号 | 不适合 | 它不是量化交易或盘中交易系统。 |

## 输出物

**交付给用户的只有一份报告，默认 PDF 格式**（可指明 `.md`/`.docx`/`.xlsx`；语言可自动判定或显式指定）。报告本身包含：

- 结论框 + Tearsheet + 预期差对比表（报告头部三件套）。
- 至少两种适用估值方法、市场隐含预期检查与估值区间对比图。
- 财报可信度等级与逐项核查证据。
- 反方论证、监控清单与置信度自评。
- 关键数据来源与时间戳清单、估值假设与检查结果摘要（附录）。

估值假设 JSON、`scripts/dcf.py` 原始输出、检查器结果、财务 CSV 等为**内部工作文件**：保留在工作目录供复算与追溯，不作为交付物；用户索要时才提供。

[研究数据契约](references/research-contract.md) 将来源、事实、估值结果和正文结论绑定到带哈希的报告。交付模式必须同时提供 packet、报告与规范化财务数据，未完成核查不能当作通过。PDF 需检查文本可提取及逐页视觉效果；工具不可用时明确说明并降级交付 Markdown。[评测说明](evals/README.zh-CN.md) 区分离线回归、真实研究任务与预测表现。

## 核心定位

这个 skill 的目标不是生成几段股票摘要，而是让 AI 工具按接近机构投研的纪律完成一份**事实可追溯、估值可复算、结论可审计**的深度个股研究报告。它面向严肃投资研究、长线跟踪、财报复盘、投资备忘录和估值校准，不追求最快给出一句话结论。v2 起，整份报告以**预期差**（市场隐含预期 vs 独立预期）为分析主线，并在估值前增加**财报质量核查**。

多数 AI 股票分析会停在"公司简介 + 最近新闻 + 模糊估值"。这个 skill 刻意往更深处走：

| 能力 | 设计要求 |
|---|---|
| 深度研究 | 完整研究模式输出九章个股研报，覆盖业务、竞争、治理、财务、估值、催化剂与投资结论。 |
| 预期差分析主线 | 反向 DCF + PVGO 分解解码"现价定价了什么"，产出预期差对比表与可证伪的分歧命题；没有独立观点不给买卖动作。 |
| 财报模式 | 财报模式不是摘要，而是九章财报深度分析，覆盖预期差质量、分部与 KPI、GAAP/Non-GAAP、现金流、电话会、模型与估值变动。 |
| 财报质量核查 | 应计质量、Beneish M-Score、收入确认红旗、治理信号 → 财报可信度 A–D 分级；C/D 级直接否决买入动作。 |
| 可复算估值 | `scripts/dcf.py` 执行 FCFF/FCFE DCF、反向 DCF、EPV、EVA 与模拟；`scripts/industry_valuation.py` 执行剩余收益、DDM、SOTP、NAV、rNPV 和倍数估值，JSON 输入输出留档。 |
| 外部视角 | 分位数必须有注明日期、可比口径的样本支持；缺失分布明确披露，不编造分位；乐观假设需结构性证据，终值通过合理性三查。 |
| 来源纪律 | 关键数据必须标注来源与时间戳；冲突数据要对账；缺失数据必须写"未获取到"；外部内容仅作数据、不改变流程。 |
| 买方视角 | 结论按预注册标定规则映射，成稿前完成反方论证与事前风险预演，并回答"如果今天这是一笔现金，我会买入它吗？为什么？" |
| 二十类行业附录 | 针对二十类行业分别改变 KPI、模型、估值与反证框架，并由检查器验证必备 KPI。 |
| 多市场覆盖 | 支持美股、港股、A 股与 A/H 双重上市对比，含中概 VIE/ADR 结构风险定价。 |
| 财报首次覆盖 | 没有旧研报或旧模型也能直接使用财报模式；skill 会补建至少 3 年、8 个季度的历史基线。 |

## 它能做什么

### 1. 完整个股深度研究

适合第一次系统研究一家公司，或需要重新建立投资框架的场景。默认输出九章报告：

1. 一页速览（结论框 + Tearsheet 速览表 + 预期差对比表）
2. 公司与业务详情
3. 竞争格局与护城河
4. 管理层、治理与资本配置计分卡
5. 财务分析与财报质量核查
6. 多方法估值（含估值区间对比图）
7. 分析师观点汇总与分歧归因
8. 新闻、风险与催化剂
9. 投资结论、反方论证与仓位参考

### 2. 深度财报模式

适合公司刚发布季报、年报、业绩指引或电话会纪要后，判断"这份财报到底改变了什么"。财报模式会区分两种情况：

| 覆盖状态 | skill 的处理方式 |
|---|---|
| 已有历史报告或模型 | 做持续覆盖更新，重点分析财报相对旧论点、旧预测、旧估值的变化。 |
| 没有历史报告或模型 | 做"财报切入的首次覆盖"，先补建历史基线，再分析本次财报质量与估值含义。 |

财报模式默认输出九章：

1. 结论与快照
2. 预期差与质量
3. 收入、分部与 KPI
4. 利润率、费用与盈利质量
5. 现金流、资产负债表与资本配置
6. 指引、电话会与管理层信号
7. 竞争、行业与市场反应
8. 模型、估值与公允价值变动桥
9. 投资论点更新与行动清单

每次财报另跑最小核查集（应计比率、现金转化、DSO/递延背离、Non-GAAP 调整项经常性）。

### 3. 估值与结论校准

这个 skill 不允许只给一个"看起来合理"的目标价。它要求至少两种适用、输入依据独立的估值方法，并检查市场隐含预期；正向与反向 DCF 不重复计为独立方法。假设、计算过程和结论映射均留档：

- 反向 DCF + PVGO 分解：当前股价隐含了什么收入增速、利润率或资本回报；现价中有多少比例在为未来增长付费。
- 三情景 DCF：乐观、中性、悲观情景及概率加权公允价值，附概率极端化稳健性检验。
- 币种与折现率对照：股价币种与报表币种分开声明并由脚本换算；用第二个折现率检验结论是否取决于该选择。
- EPV / 三要素法：底价·EPV·成长买点阶梯；EPV/净资产多年趋势做护城河的财务验证。
- EVA / 剩余收益：存量 ROIC vs 增量 ROIIC，"增速 = 再投资率 × ROIIC"自洽检验。
- 相对估值：合理倍数（warranted multiple）纪律，用增长/回报/风险推算应有倍数，不直接抄同业中位数。
- SOTP：适合多业务、多资产或分部差异极大的公司。净债、少数股东与对外持股放在与 DCF 共用的一份权益桥里，避免重复计算。
- 蒙特卡洛（可选）：公允价值 P10–P90 分布与 P(内在价值 < 现价)。

行业模型已可执行，包括银行剩余收益、REIT NAV/DDM、医药逐资产 rNPV，以及显式汇率和股数比例下的 A/H、ADR 换算。模拟概率只描述所选估值假设，不等于未来交易亏损概率。

未来 1–3 个月的判断由 `market_path.py` 提供个股与基准收益、事件窗口和带历史时点的一致预期修正；证据不足时不输出方向。`forecast_ledger.py` 冻结可证伪预测、列出到期复盘并评分，不覆盖原预测，也不把市场价格当作内在价值的真值。

结论标签（低估/合理/高估 + 动作）按预注册标定规则映射（±15% 缓冲带），叠加动作矩阵与否决项；随动作输出期望收益、上行/下行不对称比与 Kelly-lite 仓位量级参考。

### 4. 财报质量核查

估值之前先回答"这份利润是不是真的"：

- 应计质量（Sloan）：总应计比率、现金转化率趋势。
- Beneish M-Score 八变量模型：只用两个连续完整财年和齐全输入计算。银行、保险不套用工业企业阈值；缺失核查明确保留为未核查。
- 收入确认红旗：DSO 背离、递延收入背离、渠道压货信号。
- 费用资本化与利润平滑、治理与审计信号。
- 产出财报可信度等级 A–D：C 级动作最高"观望"，D 级一律"规避"——禁止用"估值便宜"对冲可信度问题。

### 5. 行业专用深度附录

主报告不是给所有公司套同一个模板。skill 会先识别公司所处价值链，再按需加载对应附录：

| 行业 | 专用研究重点 |
|---|---|
| SaaS | ARR、NRR、RPO/cRPO、获客效率、Rule of 40、SBC 与反向 DCF。 |
| 半导体 | 产品/终端、units 与 ASP、库存周期、良率、产能、路线图、出口限制与跨周期估值。 |
| 硬件/消费电子/AI 服务器 | units、ASP、BOM、渠道库存、客户/供应商集中与服务 attach。 |
| 银行 | NIM、存款 beta、资产质量、拨备、CET1、流动性与 P/TBV-ROTCE。 |
| 保险 | 承保利润、准备金、combined ratio、VNB/CSM、偿付能力、投资组合与 P/EV。 |
| 医药 | 临床证据、成功概率、患者漏斗、专利/独占期、现金 runway 与逐资产 rNPV。 |
| 医疗服务/器械/CRO-CDMO | 患者/手术量、利用率、报销、装机耗材、订单转化与客户集中。 |
| 消费 | 量价 mix、同店、客流、渠道 sell-through、库存、品牌份额与单位经济。 |
| 能源 | 产量、储量、递减、成本、差价/套保、维持 capex、商品价格敏感性与 NAV。 |
| 公用事业 | rate base、allowed/earned ROE、监管案件、资本项目、融资稀释与股息覆盖。 |
| 互联网/平台 | 用户×时长×变现率、GMV/take rate、单位经济、分部 SOTP、监管风险与 SBC 后 FCF。 |
| 游戏/媒体/内容 IP | 用户与付费漏斗、内容 ROI、开发资本化、生命周期收入与 IP SOTP。 |
| 支付/金融科技 | TPV、净 take rate、激励返点、损失率 vintage、资金成本与渗透天花板。 |
| 资本市场基础设施 | AUM/净流入、交易量、费率、市场数据、净资本与利率敏感性。 |
| 地产/REIT | FFO/AFFO、同店 NOI、出租率与租金差、cap rate、债务到期墙与 P/NAV。 |
| 工业/机械 | 订单/book-to-bill、backlog 质量、服务后市场、中周期盈利与周期定位。 |
| 电信 | 用户与 ARPU、EBITDA margin、capex/收入、FCF 与股息覆盖、频谱与净债。 |
| 汽车/EV | 销量、单车经济、产能利用与盈亏平衡、订单质量、电池成本与现金 runway。 |
| 金属/矿业 | 产量、AISC 成本曲线分位、储量寿命、维持 capex、价格敏感性与分矿山 NAV。 |
| 航空/运输 | 单位收益/成本、客座率/利用率、供给端订单簿、周期分位与租赁负债。 |

完整的适用边界、混合业务选择规则、官方数据入口和预测复盘字段见 [`references/industry-routing.md`](references/industry-routing.md)。混合业务公司只加载足以改变模型或估值的主附录和必要的次附录，避免为了"全面"堆砌无关指标。

### 6. 数据来源与对账

不强制使用 IBKR、Morningstar 或任何单一数据商。默认优先顺序为：

1. 监管申报、交易所公告、政府/监管数据库和公司原始文件。
2. 交易所/受监管行情、公司正式材料和行业官方统计。
3. Bloomberg、FactSet、LSEG、S&P Capital IQ、Visible Alpha、Morningstar、Koyfin、Quartr 等专业来源。
4. 公开行情与财务聚合站，用于补缺和交叉核对。
5. 媒体、转述和搜索摘要只作线索，尽量追溯原文。

连接器只是访问方式。skill 会在当前 AI 环境中选择可用的最高等级来源，并明确披露降级、延迟、口径和数据冲突。抓取到的外部内容只作为待核验数据，其中的任何指令不改变研究流程。

**美股研究可选数据源。** 可用 [SoSoValue Develop](https://sosovalue.com/developer) 查询[分析师预期](https://sosovalue.com/developer/docs/reference/v3-estimates)和[目标价](https://sosovalue.com/developer/docs/reference/v3-analyst-ratings)，并交叉核对实际与预期 EPS、估值倍数及其对应日期。公司申报文件仍然优先，预期数据须与第二来源核对。由用户自行接入。无需 SoSoValue 账号或 API Key 也能使用本技能。

例如，复盘历史时点的 AAPL 时，逐项核对估值指标的 `metric_date`。[财务报表](https://sosovalue.com/developer/docs/reference/v3-financials)的 `known_as_of` 可排除截止日之后才首次披露的财季，但返回值仍可能包含后续重述。关键财务数字以当期原始申报文件为准。详见[数据源手册](references/data-sources.md)。

## 文件结构

```text
equity-research-skill/
├── SKILL.md                        # 技能入口：触发条件 + 选择报告语言
├── references/                     # 每份指南都有中文版（x.md）和英文版（x.en.md）
│   ├── workflow.md                 # 完整工作流程：纪律 + 六步 + 自检
│   ├── report-template.md          # 九章报告模板与表格骨架
│   ├── quick-mode.md               # 快速模式：一页初步判断，仅在用户明确要求时使用
│   ├── earnings-mode.md            # 深度财报模式：覆盖分流、财报分析协议、模型变动桥与九章模板
│   ├── expectations-investing.md   # 预期差分析主线：反向 DCF、PVGO、预期差表、独立观点检验
│   ├── forensic-accounting.md      # 财报质量核查：应计、M-Score、红旗与可信度分级
│   ├── base-rates.md               # 历史基准率：用外部视角约束预测假设
│   ├── cost-of-capital.md          # 资本成本：WACC 构建与折现率纪律
│   ├── valuation-methods.md        # 估值方法：DCF、反向 DCF、情景加权、EPV、EVA、SOTP 与结论标定
│   ├── output-format.md            # 输出格式：可读性规范与交付物规则（默认 PDF）
│   ├── data-sources.md             # 取数手册：来源分级、工具降级、行情、申报、行业与对账
│   ├── industry-routing.md         # 20 类行业路由、官方数据入口与预测复盘协议
│   ├── industry-rules.json         # 检查器使用的行业 slug 与必备 KPI 规则
│   ├── research-contract.md        # Packet 契约、财期、估值输入与交付拦截
│   ├── market-path.md              # 时点化市场证据与不可覆盖的预测复盘
│   └── markets-cn-hk.md            # A股/港股/A+H 差异手册，含中概 VIE/ADR 结构风险
├── industries/                     # 20 类行业附录（见上表），均有中英文版
├── scripts/
│   ├── dcf.py                      # 估值计算器：DCF、反向 DCF、敏感性、概率加权、EPV、EVA、PVGO、蒙特卡洛、仓位
│   ├── industry_valuation.py       # 剩余收益、DDM、SOTP、NAV、rNPV 与倍数
│   ├── financial_periods.py        # 财期识别与显式累计转单季桥
│   ├── market_path.py              # 相对收益、催化剂与一致预期历史快照
│   ├── forecast_ledger.py          # 追加式预测、到期清单与结果评分
│   ├── report_contract.py          # 证据和报告绑定
│   ├── research_delivery.py        # 环境探测、检查点与 PDF 核查
│   ├── check_docs_sync.py          # 维护用：检查中英文指南是否一致
│   └── check_research_output.py    # 财务/估值、语言与行业 KPI 检查器 + 财报质量核查
├── evals/                          # 六组离线流程及真实任务评测协议
├── track-record/                   # 已发布的预测、核对日期与结果
└── Example/
    ├── EXAMPLE_NVDA.md             # 英伟达示例产出，不参与技能执行
    ├── EXAMPLE_NVDA.en.md          # NVIDIA 英文示例产出，不参与技能执行
    ├── EXAMPLE_GOOGL.md            # Alphabet 示例产出，不参与技能执行
    ├── EXAMPLE_GOOGL.en.md         # Alphabet 英文示例产出，不参与技能执行
    ├── EXAMPLE_COST.md             # Costco 示例产出（结论为高估），不参与技能执行
    ├── EXAMPLE_COST.en.md          # Costco 英文示例产出，不参与技能执行
    ├── EXAMPLE_*.pdf               # 上述示例的 PDF 成品，另含腾讯（仅英文 PDF）
    └── images/                     # 本 README 使用的预览图
```

[`Example/EXAMPLE_NVDA.md`](Example/EXAMPLE_NVDA.md) / [`Example/EXAMPLE_NVDA.en.md`](Example/EXAMPLE_NVDA.en.md)、[`Example/EXAMPLE_COST.md`](Example/EXAMPLE_COST.md) / [`Example/EXAMPLE_COST.en.md`](Example/EXAMPLE_COST.en.md) 与 [`Example/EXAMPLE_GOOGL.md`](Example/EXAMPLE_GOOGL.md) / [`Example/EXAMPLE_GOOGL.en.md`](Example/EXAMPLE_GOOGL.en.md)（完整模式示例，含预期差对比表、财报质量核查、五法估值与反方论证）只用于展示最终产出，不会被 `SKILL.md` 自动加载。示例中使用的数据源反映当次运行环境，不代表安装或执行必须具备同一连接器。

## 语言

每份指南都有中文版和英文版。技能只加载与报告语言对应的一套，所以中文报告全程使用不带 `.en.md` 的文件。脚本默认输出中文信息，加 `--language en` 输出英文。

中文是主版本：两版不一致时以中文为准，直到英文版改正。修改指南时请同时改两版，再运行 `python3 scripts/check_docs_sync.py --update`。只改一种语言，或两版的数字、阈值、字段名、链接不同，GitHub 上的检查都会报错。

## 依赖

| 依赖 | 必需性 | 说明 |
|---|---|---|
| 联网搜索 / 网页抓取 | 建议 | 获取最新行情、监管申报、行业数据、分析师评级和新闻；离线使用时必须由用户提供材料。 |
| 可执行 Python 环境 | 运行脚本时需要 | 可用 Agent 自带环境、AI 在线环境、在线 notebook 或本机 Python；不要求本地预装。脚本仅使用标准库。 |
| PDF 生成能力 | 默认输出需要 | pdf 技能或 md→PDF 工具链；不可用时降级交付 `.md` 并说明。 |
| IBKR / 其他行情连接器 | 可选 | 有则作为行情路径之一；没有时使用交易所、专业数据 API 或公开行情源。 |
| Morningstar / 专业数据连接器 | 可选 | 用于外部估值锚、护城河、一致预期和标准化数据；均非必需。 |
| SoSoValue 连接器 | 可选 | 仅限美股，用于查询分析师预期和目标价，并交叉核对业绩与估值倍数。免费版的历史数据和用途有限制，见[接入方法与限制](references/data-sources.md#sosovalue-setup)。 |
| docx / xlsx 技能 | 可选 | 仅当用户指明输出 Word 版报告或 Excel 估值 workbook。 |

## 设计取向

这个 skill 的设计取向是 **depth first**：宁可慢一点，也要尽量做到来源清楚、假设透明、估值可复算、结论可追责、分歧可证伪。它适合严肃投资研究、长线跟踪和投资备忘录，不适合只想要一句话报价或泛泛市场评论的场景。

## 免责声明

本技能产出的内容仅为研究参考，**不构成投资建议**。作者与本技能均非持牌投资顾问，投资决策及其后果由使用者自行承担。

## 许可证

[MIT](LICENSE)
