# Autos/EV Industry Deep Research Appendix

Applies to vehicle makers (OEM), EV startups, auto parts, dealers and the vehicle side of the battery chain. Features: capital-heavy, low-margin and strongly cyclical + a value chain being rebuilt by electrification and smart driving. **The traditional framework and the growth framework must be used separately, then reconciled**.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Autos value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Identify the company type first**; the frameworks are completely different:
  - **Traditional OEM**: cyclical value framework: mid-cycle earnings, capacity utilization, net cash. **The finance subsidiary must be split out**: value the industrial entity and the finance entity separately.
  - **EV pure play**: growth framework: economics per vehicle (ASP − BOM − manufacturing cost), ramp slope, cash runway. For pre-profit companies use reverse DCF + scenarios.
  - **Parts**: ties to customers/platforms, logic for higher content per vehicle (CPV) (does electrification help or hurt), pressure from annual price-downs.
  - **Dealers**: new-vehicle gross margin, after-sales service, finance and insurance penetration, inventory turnover.
- **Smart driving/software revenue is an option-like asset** and must be priced separately, **with a probability and not a certainty**. Software revenue not yet realized must not be included in the base scenario.
- Autos are a capital-heavy, strongly cyclical industry. Any judgment on profit must answer what the **breakeven volume** is, and where current volume stands relative to it.
- **Wholesale and retail definitions must be kept apart**. A widening wholesale-retail gap is direct evidence of channel stuffing.
- Gross profit per vehicle must be calculated **after excluding regulatory credit revenue**; otherwise manufacturing ability is systematically overstated.

## 2. Sources and fairness mechanism

### Source priority

1. **National insurance/registration data**: China's compulsory traffic insurance, Europe's ACEA, US registrations. **These are better than company-reported deliveries** because they reflect real end sales rather than channel shipments.
2. **Regulatory filings and company disclosure**: 10-K/10-Q/annual reports, monthly or quarterly delivery announcements, capacity and plant disclosure, separate statements of the finance subsidiary.
3. **Industry associations and government data**: production and sales data of national auto associations, original subsidy policy texts, emission rules and credit systems.
4. **End-price monitoring**: dealer discounts, transaction prices, inventory ratio. The key high-frequency indicators during a price war.
5. **Supply chain and channel checks**: battery and chip supply, only as leads; must be cross-checked.

### Fairness mechanism

- **State the delivery definition**: wholesale vs retail, whether exports are included, whether rental fleets are included, whether built but undelivered vehicles are included.
- **Definition of gross profit per vehicle**: must state whether regulatory credits (such as China's dual credits, US ZEV credits, EU CO2 pooling) are excluded, whether freight is included and whether warranty provisions are included.
- **Volume and price must be separated**: split revenue growth into volume, ASP, model mix, regional mix and FX.
- **Write counter-evidence first**: for example, "demand is strong" must be tied to registrations, orders/delivery lead times, end discounts and inventory days, not only to management's description.
- **Separate cycle from structure**: falling volume may be the industry cycle or weaker product competitiveness. They must be separated with evidence from share and end prices.
- **Avoid survivorship bias**: the peer set must include traditional OEMs losing share and EV startups that have already failed.

## 3. Autos value-driver tree

```text
vehicle maker value =
  volume × (ASP − cost per vehicle) × cycle adjustment
  + after-sales/parts business
  + value of the finance subsidiary (valued separately)
  + software/autonomous driving option (probability-weighted)
  − overcapacity and fixed cost burden
  − residual value, recall and warranty liabilities
  − capital expenditure for the electrification transition

economics per vehicle = ASP − material cost (BOM) − direct labor − allocated manufacturing cost − freight and warranty
breakeven volume = fixed costs / contribution per vehicle
```

The report answers at least:

- What is the true gross profit per vehicle excluding regulatory credits? What is the trend?
- What is the breakeven volume? Where does current volume stand relative to it, and how large is the safety margin?
- Does volume growth come from new models, price cuts or channel stuffing?
- What is the path of battery cost ($/kWh)? Does the technology route have a cost or performance disadvantage?
- How many quarters can cash last (must be answered for EV startups)?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to | Common traps |
|---|---|---|---|
| Sales / deliveries | By region and model | OEM, EV | **Wholesale and retail definitions must be kept apart** |
| Insured/registered vehicles | Real end sales | OEM, EV | Better than company-reported deliveries |
| Wholesale-retail gap | Wholesale − retail | OEM | **Widening means channel stuffing** |
| Channel inventory days | Dealer inventory / average daily sales | OEM, dealers | High inventory signals later price cuts |
| ASP | Average selling price | OEM, EV | Model mix changes hide real price cuts |
| Gross profit per vehicle | (ASP − cost per vehicle) | OEM, EV | **Must be calculated excluding regulatory credits** |
| Regulatory credit revenue | ZEV/dual credit/CO2 pool revenue | EV, OEM | Often included in gross profit to flatter the margin |
| Cost per vehicle / BOM | Bill of materials cost | EV | The battery has the largest share; list it separately |
| Battery cost $/kWh | Cell and pack cost | EV | Raw-material-linked pricing works with a lag |
| Capacity utilization | Actual output / design capacity | OEM, EV | Low utilization spreads fixed costs too thinly |
| Breakeven volume | Fixed costs / contribution per vehicle | OEM, EV | **The core metric of a capital-heavy industry** |
| Orders / delivery lead time | Orders on hand and waiting time | EV | **Orders with refundable deposits are easily inflated** |
| End discount | Transaction price relative to list price | OEM, EV | A direct reading of the price war |
| CPV (content per vehicle) | Value of the part in one vehicle | Parts | Electrification raises or lowers it depending on the part |
| Annual price-down | Yearly price cut demanded | Parts | Usually 3–5%/year, squeezing gross margin |
| ICE-dependent revenue share | Revenue tied to combustion vehicles | Parts | Key factor in the terminal value discount |
| Finance penetration | Share of sales using finance plans | OEM finance | Promotional interest subsidies may be hidden in the finance subsidiary |
| Residual value risk | Residual assumptions on leased vehicles | OEM finance | Falling EV residual values are a major risk |
| Bad debt rate | Credit losses of the finance subsidiary | OEM finance | Rises quickly in an economic downturn |
| Cash runway | Cash / quarterly net burn | EV startups | **The first metric for pre-profit companies** |
| R&D capitalization rate | Capitalized R&D / total R&D | All types | Aggressive capitalization flatters current profit |

The 8 metrics that must be disclosed first: volume (wholesale/retail listed separately), registrations, gross profit per vehicle excluding credits, breakeven volume, channel inventory days, end discounts, battery cost trend, cash runway (EV).

## 5. Financial model structure

### Revenue and per-vehicle economics model

1. **Volume model**: model by region × model, separating wholesale and retail and showing channel inventory changes explicitly.
2. **ASP model**: `list price − end discount × mix adjustment`; during a price war it must be updated every quarter.
3. **Cost per vehicle**: split BOM (battery, chips, other), direct labor, allocated manufacturing cost, freight and warranty provisions.
4. **Parts**: `customer platform volume × CPV × share`, less annual price-downs.
5. **Finance subsidiary**: build a separate balance sheet: earning assets, spread, penetration, residual values and bad debt; it **must not be combined with the industrial entity**.
6. **Software/autonomous driving**: model as penetration × price × probability, listed separately and labeled as option value.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years, showing the capacity ramp curve and the breakeven date explicitly (EV companies).
- Gross profit per vehicle must be given quarter by quarter, excluding regulatory credits.
- Traditional OEMs must use through-cycle volume normalization; extrapolating from the cycle peak is not allowed.

### Cost, capacity and cash model

- **Fixed costs and breakeven**: state the size of fixed costs and calculate breakeven volume. Losses during a new plant's ramp **must not be classed as "one-off"**: ramping is part of normal operations.
- **Battery cost path**: give the $/kWh trend by technology route (LFP/ternary/solid-state) and state the lag in raw material price linkage.
- **Capacity and utilization**: overcapacity significantly worsens unit cost; link utilization with cost per vehicle.
- **Working capital**: **an abnormally long payables cycle amounts to using suppliers as financing**; it must be identified separately and deducted in the cash flow quality assessment.
- **Cash runway** (mandatory for EV startups): `available cash / quarterly net burn`, stating the timing of the next funding round and the size of dilution.
- **Warranty and recalls**: whether provisions are adequate, the historical recall frequency and the cost per recall.

### Limits on steady-state assumptions

- The terminal value of a traditional OEM must use a mid-cycle margin; the historical range is usually well below the manufacturing average, and a high margin in perpetuity is not allowed.
- If an EV company's volume is below breakeven, you cannot also assume rapid cost cuts, a stable ASP and funding without dilution.
- The steady-state penetration of software/autonomous driving revenue must be constrained by a probability; full realization must not be the default.
- The terminal value of parts companies needs a discount based on the ICE-dependent revenue share.

## 6. Valuation methods

### Mandatory

1. **Traditional OEM**: mid-cycle EPS × historical mid-range P/E (usually 6–10x) + industrial net cash adjustment + separate valuation of the finance subsidiary. **EV/Sales is meaningless for cyclical stocks.**
2. **EV growth stage**: reverse DCF is the main framework: solve back from the current price for the implied volume × profit per vehicle, and **check its plausibility against the physical ceiling of the global auto industry's total profit pool**.
3. **Three-scenario DCF**: cover volume, ASP/price war, cost per vehicle, capacity utilization and funding dilution.
4. **Parts**: EV/EBITDA + order book coverage; **electrification exposure (ICE-dependent revenue share) as the terminal value discount factor**.

### Optional

- **SOTP**: value the industrial entity + finance subsidiary + software option + other investments separately.
- **Per-vehicle economics method**: `steady-state volume × steady-state net profit per vehicle × mid-range P/E` as a cross-check.
- **Replacement value**: when extremely undervalued, set a floor with capacity replacement cost.

**Residual value, recall and price war risks must be handled with scenario probabilities, not averaged**: these are tail risks, and averaging hides the chance of bankruptcy.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Type: traditional OEM, EV pure play, parts and dealers cannot be mixed.
- Price band and brand position: gross margin structure differs enormously among luxury, mainstream and economy.
- Electrification stage: mainly ICE, in transition, fully electric.
- Region: competitive intensity, subsidies and regulation differ in China, Europe and North America.
- Profit status: profitable, near breakeven or deeply loss-making; valuation frameworks differ.

Exclusions must be explained: if a company looks like a peer but its profit status or electrification stage clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

| Module | Must-ask questions |
|---|---|
| Surprise | Where do deliveries, ASP, gross profit per vehicle, EPS and guidance differ from consensus? |
| Volume quality | Do wholesale and retail diverge? How did channel inventory days change? What do registrations confirm? |
| Gross profit per vehicle | **Quarter-over-quarter change excluding credits**? Do cost cuts come from batteries, scale or design? |
| Price action | Were prices cut this period? How large are end discounts? What is the effect on later gross margin? |
| Capacity ramp | Are new plants/models ramping on plan? Utilization and unit cost? |
| Breakeven | How far is current volume from breakeven? When can it be reached? |
| FCF | **For growth-stage companies cash matters an order of magnitude more than profit**: how did the burn rate and runway change? |
| Finance subsidiary | Did penetration, residual assumptions or the bad debt rate worsen? Is it subsidizing sales? |
| Software revenue | Is deferred revenue actually being recognized? Penetration and pricing? |
| Guidance | Does guidance for deliveries, gross margin and capex change the long-term model? |
| Call | Did the wording on demand, the price war, orders, capacity and funding weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade deliveries, gross profit per vehicle, the price war or autonomous driving progress? |

**Monthly volume must be tracked at high frequency**, together with end-discount data to monitor the intensity of the price war.

Remove market and peer performance from the price reaction after results: if the company rises 10% but the auto sector rises 5% the same day, the company-specific reaction is about +5%.

## 8. Moat and competitive judgment

Autos are a capital-heavy, low-margin, highly competitive industry where moats are rare. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Brand and pricing power | Long-term premium pricing; end discounts well below peers | Relies on discounts and promotions to hold volume |
| Cost structure | Cost per vehicle structurally below peers, and sustainable | The cost advantage comes from subsidies or temporary raw material prices |
| Scale and platform | Platforms spread R&D and manufacturing costs | Scattered models; low platform reuse |
| Battery and powertrain technology | In-house batteries or deep ties; leading $/kWh | Relies on bought-in batteries with no bargaining power |
| Software and data | Fleet data scale gives an autonomous driving iteration advantage that is already monetized | Software is only a story with no revenue evidence |
| Channel and service network | Wide direct/dealer coverage; stable after-sales profit | Insufficient network or loss-making dealers |
| Supply chain control | Key parts made in-house or locked by long-term agreements | Dependent on others for chips/batteries |
| Transition execution | Electrification proceeds on plan without hurting cash flow | Huge transition spending with no share gain |

A qualitative moat must be cross-checked with financial evidence: if "a brand premium" is claimed while end discounts widen and gross profit per vehicle excluding credits is below peers, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- **The wholesale-retail gap widens** (wholesale far above retail) and channel inventory days rise.
- **The payables cycle lengthens abnormally**: suppliers are used as a source of funding.
- Gross profit per vehicle relies on regulatory credits and is near or below zero without them.
- The R&D capitalization rate rises aggressively, flattering current profit.
- Losses from ramping new plants are repeatedly classed as "one-off" costs.
- Order numbers look strong but deposits are fully refundable and delivery lead times are shortening.
- Finance subsidiary penetration rises quickly; it may be subsidizing sales through interest rates.
- EV residual assumptions are not lowered as used-car prices fall.
- A high share of the founder's or major shareholder's stake is pledged.
- Cash runway is under 4 quarters but no funding plan is disclosed.
- Frequent price cuts without matching volume growth (demand elasticity fails).

### Disconfirming-evidence checklist

Every autos report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Registrations fall year over year for N consecutive months, or market share drops below a threshold.
- Gross profit per vehicle excluding credits falls below a threshold or turns negative.
- Channel inventory days exceed a set level.
- End discounts exceed a set percentage.
- Capacity utilization is below the level needed to break even.
- Cash runway is below N quarters and the funding environment worsens.

### Common misjudgments

- **Valuing a cyclical OEM on EV/Sales**: the metric is meaningless in a capital-heavy, low-margin industry.
- Treating a gross margin that includes regulatory credits as manufacturing ability.
- Treating wholesale deliveries as end demand while ignoring channel stuffing.
- Treating order volume as locked-in demand while ignoring refundable deposits.
- Valuing the industrial entity and the finance subsidiary together, hiding risk on the finance side.
- Including autonomous driving/software revenue in the base scenario instead of as option value.
- Ignoring breakeven volume and underestimating the damage from fixed-cost leverage.
- Looking only at profit and not cash for growth-stage EV companies, ignoring funding dilution.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, an autos report must add the following tables or paragraphs:

### Economics per vehicle table (required, by quarter)

| Quarter | Deliveries | ASP | Regulatory credit revenue | ASP excluding credits | Cost per vehicle | **Gross profit per vehicle excluding credits** | Gross margin per vehicle |
|---|---:|---:|---:|---:|---:|---:|---:|

### Breakeven calculation (required)

| Item | Value | Notes |
|---|---:|---|
| Annual fixed costs | | |
| Contribution per vehicle | | |
| **Breakeven volume** | | |
| Current annualized volume | | |
| Safety margin | | |

### Volume quality table

| Metric | Latest value | YoY/QoQ | Trend | Source and definition |
|---|---:|---:|---|---|
| Wholesale deliveries | | | | |
| Retail/registrations | | | | |
| Wholesale-retail gap | | | | |
| Channel inventory days | | | | |
| Size of end discount | | | | |
| Market share | | | | |

### Cash runway table (required for EV names)

| Item | Value |
|---|---:|
| Available cash and equivalents | |
| Quarterly net operating cash flow | |
| Quarterly capex | |
| Quarterly net burn | |
| **Quarters of runway** | |
| Next funding assumption and dilution | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Steady-state volume | | | | |
| Steady-state ASP | | | | |
| Steady-state gross profit per vehicle excluding credits | | | | |
| Capacity utilization | | | | |
| Software revenue probability and size | | | | |
| Value of the finance subsidiary | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this quarter's deliveries, but whether gross profit per vehicle excluding credits can stay at X, and whether volume can stay above the breakeven point Y."
- "The combination of volume and profit per vehicle implied by the current price is ...; against the total profit pool of the global auto industry, this implied requirement is reasonable/aggressive/conservative."
- "If any core metric among registrations / gross profit per vehicle excluding credits / channel inventory / end discounts / cash runway triggers the following thresholds, I will lower my long-term assumptions: ..."
