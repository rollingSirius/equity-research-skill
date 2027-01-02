# 1–3 个月市场路径与预测复盘

在估值完成后、写结论前读取。方向是基于证据的条件式判断，和长期内在价值分开；不是自动交易信号。

## 市场输入与计算

`market_path.py --input market.json` 输出 JSON，也可把相同对象放入 packet.market_path。

**先查能否得出方向，再收集行情**：先找未来 90 天有来源的催化剂，以及两个不同日期的同口径一致预期快照。缺任何一项，方向只能是无法判断，不必再整理全套日线；写明缺什么，只取解释财报或事件反应所需的价格。

顶层：as_of（含时区）、ticker、benchmark、currency、adjustment（split_adjusted/total_return）。prices[] 每行 timestamp, close, benchmark_close, volume；顶层 price_source。至少 21 个同交易日对齐的收盘观测，可计算20交易日收益、超额收益；61个观测可计算60交易日。股息总回报和只拆股复权不能混用；跨市场先对齐交易日与币种。currency 是股价币种；一致预期按报表币种给出时（如港股价格 HKD、EPS 为 CNY），另填 consensus_currency。

events[]：id,name,date,announced_at,status(confirmed/tentative),source_url,market_expectation,upside_trigger,downside_trigger。历史事件可计算事件前最后一个交易日到事件后第一个交易日的反应（保守跨日窗口，不假定盘前/盘后时点），未来90天事件形成催化剂日历。

consensus[]：metric,fiscal_period,provider,basis,currency,value,published_at,captured_at,source_url。只有同指标/同财年/同提供方/同口径的两份历史快照才能比较。快照与价格必须在截止日前可得；没有旧快照写未获取到，不能把今天的数据放进历史窗口。基期为负或零时只报告绝对变化，不机械计算增长百分比。

脚本输出20/60交易日个股与基准收益、超额收益百分点、年化波动率、最大回撤、最近成交量相对前20日、事件反应和预期修正。价格不足/陈旧、缺少前瞻催化剂或缺历史共识时返回 insufficient_data 和缺失项；不返回模型自造的方向或概率。

报告第一章写清：期限、方向（或无法判断）、市场最可能交易的变量、证据来源、催化剂、上行确认、下行失效、下次复核日期。研究者可以解释部分证据，但 packet 在数据不足时要求 market_direction=unavailable。强证据不等于某个固定概率；只有可解释先验及更新依据或经评测校准的模型才给精确概率。

## 冻结与到期复盘

```bash
python scripts/forecast_ledger.py freeze --ledger work/forecasts.jsonl --input forecast.json
python scripts/forecast_ledger.py due --ledger work/forecasts.jsonl --as-of 2026-10-31
python scripts/forecast_ledger.py review --ledger work/forecasts.jsonl --input actual.json
python scripts/forecast_ledger.py verify --ledger work/forecasts.jsonl
```

forecast.json 通用字段：id,report_id,ticker,metric,unit,kind,baseline,created_at,review_date,invalidation,source_url。review_date 必须晚于创建日，应提前选定可获取收盘数据的交易日。

| kind | 额外字段 | 复盘输出 |
|---|---|---|
| kpi | low,high；可选 point | 区间命中、绝对误差、相对实际值误差；实际为0时相对误差为空。 |
| event | probability,event_definition（截止日及判定标准） | Brier Score；概率未校准时应在报告标“主观概率”，不合并成准确率。 |
| relative_return | direction(up/neutral/down),neutral_band,benchmark,adjustment=total_return,cost_bps,start_price,start_benchmark | 扣成本超额收益、方向命中、long_max_adverse_excursion（仅多头入场基准，不是空头风险）。 |
| valuation | low,high | 只记录 price_in_valuation_range，status=market_observation_only；不据此判定内在价值真实。 |

actual.json 通用字段：forecast_id,observed_at,target_date,source_url,attribution。观察不能早于到期日，target_date 必须等于注册的 review_date。KPI/估值另含 actual/unit；事件另含 occurred 布尔值；收益另含 benchmark/adjustment/prices[]（date,close,benchmark_close），起止日期和价格与冻结预测严格一致。应提供完整交易日序列，脚本不能独立核实缺失交易日，抽样数据不能当作全窗口最大不利波动。

数据不足、未发生但延期等无法按原定义判定时，用 status=unverifiable 加 reason，不假装命中。后续变更通过新预测 ID 记录，不覆盖已记录的 review。

账本使用文件锁、追加写入及哈希链校验；保存真实 recorded_at。只在 created_at 距实际登记不超过24小时且验证日期仍在未来时标 prospective，其余为 retrospective_import，不能计入前瞻效果。哈希链可以发现普通修改，不能防止拥有本机写权限的人整体重写。真正的前瞻评测应把发布时的账本哈希保存在独立的时间戳记录中。账本锁依赖 POSIX，Windows 使用 WSL 或其他 POSIX 宿主。

持续覆盖在 packet 中附旧 packet 路径与哈希、变化桥 changes[]、到期 reviews[]；保留旧预测对象，评分后才更新假设。该模块提供本地命令，不会擅自设置定时任务或外发通知。
