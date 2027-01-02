# 1–3 Month Market Path and Forecast Review

Read after the valuation is complete and before writing the conclusion. The direction is a conditional, evidence-based judgment, separate from long-term intrinsic value; it is not an automatic trading signal.

## Market inputs and calculation

`market_path.py --input market.json` outputs JSON; the same object can also go in packet.market_path.

**First check whether a direction is possible, then collect prices**: look first for a sourced catalyst in the next 90 days and for two consensus snapshots of different dates on the same basis. If either is missing, the direction can only be "cannot be determined", so there is no need to assemble the full daily series; state what is missing and take only the prices needed to explain the reaction to results or events.

Top level: as_of (with time zone), ticker, benchmark, currency, adjustment (split_adjusted/total_return). Each prices[] row has timestamp, close, benchmark_close, volume; price_source is at the top level. At least 21 closing observations aligned on the same trading days allow 20-trading-day return and excess return; 61 observations allow 60 trading days. Total return with dividends and split-only adjustment must not be mixed; across markets, align trading days and currency first. currency is the quote currency; when consensus is given in the statement currency (for example, a Hong Kong stock priced in HKD with EPS in CNY), also fill in consensus_currency.

events[]: id,name,date,announced_at,status(confirmed/tentative),source_url,market_expectation,upside_trigger,downside_trigger. For past events, the reaction from the last trading day before the event to the first trading day after it can be calculated (a conservative multi-day window that does not assume pre-market/after-hours timing); events in the next 90 days form the catalyst calendar.

consensus[]: metric,fiscal_period,provider,basis,currency,value,published_at,captured_at,source_url. Only two historical snapshots with the same metric/fiscal year/provider/basis can be compared. Snapshots and prices must have been available before the cutoff; with no old snapshot, write "Not obtained", and never put today's data into a historical window. When the base is negative or zero, report only the absolute change and do not mechanically calculate a growth percentage.

The script outputs stock and benchmark returns over 20/60 trading days, excess return in percentage points, annualized volatility, maximum drawdown, recent volume relative to the prior 20 days, event reactions and expectation revisions. When prices are insufficient/stale, forward catalysts are missing or historical consensus is missing, it returns insufficient_data and the missing items; it does not return a direction or probability made up by the model.

Chapter one of the report states clearly: horizon, direction (or cannot be determined), the variable the market is most likely to trade, evidence sources, catalysts, upside confirmation, downside invalidation and next review date. The researcher may interpret partial evidence, but when data is insufficient the packet requires market_direction=unavailable. Strong evidence does not equal some fixed probability; give a precise probability only with an explainable prior and basis for updating, or a model calibrated by evaluation.

## Freezing and reviewing when due

```bash
python scripts/forecast_ledger.py freeze --ledger work/forecasts.jsonl --input forecast.json
python scripts/forecast_ledger.py due --ledger work/forecasts.jsonl --as-of 2026-10-31
python scripts/forecast_ledger.py review --ledger work/forecasts.jsonl --input actual.json
python scripts/forecast_ledger.py verify --ledger work/forecasts.jsonl
```

Common fields in forecast.json: id,report_id,ticker,metric,unit,kind,baseline,created_at,review_date,invalidation,source_url. review_date must be later than the creation date; choose in advance a trading day for which closing data will be available.

| kind | Extra fields | Review output |
|---|---|---|
| kpi | low,high; optional point | Range hit, absolute error, error relative to the actual value; the relative error is empty when the actual is 0. |
| event | probability,event_definition (deadline and criteria) | Brier Score; when the probability is not calibrated, label it "subjective probability" in the report and do not merge it into an accuracy rate. |
| relative_return | direction(up/neutral/down),neutral_band,benchmark,adjustment=total_return,cost_bps,start_price,start_benchmark | Excess return after costs, direction hit, long_max_adverse_excursion (based on a long entry only; not short-side risk). |
| valuation | low,high | Records only price_in_valuation_range, status=market_observation_only; it does not establish that the intrinsic value is true. |

Common fields in actual.json: forecast_id,observed_at,target_date,source_url,attribution. An observation cannot be earlier than the due date, and target_date must equal the registered review_date. KPI/valuation also has actual/unit; event also has the boolean occurred; return also has benchmark/adjustment/prices[] (date,close,benchmark_close), with start and end dates and prices strictly matching the frozen forecast. Provide the complete series of trading days; the script cannot independently verify missing trading days, and sampled data must not be treated as the maximum adverse move over the full window.

When an outcome cannot be judged by the original definition, for example because data is insufficient or the event was postponed, use status=unverifiable with a reason; do not pretend it was a hit. Record later changes under a new forecast ID; do not overwrite a recorded review.

The ledger uses file locks, append-only writes and a hash chain; it saves the true recorded_at. A forecast is marked prospective only when created_at is within 24 hours of actual registration and the validation date is still in the future; all others are retrospective_import and cannot count toward prospective performance. The hash chain can detect ordinary edits but cannot stop someone with local write access from rewriting the whole ledger. A true prospective evaluation should save the ledger hash at publication in an independent timestamped record. Ledger locking depends on POSIX; on Windows use WSL or another POSIX host.

Continuing coverage attaches to the packet the old packet's path and hash, the change bridge changes[] and the due reviews[]; keep the old forecast objects, and update assumptions only after scoring. This module provides local commands; it does not set up scheduled tasks or send notifications on its own.
