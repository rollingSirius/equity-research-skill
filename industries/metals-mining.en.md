# Metals/Mining Industry Deep Research Appendix

Applies to miners of base metals, precious metals, battery metals, iron ore and coal, and to smelting and processing. Features: **price takers + depleting assets**. Core formula: value = commodity price assumption × cost curve position × reserve life. For oil and gas resource companies use `industries/energy.en.md`.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Mining value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Miners have no pricing power**. Half of the research is on the commodity itself: supply-demand balance, cost curve (**90th-percentile cash cost is the long-term price anchor**), inventory cycle and substitutes.
- **NAV is the main framework**: mine-by-mine DCF added up − net debt − closure/reclamation liabilities. **Mine life is finite, and an infinite perpetuity assumption is never allowed**: this is the most fundamental difference between mining and manufacturing.
- **Cost curve position decides survival**: miners in the first/second cost quartile can get through the cycle; a fourth-quartile miner is in essence a call option on the commodity price, with a completely different valuation framework.
- For precious metals miners also look at AISC and the reserve replacement ratio; **an exploration company is a portfolio of options, not a cash-flow asset**, and DCF must not be its main valuation.
- Falling grade is a law of nature in mining. Holding production while grade falls means unit cost must rise, and this must be modeled explicitly.
- Political and tax risk is a first-order variable in mining; discount it separately by the country where each mine is located.

## 2. Sources and fairness mechanism

### Source priority

1. **Technical reports**: NI 43-101 (Canada), JORC (Australia) and SK-1300 (US) are the **first-hand authoritative sources** for reserves, grade, cost and mine plans. Annual report reserve tables need year-by-year reconciliation.
2. **Regulatory filings and company disclosure**: annual reports, quarterly reports, production reports, reserve updates, site visit materials.
3. **Commodity market data**: inventories and prices at LME/COMEX/SHFE, SHFE warehouse receipts, exchange positions.
4. **Cost curve data**: global cost curves from Wood Mackenzie and CRU (mostly paid); public substitutes include a cross-company summary of peers' AISC disclosure.
5. **Official statistics**: USGS minerals yearbook, national customs imports and exports, industry association production statistics.

### Fairness mechanism

- **The reserve definition must be stated**: Proven & Probable (P&P, reserves) and Measured/Indicated/Inferred (M&I&I, resources) are completely different concepts. **Resources are not mineable reserves**.
- **Reserve price assumption**: reserve calculations depend on a commodity price assumption. **Raising the price assumption can "create" reserves**, so the prices used in past reserve reports must be checked.
- **Unify the cost definition**: the definitions of C1 cash cost, AISC (all-in sustaining cost) and total cost differ enormously, and **by-product credit treatment is especially inconsistent**. Unify before comparing companies.
- **Write counter-evidence first**: for example, "a low-cost producer" must be tied to the industry percentile of AISC, the grade trend and maintenance capex, not only to the company's C1 cost.
- **Separate cycle from structure**: higher unit cost may be the inflation cycle, or structural factors such as falling grade or deeper mines. They must be separated with grade and strip ratio data.
- **Avoid survivorship bias**: the peer set must include high-cost miners and mines already shut because of falling prices.

## 3. Mining value-driver tree

```text
NAV = Σ each mine [ production × (realized price − AISC) × remaining life, discounted year by year ]
      + options on exploration/undeveloped resources (after a risk discount)
      − net debt
      − reclamation and closure liabilities
      − corporate-level expenses

Growth in value per share =
  reserve replacement ratio (exploration or acquisition)
  × resource quality (grade, strip ratio, metallurgical recovery)
  × ability to hold the cost curve percentile
  − share dilution
  − M&A losses at the cycle peak
```

The report answers at least:

- In which percentile of the global cost curve is the company's AISC? Can that percentile keep cash flow positive when prices fall?
- What is the remaining life of each mine? What is left after the weighted average life ends?
- What is the grade trend? How much extra ore must be processed to hold current production (and at what extra cost)?
- How much is maintenance capex? What is true free cash flow after deducting it?
- What is the reserve replacement ratio? Are the grade and cost of new reserves better or worse than existing assets?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Research use | Common traps |
|---|---|---|---|
| Production guidance | By mine and metal | Revenue base | **Falling grade is often hidden by total production** |
| Grade | Metal content per unit of ore | Root driver of cost and production | Mining high-grade zones first (high-grading) draws down the future |
| Strip ratio | Waste / ore | Cost driver of open-pit mines | Rises with mining depth |
| Recovery rate | Metallurgical recovery | Actual output | Changes in ore type lower recovery |
| **C1 cash cost** | Direct cash operating cost | Judging short-term shutdown | **By-product credit treatment differs widely** |
| **AISC** | All-in sustaining cost (including maintenance capex, reclamation and corporate expenses) | **Core competitiveness metric** | Definitions still differ by company; check them |
| Cost curve percentile | Position of AISC on the global curve | Ability to survive the cycle | The first/second quartile can get through the cycle |
| P&P reserves | Proven + probable reserves | Mineable resources | **Depends on the price assumption** |
| M&I&I resources | Measured/indicated/inferred resources | Potential resources | **Not mineable reserves** |
| Reserve life | Reserves / annual production | Asset duration | Decides the length of the explicit DCF period |
| Reserve replacement ratio | Reserves added / reserves depleted | Sustainability | Replacement by acquisition and by exploration have different value |
| Maintenance capex | Investment to hold current capacity | Deduction for true FCF | **Below depreciation year after year is a danger signal** |
| Growth capex | Expansion/new-build investment | Future capacity | Assess returns separately |
| Realized price | Actual selling price | Revenue | Gap to the benchmark (grade penalties, freight, processing fees) |
| TC/RC | Treatment and refining charges | Smelting, concentrate sales | Affects net revenue of concentrate producers |
| Hedge position | Production and prices locked in | Price exposure | **Hedges cap the upside in a bull market** |
| Reclamation/closure liabilities | Mine closure obligations | Hidden liabilities | **An aggressive discount rate understates the liability** |
| Country risk | History of resource nationalization and windfall taxes | Discount factor | Assess separately by country of each mine |
| Community/environmental conflict | ESG and permit risk | Shutdown risk | Escalation can cause a long shutdown |

The 8 metrics that must be disclosed first: production and grade by mine, AISC and cost curve percentile, P&P reserves and life, reserve replacement ratio, maintenance capex, realized price and gap to benchmark, reclamation liabilities, country risk exposure.

## 5. Financial model structure

### Production and revenue model

**Must be modeled mine by mine**; combining is not allowed:

1. **Production**: `ore processed × grade × recovery = metal production`. Grade changes each year with the mine plan and must not be a fixed value.
2. **Revenue**: `production × realized price`. Realized price is the benchmark less grade penalties, freight, TC/RC and hedge effects.
3. **Mine life**: calculate remaining years from P&P reserves and annual capacity. **The explicit DCF period runs to the end of mine life, with no terminal value afterwards** (or only residual value/reclamation spending).
4. **Undeveloped projects**: model by development probability, construction period, capital expenditure and cash flow after start-up; include after a risk discount.
5. **Exploration assets**: treat as options; they do not enter the base DCF.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- The explicit period covers the full life of the main mines.
- The grade trend must be given explicitly and linked with unit cost.
- The source of commodity price assumptions must be stated (forward curve, long-term incentive price, institutional forecasts).

### Cost, capital and liability model

- **Cost structure**: split by mine into cash operating cost, royalties, transport, TC/RC, maintenance capex and corporate expenses, adding up to AISC.
- **Cost linked to grade**: when grade falls, more ore must be processed for the same metal production, so unit cost must rise. This link must be modeled; cost cannot be assumed constant.
- **Maintenance capex**: estimate separately. **True free cash flow = operating cash flow − maintenance capex**. Below depreciation year after year signals that capacity is being drawn down.
- **Reclamation and closure liabilities**: check adequacy of provisions, the discount rate assumption and the cash spending schedule. **An aggressive discount rate systematically understates the liability**.
- **Hedging**: list positions, prices, tenors and coverage. Hedges cap the upside in a bull market.
- **Country taxes**: model royalties, windfall taxes and export restrictions separately by the country of each mine.

### Limits on steady-state assumptions

- **Making the spot price perpetual is prohibited**. The long-term price should be anchored to the **incentive price**, the price needed to support new supply, usually the 90th percentile of the cost curve plus a reasonable return.
- Cash flow ends when mine life ends; **assuming an infinite perpetuity is not allowed**. If reserves are assumed to be replaced continuously, replacement cost and grade assumptions must be given.
- If grade falls, the strip ratio rises and maintenance capex increases, you cannot also assume flat cost and production growth.
- A fourth-quartile miner must not get the same valuation multiple as a low-cost miner: the former shuts down when prices fall.

## 6. Valuation methods

### Mandatory

1. **NAV / P/NAV (main method)**: mine-by-mine DCF added up. Commodity prices use **two anchors, the forward curve + the long-term incentive price**; **making spot perpetual is prohibited**.
2. **Cost curve positioning**: state the percentile of the company's AISC on the global cost curve, which decides its ability to survive the cycle and its valuation center.
3. **Commodity price sensitivity (mandatory)**: the elasticity of FCF and NAV to a ±20% commodity price. **For highly leveraged miners elasticity can reach 3–5 times**.
4. **Mid-cycle earnings × mid-range EV/EBITDA**: as a cross-check on NAV, listing spot and long-term price scenarios separately.

### Optional

- **Historical P/NAV range**: compare with the historical P/NAV premium/discount range of the company and peers.
- **Replacement value**: the capital expenditure to build the same capacity, as a floor reference when extremely undervalued.
- **Option pricing**: use an option framework, not DCF, for exploration companies and undeveloped projects.
- **Value per unit of resource**: `EV / resources` as a rough cross-company comparison, not a main valuation.

**Political/tax risk is discounted separately by the country of each mine**: the record of resource nationalization, windfall taxes and export bans is an important input.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Metal type: cycle drivers are completely different for precious metals, base metals, battery metals, iron ore and coal.
- Cost curve percentile: valuation frameworks differ for low-cost and high-cost miners.
- Asset stage: producing, under construction, exploration.
- Mine life and reserve quality: long-life quality mines vs short-life marginal mines.
- Country risk: assets in OECD countries vs high-risk jurisdictions.

Exclusions must be explained: if a company looks like a peer but its cost percentile or country risk clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

| Module | Must-ask questions |
|---|---|
| Surprise | Where do production, AISC, realized price, EPS and FCF differ from consensus and guidance? |
| Production and grade | Does the production change come from volume processed, grade or recovery? Is grade falling as planned? |
| High-grading or not | Are high-grade zones mined first to flatter short-term cost? |
| AISC QoQ | Does the cost change come from grade, strip ratio, inflation, FX or dilution over more volume? |
| Realized price | How did the gap to the benchmark change? How large is the hedge effect? |
| Maintenance capex | Was it held down to flatter FCF? What is its ratio to depreciation? |
| Project progress | Are projects under construction over budget or delayed? Is capital intensity rising? |
| Reserve update | Do reserve changes come from exploration, reassessment or a changed price assumption? |
| Reclamation liabilities | Did provisions or the discount rate assumption change? |
| Capital allocation | Is the company paying peak dividends or doing large M&A at high prices? |
| ESG/community | Is there escalating risk of shutdowns, permits or community conflict? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade commodity prices, cost control, project progress or capital return? |

Remove market and commodity price effects from the price reaction after results: if the company rises 7% but higher metal prices lift the sector 5% over the same period, the company-specific reaction is about +2%.

## 8. Moat and competitive judgment

Mining is a pure commodity business, and its moat comes only from **resource endowment and cost position**. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Cost curve percentile | AISC in the global first/second quartile; still generates cash at price lows | Fourth-quartile cost; forced to shut at low prices |
| Resource grade and scale | High grade, large scale, low strip ratio | Low grade, deep, high strip ratio |
| Mine life | Long weighted average life; no near-term depletion risk | The main mine has a short remaining life and no successor |
| Infrastructure | Own rail, port and power lower transport cost | Depends on costly and unstable third-party logistics |
| Country and permit stability | OECD jurisdiction, stable permits, predictable tax | High-risk jurisdiction with a history of nationalization or windfall taxes |
| By-product mix | By-product credits significantly lower the main metal's cost | A single metal with no cost cushion |
| Project execution | Past projects started up on budget and on time | Repeated overruns and delays |
| Capital discipline | No expensive M&A or over-expansion at high prices | Expands with the cycle; acquires at the peak |

A qualitative judgment must be cross-checked with financial evidence: if "a low-cost producer" is claimed while AISC is above the peer median or grade keeps falling, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- **The price assumption for reserves is raised every year**: reserves are "created" by price rather than exploration.
- **Maintenance capex is below depreciation year after year**; capacity is being drawn down.
- High-grade zones are mined first (high-grading) to lower short-term AISC at the cost of the mine's overall economics.
- Large M&A or sharply higher dividends at high commodity prices.
- An aggressive discount rate for reclamation and closure liabilities, or provisions clearly below peers.
- Escalating community, environmental or indigenous conflict that may cause permit withdrawal or a long shutdown.
- Production guidance is held but grade guidance is cut, without raising cost guidance.
- The hedge ratio is low at low prices and high at high prices (failed timing).
- Frequent changes to mine plans or delayed technical report updates.
- Resources (M&I&I) rather than reserves (P&P) are used to support the valuation.

### Disconfirming-evidence checklist

Every mining report lists at least 3 evidence thresholds that could overturn the main conclusion:

- AISC rises by more than a threshold, or its cost curve position worsens.
- Grade falls by more than a set share below the mine plan.
- Reserve replacement ratio below 100% for consecutive periods.
- The commodity price falls below the company's AISC or the industry's 90th-percentile cost.
- A shutdown, permit or community conflict event occurs at a key mine.
- Net debt/EBITDA breaches the covenant threshold in the low-price scenario.

### Common misjudgments

- **Building NAV on a perpetual spot price**, systematically overestimating at the cycle peak.
- **Assuming infinite life for a mine**: resources deplete and must have an end point.
- Counting resources (M&I&I) in value as if they were reserves (P&P).
- Judging competitiveness by C1 cash cost rather than AISC, understating true cost.
- Ignoring the link between falling grade and rising cost.
- Ignoring maintenance capex and treating operating cash flow as free cash flow.
- Judging a low P/E as cheap at the cycle peak (as with all cyclicals).
- Applying no country discount to assets in high-risk jurisdictions.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a mining report must add the following tables or paragraphs:

### Cost curve positioning (required)

State clearly in words: **"The company's AISC is X, at percentile Y of the global cost curve for this metal"**, and give the data source and peer comparison.

| Company | AISC | Cost curve percentile | Main mine countries |
|---|---:|---:|---|

### NAV by mine table (required)

| Mine | Country | Production | Grade trend | AISC | Remaining life | Country discount | NAV | Share |
|---|---|---:|---|---:|---:|---:|---:|---:|

### Reserves and resources table

| Item | Current period | Prior period | Reason for change | Price assumption used |
|---|---:|---:|---|---:|
| P&P reserves | | | | |
| M&I resources | | | | |
| Inferred resources | | | | |
| Reserve replacement ratio | | | | |
| Weighted average mine life | | | | |

### Unit economics and maintenance capex

| Metric | Current period | YoY | Position vs. peers | Source |
|---|---:|---:|---|---|
| C1 cash cost | | | | |
| AISC | | | | |
| Maintenance capex | | | | |
| Maintenance capex / depreciation | | | | |
| True FCF (operating cash flow − maintenance capex) | | | | |

### Commodity price sensitivity table (required)

| Scenario | Commodity price | NAV | NAV per share | FCF | Net debt/EBITDA |
|---|---:|---:|---:|---:|---:|
| Price −20% | | | | | |
| Forward curve | | | | | |
| Long-term incentive price | | | | | |
| Price +20% | | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not the current metal price, but the long-term incentive price assumption X, and whether the company's AISC can stay at percentile Y of the global cost curve."
- "The weighted average remaining life of the main mines is N years; the successor assets after that are ..., and the risk discount I apply to them is ..."
- "If any core metric among AISC / grade / reserve replacement / commodity price / country policy triggers the following thresholds, I will lower my long-term assumptions: ..."
