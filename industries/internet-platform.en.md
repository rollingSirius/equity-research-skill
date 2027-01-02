# Internet/Platform Industry Deep Research Appendix

Applies to platform companies in search, e-commerce, social, advertising, local services, streaming and the sharing economy. Core features: network effects + falling marginal cost + incubation of several businesses; the valuation difficulty is the mix of "mature cash cows + cash-burning options". If the company has a cloud/infrastructure segment, model it separately (see `industries/saas.en.md`) and do not share a multiple with advertising.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Platform value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Identify the business type first**, then choose KPIs:
  - **Advertising platforms** (search/feed/social): user time × monetization (ad load, eCPM), advertiser ROI, sensitivity to the macro advertising cycle.
  - **E-commerce/marketplaces**: GMV, take rate, fulfillment cost ratio, category mix (high-frequency low-margin vs low-frequency high-margin).
  - **Subscription/streaming**: net subscriber adds, ARPU, churn, content amortization policy (gap between cash spending and amortization).
  - **Local services/sharing economy**: order volume, economics per order, rider/driver supply cost, subsidy intensity.
  - **Cloud/infrastructure segment**: model separately; see the SaaS appendix.
- **Most platforms are SOTP names**: use DCF/multiples for mature businesses and option pricing or unit economics for new ones; **packaging everything into one P/E is prohibited**.
- Revenue growth must be split into **volume and price**. Reporting only advertising revenue without splitting impressions and eCPM hides cyclicality.
- In an AI / cloud / data center expansion, **maintenance capex and growth capex** must be separated: the former is the cost of keeping current revenue capacity, the latter is future revenue capacity. **Do not mechanically lower the quality judgment just because growth capex holds down FCF margin.**
- SBC is a real cost for platform companies. Always use FCF after SBC and the diluted share count.

## 2. Sources and fairness mechanism

### Source priority

1. **Results and 10-K segment notes**: segment revenue, operating profit, capex, definitions of user metrics. **Antitrust litigation documents often disclose internal data** and are a high-value source.
2. **Operating data reported by the platform**: MAU/DAU, GMV, orders, subscribers. **Watch for definition changes and how "active" is defined**.
3. **Third-party measurement**: Sensor Tower, data.ai, Similarweb, eMarketer (advertising share), Nielsen. Sampling method and coverage bias must be stated.
4. **Advertiser/merchant surveys and channel checks**: only as leads; cross-check with company disclosure.
5. **Original regulatory and policy texts**: privacy policy (such as ATT), antitrust rulings, content regulation, platform liability legislation.

### Fairness mechanism

- **Definition changes must be flagged**: changes in the definition of MAU, DAU, GMV or "active users" create false growth. Whether history was restated must be stated.
- **GMV definition**: whether it includes returns, cancellations, first-party and third-party, cross-border and taxes. GMV on different definitions is not comparable.
- **Volume and price must be separated**: advertising revenue must be split into impressions (volume) and eCPM (price); e-commerce must be split into GMV and take rate.
- **Write counter-evidence first**: for example, "AI improves advertising efficiency" must be tied to eCPM trends, advertiser retention or conversion data, not only to management's description.
- **Separate cycle from structure**: falling advertising revenue may be the macro advertising cycle, share loss or cannibalization by new formats. They must be separated with share and volume/price data.
- **Avoid survivorship bias**: the peer set must include platforms that have lost share and companies disrupted by new formats.

## 3. Platform value-driver tree

Choose the driver tree by business type:

```text
advertising value    = users × time × ad load × price (eCPM) × advertiser retention
e-commerce value     = GMV × take rate − fulfillment/subsidies − acquisition cost
subscription value   = subscribers × ARPU × retention period − content/service cost
local services value = orders × GMV per order × take rate − fulfillment subsidies

Enterprise value =
  Σ mature businesses (steady-state profit × sustainability)
  + Σ new businesses (probability that unit economics turn positive × scale ceiling)
  + net cash and investments
  − SBC dilution
  − regulatory penalties and structural risk (scenario probability)
  − risk that growth capex does not pay off
```

The report answers at least:

- Does revenue growth come from user growth, time growth, better monetization or price? How much does each contribute?
- How much room is left for monetization? Is ad load already near the limit of user experience?
- Do the unit economics of new businesses have a clear path to positive? Or are they held up by a TAM story?
- What is the revenue conversion path of growth capex (especially AI/data centers)? What are utilization and ROIIC?
- Is the regulatory risk at the level of fines, or could it force a break-up or change the business model?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to business | Common traps |
|---|---|---|---|
| MAU / DAU | Monthly/daily active users | All platforms | **Definition changes are the most common way to dress up results** |
| DAU/MAU | User stickiness ratio | Social, content | A high ratio means high-frequency use |
| Time spent | Average time per user | Advertising platforms | Time growth from low-quality content hurts advertising value |
| Ad load | Advertising load rate | Advertising platforms | Raising ad load is a one-time benefit with an experience ceiling |
| Impressions | Ads shown | Advertising platforms | Separate volume growth from price |
| eCPM / unit price | Revenue per thousand impressions | Advertising platforms | A price decline is often hidden by impression growth |
| Number/concentration of advertisers | Active advertisers and concentration | Advertising platforms | Risk of losing large advertisers |
| GMV | Gross merchandise value on the platform | E-commerce, local services | **State whether returns and cancellations are included; easily inflated** |
| Take rate | Platform revenue / GMV | E-commerce, local services | Raising the take rate may hurt merchant retention |
| Fulfillment cost ratio | Fulfillment cost / GMV or revenue | E-commerce | Decides the true profitability of e-commerce |
| Unit economics (UE) | Contribution profit per order/user | New businesses | **TAM cannot replace a UE argument** |
| Net subscriber adds | Adds − churned | Subscription, streaming | Subscribers won in promotions are low quality with high churn |
| ARPU | Revenue per user | All platforms | Separate the effect of regional mix changes |
| Churn | Rate of loss | Subscription | Look separately at churn after free trials convert |
| Content cost and amortization | Cash spending vs amortization | Streaming | **The gap between cash and amortization is key**; check the notes for off-balance-sheet content obligations |
| Subsidy intensity | Subsidies / GMV or orders | New businesses, local services | Subsidy-driven growth retains poorly |
| Acquisition cost | Marketing expense / new users | All platforms | Compare with user lifetime value |
| SBC / revenue | Share of stock compensation | All platforms | **Using FCF multiples that exclude SBC is prohibited** |
| Maintenance vs growth capex | Split of capital expenditure | Cloud/AI businesses | When not split, it must be stated and handled with a range |
| RPO / backlog | Contracts on hand in the cloud segment | Cloud segment | Measures how fast growth capex is absorbed |
| ROIIC | Return on incremental invested capital | All platforms | Tests whether reinvestment creates value |

The 8 metrics that must be disclosed first: user scale and stickiness, time or frequency, volume/price split of monetization (eCPM or take rate), GMV definition, unit economics of new businesses, SBC/revenue, split of maintenance and growth capex, segment operating margin.

## 5. Financial model structure

### Revenue model

Model each business segment separately; combined forecasts are prohibited:

1. **Advertising**: `users × time × ad load × eCPM`, splitting demand by region and vertical (e-commerce/gaming/finance/autos).
2. **E-commerce**: `GMV × take rate`, with GMV split into buyers × frequency × average ticket; list first-party and third-party separately.
3. **Subscription/streaming**: `opening subscribers + adds − churned = closing subscribers`, times ARPU; layer by region (ARPU differs enormously).
4. **Cloud segment**: see the SaaS appendix; driven by RPO/backlog and consumption growth.
5. **New businesses**: model as unit economics × scale path, stating when it turns positive and the scale required.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years with segments listed separately; forecasting only a consolidated revenue CAGR is not allowed.
- Advertising revenue must have separate forecasts for volume (impressions) and price (eCPM).
- List organic growth and M&A separately; when they cannot be split, write "split not obtained" and lower confidence.

### Cost, capex and margin model

- **Segment margins**: model each segment separately. The high margin of mature businesses should not be used to hide continued losses in new ones.
- **Fulfillment and content cost**: the fulfillment cost ratio of e-commerce and the content amortization policy of streaming must be discussed separately. **For streaming, compare the gap between content cash spending and amortization expense**: a persistently negative gap means profit is flattered by the amortization policy.
- **Growth capex bridge**: when AI infrastructure, training/inference cost or data center investment is significant, you must give the conversion between maintenance capex, growth capex, the unit inference cost trend, utilization, RPO/backlog and new revenue.
- **SBC**: enters both diluted shares and the discussion of true economic cost. Non-GAAP margin cannot replace FCF after SBC.
- **Working capital**: payment terms in e-commerce and merchant settlement cycles on platforms significantly affect cash flow; list them separately.

### Limits on steady-state assumptions

- Advertising monetization has a ceiling: ad load is constrained by user experience and eCPM by advertiser ROI. **The global advertising market is roughly 1–1.5% of GDP, so share has a ceiling**; the reverse DCF must test whether the implied share is reasonable.
- If user growth stalls, time falls and eCPM is under pressure, you cannot also give high revenue growth and a high margin.
- New businesses must not all be assumed to succeed. A probability of turning positive must be given, or scenario weighting used.
- If growth capex continues but revenue conversion and utilization do not improve, lower ROIIC and reassess the value of the investment.

## 6. Valuation methods

### Mandatory

1. **SOTP as the main framework**: a three-stage DCF for core businesses; "scenario × unit economics" or a discounted private-market comparison for loss-making new businesses; **net cash listed separately**.
2. **Reverse DCF**: especially useful for platform giants: solve back from the current price for the implied advertising market share, GMV scale or user monetization, and **test whether it is possible against the market ceiling**.
3. **FCF multiple after SBC**: calculated on diluted shares; using a basis that excludes SBC is prohibited.
4. **Owner earnings bridge** (when AI/cloud capex is significant): `operating cash flow − maintenance capex = maintenance FCF`; tie growth capex separately to revenue conversion, utilization, RPO/backlog, segment margin and ROIIC. If it cannot be split, write "maintenance/growth capex split not obtained" and handle it with a range or scenarios.

### Optional

- **Segment multiple method**: EV/EBIT for mature advertising, EV/Revenue for cloud, EV/GMV or EV/EBITDA for e-commerce.
- **Option pricing**: a real options framework can be used for early new businesses, but the fragility of the assumptions must be explained.
- **User value method**: `value per user × number of users` as a cross-reference, not a main valuation.

**The regulatory discount must be explicit**: handle antitrust fines, forced break-ups and business model restrictions with **scenario probabilities**; **do not hide them in WACC**.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Monetization model: advertising, commissions, subscriptions and transactions cannot be mixed.
- Type of network effect: cross-side (marketplaces), same-side (social), none (content).
- Growth stage: mature cash cow, high-growth monetization, cash-burning expansion.
- Region and regulation: degree of exposure to privacy policy, antitrust and content regulation.
- Capital intensity: asset-light platforms differ from asset-heavy platforms (data centers, logistics).

Exclusions must be explained: if a company looks like a peer but its monetization model or capital intensity clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

| Module | Must-ask questions |
|---|---|
| Surprise | Where do segment revenue, operating profit, EPS and capex guidance differ from consensus? |
| Advertising volume/price | How much did impressions and eCPM each contribute to revenue growth? Did eCPM fall year over year? |
| Vertical demand | How does demand diverge among advertiser industries (e-commerce/gaming/finance/autos)? |
| New format impact | How far do new formats such as short video and AI search cannibalize existing ad slots? |
| E-commerce | Do GMV and revenue diverge? Why did the take rate change? What is the fulfillment cost trend? |
| Subscription/content | What is the quality of net adds? Is the gap between content cash spending and amortization widening? |
| Cloud segment | How does growth compare with the big peers this quarter? Is the operating margin ramping? How fast is RPO/backlog absorbed? |
| Capex | How much did capital expenditure guidance change? How is it split into maintenance and growth? What is utilization? |
| New businesses | Is the path to smaller losses being delivered? Are unit economics improving? |
| SBC | What is the SBC/revenue trend? Is dilution fully offset by buybacks? |
| Capital allocation | Did management's wording on capex, buybacks and narrowing losses in new businesses change? |
| Regulation | What is the real effect of litigation, fines and policy changes on the business model? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade AI monetization, the advertising cycle, capex returns or regulatory outcomes? |

Remove market and peer performance from the price reaction after results: if the company rises 9% but the internet sector rises 5% the same day, the company-specific reaction is about +4%.

## 8. Moat and competitive judgment

The core of a platform moat is the **network effect**, but network effects have limits and can fade. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Cross-side network effect | Buyers and sellers attract each other; the scale advantage reinforces itself | Multi-homing is common; users can use several platforms at once |
| Same-side network effect | More users mean more social value; moving needs collective action | The social graph can be copied; young users move to new platforms |
| Data and algorithm flywheel | Data scale turns into a measurable recommendation/advertising efficiency advantage | Data is replaceable and the algorithm gap is narrowing |
| Ecosystem and switching costs | Accounts, payments, content and devices form an ecosystem lock-in | A single service with low switching costs |
| Monetization efficiency | eCPM or take rate above peers and stable | Raising monetization drives users or merchants away |
| Supply-side barriers | Exclusive content, exclusive merchants, scarce supply | Suppliers have strong bargaining power and costs keep rising |
| Distribution entry point | Controls the operating system, browser or default entry | Relies on third-party distribution and is bound by platform policy |
| Return on reinvestment | New business ROIIC above the cost of capital | Long-term cash burn without better unit economics |

Financial verification: cross-check **share stability + pricing power (eCPM/take rate trend) + ROIIC**. If "a strong network effect" is claimed while share falls, eCPM declines and new business ROIIC is negative, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- The definition of MAU/DAU/GMV changes without restating history.
- The gap between GMV and revenue keeps widening (GMV grows but monetization falls).
- "Other revenue" or unallocated revenue swells quickly, hiding weakness in the main business.
- Advertising revenue growth relies entirely on impressions while eCPM keeps falling.
- Ad load is near or above the industry ceiling, yet monetization is still assumed to rise.
- New businesses replace unit economics with a TAM story while losses keep widening.
- Streaming content cash spending is well above amortization, and off-balance-sheet content obligations grow quickly.
- Regulatory penalties become routine, or the core business model faces structural limits.
- SBC is high and buybacks only offset dilution, leaving shareholders no real return.
- The founder/executives keep selling large amounts, at a pace that diverges from fundamentals.
- Growth capex rises sharply without matching improvement in utilization, RPO or revenue conversion.

### Disconfirming-evidence checklist

Every platform report lists at least 3 evidence thresholds that could overturn the main conclusion:

- DAU/MAU or user time falls for N consecutive quarters.
- eCPM or take rate falls below a threshold.
- The gap between GMV and revenue growth exceeds a set number of percentage points.
- New business unit economics do not turn positive by the promised date.
- Cloud/AI segment utilization or RPO growth falls below a threshold and growth capex cannot be absorbed.
- An antitrust ruling requires divesting a core business or changing default distribution.

### Common misjudgments

- Valuing a multi-business platform on a single P/E, hiding losses in new businesses or decline in mature ones.
- Treating GMV growth as revenue growth while ignoring take rate changes.
- Treating user growth as value growth while ignoring how well new users monetize (ARPU in emerging markets is very low).
- Using FCF multiples that exclude SBC, which systematically overstates value.
- Treating FCF held down by growth capex as worse quality or, conversely, treating all capex as growth investment.
- Justifying new business value with TAM while ignoring that unit economics have never turned positive.
- Stuffing regulatory risk into WACC instead of modeling it explicitly with scenario probabilities.
- Ignoring how the streaming content amortization policy flatters profit.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a platform report must add the following tables or paragraphs:

### Segment revenue-profit-valuation table (must reconcile with the SOTP total)

| Segment | Revenue | Growth | Operating profit | Margin | Valuation method | Value |
|---|---:|---:|---:|---:|---|---:|

### Core KPI table

| Metric | Latest value | YoY/QoQ | 8-quarter trend | Position vs. peers | Source and definition |
|---|---:|---:|---|---|---|
| MAU / DAU (with definition) | | | | | |
| Time per user / frequency | | | | | |
| Impressions (volume) | | | | | |
| eCPM (price) | | | | | |
| GMV (with definition) | | | | | |
| Take rate | | | | | |
| Net subscriber adds / ARPU / churn | | | | | |
| SBC / revenue | | | | | |

### New business unit economics table

| Business | Current UE | Path to positive | Scale required | Burn rate | Probability of turning positive |
|---|---:|---|---:|---:|---:|

### AI / capex return bridge

| Item | Amount | Notes |
|---|---:|---|
| Operating cash flow | | |
| Maintenance capex | | |
| Maintenance FCF | | |
| Growth capex | | |
| Matching new revenue / RPO | | |
| Utilization | | |
| Incremental ROIIC | | |

### Regulatory scenario table

| Scenario | Probability | Effect on revenue/profit | Effect on valuation |
|---|---:|---|---|

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this quarter's advertising revenue, but whether monetization can keep rising over the next N years, and whether the ROIIC of new business/AI investment can exceed the cost of capital."
- "The advertising market share or GMV scale implied by the current price is ...; against the market ceiling, this implied requirement is reasonable/aggressive/conservative."
- "If any core metric among user time / eCPM / take rate / new business UE / capex returns triggers the following thresholds, I will lower my long-term assumptions: ..."
