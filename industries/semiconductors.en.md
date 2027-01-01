# Semiconductor Industry Deep Research Appendix

Applies to chip design, foundry, IDM, memory, equipment, materials, EDA/IP, packaging and test, and semiconductor systems companies. First split by value-chain position and product category; different segments cannot share one set of cycle indicators or valuation multiples. If the company also has systems, software or services, first split revenue and gross profit, then apply this appendix to each segment separately.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Semiconductor value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Locate the value-chain segment first**, then choose KPIs and valuation methods. Under the one label "semiconductors", the cycle drivers of equipment and memory companies barely overlap.
  - **Fabless / accelerators / CPU**: product performance, software ecosystem, system value content, design win, foundry and advanced packaging supply.
  - **Foundry / IDM**: process node, yield, capacity utilization, wafer ASP, capital intensity and depreciation cycle.
  - **Memory**: bit shipment, bit growth, ASP, inventory, supply discipline and unit cost; **never look only at year-over-year revenue**.
  - **Equipment / Materials / EDA / IP**: backlog, orders, customer capex, service revenue, installed base, export controls and customer concentration.
  - **OSAT / test**: advanced packaging share, utilization, value content per unit, yield and customer qualification.
- Semiconductors are a **cyclical industry**. Any growth conclusion must also state where the industry is in the inventory cycle, capacity cycle and price cycle.
- End markets such as AI, autos, industrial, phones and PCs have different cycles; split by end market, region, customer and product, and **do not apply total industry growth directly to the company**.
- Revenue growth must be split into the contributions of units, ASP, product mix, share and FX. Growth driven by price and growth driven by share have completely different value.
- Geopolitics is a structural variable in this industry, not a footnote in the risk section. Export controls, industrial subsidies and supply-chain regionalization must enter the model.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory filings and company disclosure**: 10-K/10-Q/20-F/annual reports, earnings presentations, original disclosure by suppliers and customers. Used to confirm segment revenue, customer concentration, purchase commitments, inventory and capacity plans.
2. **Industry statistics bodies**: WSTS/SIA sales, unit and ASP statistics; SEMI/SEAJ equipment and fab data; national customs and USGS materials data.
3. **Original regulation and policy texts**: for export controls use the original texts of the BIS Entity List, the EU, Japan and local regulators, not second-hand accounts.
4. **Commercial research**: Gartner, Omdia, TechInsights, TrendForce, Counterpoint, IDC and Yole can supplement share and price, but **the sample, definition and publication date must be stated**.
5. **Teardowns, channel and supply-chain news**: leads only; they can go in the report only after cross-checking with at least company, customer or industry data.

### Fairness mechanism

- **The denominator must be stated**: explain the denominator of any share or TAM (by value or units, with or without memory, with or without internal transactions).
- **Definition warning**: WSTS monthly data may use a moving average; orders may be duplicated, cancelled or span periods; company-defined "AI revenue" differs from one company to another, and the company's definition must be written when it first appears.
- **Separate cycle from structure**: for revenue growth, answer whether it is restocking, share gains, higher content or price rises. The four have completely different durability.
- **Write counter-evidence first**: for example, "strong AI demand" must be tied to orders, capacity reservations, customer capex guidance or HBM/advanced packaging allocation, not only to management's description.
- **Avoid survivorship bias**: the peer set must include companies at the cycle peak, pressured companies and companies that have lost node leadership.
- **Three-layer inventory check**: company inventory days, customer/channel inventory and industry shipments/ASP must all confirm one another; looking only at company inventory lags badly.

## 3. Semiconductor value-driver tree

The intrinsic value of a semiconductor company can be split into:

```text
Enterprise value =
  total end demand (modeled separately by end market)
  × content per device/system (content per unit)
  × market share
  × ASP and position in the price cycle
  × steady-state gross margin (yield, mix, cost curve)
  × return on R&D and capital intensity
  × through-cycle ROIC
  ÷ risk-adjusted discount rate (including a geopolitical premium)
  − inventory/capacity mismatch losses
  − customer and foundry concentration risk
  − export control and market access losses
```

The report answers at least:

- Does growth come from end demand, higher content, share gains, price rises or restocking?
- Has technology leadership already shown up as share, ASP, gross margin or return on capital? If not, is the lead only a story?
- Where is the company in the inventory cycle? Do the three layers of company, customer and channel inventory agree?
- What is the return path of capital expenditure? Does the timing of capacity match the timing of demand?
- Is revenue lost to export controls permanent, or will other regions/customers replace it?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to segment | Common traps |
|---|---|---|---|
| Units / shipments | Quantity shipped | Fabless, IDM | Distinguish from end sales (sell-through); channels can stockpile |
| ASP | Average selling price | All segments | Mix changes hide real pricing; a higher high-end share raises ASP |
| Content per unit | Semiconductor value per device | Fabless | Higher content is a long-term structural driver; separate it from share |
| Design win | Design selected by a customer | Fabless | **An announced design win is not realized revenue**; check the mass-production date |
| Market share | Share (by value or units) | All segments | A different denominator can reverse the conclusion |
| Wafer shipments | Wafers shipped | Foundry, IDM | Read with node mix; advanced-node prices differ enormously |
| Utilization | Capacity utilization | Foundry, IDM, OSAT | **Full load is not a high return**; it depends on node and pricing |
| Node mix | Process node structure | Foundry | Advanced-node share determines gross margin and the technology premium |
| Yield | Share of good dies | Foundry, IDM, OSAT | Early-node yield ramp directly decides when profit arrives |
| Wafer ASP | Price per wafer | Foundry | Heavily affected by customer structure and node changes |
| Bit shipment / bit growth | Bits shipped and their growth | Memory | Revenue growth may come only from price; volume and price must be split |
| Cost per bit | Unit cost | Memory | Process migration is the long-term path to lower cost |
| Inventory days | Inventory / daily cost | All segments | Read together with customer and channel inventory |
| Bookings / backlog | Orders and orders on hand | Equipment, materials | **Backlog can be cancelled, postponed or double-ordered** |
| Book-to-bill | Ratio of orders to shipments | Equipment | Some companies have stopped disclosing it; use substitutes |
| WFE | Global wafer fab equipment spending | Equipment | An industry total; cross-check with customer capex |
| Service / installed base | Service revenue and equipment in service | Equipment | Service revenue cushions the cycle; list it separately |
| RPO / ARR / royalty | Subscriptions and royalties | EDA/IP | **Subscription metrics and the royalty cycle cannot be mixed** |
| Advanced packaging revenue share | Share of CoWoS/HBM and similar | OSAT, Foundry | Valuation of ordinary and advanced packaging cannot be mixed |
| Capex / revenue | Capital intensity | Foundry, IDM, Memory | Match with the depreciation cycle and capacity timing |
| Through-cycle ROIC | Return on invested capital averaged over the cycle | Asset-heavy segments | Single-year ROIC is meaningless; it must span the cycle |
| Restricted revenue share | Revenue affected by export controls | All segments | Separate permanent loss from the replaceable part |

The 8 metrics that must be disclosed first: units and ASP split, product/end-market mix, share, gross margin bridge, inventory days (three layers), capex and depreciation, customer concentration, share of export-restricted revenue.

## 5. Financial model structure

### Revenue model

Choose drivers by segment, and avoid extrapolating a single revenue growth rate:

1. **Fabless**: `end-market units × content × share × ASP`, modeled separately by end market (AI/data center, phones, PCs, autos, industrial).
2. **Foundry / IDM**: `wafer starts × utilization × wafer ASP`, layered by node.
3. **Memory**: `bit shipment × ASP`, with a supply-demand balance table (supply growth vs. demand growth) to judge the price direction.
4. **Equipment**: `customer capex × share × equipment mix` + service revenue (installed base × service revenue per unit).
5. **EDA/IP**: model subscription revenue (driven by ARR/RPO) and royalty revenue (customer shipments × royalty rate) separately.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; cycle assumptions must be stated explicitly (turning points of the price, inventory and capex cycles).
- List the contributions of volume, price, mix, share and FX separately; when they cannot be split, write "split not obtained" and lower confidence.
- For the inventory cycle use the **three-layer check**: company inventory days + customer/channel inventory + industry shipments/ASP.

### Cost, capital and gross margin model

- **Gross margin bridge**: split at least price, product mix, yield, foundry/material cost, depreciation and one-off inventory write-downs/reversals. Gross margin from shortage pricing cannot be extrapolated.
- **Capex and depreciation**: build a 5–10 year bridge, stating the capacity start date, depreciation life and ramp curve. Subsidies (such as the CHIPS Act) and customer prepayments distort FCF and must be listed separately.
- **R&D intensity**: R&D on advanced nodes and large chips is both a barrier to entry and a fixed cost. R&D/revenue must match the pace of the product roadmap.
- **Net working capital**: inventory, receivables and purchase commitments all worsen at once when the cycle turns, and must be modeled together.
- **Purchase commitments and capacity reservations**: long-term agreements (LTA) and capacity prepayments become liabilities when demand falls; they must be extracted from the notes.

### Limits on steady-state assumptions

- For asset-heavy segments (Foundry/IDM/Memory), the DCF **must check through-cycle ROIC**; peak margins cannot be used as a perpetual assumption.
- If inventory days rise, customer capex is revised down and prices enter a downcycle, you cannot also give high growth, high gross margin and a low discount rate.
- Memory has no stable steady-state margin; it must be derived from a through-cycle average or the supply-demand balance.
- If the effect of export controls is judged a permanent loss, TAM and terminal share must be lowered directly, not just covered by a risk premium.

## 6. Valuation methods

### Mandatory

1. **Reverse DCF**: solve back from the current price for implied end demand, share, ASP path and steady-state gross margin, answering "what has the market already priced in".
2. **Three-scenario DCF**: scenarios must cover end demand, share, the ASP/price cycle, gross margin, export restrictions, supply bottlenecks and capex returns. **Probabilities cannot be set by management guidance alone**.
3. **Through-cycle multiples**: P/E, EV/EBITDA and EV/Sales must all use through-cycle normalized earnings. **Applying a mid-range multiple to peak profit is prohibited**: it is the most common fatal error in semiconductor valuation.
4. **Cycle position calibration**: state where current earnings are relative to the through-cycle mean (X% above/below the peak) and explain why.

### Optional

- **P/B and replacement value**: usable for Foundry/IDM at the cycle bottom, reflecting the cost of rebuilding capacity.
- **Normalized earnings method**: at the cycle bottom, restore earnings with the through-cycle average margin, then apply the mid-range multiple.
- **SOTP**: value multi-business companies by design, manufacturing, networking, software or services segment; **list net cash and strategic investments separately to avoid double counting**.
- **Capacity value method**: for equipment and materials companies, cross-check with installed base × lifetime service value per unit.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- **Value-chain segment**: Fabless, Foundry, IDM, Memory, Equipment, EDA/IP, OSAT; **they cannot be mixed across segments**.
- End-market exposure: share of AI/data center, phones, PCs, autos, industrial and consumer.
- Cycle position: restocking, destocking, prices rising or falling.
- Capital intensity: asset-light design companies and asset-heavy manufacturers need different valuation frameworks.
- Geopolitical exposure: how far export controls apply, where capacity is located, customer regions.

Exclusions must be explained: if a company looks like a peer but its capital intensity, end-market structure or cycle position clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

Four bridges must be built after results: **revenue bridge** (units/ASP/mix), **gross margin bridge** (price/yield/cost), **inventory bridge** (company/customer/channel) and **supply bridge** (capacity/advanced packaging/HBM/equipment).

| Module | Must-ask questions |
|---|---|
| Surprise | Where do revenue, gross margin, EPS and next-quarter guidance differ from consensus? |
| Revenue split | Did the increase come from units, ASP, mix, share or FX? From which end market? |
| Orders and consumption | Do orders match actual end consumption? Is it real demand, or restocking/double ordering? |
| Inventory | Do company, customer and channel inventory move the same way? At what percentile are inventory days? |
| Gross margin | Did the change come from price, yield, mix, depreciation or inventory write-downs/reversals? |
| Product roadmap | Are mass production, yield ramp and customer adoption of the next generation on schedule? Any delay? |
| Supply | Are advanced packaging, HBM or foundry capacity a bottleneck? How is allocation decided? |
| Capex | Are capital expenditure and purchase commitments ahead of real demand? Is the return path clear? |
| Geopolitics | Does the effect of export controls shift to other customers/regions, or disappear for good? |
| Guidance | Does guidance for revenue, gross margin and capex change the long-term model and the view of the cycle? |
| Call | Did the wording on demand visibility, order quality, pricing environment and customer inventory weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade AI demand, the inventory turning point, the price cycle or capex returns? |

Remove market and peer performance from the price reaction after results: if the company rises 10% but the semiconductor index (such as SOX) rises 6% the same day, the company-specific reaction is about +4%.

## 8. Moat and competitive judgment

A semiconductor moat cannot just be "technology leadership". **Technology leadership must show up as share, ASP, gross margin or return on capital**; otherwise it is only R&D spending. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Software ecosystem lock-in | Developer toolchain and programming model form a migration barrier (such as CUDA) | Only a hardware performance lead; the software is replaceable |
| Process learning curve | Advanced-node yield ramps consistently faster, with a steeper cost curve | A node follower, one generation behind in yield |
| IP and patent barrier | Core IP portfolio gives cross-licensing leverage and an entry threshold | The IP can be worked around or has expired |
| Qualification and switching cycle | Long automotive/industrial/medical qualification cycles with very high switching costs | Consumer products; customers can switch quickly |
| Scale and purchasing power | Scale brings cost advantages in wafers, materials and packaging | Insufficient scale and weak bargaining power over capacity |
| Installed base and service | Equipment in service creates lasting service revenue and customer stickiness | One-off sales with no later revenue |
| Customer co-design | Deep joint development with leading customers; part of their roadmap | Supplier of standard parts competing on price |
| Control of capacity and allocation | Holds scarce capacity (advanced packaging/HBM) and can allocate it | Depends on third-party capacity with no priority |

A qualitative moat must be cross-checked with financial evidence: if "technology leadership" is claimed while share is falling, ASP is under pressure and gross margin is below peers, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- Inventory and receivables rise together, faster than revenue.
- Backlog is strong but customer capex guidance is revised down: orders may be double-booked or about to be cancelled.
- Gross margin improves mainly from shortage pricing, not lower cost or a better product mix.
- High capex together with falling capacity utilization.
- Repeated product roadmap delays, or mass production dates that keep moving back.
- Excessive exposure to a single customer, foundry or region with no alternative.
- Company-defined "AI revenue" lacks a clear definition or the definition keeps changing.
- Large buybacks or expensive acquisitions at cycle-peak profit levels.
- Large purchase commitments (LTA) and capacity prepayments while demand visibility falls.
- A memory company expands at high prices while peers expand too (supply discipline breaks down).

### Disconfirming-evidence checklist

Every semiconductor report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Share in an end market falls for N consecutive quarters.
- Gross margin falls below a threshold and mix or one-off factors cannot explain it.
- Inventory days exceed a historical percentile, or channel inventory is well above the company inventory trend.
- Yield ramp or mass production of a new node is delayed beyond a set period.
- Customer capex guidance is cut by more than a set amount.
- Export controls widen to product categories that can still be sold today.

### Common misjudgments

- **Applying a mid-range multiple to peak profit**: the number one error in semiconductor valuation. A low P/E at the cycle high is often the most expensive moment.
- Treating restocking demand as structural growth and being unprepared for the downcycle.
- Treating backlog as locked-in revenue and ignoring cancellation and postponement terms.
- Treating a design win as revenue and ignoring the mass-production date, share allocation and final volume.
- Treating full load as a high return and ignoring node structure and price levels.
- Treating memory revenue growth as volume growth when it all came from price.
- Equating technology leadership with investment value without asking whether it turns into financial results.
- Simply adding a risk discount for export controls without adjusting TAM and terminal share.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a semiconductor report must add the following tables or paragraphs:

### Value-chain position and KPI table

| Metric | Latest value | YoY/QoQ | 8-quarter trend | Position vs. peers | Source and definition |
|---|---:|---:|---|---|---|
| Value-chain position and main segments | | | | | |
| Units / ASP split | | | | | |
| End-market revenue structure | | | | | |
| Share (state the denominator) | | | | | |
| Gross margin (with bridge) | | | | | |
| Inventory days (company/channel) | | | | | |
| Capex / depreciation | | | | | |
| Customer concentration | | | | | |
| Share of export-restricted revenue | | | | | |

### Inventory and supply cycle table

| Layer | Current level | Historical percentile | Direction | Source |
|---|---:|---:|---|---|
| Inventory cycle position (restocking/destocking) | | | | |
| Capacity utilization (company or foundry) | | | | |
| Company inventory days | | | | |
| Customer/channel inventory | | | | |
| Industry shipments / ASP | | | | |
| Key supply bottlenecks (advanced packaging/HBM/equipment) | | | | |

### Roadmap and validation points

| Product/node | Planned mass production | Yield status | Customer adoption | Risk |
|---|---|---|---|---|

### Valuation assumptions table (through-cycle)

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| End demand growth | | | | |
| Share path | | | | |
| ASP / price cycle | | | | |
| Through-cycle gross margin | | | | |
| Through-cycle ROIC | | | | |
| Normalized earnings and mid-range multiple | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this quarter's revenue, but whether over the next N years it can hold Y% share in end market X and keep through-cycle gross margin at Z%."
- "Current earnings are at ... relative to the through-cycle mean; using normalized rather than current earnings, the valuation multiple would be ..."
- "If any core metric among share / gross margin / inventory / yield / customer capex triggers the following thresholds, I will lower my long-term assumptions: ..."
