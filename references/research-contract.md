# 研究数据契约与交付检查

完整研究和财报报告成稿前读取。结构化文件留在本地工作目录，不随 PDF 自动交付。历史示例维持原样；它们不是本契约的验收样例。

## 1. 工作目录与恢复

每次覆盖使用独立目录，以新 `report_id` 区分版本。最小文件集为 `packet.json`、`financials.csv`、`report.template.md`、`report.md`，以及需要的原文、估值配置、`forecasts.jsonl` 和 PDF。

```bash
python scripts/research_delivery.py doctor
python scripts/research_delivery.py checkpoint --root work/ACME --stage collected --files work/ACME/packet.json work/ACME/financials.csv
python scripts/research_delivery.py status --root work/ACME
```

检查点只证明列入其中的文件哈希没变，不证明内容正确。把每阶段全部输入与输出都列入；输入变化后重做下游阶段。目录中私有数据不能提交到公共 Skill 仓库。

## 2. packet.json

`schema_version: 1`。单个文件包含以下对象，避免多文件之间的 ID 漂移。完整可执行示例由 `evals/run_golden.py --output <不存在的临时目录>` 生成；**其中数字和来源定位明确为合成测试输入，不能当作真实披露引用**。

| 对象 | 必需字段 / 纪律 |
|---|---|
| manifest | report_id, ticker, listing, industry, language(zh/en), currency, unit, fiscal_year_end, accounting_basis, shares_basis, mode(full/earnings), coverage(initiation/update), price, price_currency, shares, price_timestamp, data_cutoff, published_at；可选 secondary_industries（多业务集团的次附录 slug，最多三个，其 KPI 一并检查）；可选 market_cap，用 price_currency 计，需等于 price×shares。currency 是报表币种；price_currency 与它不同时，另需 fx_to_reporting（每 1 单位股价币种折合多少报表币种）, fx_timestamp（7 天内）, fx_source_id。所有时间戳含时区。 |
| sources[] | id, url, locator（文件/页/表）, published_at, retrieved_at；来源发布日期不能晚于数据截止时间；可选 name 是正文链接显示的名称，缺省时显示 id。 |
| facts[] | id, metric, value（有限 JSON 数字）, period, unit, basis, source_id；对应财务 CSV 的金额事实必须增加 financial_column，以同财期核对数值、单位、口径和来源。不能用缺失值、估计值冒充事实。 |
| claims[] | id, text, fact_ids[], rationale, invalidation；每个核心论点关联事实，论证与原始数据分开。 |
| decision | credibility(A/B/C/D), action(buy/hold/wait/reduce/avoid), intrinsic_value, market_direction(up/neutral/down/unavailable), claim_ids[], upside_invalidation, downside_invalidation。C 禁止 buy；D 必须 avoid；buy 须对应低估或显著低估的标签，A/H 逐个市场核对。 |
| valuations[] | method, inputs, per_share, fact_ids[], independence_rationale；至少两个不同且适用的方法，脚本复算结果，输入 currency/unit/shares 与 manifest 一致。 |
| value_range（可选） | low, high, rationale；缺省使用各方法每股值的最小/最大值；自定区间须与这一跨度有重叠。value_range 用报表币种。intrinsic_value 使用 significantly undervalued / undervalued / fairly valued / overvalued / significantly overvalued，由该区间与换算后的现价按标定规则核对；正文每一处内在价值判断都须与它一致。 |
| market_implied | variable, value, rationale, source_id；解释从现价反推了什么。非 DCF 行业可反推 P/TBV、成功率、cap rate 等，不强制反向 DCF。该推导仍须人工核对。 |
| checks[] | id, status, reason；id 至少含 accruals, cash_conversion, m_score, receivables, governance, coverage。status 只能 verified/not_checked/not_applicable；verified 需 source_ids，not_checked 需 impact。 |
| market_path | 按 `market-path.md` 的输入对象；缺数据必须显式 unavailable，不能伪造概率。 |
| forecasts[] | 按 `market-path.md` 的冻结预测对象；每次发布至少登记一个可验证预测。 |
| report_sha256 | 最终 Markdown 字节的 SHA-256；编辑后重算并重新检查。 |

`verified` 表示完成特定核查，不代表没有风险。银行/保险的工业企业应计与 M-Score 标记 `not_applicable`，在 reason 和来源中写清信用成本、准备金、资本及监管指标的替代检查。不要把工具没有运行写成“不适用”。任一必需检查 `not_checked` 时不允许 buy，交付检查返回未完成状态。

银行/保险另需 `industry_risks` 检查项且 status=verified，提供替代核查的原文来源；普通行业不能以金融业豁免绕过应计检查。

持续覆盖还需 `manifest.previous_packet`（相对路径）、`previous_packet_sha256`、`changes[]`（field/before/after/reason）、`reviews[]`。复盘到期预测后追加新报告，旧文件和预测原值不得覆盖。研究登记不会自动执行定时任务；用户下次调用或授权的外部调度器运行 `due`。

A/H 对比设置 `manifest.cross_listing_comparison: true`，增加 `listings[]`：symbol, currency, price, fx_to_reporting, underlying_shares_per_security, price_timestamp, fx_timestamp, source_id, action, action_reason。FX 定义为每一单位本币折合多少报告币；ADR 比例是每份凭证代表多少底层股。价格/FX 超过 7 天不通过。两地估值和动作分别披露，不把两地全部股数各算一次公司总市值。

正文用 `{{listings}}` 生成换算表与溢价。该表明确使用 valuations 的第一个方法作为共同估值锚；选择及理由应在正文说明，不暗中把某一市场的本币价格当作底层股价值。

## 3. 财务 CSV

期间格式：`FY2025`/`2025`、`2025Q1`、`2025H1`、`2025YTD2`（上半年累计）、`2025TTM4`。必须带财年，不能只写 Q1/Q2。

每行保留 `period,currency,unit,accounting_basis,period_end,available_at,source_url`；`available_at` 是该行数据在当时公开可得的时点。`period_end` 是实际财务期末，不用日历年假定替代非自然财年。选择一个明确的重述版本后再检查，不混用 restated 与原始数字；可选 `vintage` 记录统一数据快照。

公司自定义的自由现金流另有扣减时（如内容付款、租赁付款），增加 `fcf_other_deductions`（金额合计）与 `fcf_definition`（定义原文或概述）。检查器按 `cfo − capex − 其他扣减` 勾稽，不符仍报 P1。若公司定义另有加项（如政府补助、资产出售款），CSV 的 `fcf` 仍填 `cfo − capex`，公司口径只在正文列示并写明差额。租赁付款已从 FCF 扣除时，净债不再计入租赁负债。

数值列沿用检查器：revenue, gross_profit, net_income, cfo, capex, fcf, shares, eps, total_assets, receivables, ppe, current_assets, depreciation, sga, total_liabilities 等。统一数值单位，期末资产不能和期间平均股数混淆；禁止带金额单位的模糊字符串。

同比按同频率、同财期上一年匹配；季度环比按前一季度匹配。重复、乱序、缺期单独提示，不用行号替代时间。完整首次覆盖要求 5 个财年及 8 个季度；财报首次覆盖要求 3 个财年及 8 个季度。只披露半年报和年报的公司（常见于港股）在 manifest 写 `interim_frequency: "half-year"`，用 4 个半年度（`2025H1`、`2025H2`；下半年由全年减上半年得出）代替 8 个季度。新上市公司不足时写 `coverage_exception: {reason, impact}`，动作不能 buy；其他未核查项仍须披露，不能宣称已完成全部质量检查。

累计数转单季，只对明确指定的可加总流量做差分：

```bash
python scripts/financial_periods.py --input cashflow-ytd.csv --flows cfo,capex --output cashflow-quarter.csv --bridge normalization-bridge.json
```

转换保留逐项输入和来源期间，拒绝缺失前期累计值。不要差分 EPS、比率、资产负债表、平均股数。M-Score 只使用连续完整年度，季度/半年/YTD/TTM 不自动代入年度阈值；季度红旗由报告单列同比核查。

## 4. 估值输入

给出 `price` 就必须同时声明 `currency`（报表、现金流和估值区间的币种）和 `price_currency`（股价币种）；两者不同须给 `fx_to_reporting`。脚本统一换算并同时输出两种币种的每股值，缺声明直接报错。`epv`/`pvgo` 内的 price 只能省略或与顶层相同，`pvgo.earnings_ps` 用报表币种。ADR 的 price 先按比例折成每股底层股。

**权益桥 `equity_bridge`**（FCFF 的 DCF、SOTP、NAV 和 enterprise 口径倍数通用，替代手工 net_debt）：

```json
{"net_debt": 13.7, "minority_interest": 86.4,
 "stakes": [{"id": "listed", "value": 505.4, "haircut": 0.3, "haircut_reason": "...", "income_excluded": true}]}
```

net_debt 不含任何持股；value 为未折价金额，币种不同时加 fx_to_reporting。`income_excluded` 必须在确认持股收益已从现金流和利润中剔除后写 true。给出后不得再填 net_debt/excess_cash，EPV 与 EVA 自动沿用；EPV 须为 NOPAT 口径。`asset_series` 各行净债填同口径净扣减（净债 + 少数股东 − 折后持股），否则多年趋势与当期比率口径不一。packet 同时含 FCFF 的 DCF 与 SOTP/NAV 时两者必须带完全相同的 equity_bridge（无持股则 stakes 为空数组），否则不通过；任一方法使用权益桥时，enterprise 口径倍数也须带同一份。FCFE、DDM、剩余收益和 equity 口径倍数（如 P/E）不接受权益桥。脚本不能核实 income_excluded 是否属实，审阅时须对照利润表。

可选 `rate_check: {alternative, basis, risk_free}` 用对照折现率重算概率加权值，用法见 `cost-of-capital.md` 第 2 节。

DCF 必须显式写 `cash_flow_type: FCFF|FCFE`。FCFF 用 `wacc`、减净债；FCFE 用 `cost_of_equity`，不得再扣净债。price/shares 正数、概率在 [0,1] 且合计 1、数组非空且长度一致、终值现金流为正、折现率大于终值增长率；不合法输入直接报错。

`annual_dilution` 采用保守的“期末股数统一分母”近似，覆盖显性期和衰减期，衰减结束后股数固定；负值（净回购）按当前股数计算，因为 FCF 未扣除回购现金，再缩减股数会重复计算价值；它不是逐期融资发行定价模型。报告需说明该约定，并避免既把 SBC 全额计为现金成本又重复扣全部股数稀释。反向 DCF 当前仅支持 FCFF，始终按当前股数、不含稀释计算；情景含稀释时脚本会提示，报告须披露两者口径不同。隐含稳态首年为 t=N+1，CAGR 同样采用 N+1 年。

```bash
python scripts/dcf.py --config assumptions.json --language zh --json
python scripts/industry_valuation.py --config industry-model.json
```

行业计算器所有输出均为权益及每股价值：

| method | inputs（除通用 shares/currency/unit） |
|---|---|
| residual_income | book_equity, cost_of_equity, net_income[], dividends[]；按期初账面权益计算剩余收益，并遵守 clean surplus。terminal 默认 type=zero_residual；growing_residual 需 next_residual_income/growth。 |
| ddm | dividends[]（总额，非每股）, cost_of_equity, terminal_g。 |
| sotp / nav | components[]：id,value,basis(enterprise/equity),ownership,fx_to_reporting；enterprise 项必须有 net_debt。另列 unallocated_cash/unallocated_debt/corporate_cost_pv，不能重复计入分部债务。组件可用 metric_name/metric/multiple（单值或 [低,高]）代替 value，输出含 per_share_low/high，可选 group_metric 核对分部合计。给出 equity_bridge 时组件均为并表业务的 enterprise 值，不写 net_debt。NAV 输入应为有证据支持的资产价值；不自动估计 cap rate。 |
| rnpv | assets[]：id,discount_rate,success_probability,success_cashflows[],development_costs[],cost_probabilities[]；逐年成本按到达阶段的概率计算，不全部乘最终成功率。无永续终值，显式建模专利到期/资产寿命；另列 cash/debt/corporate_cost_pv。 |
| multiple | metric_name,metric,multiple,basis(enterprise/equity)；enterprise 需 net_debt 或 equity_bridge。适用于 P/TBV、P/EV、P/AFFO、EV/EBITDA 等，倍数合理性与来源由研究者论证。 |

公开公式依据：[Damodaran 现金流与折现率口径](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/val.html)、[CFA 剩余收益估值](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/residual-income-valuation)。SOTP/NAV 是权益桥接计算器，不代替资产定价；rNPV 不替代临床成功概率研究。

## 5. 绑定报告与交付

报告沿用九章，二级标题编号 `## 1. ...` 至 `## 9. ...` 或中文一至九。不要保留空表；缺失项写原因与影响。

正文中的关键数字用 `{{fact:fact-id}}`，估值结果用 `{{valuation:method}}`，第一章动作行用 `{{decision}}`。绑定后得到事实数值/单位/来源链接及统一动作。packet 中每条 fact 都必须在正文绑定一次；DCF 的 per_share 取 `dcf.py --json` 输出的 `weighted_per_share`。修改后重新绑定前，先删除旧的 report.md。核心 claims.text 写入对应章节。

```bash
python scripts/report_contract.py --packet packet.json --template report.template.md --output report.md
# 将命令输出的 report_sha256 写回 packet.json，然后执行：
python scripts/check_research_output.py --report report.md --financials financials.csv --packet packet.json --industry saas --language zh --delivery
```

`--delivery` 不要求单独 assumptions 文件，packet 中的每种估值都会复算，DCF 的情景概率、证据强度、折现率和永续 g 也一并检查；单独调试仍可用 `--assumptions`。P0/P1/P2 阻止完整交付，P3 提供状态。URL 存在、哈希匹配和公式可复算都不证明事实真实或论证合理，仍须逐项阅读原文及反方审核，尤其核查人工 market_implied 和 not_applicable 理由。

财务红旗本身不是报告生成错误。B/C/D 报告可增加 `risk_responses[]: {code, interpretation, action_impact}`，在正文逐字披露解释及动作影响后，把已处理的经济风险提示保留为 P3（仍显示原严重性）；只适用于应计/现金转换/应收/递延/M-Score 风险代码。B 级最多处理两类轻度红旗，高应计只能出现一次；M-Score 越限须评 C 或 D。错数、缺数据、零分母、口径错误和前视偏差不能用此机制豁免。

PDF 使用宿主可用工具生成后：

```bash
python scripts/research_delivery.py check-pdf --pdf report.pdf --packet packet.json --render-dir pages
```

可选 PyMuPDF (`pip install pymupdf`) 检查可提取文本、替代字形、越界文字和关键结论，渲染全部页面。逐页查看字体、表格与重叠后保存 `visual-review.json`：pdf_sha256, pages_reviewed(全部1-based页号), fonts_readable, tables_readable, no_overlap。再次加 `--visual-review visual-review.json` 检查，未实看不得填 true。PDF 自动检查不承诺发现所有视觉缺陷。

PDF 工具缺失则明确降级交付 Markdown，使用当前宿主的附件/绝对路径链接；不能因为没有 `present_files` 而阻塞。只交付报告，内部证据、检查日志和预测登记保留本地。
