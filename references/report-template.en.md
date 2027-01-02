# Report Template: Nine Chapters

Output strictly in the chapter order below. **Before writing, read `references/output-format.en.md`** (it covers the verdict box/tearsheet/key takeaways/number conventions/football field drawing). Where there is no data, write "Not obtained"; do not leave a table with empty cells.

The empty tables below are for drafting only; the finished report must fill them with evidence or an explicit reason for the gap. Following `research-contract.en.md`, bind core numbers and conclusions with `{{fact:id}}`, `{{valuation:method}}` and `{{decision}}`; use `{{listings}}` for A/H comparisons. Fill in the chapter one conclusion after the model and counter-case are complete; do not set a rating first and then look for evidence.

Format: use the title `# Company (Ticker) Equity Research Report`. The subtitle gives "Report date / Data cutoff / Reporting currency", and the next line declares `Industry appendix: <primary slug>[, <secondary slug>]`. For A/H stocks, append a two-market comparison at the end of chapter six, and give separate conclusions for each market in chapters one and nine.

---

## 1. Executive Summary (one page)

Include in order (the order is fixed):

1. **Verdict box** (block quote): the three-part decision (intrinsic value view / 1–3 month market trading direction / investment action) + earnings-credibility grade + confidence + one-sentence thesis + fair value range and implied upside + biggest risk.
2. **Tearsheet snapshot**: price/market cap/52-week range/key multiples/moat/credibility/Top1 catalyst/Top1 upside invalidation/Top1 downside invalidation (source + timestamp on each row).
3. **Expectations-gap table** (the spine of this template; skeleton in `expectations-investing.en.md`): market-implied vs. my expectation vs. base rate percentile, and the net direction of the gap.
4. Core bull and bear logic, 3 points each (concise and falsifiable).

## 2. Business Overview

Key takeaways first. Break down the business model, revenue structure (business line/region/customer, with share + growth tables), concentration and position in the value chain.

| Business line/segment | Latest-period revenue | Share | Year over year | Notes |
|---|---|---|---|---|

## 3. Business and Competitive Analysis

Industry size and cycle position; competitive landscape and share trends; **moat scorecard** (intangible assets/switching costs/network effects/cost advantage/scale, each with yes-no + strength + basis, and an overall none/narrow/wide), which must be cross-checked against the financial evidence of EPV/net assets and EVA in chapter six, with any inconsistency explained explicitly; growth engines and points of disproof.

## 4. Management, Governance, and Capital-Allocation Scorecard

Executive backgrounds and track records, insider ownership and incentive alignment, governance red flags. **Capital-allocation scorecard** (upgraded to quantitative):

| Dimension | Record over the last 5 years | Score (good/medium/poor) | Basis |
|---|---|---|---|
| Buybacks | Buyback price vs. intrinsic value estimate at the time | | Buying when undervalued is good; buying when overvalued is poor |
| M&A | History of goodwill impairment, later ROIC of targets | | |
| Reinvestment | ROIIC on incremental investment | | Same source as the EVA module in chapter six |
| Dividends | Coverage and stability | | |
| Share dilution | SBC/revenue, net dilution rate | | |
| **Overall** | | | A poor score is considered among the vetoes |

## 5. Financial Analysis and Earnings Quality

**5.1 Financial trends**: a five-year table of revenue/gross margin/operating margin/FCF/ROIC/ROE for the last 5 years + balance sheet health + peer comparison table (keep the original skeleton).

**5.2 Earnings quality (forensic, mandatory)**: follow `forensic-accounting.en.md`: accruals ratio and cash conversion trend, M-Score (when it can be calculated), DSO/deferral divergence, capitalization policy, governance signals; output the **earnings-credibility grade A/B/C/D** and an item-by-item evidence table:

| Check | Result | Verdict | Evidence/source |
|---|---|---|---|
| Accruals ratio / cash conversion | | | |
| Beneish M-Score | | | |
| Revenue-recognition red flags | | | |
| Expense capitalization | | | |
| Governance/audit signals | | | |
| **Credibility grade** | A/B/C/D | | Feeds the vetoes in chapter nine |

## 6. Valuation (cross-checked with several methods)

Follow `valuation-methods.en.md`: **at least two applicable methods with independently justified inputs + a market-implied expectations check**. Forward and reverse DCF are not counted twice; banks, insurers, REITs and pharma choose by industry routing. The following are options, not all mandatory:

1. **Reverse DCF + PVGO** (opening: what the current price implies, compared with base rates).
2. Three-scenario probability-weighted DCF (+ optional Monte Carlo distribution).
3. Three-factor/EPV (including financial verification of the moat).
4. EVA/residual income (including the g = RR×ROIIC consistency check).
5. Relative valuation (warranted-multiple discipline) / SOTP / industry-specific methods.

Output: assumption table for each method (write a base rate percentile only with a comparable sample) → **valuation summary table + text football field chart** → sensitivity of key parameters for applicable methods → fair value range. Scenario probabilities must state their evidence and subjectivity; do not mechanically convert evidence strength into a probability. DCF/EPV/EVA are run by `scripts/dcf.py`; residual income/DDM/SOTP/NAV/rNPV/multiples are run by `scripts/industry_valuation.py`; keep the assumptions JSON on file.

## 7. Analyst View Summary

Rating distribution/target price range and median/recent changes; **where consensus and I disagree** (linked to the gap table in chapter one; this is the most valuable part of the report).

## 8. Recent News and Catalysts

Important events of the last 1–3 months; catalyst timetable for the next 6–12 months (separating confirmed dates/management targets/market expectations), with bullish or bearish direction and the logic of the effect.

Evidence on direction for the next quarter uses `market_path.py` and `market-path.en.md`: frozen historical consensus snapshots, event announcement times and benchmark returns on the same basis; when any are missing, write "cannot be determined"; a short-term probability of rising or falling cannot be derived from valuation upside.

| Date | Event | Bull/bear | Logic of the effect | Confirmation status |
|---|---|---|---|---|

**8.1 Forecast register and validation (mandatory)**: break the core thesis into operating, catalyst and valuation forecasts that can be verified when due. Keep the original forecasts and timestamps; later updates only append results and error attribution, and must not rewrite the original forecast.

| Forecast | Baseline/data cutoff | Range or direction | Validation date | Leading indicators and thresholds | Upside/downside invalidation | Status |
|---|---|---|---|---|---|---|

## 9. Investment Conclusion, Counter-Case, and Position Sizing

**9.1 Conclusion**: restate the three-part decision from chapter one (intrinsic value view / 1–3 month market trading direction / investment action) and explain why the three may differ; answer "If this were cash today, would I buy it, and why?"

**9.2 Counter-case / pre-mortem (mandatory)**: switch to the opposing side and write "One year from now this investment has failed; the 3 most likely reasons are"; for each, give the current evidence strength and monitoring signal. The counter-case is not boilerplate: at least one reason must directly attack this report's core thesis; if the current evidence strength is medium-high/strong, you must explain how it changes the market trading direction, scenario probabilities or investment action in chapter one.

| Failure scenario | Trigger mechanism | Current evidence strength | Monitoring signal | Date of disproof |
|---|---|---|---|---|

If a previous report or due forecasts exist, this section starts with a **forecast review table**. Evaluate operating KPIs, the catalyst path, valuation multiples and total return separately; a share price change must not by itself prove the operating thesis right.

| Original forecast and timestamp | Actual result | Hit status | Error attribution | Model/probability write-back |
|---|---|---|---|---|

**9.3 Position sizing**: upside of the scenario-weighted value relative to the current price, upside/downside asymmetry and the Kelly-lite magnitude (not an allocation recommendation). The Monte Carlo P(model value below current price) is not the probability of a trading loss; without a real return distribution, do not provide P(loss).

**9.4 Monitoring checklist**: 3–5 indicators to keep tracking (KPIs/valuation anchors/disproof signals), each with a threshold; include at least one upside invalidation and one downside invalidation, and never mix the directions.

**9.5 Confidence self-assessment table** (skeleton in section 7 of `output-format.en.md`).

---

## Appendix (required)

1. **Sources and timestamps**: | Data item | Source | Time |
2. **Key valuation assumptions** and a summary of the `check_research_output.py` results (JSON and raw script output are internal records, not delivered with the report; provide them when the user asks).
3. Disclaimer: not a licensed investment advisor; not investment advice.
