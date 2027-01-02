# Base Rates Reference (the Outside View)

Purpose: constrain forecasts with historical distributions. In a DCF, a 2% difference in growth can mean a 50% difference in value; the only antidote is to place every assumption within "the actual historical distribution of all companies". The empirical ranges below come mainly from Mauboussin's "The Base Rate Book", Chan/Karceski/Lakonishok and long-run research in McKinsey's Valuation (large samples of US listed companies). **They are orders of magnitude, not exact values**; where possible, check the latest research online and state the edition cited.

## 1. Revenue growth: mean reversion is faster than anyone's intuition

| Starting state | Empirical pattern (10-year view) |
|---|---|
| Companies growing > 20%/year | Median growth falls to mid-single digits after 10 years; about 1–3% sustain 20%+ for 10 consecutive years |
| Growth of 10–20% | Median falls back to 5–8% within 5 years |
| Double-digit growth for 5 consecutive years | Probability drops markedly with size; almost extinct among the largest companies (>$100B revenue) |
| Analysts' long-term growth forecasts | Systematically 3–5 percentage points too high, with larger errors for high-growth forecasts |

**Size penalty**: each order of magnitude in the revenue base roughly halves the historical probability of sustaining the same growth. Assuming a 15% CAGR for a company with $300B in revenue is assuming it creates another Fortune 100 company every 5 years.

## 2. Margins: high gross margins last longer than high growth

- Gross margin has very high year-to-year autocorrelation (>0.9): it is a property of the business model, and assuming a sharp improvement needs structural evidence (mix, pricing power, process).
- Operating margins revert toward the industry center, but **the moat group (high and stable ROIC) reverts markedly more slowly than the no-moat group**. This is the empirical basis for paying for a moat.
- "Steady-state margin = the best peer's current level" is a common cheat: also state how many years that peer took to reach the margin and the scale it had.

## 3. ROIC persistence

- About 40–50% of high-ROIC (top-quartile) companies are still in the top quartile 10 years later: persistence exists but is far from certain.
- ROIC reversion is driven mainly by margins, not turnover; turnover is the more "structural" component.
- **Incremental ROIC (ROIIC) matters more than existing ROIC**: use ROIIC to value growth; passing off historical ROIC on existing capital as ROIIC is not allowed.

## 4. Historical anchors for terminal assumptions

- Upper limit for perpetual g = long-term nominal GDP; anything above it implies "eventually swallowing the whole economy". It is a ceiling, not a default: g must also not exceed the risk-free rate in the same currency used in the discount rate; to use a higher g, raise the risk-free rate in step and recompute the discount rate (see section 3 of `cost-of-capital.en.md`).
- Compare the implied exit P/FCF (output automatically by `dcf.py`) with mature peers' current multiples: if the exit multiple is > 25x while the assumed steady-state growth is only 3%, the terminal value is quietly optimistic.
- Competitive advantage period (CAP): historically very few companies have earned excess returns for more than 15–20 years; by default, let ROIIC converge to WACC in the terminal period (terminal value discipline in `valuation-methods.en.md`).

## 5. Rules of use (hard rules)

1. State the reference sample, period, filters and source for key assumptions. A percentile can be computed only when a comparable sample distribution has been obtained; the empirical ranges on this page must never be converted directly into "the 85th percentile".
2. When a sample exists and the assumption is above the 80th percentile, write the structural reason and verifiable leading indicators; without a sample, write "percentile not obtained" and lower confidence.
3. The bear scenario must cover adverse mechanisms supported by evidence. Do not force every company mechanically to the same percentile, and do not pass off subjective scenario weights as statistical probabilities.
4. The older empirical numbers on this page are only leads for finding the original research. Before citing them in a report, check the original table, sample and date; if that is not possible, do not cite a specific probability or percentile.
