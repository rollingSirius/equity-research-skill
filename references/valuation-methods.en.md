# Valuation Methods

Goal: give a fair value range using **at least two applicable methods with independently justified inputs, plus a market-implied expectations check**. Forward and reverse DCF are not counted twice, and rewriting the same cash flows as EVA is not automatically independent. When methods disagree widely, explain why and the basis for which one is adopted; industry fit matters more than the number of methods.

Principles:
- Every method **lists its key assumptions explicitly**; assumptions matter more than decimals. State a base rate percentile only when a verifiable distribution exists; otherwise disclose that it is missing (see `base-rates.en.md`).
- **All DCF/EPV/EVA/Monte Carlo calculations must be run with `scripts/dcf.py`; mental arithmetic is prohibited**. Assumptions are saved as JSON, which is itself the record.
- Residual income, DDM, SOTP, NAV, rNPV and multiples use `scripts/industry_valuation.py`; see `research-contract.en.md` for fields and routing. EPV/EVA may serve as supplementary checks; at present they do not count as one of the packet's two required valuation anchors.
- A DCF must declare FCFF or FCFE explicitly and use WACC or the cost of equity respectively; FCFE does not subtract net debt again. Dilution covers the explicit and fade periods and currently uses the terminal share count as an approximate denominator, whose limits must be disclosed; net buybacks do not reduce the share count. Deducting SBC, dilution or net debt twice is prohibited.
- Within one cash-flow basis, the discount rate shares one source across the whole report; FCFF and FCFE need not have the same value. See `cost-of-capital.en.md` for construction; the same risk must not be penalized twice.
- Valuation is a range, not a point; the conclusion label is produced by the pre-registered rule mapping in section 9, and improvising is not allowed.
- **Precondition for valuation**: when the earnings-credibility grade (`forensic-accounting.en.md`) is C/D, valuation gives way to the credibility problem.

---

## 1. Relative valuation (comparables + historical range + warranted multiple)

Choose common multiples by company type: P/E (stable earnings), EV/EBITDA (asset-heavy/large differences in capital structure), P/S (unprofitable growth), PEG (rough), EV/ARR (subscription), P/B–ROE (financials).

Steps:
1. The company's own **historical multiple range** (25th/50th/75th percentiles over the last 5–10 years), and where it is now.
2. Compare 3–6 **comparable companies** on the same multiple (for the A-share/Hong Kong reference group see section 6 of `markets-cn-hk.en.md`).
3. **Warranted-multiple discipline**: copying the peer median directly is not allowed. A multiple is a function of growth g, return ROIC and risk r; in steady state, warranted P/E ≈ (1 − g/ROIIC)/(r − g). First calculate the multiple the company's fundamentals deserve, then compare it with the market's; the difference is either a market error (opportunity) or a risk you have not seen (alarm), and must be attributed explicitly.
4. "Warranted multiple × matching financial metric" = fair value per share range.

| Multiple | Current | Own historical center | Comparable median | Warranted multiple (formula) | Selected | Implied value per share |
|---|---|---|---|---|---|---|

---

## 2. Absolute valuation: DCF (forward) + terminal value discipline

Three stages: explicit period of 5–10 years + growth fade of 3–6 years + perpetuity. The fade period brings final-year growth down linearly to perpetual g, avoiding a cliff.

Key assumptions (must be listed; attach a percentile only with a sample): revenue path, cash-flow basis and margin path, matching cost of capital (see `cost-of-capital.en.md`), perpetual g, share dilution rate.

**Align the start with the balance sheet, with no overlap and no gap**: cash flow from quarters already reported is in net cash, and putting it in the first year as well counts it twice. Choose one of two starts and name it in the report: (1) the first forecast year starts the day after the latest balance sheet date; partway through a fiscal year, use the next 12 months, not the whole fiscal year; (2) the first forecast year is the next fiscal year, and the expected cash flow of the months in between is first added to net cash (subtracted when negative). If the share count already reflects buybacks or issuance after the balance sheet date, adjust net cash by the cash actually paid or received. Deduct refundable customer deposits as debt when they are not counted in operating cash flow, and do not deduct their repayment from the forecast again.

**Terminal value discipline (three sanity checks)**:
1. Implied exit P/FCF (output automatically by the script) ≤ mature peers' current multiple; anything above must be justified.
2. Terminal value > 80% of total value → shows the explicit period is too short or the market is buying a distant story; say so.
3. **By default, let incremental returns converge to the cost of capital**: in perpetuity, ROIIC on new investment → WACC (growth adds no more value, so the perpetuity value ≈ an EPV-style zero-growth value). Keeping excess returns in the terminal value must be justified explicitly with the moat's duration (CAP); historically very few companies had excess returns for >15–20 years (section 4 of `base-rates.en.md`).

Execution: assumptions JSON → `scripts/dcf.py --language en --config`. A WACC×g 3×3 sensitivity is mandatory; for growth stocks add revenue growth × steady-state margin.

---

## 3. Three-factor valuation: asset reproduction · EPV · franchise growth (Graham–Greenwald)

(The method is unchanged from the previous version; where it conflicts with other methods in this handbook, Greenwald's original work prevails.)

**Layer one · Asset reproduction value (floor price)**: squeeze the excess out of the balance sheet item by item, less total liabilities. Reference haircuts: cash 100%, securities 95–100%, receivables 80–90%, inventory (raw materials/finished goods) 80–90%/50–70%, equipment 20–30%, plant 40–60%, real estate at market price, goodwill mostly 0.

**Layer two · EPV (core)**: `EPV = normalized earnings ÷ cost of capital` (zero-growth perpetuity). Normalized earnings exclude non-recurring items and add back growth capex above maintenance capex; the default is the NOPAT basis (÷WACC gives EV; subtract net debt and add excess cash to get equity); with insufficient data, fall back to the net income basis (coc is treated as the cost of equity). The cost of capital shares its source with the DCF's WACC. **Financial verification of the moat**: the multi-year trend of EPV/adjusted net assets: ≈1 no moat, <1 value destruction, ≫1 and stable over time = the financial measure of a moat; cross-check with the qualitative score in chapter three. The numerator must always be the EPV **equity value** (on the NOPAT basis, subtract net debt and add excess cash); the single period and every year of the trend use the same basis, and dividing EV directly by net assets is not allowed.

**Layer three · Growth value**: `value = E×(1 − g/ROIIC)/(coc − g)`, requiring g<coc and 0≤g≤ROIIC. When ROIIC=coc growth creates no value, and when ROIIC<coc growth destroys value; with insufficient input, do not calculate a growth premium, and do not use EPV×(1+g) as a fallback.

Execution: JSON `epv` block → the script outputs the entry ladder (floor price < EPV < growth-adjusted) and where the current price sits. Fill the multi-year trend in `asset_series`, each row `[year, normalized earnings, adjusted net assets, net debt that year, excess cash that year]`; when the last two are omitted, current values are reused and marked `*` in the output, so fill in historical years as far as possible.

---

## 4. Reverse DCF + PVGO decomposition: the spine of the expectations gap (opening framework of chapter one)

Reverse DCF asks "**what does the current price assume**" and is the spine of the whole report (full method in `expectations-investing.en.md`).

- `reverse` block: solve the steady-state FCF required by the current price → convert it, by steady-state margin tier, into required revenue and implied CAGR.
- The steady state of the reverse model occurs in year n+1 after the explicit period, and the CAGR matches that date. Only FCFF is supported at present, using the current share count with no dilution; when scenarios include dilution, disclose the difference in basis, and do not pass it off as the inverse of the full model. E/r in PVGO uses the cost of equity.
- `pvgo` block: `current price = E/r (zero-growth value) + PVGO`, which outputs **the percentage of the current price paid for future growth**. When PVGO is >50%, the report must answer "where does this growth come from, and who pays for it".
- Presentation: translate the implied requirement into a reference (against base rates: "implies Y% growth for N consecutive years; historically Z% of companies achieved this"). Sentence pattern for the conclusion: "The market is not pricing ×; it is pricing ×".
- Produce the **expectations-gap table** (skeleton in section 2 of `expectations-investing.en.md`) and place it in chapter one.

---

## 5. Scenario-weighted fair value + Monte Carlo

**Three scenarios (mandatory)**: bear/base/bull are each an internally consistent set of assumptions (not base ±20%); for the bear case ask "what would a rational management do then". Assign probabilities (summing to 1) with written reasons; the script does the weighting in one pass. Each scenario must state its **current evidence strength** (weak/medium/medium-high/strong) and the evidence source. If medium-high/strong evidence already supports the bull or bear scenario (such as the latest KPIs, margins rising together, orders/backlog, price reaction or regulatory progress), a tail probability alone is not allowed; you must raise the probability, or explain explicitly why the evidence is not yet enough to change it. **Robustness test**: push the probabilities to the combination least favorable to the conclusion and see whether the label flips; if it does, state truthfully "the conclusion is sensitive to the probabilities".

**Monte Carlo (optional)**: the `montecarlo` block sets distributions for the drivers, runs N≥2000 simulations, and outputs model fair value P10/P25/P50/P75/P90, **P(model value < current price)** and the expected value. This probability is conditional on the chosen distributions; it is not the probability of a wrong purchase or a trading loss. The script does not estimate the market path or learn correlations automatically; the limits of the distributions and correlations must be disclosed.

**Market repricing note**: scenario value answers "what is it finally worth", and does not automatically answer "what will the market trade first". When the latest results or an event have just changed a core variable, write the 1–3 month market trading direction separately: whether the market is more likely to trade first accelerating revenue/orders, margins, capex returns, regulatory risk, buyback changes, or valuation mean reversion. This judgment enters the three-part decision in chapter one; it does not change the intrinsic value label, but it affects the pace of action.

---

## 6. EVA / residual income (economic profit): another measure of the moat

`EVA_t = NOPAT_t − WACC × invested capital_{t-1}`; `value = current invested capital + Σ discounted future EVA`.

Why it deserves separate work: it splits value into "existing capital + excess return" and directly exposes two questions a DCF hides:
1. **Does the company earn more than its cost of capital today** (a "growth stock" with negative EVA year after year is a value shredder);
2. **Where the value of growth comes from**: `organic growth g = reinvestment rate RR × ROIIC`. Wanting 10% growth with ROIIC of only 12% means reinvesting 83% of profit, leaving little FCF. In a DCF, growth and margin are two free parameters; the EVA framework forces them to be consistent.

Execution: JSON `eva` block (invested_capital, nopat, wacc, fade_years: the excess return Δ=ROIC−WACC fades linearly to 0) → the script outputs the EVA series, residual income value and value per share. Financial stocks use the equity version of residual income (net income − CoE×net assets), the main absolute valuation method for banks/insurers.

---

## 7. Other applicable methods

- **SOTP**: add up the segments of a multi-business company, less net debt and corporate costs; differences from the DCF must be attributed to specific segments or stakes. Mandatory for platforms/groups, under these rules:
  1. Use `sotp` in `industry_valuation.py`; write `metric_name`, `metric` and `multiple` (single value or [low, high]) for each segment, and use `group_metric` to check that the segments add up to the group. When the company does not disclose segment profit, state the allocation method and label it an estimate.
  2. Segment multiples come from peers of that business, not peers of the group. When corporate costs are not allocated, list them separately with `corporate_cost_pv`.
  3. Net debt, minority interests and unconsolidated stakes go in `equity_bridge`; the DCF and SOTP use the same one. **Stakes appear only here, once**: the matching dividends, associate profits and fair-value changes must not remain in free cash flow, NOPAT or segment profit; a consolidated subsidiary is not a stake, and the share held by its outside shareholders goes in `minority_interest`.
  4. Take listed stakes at market value on the same cutoff date, and unlisted stakes at book value or the latest funding round, with the date. The haircut covers tax, liquidity and lack of control, and must come with a reason; a risk already handled in the haircut no longer enters the discount rate or scenarios. The report gives the per-share effect at both ends, "no haircut" and "counted as nothing" (output automatically by `dcf.py`).
  5. P/E already includes associate profits, so do not add stakes on top; to add stakes separately, first remove associate profits and investment income from earnings.
- **Morningstar fair value**: a third-party anchor; state the date/stars/uncertainty; distinguish analyst FV from a quantitative rating.
- **Industry-specific**: NAV (mining/shipping/real estate), rNPV (drug pipelines), P/EV (insurance), P/AFFO (REIT), mid-cycle earnings (cyclicals; general rule: mid-cycle EPS = midpoint of the 10-year margin band × current revenue; peak × peak is prohibited).

---

## 8. Valuation summary and football field

Collect each method's range in one table + a text football field chart (drawing method in section 4 of `output-format.en.md`), and give the fair value range and implied upside; say in one sentence which method carries more weight and why; differences between methods must be attributed, and silently averaging them is not allowed.

| Method | Fair value range | Implied upside/downside | Weight/credibility | Key assumptions/differences |
|---|---|---|---|---|
| Reverse DCF + PVGO | (used to test the price) | | Framework | Market-implied vs base rate |
| Scenario-weighted DCF (±Monte Carlo) | | | | |
| Three-factor/EPV | | | | |
| EVA/residual income | | | | |
| Relative valuation (warranted multiple) / SOTP | | | | |
| **Fair value range [L, H]** | | | | |

When the input cannot support a credible range, honestly write "a reliable valuation range cannot be given" and explain what is missing.

---

## 9. Calibrating the conclusion and sizing (pre-registered; no improvising)

**Valuation label** (fair value range [L, H], current price P, ±15% buffer band):

| Condition | Label |
|---|---|
| P < 0.50L | Significantly undervalued |
| 0.50L ≤ P < 0.85L | Undervalued |
| 0.85L ≤ P ≤ 1.15H | Fairly valued |
| 1.15H < P ≤ 1.50H | Overvalued |
| P > 1.50H | Significantly overvalued |

**Action matrix** (label × uncertainty; prefer Morningstar's uncertainty rating, and if missing assess it yourself and write the basis):

| Label \ uncertainty | Low / medium | High / very high |
|---|---|---|
| Significantly undervalued | Buy | Buy in tranches (first purchase only when P < 0.70L) |
| Undervalued | Buy/buy in tranches | Small trial position or wait |
| Fairly valued | Wait and see (holders hold) | Wait and see |
| Overvalued | Reduce/avoid | Avoid |
| Significantly overvalued | Avoid; holders reduce | Same as left; shorting is not recommended by default |

**Vetoes (any one downgrades)**: governance red flags ≥2 at the serious level or **earnings credibility C** → action capped at "wait and see"; **credibility D** → avoid; moat "none" and label overvalued → avoid directly. Dual listings are calibrated by market under `markets-cn-hk.en.md`.

**Pace of action**: the matrix gives the default action under value discipline; if the 1–3 month market trading direction is opposite to the value label (such as intrinsic value "fairly valued/a little expensive" while the repricing after results points "upward"), simply writing "wait and see" is not allowed. State clearly whether it is "wait for a pullback", "hold, do not chase", "review when a breakout/pullback triggers" or "track with a small position", and give the trigger.

**Position sizing (`position` block, giving the action a magnitude)**:
- Expected return `EV = Σ p_i × (V_i/P − 1)` (using the per-share value and probability of the three scenarios).
- **Asymmetry = probability-weighted average upside within the upside scenarios ÷ probability-weighted average downside within the downside scenarios**; when one side does not exist, do not read it as a risk-free opportunity.
- Kelly-lite reference position = ¼ × the Kelly fraction (calculated by the script with a two-point approximation), only an order of magnitude, capped at 15%, and **not an allocation recommendation**: the report only says "these odds support a small/medium/standard position". When the action is not buy, do not quote this size; write "no new position".
- Without a real return distribution, do not provide a loss probability P(loss); list the probability that model value is below the current price and the tolerable downside separately, and do not confuse the two.

**Consistency requirement**: the label, action and direction of the expectations gap in chapters one and nine must match this rule reproducibly; `dcf.py` outputs a suggested label automatically when range_low/range_high are given, and `check_research_output.py` rechecks that the report text is consistent.
