# Public track record

Chinese version: [README.zh-CN.md](README.zh-CN.md)

This page records the forecasts in this skill's published reports, with the date each one will be checked. When a date arrives, the result goes here, right or wrong.

**There are no results yet.** As of 2027-01-02, 9 forecasts are waiting and 0 have been checked. The first check date is 2027-03-31. This page cannot yet tell you whether the skill is accurate.

## Forecasts waiting to be checked

Ranges, baselines and invalidation lines are recorded as the reports published them. A forecast is a hit only if the actual figure falls inside the range.

### Costco (COST)

Report date 2027-01-02, entered here 2027-01-02. Report: PDF ([English](../Example/EXAMPLE_COST.en.pdf) / [Chinese](../Example/EXAMPLE_COST.pdf)), [Markdown](../Example/EXAMPLE_COST.en.md).

| Forecast | Baseline | Forecast range | Invalidation: upside / downside | Check date | Result | Record |
|---|---|---|---|---|---|---|
| Q2 fiscal 2027 comparable sales growth, excluding gasoline prices and currency | 7.7% (Q1) | 6.0% to 7.5% | Above 8% / below 5% | 2027-03-31 | Open | `cost-q2-comps` |
| Q2 fiscal 2027 diluted EPS | $4.58 (a year earlier) | $4.60 to $5.00 | Above $5.15 / below $4.45 | 2027-03-31 | Open | `cost-q2-eps` |
| Q2 fiscal 2027 US and Canada renewal rate | 92.4% (Q1) | 92.2% to 92.6% | Above 92.8% / below 92.0% | 2027-03-31 | Open | `cost-q2-renewal` |
| Fiscal 2027 diluted EPS | $20.76 (fiscal 2026) | $21.80 to $23.20 | Above $23.60 / below $21.20 | 2027-10-31 | Open | `cost-fy27-eps` |
| Fiscal 2027 capital spending, $ billions | 6.4 (fiscal 2026) | 7.1 to 7.9 | Above 8.3 / below 6.8 | 2027-10-31 | Open | `cost-fy27-capex` |

### Tencent (0700.HK)

Report date 2027-01-01, entered here 2027-01-02. Report: [PDF (English only)](../Example/EXAMPLE_TENCENT.en.pdf).

**This report is partial.** It contains 2 figures that come from a single secondary source and could not be confirmed: that 57% of 2025 revenue came from businesses held through contracts, and that contracted commitments were RMB372.9bn at 2026-06-30. Neither of the 2 is used in the valuation or as a baseline below.

| Forecast, RMB billions | Baseline | Forecast range | Invalidation: upside / downside | Check date | Result | Record |
|---|---|---|---|---|---|---|
| Q4 2026 revenue | 194.4 (Q4 2025) | 207 to 214 | Above 216 / below 205 | 2027-03-31 | Open | `tencent-q4-revenue` |
| Q4 2026 cash capital spending | 65.1 (Q3 2026) | 55 to 75 | Below 50 / above 80 | 2027-03-31 | Open | `tencent-q4-capex` |
| Q4 2026 free cash flow, company definition | -69.1 (Q3 2026) | -30 to 20 | Above 30 / below -40 | 2027-03-31 | Open | `tencent-q4-fcf` |
| 2027 non-IFRS EPS, in RMB | 28.4 (analyst consensus) | 26 to 30 | Above 31 / below 25 | 2028-03-31 | Open | `tencent-eps-2027` |

## Valuation verdicts: shown, not scored

A share price inside or outside the range does not prove a valuation right or wrong, because market price is not proof of intrinsic value. So this table only adds the share price on the check date. It gives no pass or fail and does not count toward the hit rate.

| Company and discount rate | Verdict in the report | Share price, 2026-12-31 | Fair value range | Price check date | Price that day | Record |
|---|---|---|---|---|---|---|
| Costco, 8.8% | Overvalued, reduce; new buyers stay out | $1,051.37 | $419 to $759 | 2027-12-31 | Open | `cost-value-range` |
| Tencent, 7.5% RMB rate | Fairly valued, wait and see; holders hold | HK$350.60 | HK$362 to 477 | 2027-12-31 | Open | `tencent-value-range-7.5` |
| Tencent, 10.7% converted US dollar rate | Fairly valued, wait and see; holders hold | HK$350.60 | HK$293 to 311 | 2027-12-31 | Open | `tencent-value-range-10.7` |

The Tencent report gave no date for checking its price. 2027-12-31 was chosen on entry, to match Costco. The report also called the next 1–3 months "neutral, with downside risk", but did not say how large a move still counts as neutral or give an end date. Setting a test afterwards would be unfair, so that call is not scored. The Costco report gave no short-term direction.

## Rules

1. **Forecasts are not edited.** A changed view is recorded as a new forecast. The old one stays and is still checked.
2. **Everything is published.** Misses are shown too. A forecast that cannot be checked by its original definition is marked "unverifiable" with the reason, and counted separately.
3. **Results wait for the check date.** Each one links to its source. A company may report earlier, but the result is recorded only from the check date.
4. **The sample is small.** It covers only 2 companies, and forecasts about one company are related to each other. Any hit rate will be shown with the number of forecasts behind it.

## What is not included

- **The NVIDIA and Alphabet samples.** They use prices from July 2026, and their forecasts were only written down on 2027-01-01, after some of the check dates had passed. Adding them now would be hindsight.
- **Adobe.** Costco was chosen to show a different verdict. Adobe had been valued in full before it, came out fairly valued and was not published, so it is not here.

## Check it yourself

The raw records are in [`forecasts.jsonl`](forecasts.jsonl). Each record carries the hash of the one before it, so changing any of them makes the check fail. Run:

```bash
python3 scripts/forecast_ledger.py verify --ledger track-record/forecasts.jsonl
python3 scripts/forecast_ledger.py due --ledger track-record/forecasts.jsonl
```

On 2027-01-02, 12 records were entered. The hash of the last one is below. A hash chain cannot stop someone from rewriting the whole file, so compare it with this page's Git history.

`a766d7590fbdf0ad3bcbb7d95533fddc41a2fe098bfd706e3f76f96b5ac1dd34`

Entry times come from the computer that ran the script. Each forecast carries the time its report was first committed to this repository: 2027-01-02T07:00:21Z for Costco and 2027-01-02T06:35:06Z for Tencent. For how results are checked, see the [market path guide](../references/market-path.en.md).

This page is for research reference only and is not investment advice.
