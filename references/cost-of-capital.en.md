# Cost of Capital Handbook (WACC / Discount Rate)

Principle: the discount rate is an "opportunity cost", not a "tuning knob". **Within one report, the DCF's WACC, the EPV's coc and the EVA capital charge must share the same source and value**; inconsistent discount rates across methods are the most hidden form of cheating.

## 1. Build order

1. **Risk-free rate**: the 10-year government bond yield in the valuation currency (same day, with a timestamp). Use the China 10-year government bond for mainland China business, and the UST 10Y for US dollar statements.
2. **Equity risk premium (ERP)**: prefer Damodaran's monthly **implied ERP** (forward-looking), then historical ERP (4–6%). Add a country risk premium for emerging markets (Damodaran country risk premia, weighted by where revenue is earned, not by where the stock is listed).
3. **Beta**: the industry unlevered beta relevered at the target capital structure is better than a single-stock regression beta (too noisy). High or low certainty may adjust it within ±0.2, with the reason written down.
4. **Cost of debt**: the actual issuance rate or "risk-free + credit spread" (by rating), after tax.
5. **Weighting**: use market-value weights and the target capital structure; for companies with very large cash balances, note that with negative net debt WACC ≈ cost of equity.

## 2. Reference anchors (only to test the result of section 1, not to replace it)

**Fix the currency first, then compare levels.** The discount rate must be in the same currency as the cash flows; discount rates in different currencies cannot be compared directly. The table below is computed as `risk-free rate + β × ERP`; recompute it when rates or the ERP change, and do not reuse old values: when the parameters are more than 3 months old, or the day's 10-year government bond yield differs from the table by more than 0.3pp, recompute both ends with that day's yield and the latest ERP over the same β range, and state the new parameters and dates; this applies to quick mode too.

| Market/type | Cost of equity reference | Currency | Calculation at the end of 2026 |
|---|---|---|---|
| US large-cap blue chips | 8.5–10% | USD | 5.2% + 0.7–1.0 × 4.6% |
| US high-volatility growth | 10.5–13.5% | USD | 5.2% + 1.2–1.8 × 4.6%; or carry the risk in scenario probabilities and keep the discount rate neutral (choose one) |
| Mainland China business, RMB cash flows (same for A-shares, H-shares and US-listed Chinese companies) | 6.5–8.5% | CNY | 1.5% + 0.9–1.3 × 5.4% |
| Mainland China business, HKD or USD cash flows | 10–12% | HKD/USD | 5.2% + 0.9–1.3 × 5.4% (the Hong Kong dollar is pegged to the US dollar) |
| Simplified EPV tier | US ≈10% / mainland China ≈7% | USD / CNY | The formula above with β = 1; use only when a company-level WACC cannot be built |

Parameters: [US 10-year Treasury 5.21% (2026-12-31)](https://www.advisorperspectives.com/dshort/updates/2026/12/31/treasury-yields-snapshot-december-31-2026), [China 10-year government bond 1.53% (2026-12-28)](https://asianbondsonline.adb.org/china/), [Damodaran US implied ERP 4.62% (2026-12-01)](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm). The China ERP of about 5.4% is derived: the US ERP minus the US default spread of 0.22%, plus a China country premium of about 1.0% ([0.91% in the 2026-01 table](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html)). **Rates and ERP must have close dates**; a start-of-year ERP cannot be paired with a year-end rate. Government bond yields are not reduced for sovereign default spread, which is slightly conservative. The β range is set by this handbook, not a statistical result. The anchors share their source with the formula in section 1, so they can only catch errors in currency, β or outdated parameters; they are not independent evidence.

**Limits of the RMB range**: it depends on low onshore rates. The China–US government bond spread is about 3.7pp, larger than a typical long-term inflation differential; for example, with an inflation differential of 0.5–1pp, a US dollar rate of 10–12% converts to about 9–11.5% in RMB, clearly above 6.5–8.5%. The RMB range suits onshore investors; for securities that international investors can price freely, such as Hong Kong stocks and ADRs, the inflation-converted value below must also be run.

**Common error with Hong Kong-listed Chinese companies**: the company reports in RMB, yet 10–12% is applied to RMB cash flows. This puts a US dollar rate level into an RMB model and systematically understates value. The listing venue does not change the discount rate; only the cash-flow currency does.

**Conversion**: `1 + r(CNY) = (1 + r(USD)) × (1 + long-term inflation CNY) ÷ (1 + long-term inflation USD)` ([Damodaran](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/dcfrates.pdf)). When no reliable long-term inflation forecast is available, the 10-year government bond spread between the two markets may be used as an approximation and labeled as such, but the result will necessarily be close to the table above and cannot count as an independent comparison.

**How to choose when they conflict**:

1. Use the result built item by item in section 1, and compare it with the anchor in the same currency.
2. Fill in the comparison discount rate, its basis and the risk-free rate in the `rate_check` block of `dcf.py`; the script shows both results side by side. By default, take the end of the same-currency range more likely to overturn the conclusion (upper end for a bullish lean, lower end for a bearish lean); for Hong Kong stocks and ADRs with mainland China business, instead use "the US dollar discount rate converted to RMB by the inflation differential".
3. If they differ by more than 1pp: the report must state both discount rates, both per-share values and the source of the difference; showing only one of them is not allowed.
4. If the label changes under the comparison value: write "the conclusion depends on the discount rate", take the more cautious action, and lower the confidence level.

## 3. Discipline

- **Penalize risk only once**: either in the discount rate (an added premium) or in the cash flows (scenario probabilities). Penalizing in both (double counting) or in neither is prohibited.
- **Governance, VIE and liquidity risks are also counted only once**: the table above does not include such premiums. Once handled through a tail scenario or an explicit discount under section 8 of `markets-cn-hk.en.md`, they must not also raise the discount rate.
- **Perpetual g shares its source with the discount rate**: g does not exceed the risk-free rate in the same currency used in the discount rate; a discount rate built on low rates cannot be paired with a high g. If you believe long-term nominal growth is above the current rate, raise the risk-free rate to the same level and recompute the discount rate; raising only g is not allowed.
- Small-cap/liquidity premium: academically disputed; if used, list it explicitly and show a comparison sensitivity without the premium.
- Multi-currency businesses: match the cash-flow currency with the discount-rate currency; for A/H dual listings follow section 6 of `markets-cn-hk.en.md`: one enterprise value, two prices converted for their own markets.
- Write the reasons for the WACC value (each component's number) in the valuation chapter; the sensitivity table covers ±1pp.
