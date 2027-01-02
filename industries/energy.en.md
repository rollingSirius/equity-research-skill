# Energy Industry Deep Research Appendix

Applies to resource companies in oil and gas upstream, integrated energy, refining and chemicals, oilfield services, midstream pipelines/LNG and coal. For renewable power utilities use `industries/utilities.en.md` first; for metals mining use `industries/metals-mining.en.md`. If the company spans several segments, first split production, cost and capital expenditure by segment, then apply the matching framework to each.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Energy value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **An energy company's value is the sum of its assets, not a multiple of profit**. Upstream must be built as NAV asset by asset; valuing upstream on P/E is a methodological error.
- Commodity prices are exogenous and the company cannot control them. Research should focus on **what the company can control**: unit cost, capital efficiency, reserve replacement, asset quality and capital allocation.
- **Production growth has no value in itself**. What has value is growth in reserves per share, production per share and free cash flow per share. Production growth bought with share issuance or debt-funded M&A may destroy value.
- Spot, futures, realized price, benchmark differential and hedged prices **must not be mixed**. Revenue must be bridged layer by layer from the benchmark to the price actually realized.
- Reserve definitions must be stated: proved/probable/possible, SEC or PRMS standard, the benchmark price used and the effective date. Reserves on different definitions are not comparable.
- **Maintenance capex is the item most easily underestimated in energy**. The investment needed to hold current production must be estimated separately.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory filings and technical/reserve reports**: 10-K/20-F, reserve reports (SEC or independent third-party assessment), technical reports. Used to confirm reserves, decline rates, unit costs and abandonment obligations.
2. **Government energy and permit data**: for the US use the EIA API (oil, gas, power, inventories, production), BSEE and state regulators; globally use national energy ministries and permit databases.
3. **International agencies and exchanges**: supply-demand balances from the IEA, OPEC and JODI; exchange futures curves and benchmark prices.
4. **Company disclosure**: results, investor presentations, operating updates, reserve replacement disclosure.
5. **Commercial databases**: Rystad, Wood Mackenzie, S&P Commodity Insights, Argus and Kpler can supplement, but **the model/survey basis must be stated**.

### Fairness mechanism

- **Write out the price layers**: benchmark (WTI/Brent/HH/JKM) → quality differential → location differential → hedge effect → realized price. Every layer needs data.
- **Label reserves**: state proved developed / proved undeveloped / probable and the price assumption used in the assessment. A high price assumption inflates reserves.
- **The forward curve is a market anchor, not a forecast**: it can be one scenario, but the base scenario should use an explainable cycle price, with separate low-price/high-price stress tests.
- **Write counter-evidence first**: for example, "well inventory supports 10 years of development" must be tied to acreage, tiering by grade/productivity, well spacing and realized well productivity curves, not only to the company's statement.
- **Separate cycle from structure**: lower unit costs may be a deflation cycle (falling oilfield service prices) or better efficiency. They must be separated with operating efficiency metrics.
- **Avoid survivorship bias**: the peer set must include peers with high cost, high leverage and declining asset quality.

## 3. Energy value-driver tree

The value of an upstream resource company can be split into:

```text
asset NAV =
  Σ each asset (
      recoverable reserves
      × (realized price − unit cash cost − taxes/royalty)
      × production curve and decline rate
      − development capex
      − abandonment and environmental liabilities
    ) discounted
  + undeveloped resources (after a risk discount)
  + midstream/other assets
  − net debt
  − corporate-level expenses

Growth in value per share =
  reserve replacement ratio × asset quality
  × capital efficiency (investment per unit of production)
  − share dilution
  − losses from expensive M&A
```

The report answers at least:

- How much capex is needed to hold current production? Only the free cash flow left after that is truly distributable.
- What is the reserve replacement ratio? Are the replacement reserves better or worse than those depleted?
- At what percentile of the cost curve is full unit cost (including maintenance capex and abandonment)?
- Does the current FCF improvement come from higher prices or better operations? How much is left in the low-price scenario?
- Are shareholder returns (dividends + buybacks) sustainable in the low-price scenario?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to segment | Common traps |
|---|---|---|---|
| Production | Daily production (boe/d, mcf/d) | Upstream | **Growth may come from M&A rather than organic development** |
| Reserve life (R/P) | Reserves / annual production | Upstream | Separate proved developed and undeveloped |
| Reserve replacement ratio | Reserves added / production | Upstream | Replacement by acquisition and by drilling have different value |
| Decline rate | Natural decline rate | Upstream, shale | Shale declines steeply; holding production needs continued investment |
| Lifting cost | Unit operating cost | Upstream | Excludes maintenance capex; not full cost |
| F&D cost | Unit finding and development cost | Upstream | A three-year rolling figure is more meaningful than one year |
| Netback | Realized price − all costs | Upstream | State the scope of deductions |
| Breakeven price | Project/well breakeven price | Shale, projects | Half-cycle and full-cycle definitions differ enormously |
| Well inventory | Remaining drillable locations | Shale | **"Years of inventory" needs discounts for acreage, grade and spacing** |
| Well productivity | Initial production and EUR per well | Shale | Infill drilling causes well interference and lower productivity |
| D&C cost | Drilling and completion cost | Shale | Service costs swing widely over the cycle |
| Reinvestment rate | Capital expenditure / operating cash flow | Upstream | A high reinvestment rate means low free cash flow |
| Utilization / throughput | Run rate / volume processed | Refining | Read with the maintenance schedule |
| Crack spread | Cracking margin | Refining | **The theoretical spread is not actual profit** |
| Capture rate | Actual gross margin / theoretical spread | Refining | Reflects real operating ability |
| Turnaround | Maintenance schedule | Refining | Profit falls significantly in turnaround years |
| Contracted volume / MVC | Contracted volume / minimum volume commitment | Midstream, LNG | Look at remaining contract life and counterparty credit |
| Take-or-pay share | Share of take-or-pay contracts | Midstream, LNG | The core of cash flow visibility |
| Tariff escalator | Tariff adjustment mechanism | Midstream | Inflation linkage is important protection |
| Day rate / utilization | Day rate and fleet utilization | Oilfield services | Extremely cyclical |
| Backlog / book-to-bill | Orders on hand | Oilfield services | Look at order quality and cancellation terms |
| Cash cost | Unit cash cost | Coal | Match with coal type and haul distance |
| Abandonment obligation (ARO) | Decommissioning and environmental liabilities | All segments | Often underestimated, with cash spending far in the future |
| Hedge coverage | Share of production hedged | Upstream | Hedge gains and losses can hide fundamentals |

The 8 metrics that must be disclosed first: production and production per share, reserves and replacement ratio, decline rate, full unit cost (including maintenance capex), realized price bridge, maintenance capex, net debt and low-price coverage, shareholder return policy.

## 5. Financial model structure

### Production and revenue model

Model each asset/basin separately:

1. **Production model**: `opening production + new wells/new projects − natural decline − planned shutdowns/maintenance = closing production`. Capital expenditure is linked directly to holding production.
2. **Revenue model**: `volume × realized price`. Bridge realized price layer by layer from benchmark ± quality differential ± location differential ± hedge.
3. **Refining**: `throughput × utilization × (crack spread × capture rate)`, less the effect of maintenance.
4. **Midstream/LNG**: model contract cash flow, including the contract expiry schedule, customer credit, throughput, tariff escalators and returns on expansion projects. For LNG also split liquefaction fees, Henry Hub/oil price linkage, shipping cost and destination clauses.
5. **Oilfield services**: `fleet/rig count × utilization × day rate`, including backlog conversion and customer capex as a leading indicator.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; commodity price assumptions and their sources must be given explicitly.
- Use the forward curve as a market anchor (one scenario); the base scenario uses an explainable cycle price, with separate low/high price and differential stress tests.
- Shale companies must give the tiering of well inventory (first-tier/second-tier/third-tier acreage) and the matching breakeven prices.

### Cost, capital and liability model

- **Cost split**: cash operating cost, transport, taxes/royalty, maintenance capex, growth capex, abandonment spending and working capital, each modeled separately.
- **Maintenance capex**: separately estimate the capital expenditure needed to hold current production. `true free cash flow = operating cash flow − maintenance capex`. This is the most critical number in an energy company and the one most easily dressed up.
- **Hedging**: list hedge positions, prices, tenors and coverage. Hedge gains and losses must be discussed separately from underlying performance.
- **Abandonment and environmental liabilities (ARO)**: check adequacy of provisions, the discount rate assumption and the cash spending schedule. If methane emissions and carbon costs are regulated, they must enter cost.
- **Net debt and liquidity**: debt covenant tests, maturity schedule and refinancing risk in the low-price scenario.

### Limits on steady-state assumptions

- **Do not capitalize the terminal value at peak spot prices**. The terminal value must use a long-term equilibrium price, with the basis stated (marginal cost curve, historical range, supply-demand balance).
- If the reserve replacement ratio is below 100%, well inventory quality falls and the decline rate rises, you cannot also give production growth and low maintenance capex.
- Undeveloped resources must be included in NAV after a risk discount and must not be treated like developed reserves.
- Coverage of shareholder returns (dividends + buybacks) must be tested in the low-price scenario; returns cannot be promised on the high-price scenario.

## 6. Valuation methods

### Mandatory

1. **Asset NAV**: the main method for upstream. Model production, price, cost, tax, capex and abandonment asset by asset, discount and add up.
2. **Reverse NAV / DCF**: solve back from the current price for the long-term commodity price, production path or resource value the market implies, answering "what has the market already priced in".
3. **Normalized EV/DACF or EV/FCF**: use normalized cash flow at mid-cycle prices, not the current period.
4. **Commodity price sensitivity**: give the elasticity of NAV and FCF to price (how much NAV changes per $10/bbl).

### Optional

- **Segment SOTP**: value integrated energy companies by upstream, downstream, chemicals, midstream and trading.
- **Mid-cycle EBITDA**: for refining use EBITDA at the through-cycle average crack spread.
- **Contract cash flow DCF**: for midstream/LNG discount contracted cash flow and list the risk of the uncontracted part separately.
- **Replacement value**: when extremely undervalued, set a floor with asset replacement cost.

**Reserve value must deduct development capex, development time, tax, royalty and end-of-life abandonment liabilities**: resources in the ground are not shareholder value.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Segment: upstream, integrated, refining, midstream, oilfield services and coal cannot be mixed.
- Resource type and basin: shale, conventional, deepwater, oil sands and LNG differ in cost structure and decline profile.
- Oil/gas mix: price exposure is completely different for oil-weighted and gas-weighted companies.
- Cost curve position: resilience over the cycle differs enormously between low-cost and high-cost producers.
- Balance sheet and hedging: level of net debt/EBITDA and hedge coverage.

Exclusions must be explained: if a company looks like a peer but its resource type, cost percentile or oil/gas mix clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

After results you must build: a **production bridge**, **realized price bridge** (benchmark/differential/hedge), **unit cost bridge**, **capex bridge** and **net debt bridge**. Explain item by item the earnings capture relative to the benchmark commodity price.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do production, realized price, unit cost, EBITDA and FCF differ from consensus? |
| Production bridge | Does the increase come from new wells, new projects, M&A or slower decline? Did production per share grow? |
| Price bridge | How did the differential between realized and benchmark price change? How much did hedging contribute? |
| Unit cost | Did cost fall through efficiency, service price deflation or dilution over more volume? |
| Earnings capture | Did the conversion of benchmark prices into actual earnings worsen? |
| Capex | How much is maintenance and how much growth capex? Is the true cost of holding production underestimated? |
| Reserves and wells | Did the reserve replacement ratio, well inventory quality or well productivity decline? |
| Project progress | Are cost and start-up dates of large projects (LNG, deepwater) slipping? |
| Midstream contracts | Did contract expiry, customer credit or tariff adjustments change? |
| Capital return | Are dividends and buybacks sustainable in the low-price scenario? |
| Call | Did the wording on the price environment, service costs, resource quality and capital discipline weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade commodity prices, capital discipline, asset quality or shareholder returns? |

Remove market and commodity price effects from the price reaction after results: if the company rises 6% but higher oil prices lift the energy sector 4% over the same period, the company-specific reaction is about +2%.

## 8. Moat and competitive judgment

Energy is a commodity business, and its moat is essentially **cost curve position and asset life**. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Cost curve percentile | Full cost in a low percentile of the global cost curve; still profitable at the cycle low | A high-cost producer with negative cash flow at low prices |
| Resource quality and life | Long reserve life in prime acreage; low decline rate | Core acreage already developed; what remains is marginal |
| Inventory depth | Economic well inventory supports years of development and is tiered and verified | "Years of inventory" without quality tiering or a spacing discount |
| Infrastructure and logistics | Own pipelines, terminals and processing reduce differential losses | Depends on third-party transport; large location differential |
| Contract quality (midstream/LNG) | Long-term take-or-pay contracts with strong counterparties | Contracts about to expire or counterparty credit worsening |
| Capital discipline | No blind expansion or expensive M&A at past high prices | Expands with the cycle and buys at price peaks |
| Operating execution | Projects delivered on time and budget; capture rate consistently better than peers | Repeated project overruns and delays |
| Balance sheet resilience | Low leverage; can keep dividends and investment in the low-price scenario | High leverage; relies on high prices to meet covenants |

A qualitative moat must be cross-checked with financial evidence: if "a low-cost producer" is claimed while full cost (including maintenance capex) is above the peer median, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- Production grows but **reserves per share or FCF per share fall**: growth was bought with dilution.
- Maintenance capex is packaged as "growth investment", inflating distributable free cash flow.
- Unrisked resources (rather than reserves) are used to support NAV.
- Large M&A or buybacks at high commodity prices while adding leverage.
- Hedge gains and losses hide deterioration in the underlying business, or the hedge ratio falls when prices are low.
- Under-provisioning of abandonment, environmental and methane abatement liabilities.
- Midstream customer credit worsens, or contracts expire together without renewal.
- Repeated slippage in cost and start-up dates of large projects.
- The price assumption used in the reserve assessment is well above the current forward curve.
- Infill drilling lowers productivity per well at a shale company, but forecasts still use the old curve.

### Disconfirming-evidence checklist

Every energy report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Production or production per share falls for N consecutive quarters.
- Full unit cost rises by more than a threshold, or the cost curve percentile slips.
- Reserve replacement ratio below 100% for consecutive periods.
- A key project overruns its budget by more than a set share or is delayed beyond a set period.
- Net debt/EBITDA breaches the covenant threshold in the low-price scenario.
- Shareholder return coverage is below 1 in the low-price scenario.

### Common misjudgments

- **Applying a mid-range P/E to profit at current high prices** while ignoring the commodity price cycle.
- Treating operating cash flow as free cash flow while ignoring the capex needed to hold production.
- Treating production growth as value creation while ignoring per-share figures and the source of capital.
- Treating resources as reserves, and reserves as shareholder value (ignoring development cost, taxes and time).
- Treating the theoretical crack spread as refinery profit while ignoring the capture rate.
- Treating stable cash flow from hedging as operating ability.
- Treating stable midstream EBITDA as risk-free while ignoring customer credit and contract expiry.
- Capitalizing the terminal value at peak prices.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, an energy report must add the following tables or paragraphs:

### Asset / basin map

| Asset/basin | Share of production | Reserves | Remaining life | Decline rate | Full unit cost | Breakeven price |
|---|---:|---:|---:|---:|---:|---:|

### Reserve and decline table

| Item | Current period | Prior period | Notes |
|---|---:|---:|---|
| Proved developed reserves | | | |
| Proved undeveloped reserves | | | |
| Reserve replacement ratio | | | |
| Natural decline rate | | | |
| Economic well inventory (tiered) | | | |

### Price / differential / hedge bridge

| Layer | Current period | YoY | Notes |
|---|---:|---:|---|
| Benchmark price | | | |
| Quality differential | | | |
| Location differential | | | |
| Hedge effect | | | |
| Realized price | | | |
| Earnings capture rate | | | |

### Unit economics and maintenance capex

| Metric | Current period | Position vs. peers | Source |
|---|---:|---|---|
| Unit cash operating cost | | | |
| Taxes / royalty | | | |
| Maintenance capex (per unit) | | | |
| Full unit cost | | | |
| True FCF (operating cash flow − maintenance capex) | | | |

### Commodity price sensitivity and capital return stress test

| Scenario | Commodity price | NAV | FCF | Net debt/EBITDA | Dividend + buyback coverage |
|---|---:|---:|---:|---:|---:|
| Bear (low price) | | | | | |
| Base (mid-cycle) | | | | | |
| Bull (high price) | | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not the current commodity price, but the long-term equilibrium price assumption X, and whether full unit cost can be held at Y at that price."
- "After deducting the capex needed to hold production, true free cash flow is ...; coverage of the current shareholder return policy in the low-price scenario is ..."
- "If any core metric among production / unit cost / reserve replacement / project progress / net debt triggers the following thresholds, I will lower my long-term assumptions: ..."
