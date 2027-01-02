# Insurance Industry Deep Research Appendix

Applies to property and casualty insurance, life insurance, health insurance, reinsurance, insurance brokerage and composite insurance groups. Split by line of business first; underwriting risk, asset-liability duration and capital regimes differ, so "premium growth" alone cannot judge quality. If the group also has large asset management or banking businesses, first split profit and capital usage by segment, then apply this appendix only to the insurance part.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Insurance value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- First determine the business mix: the economics of P&C, life/annuity, health, reinsurance and brokerage are completely different, and **the same set of KPIs or valuation multiples must not be shared across them**.
- The core of insurance research is not premium growth but **whether underwriting is profitable, reserves are adequate and capital is distributable**. Premium growth at inadequate pricing destroys value.
- Separate underwriting profit from investment income. A model that covers underwriting losses with investments fails on both sides when rates fall or a credit event hits.
- Accounting definitions differ enormously: IFRS 17 and US GAAP (LDTI), statutory and group statements, EV and book value. Bridge them before comparing across markets.
- Every "profit improved" conclusion must first answer: does it come from current underwriting, prior-year reserve releases, investment income or actuarial assumption changes?
- Reserves are estimates, not facts. Any judgment on earnings quality must rest on the reserve development triangle.

## 2. Sources and fairness mechanism

### Source priority

1. **Statutory filings and solvency reports**: for the US use state regulators/NAIC statutory statements, RBC and IRIS; for the EU SFCR/Solvency II; for China the National Financial Regulatory Administration and company solvency reports; for Hong Kong HKIA. Used to confirm statutory capital, reserve adequacy and distributability.
2. **Company accounts and actuarial disclosure**: annual reports, EV reports, CSM roll-forward, reserve development triangles, sensitivity analysis.
3. **Regulatory and industry data**: industry premium statistics, rate filings, public information from catastrophe modelers (such as RMS/Verisk), industry loss estimates.
4. **Call transcripts**: track changes in management's wording on the rate cycle, reserve adequacy, catastrophe budget, reinsurance cost and capital return.
5. **Peer disclosure and third parties**: used to build the peer set and reasonable ranges; sell-side research is only a supplement and must not replace primary disclosure.

**RBC / solvency ratios are regulatory intervention tools, not a stand-alone ranking metric across companies**: values under different capital regimes cannot be compared directly.

### Fairness mechanism

- **Definition first**: whether combined ratio includes catastrophes, includes prior-year development, and is net or gross differs by company. Write the definition at first use; if undisclosed, write "company definition not obtained".
- **Separate current and prior years**: underwriting profit must be split into the current accident year and prior-year development. Looking only at the total combined ratio is seriously misleading.
- **Underwriting alongside investment**: any "ROE improved" conclusion must also state how much underwriting margin, investment yield and capital leverage each contributed.
- **Write counter-evidence first**: for example, "the pricing cycle is turning up" must be tied to rate change, retention and new-business loss ratio, not only to management's description.
- **Avoid survivorship bias**: the peer set must include peers with good underwriting discipline, cyclically pressured peers and peers that have had reserve problems.
- **Separate cycle from structure**: a better combined ratio may be a hard-market cycle or better risk selection. It must be judged with rates, exposure, loss trend and peer comparison.

## 3. Insurance value-driver tree

The intrinsic value of an insurer can be split into:

```text
Equity value =
  adjusted net assets (P&C) or embedded value EV (life)
  + value of future new business (VNB × growth and duration)
  × underwriting profitability (through-cycle combined ratio or MLR)
  × float size and cost advantage
  × risk-adjusted return on the investment portfolio
  × capital efficiency and distributability
  − risk of reserve deficiency (tail)
  − catastrophe and concentration exposure
  − regulatory capital constraints and assumption-change risk
```

The report answers at least:

- Is underwriting profitable on its own (combined ratio < 100 or a sustainable MLR)? Or is it subsidized by investments?
- Is the cost of float positive or negative? Can its size grow with the business?
- Is reserve development consistently favorable, neutral or adverse? Have years of favorable releases already used up the cushion?
- Was the higher investment yield bought with lower credit quality, duration mismatch or less liquidity?
- Can group capital be moved up to the holding company and really distributed to shareholders?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to line | Common traps |
|---|---|---|---|
| GWP / NWP | Gross/net written premium | P&C, reinsurance | The gross-net gap shows reliance on reinsurance; list separately |
| Earned premium | Premium earned | P&C, health | The lag from written premium distorts ratios in growth periods |
| Loss ratio | Claims / earned premium | P&C, reinsurance | Split current accident year and prior-year development |
| Expense ratio | Expenses / earned premium | P&C, reinsurance | List commissions and administrative expenses separately |
| Combined ratio | loss ratio + expense ratio | P&C, reinsurance | **Only below 100 is underwriting profitable**; a low value may come from prior-year releases |
| Prior-year development | Adjustment to prior-year reserves | P&C, reinsurance | Continued favorable releases may use up future buffers |
| Cat loss ratio | Catastrophe losses / earned premium | P&C, reinsurance | One year without catastrophes does not prove the result is sustainable; normalize with a multi-year average |
| Rate change | Change in renewal rates | P&C, reinsurance | Confusing it with exposure growth is a common error |
| Retention | Renewal rate | P&C, brokerage | High retention bought with price cuts is a negative signal |
| APE | Annual premium equivalent | Life | A sales-volume metric, not value |
| VNB / NBV | Value of new business | Life | Highly dependent on assumptions (discount rate, lapse, mortality) |
| VNB margin | VNB / APE | Life | Strongly affected by product mix |
| CSM | Contractual service margin (IFRS 17) | Life | Assumption changes can lift CSM with no real improvement in cash flow |
| EV | Embedded value | Life | Assumptions and sensitivity must be audited; unaudited EV has low credibility |
| Lapse / surrender rate | Policy surrender rate | Life | A surge of surrenders when rates rise forces asset sales |
| Spread | Investment yield − guaranteed cost | Life, annuity | Guaranteed rates are a rigid liability; the spread can turn negative |
| Membership | Number of insured members | Health | Margins differ widely by member mix (commercial/government) |
| MLR | Medical claims / premium | Health | Affected by risk adjustment, seasonality and policy |
| Organic growth | Revenue growth excluding M&A | Brokerage | M&A-driven growth must be restated separately |
| FCF conversion | FCF / EBITDA | Brokerage | Adjusted EBITDA often excludes recurring expenses |
| Solvency ratio | Statutory capital / minimum requirement | All lines | Group and statutory entity definitions differ; judge transferability separately |
| ROE / ROTCE | Net income / equity | All lines | Catastrophes and reserve development must be normalized |

The 8 metrics that must be disclosed first (select by line): combined ratio (split current vs prior year), rate change, reserve development, catastrophe losses, VNB/CSM (life), MLR (health), investment portfolio mix and duration, solvency ratio.

## 5. Financial model structure

### Underwriting and revenue model

Choose drivers by line of business:

1. **P&C**: `exposure units × rate = written premium` → earned premium → loss ratio split into current accident year and prior-year development → plus expense ratio → combined ratio.
2. **Life**: `APE × VNB margin = VNB`; for the in-force book use the CSM roll-forward (new business, release, assumption changes, interest accretion) and analysis of EV movement.
3. **Health**: `members × premium per member = premium revenue`; on the cost side use `medical cost trend × utilization × unit price`.
4. **Reinsurance**: model by contract type (proportional/excess of loss), including limits, attachment points, reinstatement terms and the renewal pricing cycle.
5. **Brokerage**: `commission rate × premium placed + fee income`, split into organic growth and M&A.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; catastrophe losses use a multi-year average, not the current actual figure.
- P&C must do accident-year/underwriting-year triangles, a frequency/severity breakdown, reserve development and reinsurance recoverables; separate current-year underwriting from prior-year releases.
- Life must do asset-liability duration matching, guaranteed rates, spread, lapse and reinvestment yield; check the effect of accounting changes (LDTI/IFRS 17).

### Investment, reserve and capital model

- **Investment portfolio**: split by credit rating, duration, liquidity, commercial real estate/alternative assets and unrealized gains and losses. **A higher yield may have been bought with lower credit quality or less liquidity** and must be judged separately.
- **Duration matching**: life liabilities have long duration, and the asset-liability gap hits economic value directly when rates move. The gap must be quantified.
- **Reserve adequacy**: use development triangles to judge the direction and size of bias in past reserve estimates; with continued favorable development, beware that the buffer may be running out.
- **Reinsurance**: check counterparty concentration, collateral arrangements, contract terms, limits/attachment points and the renewal price trend. Higher reinsurance cost directly squeezes net retained profit.
- **Capital bridge**: split operating earnings, market movements, model/regulatory changes, dividends and buybacks, and M&A; also look at capital transferability between the group and statutory entities.

### Limits on steady-state assumptions

- A high-quality P&C insurer can keep its combined ratio below 100 for a long time, but this must be supported by risk selection, pricing discipline and expense efficiency, not by continued prior-year releases.
- If reserves keep developing adversely, catastrophe exposure rises and reinsurance cost worsens, you cannot also give a low combined ratio, high growth and high dividends.
- If high VNB growth in life relies on aggressive assumptions (high discount rate, low lapse), sensitivity must be run and confidence lowered.
- The investment yield assumption must not exceed the current portfolio's reinvestment yield plus a reasonable spread, and must be consistent with credit risk exposure.

## 6. Valuation methods

### Mandatory

1. **P&C: P/B or P/TBV matched to normalized ROE**, plus dividend discount/residual income. Catastrophe losses and reserve releases must be normalized over the cycle.
2. **Life: P/EV and a VNB multiple**. `equity value ≈ adjusted EV + VNB × new business multiple`. EV assumptions, sensitivity, cost of capital and distributable cash must be audited.
3. **Health: normalized P/E or P/FCF** + three scenarios for members/rates/medical cost.
4. **Reverse valuation**: derive at least the combined ratio, normalized ROE, VNB growth or medical cost trend implied by the current price, answering "what has the market already priced in".

### Optional

- **SOTP**: use when a composite insurance group has P&C, life, health and asset management together; give each segment its own capital usage and multiple.
- **Brokerage: EV/EBITDA or EV/FCF** can be used (brokerage is a capital-light service business that bears no underwriting risk), but M&A, equity incentives and leverage must be restated.
- **Liquidation/adjusted net assets**: when deeply discounted, set a floor with adjusted net assets after the reserve gap, unrealized investment losses and goodwill.

**A discount to book value cannot automatically be equated with undervaluation**: if normalized ROE is below the cost of equity, the discount is reasonable.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Business mix: P&C commercial, P&C personal, life, health, reinsurance and brokerage cannot be mixed.
- Risk appetite: reserve uncertainty differs enormously between long-tail lines (liability, workers' compensation) and short-tail lines (auto, property).
- Geography and regulation: capital regime (Solvency II / RBC / C-ROSS), strictness of rate regulation, regions of catastrophe exposure.
- Cycle position: hard market/soft market, rates rising/falling.
- Capital status: how much excess solvency there is and the capacity to return capital.

Exclusions must be explained: if a company looks like a peer but its business mix, duration profile or capital regime clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

Earnings mode must answer "what did these results change", not just list beats/misses.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do premiums, combined ratio, investment income, EPS and EV/VNB differ from consensus and guidance? |
| Underwriting profit bridge | How much did the current accident-year loss ratio and prior-year reserve development each contribute? Is underwriting still profitable without releases? |
| Premium volume/price bridge | Does growth come from rates, exposure growth, new customers or M&A? Do rates cover the loss trend? |
| Catastrophes and normalization | Where are this period's catastrophe losses relative to the full-year budget and the multi-year average? |
| Reserves | Does the development triangle show an accident year that keeps deteriorating? Did management change assumptions? |
| Life only | Do changes in VNB, CSM and EV come from new business, assumption changes, market movements or operating variance? |
| Health only | Does the MLR change come from utilization, unit price, risk adjustment or member mix? |
| Investments | Did a higher yield come with lower credit quality, longer duration or less liquidity? How much did unrealized gains and losses change? |
| Capital | Is the solvency change driven by operations, markets or models? Can statutory entities upstream dividends? |
| Guidance | Does guidance for combined ratio, catastrophe budget, VNB growth or capital return change the long-term model? |
| Call | Did the wording on the rate cycle, reserve adequacy, reinsurance cost and competitive intensity weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade the rate cycle, reserve risk, investment income or capital return? |

Remove market and peer performance from the price reaction after results: if the company rises 7% but the insurance stock index rises 4% the same day, the company-specific reaction is about +3%.

## 8. Moat and competitive judgment

Insurance is a commodity business, so the moat cannot just be "a good brand". Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Underwriting discipline | Actively shrinks premiums in soft markets; through-cycle combined ratio consistently better than peers | Still chases share growth in a soft market |
| Data and pricing ability | Proprietary data and pricing models keep loss ratios lower on similar risks | Prices from the industry rate table with no differentiation |
| Distribution control | Direct, captive agents or deeply embedded channels; low and stable acquisition cost | Depends on third-party brokers; weak bargaining power |
| Cost of float | Long-run cost of float negative or very low, and the float can grow | Cost of float above the risk-free rate |
| Scale and reinsurance bargaining | Scale brings reinsurance cost and expense ratio advantages | Large scale, but an expense ratio no better than peers |
| Risk selection | Information advantage in specific niches (specialty lines) | Spread across all lines with no leading niche |
| Capital resilience | Can still expand underwriting after catastrophes/credit events (countercyclical ability) | Forced to shrink or issue shares after an event |

A qualitative moat must be cross-checked with financial evidence: if "excellent underwriting discipline" is claimed while the current accident-year loss ratio is above peers and profit is held up by prior-year releases, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- Reserves keep developing adversely, especially in long-tail lines (liability, workers' compensation, medical malpractice).
- Premium growth is clearly faster than capital growth and pricing improvement, suggesting looser underwriting.
- Combined ratio is below 100 but relies entirely on prior-year releases; the current accident year actually loses money.
- Rapid rise in the share of high-yield/illiquid/alternative assets in the investment portfolio.
- Life surrender rates and guaranteed costs rise together, especially when rates rise quickly.
- Reinsurance costs rise, attachment points go up or limits tighten, while the company does not adjust pricing or retention.
- Group capital ratios look healthy but statutory entity capital cannot be distributed (trapped capital).
- Actuarial assumptions change often, and always in the direction that helps current profit.
- Insufficient disclosure of catastrophe models and climate exposure, or models not updated to the latest version.
- Health MLR keeps rising while rate filings are limited by regulators.

### Disconfirming-evidence checklist

Every insurance report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Current accident-year combined ratio (excluding prior-year development) breaks a threshold.
- Reserve development turns from favorable to adverse, or an accident year worsens for N consecutive periods.
- Surrender rate / MLR exceeds a threshold.
- Solvency ratio falls below management's target range.
- Unrealized losses in the investment portfolio exceed a certain share of equity.
- Reinsurance costs rise by more than premium rates.

### Common misjudgments

- Treating a low combined ratio as strong underwriting while ignoring the contribution of prior-year releases.
- Treating high profit in a single catastrophe-free year as sustainable without multi-year normalization.
- Treating high premium growth as better operations while ignoring that it may be share-grabbing in a soft market.
- Treating EV or CSM growth as value creation while ignoring the contribution of assumption changes.
- Treating a high investment yield as skill while ignoring lower credit quality and duration risk.
- Treating a discount to book value as undervaluation while ignoring normalized ROE below the cost of equity.
- Treating adequate group solvency as available to shareholders while ignoring limits on moving statutory entity capital.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, an insurance report must add the following tables or paragraphs:

### Insurance KPI table (select by line)

| Metric | Latest value | YoY/QoQ | 8-quarter trend | Position vs. peers | Source and definition |
|---|---:|---:|---|---|---|
| Premium growth (rate vs exposure) | | | | | |
| Combined ratio (current / prior-year split) | | | | | |
| Catastrophe losses (vs multi-year average) | | | | | |
| Reserve development | | | | | |
| VNB / CSM / EV (life) | | | | | |
| MLR / members (health) | | | | | |
| Investment yield and portfolio mix | | | | | |
| Solvency ratio | | | | | |
| Normalized ROE | | | | | |

### Reserve and capital bridge

| Item | Opening | Components of change | Closing | Source |
|---|---:|---|---:|---|
| Reserve balance | | New provisions / prior-year development / claims paid | | |
| CSM (life) | | New business / release / assumption changes / interest | | |
| Solvency capital | | Operating earnings / market movements / model changes / dividends | | |
| Unrealized gains and losses on investments | | Rates / credit spreads / equities | | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Normalized combined ratio or MLR | | | | |
| Normalized ROE | | | | |
| Catastrophe loss ratio (multi-year average) | | | | |
| VNB growth (life) | | | | |
| Cost of equity (COE) | | | | |
| Warranted P/B or P/EV | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this period's profit, but its current-year underwriting ability excluding prior-year releases, and whether the reserve buffer is adequate."
- "If any core metric among combined ratio / reserve development / surrender rate or MLR / solvency triggers the following thresholds, I will lower my long-term assumptions: ..."
- "The normalized combined ratio and ROE implied by the current price are ...; I consider this implied requirement reasonable/aggressive/conservative because ..."
