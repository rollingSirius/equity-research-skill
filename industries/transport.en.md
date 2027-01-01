# Airlines/Transport Industry Deep Research Appendix

Applies to airlines, airports, railways, shipping, express logistics and freight forwarding. Common features: network assets + strongly cyclical freight rates and fares + high operating leverage; **valuation frameworks differ enormously among sub-sectors and cannot be mixed**. For the regulated part of airports and railways, refer first to the regulated asset framework in `industries/utilities.en.md`.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Transport value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Identify the sub-sector first**; valuation frameworks are completely different:
  - **Airlines**: **one of the industries that has destroyed the most capital in history**. Look at unit revenue (RASK/PRASK) − unit cost (CASK, ex-fuel), load factor and fleet plan. Low-cost and full-service carriers must be benchmarked separately.
  - **Airports/railways**: regulated infrastructure; use the regulated asset framework + segment valuation of non-aeronautical/diversified revenue (duty free, property).
  - **Shipping**: a pure freight rate cycle (BDI, SCFI, TCE); look at the orderbook/capacity delivery cycle + fleet value (NAV).
  - **Express/logistics**: parcels × price per parcel − unit cost, with significant scale and network effects. Separate the competitive structures of e-commerce parcels and time-definite parcels.
  - **Freight forwarding**: asset-light cyclical profit (rate spread); **profit from a freight rate spike cannot be treated as sustainable**.
- **The supply side is the main source of excess returns in this industry**. Orderbook, retirements/scrapping and regulatory constraints (traffic rights/slots/licenses) are easier to research and predict than demand.
- **Do not use P/E at the cycle peak**. At peak earnings, a low P/E is a sell signal and not a buy signal.
- High operating leverage means small changes in demand or rates cause large swings in profit. The breakeven point (load factor or rate) must be given.
- Lease liabilities, sale and leaseback, and order commitments are the most common off/semi-off-balance-sheet burdens in this industry and must be restated.

## 2. Sources and fairness mechanism

### Source priority

1. **Operating data (available at high frequency)**: monthly operating data from IATA and airlines, port throughput, Clarksons (shipping rates and orderbook), the State Post Bureau (express parcels), railway volume statistics. **This is the industry's greatest advantage: high-frequency operating data is public.**
2. **Regulatory filings and company disclosure**: 10-K/20-F, fleet detail, order and delivery schedules, lease notes, regulated pricing documents.
3. **Rate indices**: BDI, SCFI, CCFI, TCE, air cargo rate indices; ticket price monitoring.
4. **Regulation and policy**: traffic rights, slot allocation, emission rules (such as CORSIA, EU ETS), regulated pricing cycle documents.
5. **Industry associations and consultants**: IATA, ICAO and national logistics association statistics; state definitions.

### Fairness mechanism

- **Unit metric definition**: for RASK/CASK state whether cargo is included, whether fuel is excluded, and whether it is per available or revenue seat kilometer. Unify before comparing companies.
- **Label the rate source**: spot rates, long-term contract rates and TCE differ enormously; state which is used and its date.
- **Supply data first**: the orderbook/existing capacity ratio, delivery schedule and scrapping volume are verifiable hard data and take priority over demand forecasts.
- **Write counter-evidence first**: for example, "freight rates will stay high" must be tied to the orderbook, delivery pace and scrapping volume, not only to the current spot price.
- **Separate cycle from structure**: falling unit revenue may be the capacity cycle or a worse competitive structure. They must be separated with supply data and share.
- **Avoid survivorship bias**: peer sets in airlines and shipping must include companies that went through bankruptcy restructuring; this is normal in the industry, not an exception.

## 3. Transport value-driver tree

```text
airline value  = ASK (capacity) × load factor × unit revenue (RASK) − unit cost (CASK) − fuel − leases
shipping value = fleet capacity × utilization × TCE − operating cost − funding cost; the floor is fleet NAV
express value  = parcels × revenue per parcel − cost per parcel (spread by scale)
airport value  = passengers × aeronautical charges (regulated) + non-aeronautical revenue (duty free/property/advertising)

Enterprise value =
  volume/capacity growth
  × spread between unit revenue and unit cost
  × cycle position adjustment (historical percentile of rates)
  × strength of supply constraints (orderbook, slots, traffic rights)
  ÷ risk-adjusted discount rate
  − leases and off-balance-sheet order commitments
  − fuel/FX exposure
  − capital misallocation from expanding at the cycle peak
```

The report answers at least:

- At what historical percentile are current rates/unit revenue?
- How much capacity will the supply side add over the next 2–3 years (orderbook/existing capacity ratio)? Will it crush rates?
- What is the breakeven load factor or rate? How large is the current safety margin?
- Where does unit cost (ex-fuel) stand relative to peers? Is the cost advantage structural?
- What is true leverage after restating leases and order commitments?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to sub-sector | Common traps |
|---|---|---|---|
| ASK / ATK | Available seat km / available tonne km | Airlines | Capacity metric |
| RPK | Revenue passenger km | Airlines | With ASK gives the load factor |
| Load factor | RPK / ASK | Airlines | A high load factor bought with price cuts is meaningless |
| RASK / PRASK | Revenue per available seat km | Airlines | Read together with the load factor |
| CASK ex-fuel | Unit cost excluding fuel | Airlines | **Core competitiveness metric** |
| Unit spread | RASK − CASK | Airlines | Decides profitability |
| Fleet and orders | Existing fleet, orders on hand, delivery dates | Airlines | Orders are rigid capital commitments |
| Fuel hedge ratio | Share of fuel hedged | Airlines | Hedges delay the effect of oil prices |
| Ancillary revenue share | Baggage fees and other ancillary revenue | Airlines | **A sudden rise in dependence is a red flag** |
| TCE | Time charter equivalent | Shipping | The net measure of spot freight rates |
| Orderbook/capacity ratio | Capacity on order / existing capacity | Shipping | **The most important leading indicator on the supply side** |
| Fleet age / scrapping volume | Fleet age and scale of scrapping | Shipping | Scrapping of old ships signals supply clearing |
| Fleet NAV | Second-hand ship value − net debt | Shipping | Valuation floor at the cycle bottom |
| Parcel growth | Express volume | Express | Compared with industry growth it shows share |
| Revenue per parcel (ASP) | Revenue / parcels | Express | Keeps falling during a price war |
| Cost per parcel | Cost / parcels | Express | Spreading by scale is the core logic |
| Capacity utilization | Use of sorting/transport capacity | Express | Decides unit cost |
| Operating ratio (OR) | Operating expenses / operating revenue | Railways | **Improvement from cutting capex draws down the future** |
| Volume mix | Coal/chemicals/intermodal and other mix | Railways | Price and cycle differ by cargo type |
| Passengers | Airport throughput | Airports | International passengers contribute far more non-aeronautical revenue than domestic |
| Non-aeronautical revenue share | Duty free/advertising/property revenue | Airports | **Renewal of the duty-free agreement is a major risk** |
| Lease liabilities | Capitalized operating leases | All sub-sectors | Often underestimated; restate into EV |
| Breakeven load factor/rate | Level needed to break even | Airlines, shipping | Core metric of high operating leverage |

The 8 metrics that must be disclosed first: unit revenue and unit cost (ex-fuel), load factor, supply-side orderbook and delivery plan, historical percentile of rates, breakeven point, leases and order commitments, fuel/FX exposure, trend in unit economics.

## 5. Financial model structure

### Revenue model

Choose drivers by sub-sector:

1. **Airlines**: `ASK × load factor × RASK`, layered by route network (domestic/international/regional), with cargo listed separately.
2. **Shipping**: `fleet capacity × utilization × TCE`, layered by ship type and route; list long-term contracts and spot separately.
3. **Express**: `parcels × revenue per parcel`, layered by product (e-commerce/time-definite/international).
4. **Airports**: `passengers × aeronautical charge per passenger` (regulated) + `passengers × non-aeronautical spending per passenger × concession rate`.
5. **Railways**: `volume × average rate`, layered by cargo type, with OR modeled separately.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; **supply-side capacity assumptions must be given explicitly** (from the orderbook and delivery schedule).
- Rate assumptions always have three scenarios: spot price, mid-cycle price, long-term cost-support price.
- Unit revenue and unit cost must be forecast separately; forecasting only a margin is not allowed.

### Cost, asset and liability model

- **Unit cost split**: model fuel, labor, landing/port charges, maintenance, depreciation and leases separately. **CASK ex-fuel is the core reading of competitiveness**.
- **Fuel and FX**: give the size of exposure, hedge ratio and tenor, and the elasticity of profit to each unit of price change.
- **Lease restatement**: operating leases must be capitalized into EV and leverage. Apparent net debt of airlines and shipping companies often seriously understates the true burden.
- **Order commitments**: aircraft/ship orders on hand are rigid capital commitments; the amount and delivery schedule must be listed, as they become a fatal burden in a downcycle.
- **Maintenance and depreciation**: aircraft overhauls and ship special surveys (drydocking) are large periodic expenses and must not be smoothed.
- **Breakeven calculation**: state fixed costs and calculate the load factor or rate needed to break even.

### Limits on steady-state assumptions

- **Making spot rates perpetual is prohibited**. The terminal value must use a long-term cost-support price or a through-cycle average.
- If the orderbook/capacity ratio is high (many new ships/aircraft to be delivered), you cannot also assume rates stay high.
- Long-term ROIC in airlines and shipping has historically been below WACC; giving a perpetual return above the cost of capital needs a very strong structural reason.
- "Volume for price" in express has a limit: cost per parcel must fall fast enough to cover the decline in revenue per parcel, or expansion destroys value.

## 6. Valuation methods

### Mandatory

1. **Airlines/shipping: two anchors, mid-cycle earnings × low mid-range multiple (usually 5–8x) + NAV**. NAV is the second-hand market value of the fleet less net debt, as the valuation floor at the cycle bottom.
2. **Cycle positioning**: state the historical percentile of current rates/unit revenue. **Do not use P/E at the cycle peak**: a low P/E means earnings are at the peak.
3. **Reverse DCF**: solve back from the current price for implied long-term rates, unit spread and volume.
4. **Supply-side scenarios**: from the orderbook and delivery schedule give capacity growth scenarios and how they press on rates.

### Optional

- **Airports/railways: EV/EBITDA + regulated asset return framework**; stable cash flow allows a DCF with a longer explicit period.
- **Express: unit economics DCF + EV/EBITDA**, with a network barrier premium for the scale leader.
- **Freight forwarding: normalized earnings**, excluding excess profit from rate spikes.
- **Replacement value**: when extremely undervalued, set a floor with capacity replacement cost.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Sub-sector: airlines, shipping, express, airports, railways and freight forwarding **must never be mixed**.
- Business model: low-cost vs full-service carriers; e-commerce vs time-definite express.
- Asset structure: owned vs leased share, which affects leverage and cost structure.
- Route network: domestic, international and regional cycles are not synchronized.
- Cycle position and balance sheet resilience.

Exclusions must be explained: if a company looks like a peer but its asset structure or network position clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

| Module | Must-ask questions |
|---|---|
| Surprise | Where do revenue, unit revenue, unit cost, EPS and capacity guidance differ from consensus? |
| Unit economics | How did RASK/revenue per parcel and CASK/cost per parcel change quarter over quarter? Is the spread widening or narrowing? |
| Load factor | How did the load factor/space utilization change? Was it bought with price cuts? |
| Capacity guidance | Company capacity growth guidance vs demand growth? How much capacity is the whole industry adding? |
| Supply side | Did the orderbook, delivery plan or retirements/scrapping change? |
| Fuel and FX | How did exposure and hedges change? What is the effect on next period's cost? |
| Leases and commitments | Did off-balance-sheet leases, sale and leaseback or order commitments increase? |
| Ancillary/non-aeronautical | Did the ancillary revenue share jump (hiding weakness in the main business)? Is the duty-free agreement near renewal? |
| Cycle positioning | Did the historical percentile of current rates change? |
| Call | Did the wording on demand visibility, the pricing environment, capacity discipline and cost pressure weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade rates, capacity additions, cost improvement or demand recovery? |

Remove market and peer performance from the price reaction after results: if the company rises 8% but the transport sector rises 5% the same day, the company-specific reaction is about +3%.

## 8. Moat and competitive judgment

Transport is mostly a commodity service, and **its moat comes mainly from regulated scarcity and network density**. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Regulated scarce resources | Slots, traffic rights, terminals and rights of way are scarce and hard to copy | Freely competitive routes with no entry barrier |
| Network density | Hub or last-mile density brings cost and speed advantages | Sparse network; depends on third-party transfer |
| Unit cost advantage | CASK ex-fuel or cost per parcel structurally below peers | The cost advantage comes from temporary fuel hedges or subsidies |
| Asset quality | Young, efficient fleet with low fuel and maintenance cost | Aging assets with high maintenance cost and emission limits |
| Customer stickiness | Loyalty programs, corporate agreements, contract logistics lock-in | Pure price competition; no switching costs |
| Pricing discipline | High concentration and no price wars in history | Frequent price wars; overcapacity |
| Non-aeronautical/value-added business | Duty free, property and supply chain services bring stable high margins | Transport revenue only; fully exposed to the cycle |
| Capital discipline | Did not order capacity blindly at past rate peaks | Large ship/aircraft orders at the cycle peak |

A qualitative moat must be cross-checked with financial evidence: if "cost leadership" is claimed while CASK ex-fuel is above the peer median, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- **Large ship/aircraft orders at the cycle peak**: the industry's most classic value-destroying behavior.
- Frequent sale-leaseback to flatter the balance sheet while the actual burden is unchanged.
- The ancillary revenue share (baggage fees and the like) jumps, hiding falling unit revenue in the main business.
- A forwarder or shipping company expands fixed costs or makes acquisitions at high rates.
- The load factor rises but unit revenue falls (trading price for volume).
- Railway OR improves mainly by cutting maintenance capex, which draws down the future.
- An airport's duty-free agreement is near renewal and its bargaining power is falling.
- Fuel hedges are low when oil is cheap and high when oil is expensive (failed timing).
- The orderbook/capacity ratio is at a historical high but management is still bullish on rates.
- Lease liabilities and order commitments are too large relative to market value to bear in a downcycle.

### Disconfirming-evidence checklist

Every transport report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Unit revenue (RASK/revenue per parcel) falls by more than a set amount for N consecutive quarters.
- CASK ex-fuel or cost per parcel rises by more than a threshold.
- The load factor falls below the breakeven level.
- The industry orderbook/capacity ratio exceeds a historical percentile.
- Rates fall below the long-term cost-support price.
- Net debt/EBITDA after restating leases exceeds a threshold.

### Common misjudgments

- **Judging a low P/E as cheap at the cycle peak**: with earnings at the peak, a low P/E is a danger signal.
- Making spot rates perpetual while ignoring the supply shock from the orderbook.
- Looking only at the load factor and not unit revenue, ignoring trading price for volume.
- Ignoring operating leases and seriously understating true leverage.
- Ignoring the rigid capital commitments of orders on hand.
- Treating a forwarder's profit in a rate spike as operating ability.
- Treating railway OR improvement as better efficiency while ignoring cuts in maintenance spending.
- Giving airlines a long-term ROIC assumption above the cost of capital without a structural reason.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a transport report must add the following tables or paragraphs:

### Unit economics table (required)

| Period | Capacity (ASK/fleet/parcels) | Load factor | Unit revenue | Unit cost (ex-fuel) | **Unit spread** | Fuel unit cost |
|---|---:|---:|---:|---:|---:|---:|

### Supply-side orders/capacity table (required)

| Item | Number/capacity | Share of existing capacity | Delivery/retirement date | Notes |
|---|---:|---:|---|---|
| Existing capacity | | | | |
| Orders on hand | | | | |
| Planned retirements/scrapping | | | | |
| Industry orderbook/capacity ratio | | | | |
| Net capacity growth over the next 3 years | | | | |

### Cycle positioning table (required)

| Metric | Historical low | Historical median | Historical high | Current value | **Percentile** |
|---|---:|---:|---:|---:|---:|
| Rates / unit revenue | | | | | |
| Unit spread | | | | | |
| Load factor | | | | | |

### Breakeven and leverage table

| Item | Value | Notes |
|---|---:|---|
| Breakeven load factor / rate | | |
| Current level and safety margin | | |
| Reported net debt | | |
| Plus: capitalized operating leases | | |
| Plus: commitments for orders on hand | | |
| **True burden after restatement** | | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Long-term rates / unit revenue | | | | |
| Unit cost (ex-fuel) | | | | |
| Load factor | | | | |
| Mid-cycle earnings | | | | |
| Mid-range multiple | | | | |
| Asset NAV (floor) | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: current rates/unit revenue are at historical percentile X; valued on the mid-cycle rather than the current level, the implied value is ..."
- "Industry net capacity growth over the next 3 years is X% (from the orderbook), and its pressure on rates is ...; this is my main basis for judging the cycle position."
- "If any core metric among unit revenue / unit cost / load factor / orderbook ratio / restated leverage triggers the following thresholds, I will lower my long-term assumptions: ..."
