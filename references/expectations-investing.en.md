# Expectations Investing: the Spine of the Report

Core idea (Rappaport & Mauboussin): a share price is not a forecast of the future but **a set of expectations already priced in**. The output of research is not "is this a good company" but "**market-implied expectations vs. my expectations: where they differ, why, and when they will be revised**". Without a statable expectations gap (variant view), a report is only a collection of material.

## 1. Three-step framework

**Step one: read the market's expectations (decode, do not predict)**
- Use reverse DCF (the `reverse` block of `dcf.py`) to solve for the steady-state FCF, required revenue and implied CAGR in the current price.
- Use PVGO decomposition (the `pvgo` block of `dcf.py`): `current price = zero-growth value (E/r) + growth option value (PVGO)`, and compute **what percentage of the current price pays for "growth that has not happened yet"**.
- Translate implied expectations into a tangible reference: "implies X% growth for the next 10 years; historically, N companies achieved this after passing $Y in market value" (compare with `base-rates.en.md`).

**Step two: build your own expectations (disciplined by the outside view)**
- For each key driver (revenue, margin, return on reinvestment), first check the historical distribution in `base-rates.en.md` and place your assumption within it ("my assumed growth is at the 80th historical percentile").
- An assumption above the base rate must come with a **structural reason** (source of the moat, position on the industry adoption curve, verifiable leading indicators); "management is confident" is not a reason.

**Step three: state the expectations gap and the path to revision**
- Write the disagreement as a falsifiable proposition: "The market believes X; I believe Y, because of evidence Z; the validation signal is W (date)".
- Identify the **trigger for an expectations revision**: which KPI in which quarter will force the market to reprice; without a trigger, undervaluation can last a long time.
- Judge separately **the variable the market is most likely to trade first over the next 1–3 months**: it may differ from the intrinsic value view. For example, long-term valuation is fair, but the latest results just proved a hotly debated variable, so the market may keep revising upward in the short term; this path risk must be written in chapter one.

## 2. Expectations-gap table (required deliverable in chapter one)

| Key driver | Market-implied (reverse DCF/consensus) | My expectation | Base rate percentile | Basis for disagreement | Validation signal and date |
|---|---|---|---|---|---|
| Revenue CAGR (5y) | | | | | |
| Steady-state operating margin | | | | | |
| Return on reinvestment (ROIIC) | | | | | |
| Exit multiple/perpetual g | | | | | |
| **Net direction of the gap** | Bullish / bearish / neutral | | | | |

After the gap table, one sentence on the "market trading variable" is required: what the market is most likely to trade first over the next 1–3 months, and which upside/downside invalidation would change that view.

## 3. Independent-view test (hard rule)

Answer these before finalizing. Without answers, "buy/reduce" must not be given (only "wait and see"):

1. What is my **single largest disagreement** with consensus? One sentence.
2. **Why does this disagreement exist** (what identifiable mistake is the market making: extrapolation, anchoring, time-horizon arbitrage, an unnoticed structural change)?
3. If I am wrong, **when is the earliest, and through what data**, that I would find out?

## 4. Relationship to other modules

- Reverse DCF moves up from "one of the valuation methods" to **the opening framework of chapter one**; forward DCF/EPV/relative valuation answer "how much is my expectation worth".
- The direction of the gap must be consistent with the calibrated label in section 9 of `valuation-methods.en.md`: a label of "undervalued" while the gap table shows my expectations below the market-implied ones is a contradiction, and you must go back and find which side is wrong.
- Earnings mode: with each set of results, reconcile the three lines "actual vs. market expectation vs. my expectation", and record explicitly when a gap is confirmed or disproved (thesis scorekeeping).
