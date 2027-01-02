# Earnings-Quality Review (Forensic Accounting)

Purpose: before valuation, answer a more basic question: **is this profit real**. This module produces an "earnings-credibility grade (A/B/C/D)" that feeds directly into the vetoes in section 9 of `valuation-methods.en.md`: grade C prohibits new buying, and grade D is always "avoid" with an explicit warning in chapter one.

Execution discipline: all computable indicators are rechecked automatically by `scripts/check_research_output.py --financials` (required column names in section 7); for items whose data cannot be obtained, write "Not obtained"; scoring from impression is not allowed.

Save the verified / not_checked / not_applicable status, source and impact as set out in `research-contract.en.md`. The automatic annual accrual and M-Score checks use only two consecutive full fiscal years, never the latest two quarterly rows instead; banks/insurers use industry alternatives. Missing input does not mean no red flags, and `--delivery` does not allow an unchecked report to count as complete delivery.

## 1. Accrual quality (accruals, the Sloan anomaly)

Earnings = cash + accruals. The higher the accrual share, the lower the earnings quality and the worse the future returns (Sloan 1996).

- **Total accruals ratio = (net income − operating cash flow) ÷ average total assets**. Empirical reference: < 0 (cash profit above book profit) is good; 0–5% is normal; **> 10% is a red flag**.
- **Cash conversion = CFO ÷ net income**; look at the 3–5 year trend. A long-run level < 80% that keeps falling must be explained; rising profit with worsening cash conversion is a core risk, not a footnote.
- Accrual breakdown: how much did changes in receivables, inventory, payables and deferrals each contribute; list large one-off accruals (such as acquisitions) separately so they do not distort the trend.

## 2. Beneish M-Score (screening score for earnings-manipulation risk)

An eight-variable model comparing this year (t) with last year (t-1):

```text
M = −4.84 + 0.92·DSRI + 0.528·GMI + 0.404·AQI + 0.892·SGI
    + 0.115·DEPI − 0.172·SGAI + 4.679·TATA − 0.327·LVGI
```

| Variable | Meaning | Calculation | Dangerous direction |
|---|---|---|---|
| DSRI | Receivables/revenue index | (receivables t/revenue t)÷(receivables t-1/revenue t-1) | ↑ Early revenue recognition |
| GMI | Gross margin index | gross margin t-1 ÷ gross margin t | ↑ Worsening gross margin invites manipulation |
| AQI | Asset quality index | Ratio of the shares of non-current, non-PP&E assets | ↑ Expense capitalization |
| SGI | Sales growth index | revenue t ÷ revenue t-1 | ↑ High-growth companies have stronger motives |
| DEPI | Depreciation rate index | depreciation rate t-1 ÷ depreciation rate t | ↑ Slower depreciation |
| SGAI | Expense ratio index | SGA ratio t ÷ SGA ratio t-1 | ↑ Worsening efficiency |
| TATA | Total accruals/total assets | (net income−CFO)÷total assets | ↑ The term with the largest weight |
| LVGI | Leverage index | leverage t ÷ leverage t-1 | ↑ Default pressure |

Interpretation: **M > −1.78 → falls in the "possible manipulation" zone** (the original model's threshold). This is not a conviction; it moves the company to the list for "item-by-item manual review". It does not apply to financial stocks (different balance sheet structure); use the industry alternatives in section 6.

**Fast-growth exception**: the sales growth term SGI raises the score by itself. A score over the limit may count as one mild red flag, with grade B as the highest grade, when all three hold: M ≤ −1.78 when recalculated with SGI set to 1; cash conversion ≥ 90% in the latest fiscal year; accruals ratio < 5%. The report must show the original score next to the score without growth, and say that the screen was tripped. These cutoffs are this handbook's judgment and have not been tested on history; a real accounting problem can also hide in fast growth, so sections 3–5 must still be checked item by item.

## 3. Revenue-recognition red flags

- **DSO divergence**: receivables keep growing > revenue growth (DSO rising for 2 or more consecutive years) → channel stuffing / looser credit / early recognition.
- **Deferred revenue / contract liability divergence** (fatal for subscription businesses): revenue accelerates while deferred revenue slows or even falls → growth is borrowing from the future.
- Long-term contracts (POC method), bill-and-hold, loading distributors, circular transactions with related parties, rush shipments at quarter-end (abnormal Q4 share).
- Restated history, a changed revenue recognition policy, or resegmentation that breaks comparability → always build a bridge; a bridge that does not balance is a red flag.

## 4. Expense capitalization and earnings smoothing

- Share and trend of capitalized development spending / software / customer acquisition costs; **capex > 2× depreciation and amortization for a long time** without a matching rise in asset turnover → expenses may be hidden in the balance sheet.
- Inventory detail: diverging growth of raw materials and finished goods (finished goods piling up = a leading indicator of worsening demand).
- Timing of impairments: none in good markets, a concentrated "big bath" when the CEO changes; whether provision rates (bad debt/warranty/returns) move against the cycle (a tool for smoothing profit).
- "Non-recurring items" that appear for 3 or more consecutive years → reclassify as recurring and adjust normalized earnings directly.

## 5. Structure and governance signals (not quantified, but heavily weighted)

- Auditor: not a Big Four firm/frequent changes/abnormally low audit fees, material internal control weaknesses (SOX 302/404), a modified opinion.
- People: sudden departure of the CFO/audit committee chair; delayed publication of results.
- Regulation: topics and frequency of SEC comment letters / exchange inquiry letters; core allegations in short-seller reports and the quality of the company's response.
- Related-party transactions: fairness of pricing, off-book circulation (suppliers/customers linked to the controlling person); for A-shares also check the share pledge ratio and misappropriation of funds (see `markets-cn-hk.en.md`).
- Incentive structure: targets based on adjusted metrics (especially Non-GAAP EPS excluding SBC) → a built-in motive to manipulate.

## 6. Industry alternatives

Banks/insurers do not use accruals or the M-Score. Check instead: loan classification migration and restructured loans, counter-cyclical changes in the coverage ratio, the share of Level 3 financial assets, the contribution of reserve releases to profit (insurance), and reinsurance arrangements. For REITs, check AFFO adjustments and capitalized interest. For energy, check reserve restatements and the DD&A basis.

## 7. Checker integration (column naming)

`check_research_output.py --financials` computes automatically and reports P1/P2 issues when the CSV has these columns:

- Required (accruals ratio): `net_income`, `cfo`, `total_assets`
- Also needed for the M-Score: `revenue`, `receivables`, `gross_profit`, `ppe`, `current_assets`, `depreciation`, `sga`, `total_liabilities`
- Also needed for DSO/deferral divergence: `receivables`, `deferred_revenue` (optional)

## 8. Earnings-credibility grade (pre-registered)

| Grade | Criteria | Mandatory effect on the conclusion |
|---|---|---|
| A | No red flags; cash conversion ≥ 90%; accruals < 5%; clean governance | No restriction |
| B | 1–2 mild red flags (such as one year of high accruals) with a reasonable explanation | No restriction, but add to the monitoring indicators |
| C | M-Score over the limit (except under the fast-growth exception in section 2), persistent DSO/deferral divergence, recurring "non-recurring" items, or 1 serious governance red flag | **Action capped at "wait and see"**; chapter one of the report must carry a warning |
| D | Several serious red flags together / evidence suggesting fraud / modified audit opinion | **Avoid**; the valuation chapter becomes "valuation is meaningless until credibility is restored" |

Write the grade and item-by-item evidence in the "earnings quality" section of chapter five; at grade C/D, offsetting it with "the valuation is cheap" is prohibited, because cheapness is the most common disguise for fraud.
