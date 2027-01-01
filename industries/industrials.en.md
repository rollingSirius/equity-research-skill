# Industrials/Machinery Industry Deep Research Appendix

Applies to general machinery, automation, electrical equipment, aerospace and defense, diversified industrial groups, engineering and construction. Features: orders come first + mixed short and long cycles + a service aftermarket; the core of valuation is "identify the cycle position + layer by quality". Diversified groups always use SOTP.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Industrials value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Identify the cycle length first**; it decides which metric leads:
  - **Short cycle** (cutting tools, general parts, power distribution, pneumatics and hydraulics): follows PMI/industrial production, with an inventory cycle of about 12–18 months.
  - **Long cycle** (aero engines, energy equipment, large projects): look at orders/backlog and delivery pace; **revenue is a lagging indicator**.
  - **Automation/software-driven industry** (robots, PLC, industrial software): a structural penetration story on top of the cycle; the two must be discussed separately.
  - **Defense**: budget-driven; look at the weapon program life cycle and exposure to cost overruns on fixed-price contracts.
- **The core valuation discipline for industrial stocks is cycle positioning**: you must first answer "where is the current margin in its 10-year band" before discussing multiples.
- **Orders come before revenue**. Marginal changes in orders and book-to-bill are the first signal; revenue recognition often lags by 2–6 quarters.
- Service/aftermarket is the basis for layering industrial companies by quality. Service revenue from the installed base has much steadier cash flow than equipment sales and should get its own multiple in the SOTP.
- Diversified groups must use SOTP and **explicitly discuss the conglomerate discount and spin-off catalysts**.

## 2. Sources and fairness mechanism

### Source priority

1. **Results and order announcements**: 10-K/10-Q, segment disclosure, detail of orders and backlog, notes on contract assets/liabilities. For defense companies also read budget documents (US DoD budget request, national defense white papers).
2. **Macro/meso data**: PMI (especially the **manufacturing new orders component**), industrial production, core capital goods orders (US Census M3), capacity utilization.
3. **Industry association statistics**: shipments and orders from machine tool associations, the robotics federation (IFR) and electrical equipment associations.
4. **Tender and project databases, air show orders**: to verify the source of orders for long-cycle companies.
5. **High-frequency proxies**: monthly distributor data (such as Fastenal) and channel checks as a leading proxy for short-cycle demand; must be cross-checked.

### Fairness mechanism

- **The backlog definition must be stated**: whether it includes letters of intent, can be cancelled, includes option lots or includes contracts not yet effective. **Changing the backlog definition is a common way to dress up results**.
- **Separate orders and revenue**: order growth is not revenue growth; explain the conversion period and cancellation rate.
- **POC (percentage of completion) warning**: profit recognition at project companies relies on estimates of progress. **A sudden jump in margin must be verified with cash flow**.
- **Write counter-evidence first**: for example, "orders are recovering" must be tied to book-to-bill, channel inventory and end-customer capex, not only to management's description.
- **Separate restocking from real demand**: an order rebound at a short-cycle company is often channel restocking; verify it with end consumption data.
- **Avoid survivorship bias**: the peer set must include companies at the cycle trough and peers that have lost technology leadership.

## 3. Industrials value-driver tree

The value of an industrial company can be split into:

```text
Enterprise value =
  equipment/new-unit revenue × cycle position adjustment
  + service/aftermarket revenue × installed base × attach rate × service margin
  + visible revenue from long-cycle backlog conversion
  × mid-cycle margin
  × capital efficiency (ROIC vs WACC)
  ÷ risk-adjusted discount rate
  − project execution risk (overruns, claims, penalties)
  − misallocation of capital over the cycle (expanding at the peak)
  − M&A goodwill and integration losses
```

The report answers at least:

- Where in the cycle are we? At what percentile of the 10-year band is the margin?
- What is the quality of orders/backlog? How large is the cancellable share? How long does conversion to revenue take?
- What share of revenue and profit comes from service and aftermarket? Is it cross-subsidizing the equipment business?
- Do POC recognition and cash collection match in the project business? Are contract assets growing abnormally?
- Has M&A diluted ROIC? How large is goodwill relative to net assets?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to | Common traps |
|---|---|---|---|
| Orders / order growth | Newly signed orders | All types | **Ahead of revenue; the first signal** |
| Book-to-bill | Orders / shipments | Long cycle, automation | Above 1 means backlog is building |
| Backlog | Orders on hand | Long cycle, projects | **The definition may include intent; list the cancellable part separately** |
| Years of backlog coverage | backlog / annual revenue | Long cycle, defense | Decides revenue visibility and the length of the explicit DCF period |
| Channel inventory | Distributor inventory level | Short cycle | **Restocking is often mistaken for end demand** |
| Capacity utilization | Actual output / capacity | All types | Affects operating leverage and pricing ability |
| Installed base | Number of units in service | Businesses with an aftermarket | The basis of service revenue |
| Service share | Service revenue / total revenue | All types | A high service share should earn a quality premium |
| Service attach rate | Service revenue / installed base | Businesses with an aftermarket | Reflects customer stickiness and pricing ability |
| Renewal rate | Share of service contracts renewed | Businesses with an aftermarket | A decline is an early sign of stronger competition |
| POC progress | Percentage-of-completion recognition | Projects, defense | **A sudden margin jump needs cash flow verification** |
| Contract assets/liabilities | Unbilled revenue / advances received | Projects | **A surge in contract assets is a red flag** |
| Claims and disputes | Amount of pending claims | Engineering and construction | Often exposed only in litigation |
| Fixed-price contract share | Fixed-price vs cost-plus | Defense | Fixed-price contracts carry the risk of cost overruns |
| Mid-cycle margin | 10-year average operating margin | All types | **The valuation anchor; do not use the current margin** |
| Margin band percentile | Position of the current margin in the 10-year range | All types | The core tool of cycle positioning |
| ROIC | Return on invested capital | All types | Check for dilution after M&A |
| Goodwill / net assets | M&A accumulation | Diversified groups | High goodwill with low ROIC signals value destruction |
| Frequency of restructuring costs | How often "one-off" costs appear | All types | If it happens every year it is not one-off |

The 8 metrics that must be disclosed first: orders and book-to-bill, backlog and its quality, channel inventory, service revenue share and attach rate, percentile of the current margin in the 10-year band, change in contract assets, ROIC, goodwill share.

## 5. Financial model structure

### Revenue model

Choose drivers by cycle type:

1. **Short cycle**: `end demand (PMI/industrial production proxy) × share × price`, plus adjustments for channel restocking/destocking.
2. **Long cycle**: `opening backlog + new orders − deliveries recognized − cancellations = closing backlog`; revenue converts from backlog at the delivery pace.
3. **Service/aftermarket**: `installed base × attach rate × service revenue per unit`; the installed base builds with new-unit sales and decays at the retirement rate.
4. **Projects**: build the POC curve, contract value, cost budget and claims by project; list the pace of cash collection separately.
5. **Defense**: model by weapon program life cycle (development → low-rate production → full-rate production → service), separating fixed-price and cost-plus contracts.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; the cycle assumption must be given explicitly (which stage of the cycle we are in, when it peaks/bottoms).
- Equipment and service revenue must be listed separately, each with its own margin.
- List organic growth and M&A separately; when they cannot be split, write "split not obtained" and lower confidence.

### Cost, margin and capital model

- **Margin band**: build a band of the highest, lowest and median operating margin over 10 years and mark the current position. This is the core tool of cycle positioning.
- **Operating leverage**: sensitivity to volume, price and cost pass-through. For short-cycle companies, the quarter-over-quarter change in gross margin is an **immediate reading of volume, price and cost pass-through**.
- **Service margin**: must be disclosed separately or estimated. If the service margin is used to cross-subsidize equipment losses, restate the true profitability of the equipment business.
- **Project cost**: the risk of cost overruns on fixed-price contracts must be modeled, especially first units, new technology and long-term contracts.
- **Working capital**: changes in contract assets, inventory and advances received significantly affect cash flow. **Contract assets (unbilled revenue) that keep growing faster than revenue are a major red flag**.
- **M&A and goodwill**: check the ROIC contribution of past M&A, goodwill impairment risk and integration cost.

### Limits on steady-state assumptions

- **Using peak margins as a perpetual assumption is prohibited**. The terminal value must use a mid-cycle margin.
- If orders fall, channel inventory is high and capacity utilization drops, you cannot also give high growth and a high margin.
- The backlog conversion rate of long-cycle companies must deduct the historical average cancellation rate; converting 100% is not allowed.
- Service revenue growth is constrained by growth of the installed base and cannot stay above new-unit sales growth over the long run.

## 6. Valuation methods

### Mandatory

1. **Mid-cycle earnings × mid-range multiple**: the core discipline for industrial stocks. **Peak profit × peak multiple is prohibited**: it is the most common fatal error in valuing cyclicals. Use the 10-year margin band to locate the current cycle position.
2. **Reverse DCF**: solve back from the current price for the implied mid-cycle margin, growth rate and ROIC.
3. **EV/EBITDA as the main multiple**: capital structures differ widely among industrial companies, so EV measures are more comparable than P/E.
4. **SOTP**: diversified groups must be valued by segment, with a higher separate multiple for service/aftermarket.

### Optional

- **EPV**: suitable for mature, stable, low-growth industrial names.
- **Backlog discounting**: for defense/long-term agreement companies, years of backlog coverage can be converted into revenue visibility, and the explicit DCF period can be lengthened accordingly.
- **Spin-off value**: for diversified groups explicitly calculate the gap between the combined value of the parts after a spin-off and the current market value (conglomerate discount).

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Cycle length: short cycle, long cycle and projects cannot be mixed.
- Service share: valuation centers differ significantly between a high aftermarket share and pure equipment sales.
- End markets: the cycles of aviation, energy, autos, construction and semiconductor equipment are not synchronized.
- Technology content: the degree of automation/software decides the margin ceiling.
- Capital structure and M&A strategy: mainly organic growth vs M&A-driven.

Exclusions must be explained: if a company looks like a peer but its cycle length or service share clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

**In results, read orders before revenue**: marginal changes in orders / book-to-bill are the first signal.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do orders, revenue, margin, EPS and guidance differ from consensus? |
| Orders | What are the marginal changes in order growth and book-to-bill? How do they diverge by end market and region? |
| Backlog | Did backlog quality change? What is the cancellation rate? Was the definition adjusted? |
| Channel inventory | Is the order rebound at a short-cycle company restocking or end demand? |
| Gross margin QoQ | How much did volume, price and cost pass-through each contribute? (An immediate reading for short-cycle companies) |
| Service | Did service revenue growth and the attach rate improve? What is the renewal rate? |
| Project execution | Is POC progress normal? Any cost overruns, claims or penalties? |
| Contract assets | Are contract assets growing faster than revenue? Is cash collection lagging? |
| Cycle positioning | Did the position of the current margin in the 10-year band change? |
| Guidance | Does guidance for orders, revenue and margin change the view of the cycle? |
| Call | Did the wording on demand visibility, customer capex, the pricing environment and cost pass-through weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade an order turning point, margin repair, a cycle peak or a spin-off catalyst? |

Remove market and peer performance from the price reaction after results: if the company rises 7% but the industrial sector rises 4% the same day, the company-specific reaction is about +3%.

## 8. Moat and competitive judgment

The core of an industrial moat is the **installed base and switching costs**, not technology alone. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Installed base and aftermarket | A large installed base brings high-attach service revenue with a margin well above new units | Low service share, or service taken by third parties |
| Certification and specification lock-in | The product is written into customer specifications or industry standards; switching needs recertification | General parts that can be replaced directly |
| Technology and patents | Core technology creates a performance gap that shows up as a premium | The technology gap narrows and price competition intensifies |
| Distribution network | Wide, fast-responding distribution and service network | Relies on third-party distribution with no end access |
| Scale and cost | Scale brings purchasing and manufacturing cost advantages | Insufficient scale or persistently low utilization |
| Depth of customer relationships | Joint development; part of the customer's product roadmap | Priced by tender; no long-term relationship |
| Project execution record | A history of delivering large projects on budget and on time | Frequent overruns, delays and claims |
| Capital allocation | M&A keeps raising ROIC, with no goodwill impairment | M&A piles up goodwill while ROIC is diluted |

A qualitative moat must be cross-checked with financial evidence: if "technology leadership" is claimed while the mid-cycle margin is no higher than peers and ROIC keeps falling, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- **Contract assets (unbilled revenue) surge** and grow significantly faster than revenue.
- Gross margin on POC projects jumps suddenly while operating cash flow does not improve with it.
- "Restructuring costs" are booked often, and every year.
- The backlog definition changes (such as including letters of intent or option lots) without restating history.
- Orders grow but end-customer capex guidance is cut: this may be channel restocking or early ordering.
- Acquisitions keep piling up goodwill while ROIC is diluted.
- The service margin is abnormally high and may be cross-subsidizing a loss-making equipment business.
- The fixed-price contract share rises but cost inflation is not reflected in pricing.
- Receivables and inventory both grow faster than revenue.
- Large capacity expansion or expensive M&A at the cycle peak.

### Disconfirming-evidence checklist

Every industrials report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Book-to-bill below 1 for N consecutive quarters.
- Orders fall year over year by more than a set amount, or the backlog cancellation rate exceeds a threshold.
- Operating margin falls below a percentile of the 10-year band.
- The contract assets / revenue ratio exceeds a historical level.
- Service revenue growth or the renewal rate falls below a threshold.
- ROIC is below WACC while M&A continues.

### Common misjudgments

- **Multiplying peak profit by a peak multiple**: the number one error in valuing cyclicals. A low P/E at the top of the cycle is often the most dangerous.
- Treating channel restocking as a recovery in end demand and being unprepared for destocking.
- Treating backlog as locked-in revenue while ignoring cancellation terms and the conversion period.
- Treating POC-recognized profit as realized while ignoring cash flow verification.
- Treating the group margin as the true profitability of each segment while ignoring cross-subsidy from service to equipment.
- Treating M&A-driven revenue growth as better operations while ignoring ROIC dilution.
- Using a single P/E for a diversified group while ignoring differences in segment quality and the conglomerate discount.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, an industrials report must add the following tables or paragraphs:

### Cycle positioning chart (required)

| Metric | 10-year low | 10-year median | 10-year high | Current value | Percentile |
|---|---:|---:|---:|---:|---:|
| Operating margin | | | | | |
| Revenue growth | | | | | |
| Capacity utilization | | | | | |
| ROIC | | | | | |

### Orders / revenue / profit table (required)

| Quarter | Orders | YoY | Book-to-bill | Revenue | YoY | Operating margin |
|---|---:|---:|---:|---:|---:|---:|

### Backlog quality table

| Item | Amount | Share | Notes |
|---|---:|---:|---|
| Total backlog | | | |
| Of which: cancellable part | | | |
| Of which: letters of intent/option lots | | | |
| Years of coverage | | | |
| Historical average cancellation rate | | | |

### Service and aftermarket table

| Metric | Latest value | YoY | Position vs. peers | Source |
|---|---:|---:|---|---|
| Installed base | | | | |
| Service revenue share | | | | |
| Service attach rate | | | | |
| Service margin | | | | |
| Renewal rate | | | | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Mid-cycle revenue growth | | | | |
| Mid-cycle operating margin | | | | |
| Path of service share | | | | |
| Mid-range EV/EBITDA | | | | |
| ROIC vs WACC | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: this company's current margin is at percentile X of its 10-year band; valued on the mid-cycle rather than the current margin, the implied value is ..."
- "Orders and book-to-bill show the cycle is in the ... stage; if this is restocking rather than end demand, the revenue forecast must be lowered by ..."
- "If any core metric among book-to-bill / orders / margin percentile / contract assets / service renewals triggers the following thresholds, I will lower my long-term assumptions: ..."
