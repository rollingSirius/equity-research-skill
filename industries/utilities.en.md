# Utilities Industry Deep Research Appendix

Applies to regulated electricity/gas/water, utility holding companies, independent power producers and power infrastructure with long-term contracts. First separate regulated rate base, competitive generation, development projects and non-utility businesses; risk, return mechanism and valuation method are completely different across the four, and the same set of multiples cannot be shared.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Utilities value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Identify the regulatory nature first**: returns of regulated businesses are decided by regulatory rulings, and those of competitive generation by market power prices. Applying rate-base valuation to merchant generation is a fundamental error.
- The main line of value in utilities is **rate base growth × return actually earned**, not revenue growth. Revenue growth creates no value unless it brings rate base expansion and timely recovery.
- **The "allowed return" is not the actual earned ROE**; **regulatory assets are not automatically recoverable**. The original text of the final rate case ruling must be read.
- High capex is not high value per share. If capital expenditure is funded by issuing equity, growth per share is eaten by dilution.
- Weather is a major source of noise; every load and earnings comparison must be weather-normalized.
- Affordability (the customer bill) is a political constraint. Bills that grow too fast limit future room for rate increases; this is a hidden ceiling on long-term returns.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory rulings and filings**: rulings of state/national utility commissions (PUC/PSC), FERC filings. For the US use FERC eLibrary/Data (Form 1, 2, 3-Q, 714, EQR) and state PUC rate case documents. This is the only source that can confirm allowed ROE, equity layer, cost allocation and the recovery mechanism.
2. **Statutory and financial disclosure**: 10-K/10-Q, regulatory accounts, capital plan presentations.
3. **System and industry data**: EIA data on generation/load/fuel/retail prices, NERC reliability assessments, capacity and clearing prices of system operators (ISO/RTO).
4. **Other markets**: use the original texts of the local energy regulator, system operator and permits.
5. **Specialist databases and sell-side**: only as a supplement; must not replace the original rate case text.

### Fairness mechanism

- **The final rate case ruling must be read**: cost allocation, regulatory lag, fuel adjustment clauses, performance incentives and penalties are all in the ruling; summaries and press releases are not enough.
- **Allowed and earned must be shown side by side**: giving only allowed ROE is incomplete. Actual earned ROE and the reason for the gap (lag, overruns, weather, disallowed cost) must be given.
- **Disclose by jurisdiction**: the group average of a multi-jurisdiction company hides weak jurisdictions. Rate base, allowed ROE and the regulatory environment must be listed by jurisdiction.
- **Write counter-evidence first**: for example, "data center load will drive growth" must be tied to interconnection queue position, signed contracts, customer credit and construction timing, not only to letters of intent.
- **Separate accounting definitions**: GAAP EPS, adjusted EPS and regulatory accounting earnings are three sets of numbers; comparisons across periods must be consistent.
- **Avoid survivorship bias**: the peer set must include companies in both friendly and unfriendly regulatory jurisdictions.

## 3. Utilities value-driver tree

The value of a regulated utility can be split into:

```text
regulated revenue requirement ≈ operating cost + depreciation + tax + approved rate base × allowed return

Growth in value per share =
  rate base growth
  × return actually earned (earned ROE)
  × timeliness of recovery (1 − regulatory lag loss)
  − dilution from equity funding
  − project overruns and disallowed amounts
  − regulatory penalties and affordability constraints
```

The report answers at least:

- Is the rate base growth plan already approved by the regulator? Or is it only the company's plan?
- How large is the gap between earned ROE and allowed ROE? Is it structural or cyclical?
- What is the funding structure of the capital plan? How much will share issuance dilute earnings per share?
- Where does customer bill growth stand relative to inflation and income growth? Has affordability become a political issue?
- Who bears the risk of overruns and delays on large projects (nuclear, transmission, offshore wind)?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Research use | Common traps |
|---|---|---|---|
| Rate base | Net assets approved to earn a return | Basis of value growth | Definitions differ by jurisdiction; list separately |
| Rate base growth | Rate base year over year | Main driver of long-term EPS growth | Separate approved from planned |
| Allowed ROE | Return on equity approved by the regulator | Theoretical ceiling | **Not the return actually earned** |
| Earned ROE | Actual return on equity | True profitability | Persistently below allowed means a structural problem |
| Equity layer | Equity share recognized by the regulator | Decides the base for equity returns | Actual capital structure may differ from the regulatory assumption |
| Regulatory lag | Time from incurring cost to recovery in rates | Source of return erosion | Lag losses are amplified significantly in high inflation |
| Customer bill | Average bill per household | Affordability and political risk | Bills growing too fast limit future rate increases |
| Weather-normalized load | Electricity use normalized for weather | True demand trend | Load comparisons without normalization are meaningless |
| Sales / load growth | Growth in electricity sold | Demand driver | Split data centers, electrification, population and weather |
| SAIDI / SAIFI | Outage duration/frequency | Reliability | Poor reliability triggers performance penalties |
| Capacity factor | Unit utilization | Generation asset efficiency | Different technologies cannot be compared directly |
| Heat rate | Heat consumption rate | Thermal efficiency | Decides fuel cost and dispatch priority |
| Capex | Capital expenditure | Source of rate base growth | Split maintenance, reliability, growth and environmental projects |
| CWIP | Construction work in progress | Future rate base | Whether it counts in rate base affects cash flow timing |
| AFUDC | Capitalized funding cost during construction | Part of book profit | **AFUDC lifts profit but generates no cash** |
| FFO / Debt | Operating cash flow / debt | Core rating metric | A downgrade raises the cost of capital |
| Interest coverage | Times interest earned | Ability to service debt | Significant pressure when rates rise |
| Merchant exposure | Share of uncontracted generation | Power price volatility risk | Value separately from the regulated business |
| PPA / hedge coverage | Share of output locked in | Cash flow visibility | Repricing risk at expiry |
| Decommissioning and environmental liabilities | Nuclear decommissioning, coal ash, wildfire reserves | Hidden liabilities | Under-provisioning is a major risk |

The 8 metrics that must be disclosed first: rate base and growth by jurisdiction, allowed vs earned ROE, regulatory lag, capital plan and funding structure, weather-normalized load, customer bill growth, FFO/Debt, dividend coverage.

## 5. Financial model structure

### Revenue and rate base model

Model each jurisdiction separately; **the group average hides weak jurisdictions**:

1. For each jurisdiction build: rate base, capex, depreciation, allowed ROE, equity layer and regulatory lag.
2. Split the capital plan into maintenance, reliability, transmission and distribution, generation, environmental compliance and growth projects.
3. **Record project by project**: regulatory approval status, budget, amount under construction, expected in-service date and recovery mechanism.
4. Model competitive generation separately: capacity × utilization × (power price − fuel cost − variable cost), including PPA/hedge coverage and spot exposure.
5. Split the load forecast: data centers, electrification (EV/heat pumps), population/economic growth, weather and efficiency losses.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years, including the rate case schedule and expected result in each jurisdiction.
- Weather effects must be normalized, and the contribution of weather to EPS listed separately.
- **Data center/electrification load must be verified**: interconnection queue position, signed contracts, connection date, construction progress and customer credit. Load with only intent must not be counted in the base scenario.

### Funding, capital and liability model

- **The funding model must be linked**: debt issuance, interest rates, rating thresholds (FFO/Debt), equity issuance and dividend policy. **High capex growth is not high value per share**: if funding is mainly share issuance, growth per share is diluted.
- **AFUDC and regulatory assets**: capitalized interest during construction lifts book EPS but generates no cash. It must be listed separately, with the date of conversion to cash explained.
- **Rating pressure**: when FFO/Debt nears the downgrade threshold, companies are often forced to issue shares or cut capex, and both hurt value per share.
- **Environmental and decommissioning liabilities**: nuclear decommissioning, coal ash disposal and wildfire claims reserves must be checked for adequacy and recovery mechanism.
- **Dividend coverage**: dividend / operating cash flow after maintenance capex; judge whether operating cash or outside funding supports the dividend.

### Limits on steady-state assumptions

- Long-term earned ROE should not be assumed to stay above allowed ROE; jurisdictions persistently below allowed must be reflected in the model.
- If customer bills keep growing faster than household income, future room for rate increases must be lowered.
- The probability of overruns and the risk of disallowance on large projects must enter the bear scenario; full recovery cannot be assumed.
- Competitive generation must not use rate-base logic for perpetuity; use long-term equilibrium power prices and capacity prices.

## 6. Valuation methods

### Mandatory

1. **Dividend discount / DCF**: drive regulated businesses by rate-base growth, allowed/earned ROE, capital structure and funding dilution.
2. **P/B crossed with earned ROE**: `warranted P/B ≈ (earned ROE − g) / (COE − g)`, cross-checked with P/E.
3. **SOTP**: an integrated group must value regulated businesses, competitive generation, renewable development and non-core assets separately.
4. **Reverse valuation**: answer the rate-base growth, earned ROE, terminal P/E and size of equity funding implied by the current price.

### Optional

- **Normalized P/E**: earnings normalized for weather and one-off items.
- **Asset replacement value**: competitive generation can be cross-checked with replacement cost or capacity value.
- **Renewable project NPV**: add up the development pipeline by project NPV, less the development failure rate.

**Dividend yield cannot replace intrinsic value analysis**: a high yield may reflect stalled growth or an unsustainable dividend.

Sensitivity must be run on these variables: interest rates, credit spreads, allowed ROE, size of project overruns and length of regulatory lag.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Regulatory nature: purely regulated, mixed, mainly competitive generation.
- Jurisdiction quality: friendliness of the regulatory environment, past rate case results, degree of lag.
- Business type: capital intensity and growth path differ for electricity, gas and water.
- Growth stage: high-capex growth vs mature low-growth cash cow.
- Balance sheet status: FFO/Debt level and rating.

Exclusions must be explained: if a company looks like a peer but its regulatory nature or jurisdiction quality clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

After results you must build: an **EPS bridge** (weather, rates, rate base, funding, one-offs), a **capital plan bridge**, **project milestones**, **progress of regulatory cases**, **load and customer bills**, and **FFO/Debt and dividend coverage**.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do EPS, load, capex and guidance differ from consensus? |
| EPS bridge | Does growth come from rate increases, rate base growth, weather, cost control or one-off items? |
| Weather normalization | What are the true earnings and load trends excluding weather? |
| Regulatory cases | Progress of ongoing rate cases, settlement proposals, expected ruling date and result? |
| Earned vs allowed | Why does actual ROE differ from allowed? Lag, overruns or disallowed cost? |
| Capital plan | Was capex raised? Is the increase already approved by the regulator? |
| Project progress | Are large projects delayed or over budget? Who bears it? |
| Load | Is data center/electrification load contracted or only intent? Connection date? |
| Funding | Is share issuance needed? How large is the dilution? Are rating metrics under pressure? |
| Affordability | Are customer bill growth and political opinion getting worse? |
| Call | Did the wording on the regulatory environment, project recovery and funding plan weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade interest rates, rate case results, load growth or funding dilution? |

You must separate **GAAP EPS, adjusted EPS and regulatory accounting earnings**: the gap among the three is often where the problem lies.

Remove market and peer performance from the price reaction after results: if the company rises 5% but the utilities index rises 3% the same day, the company-specific reaction is about +2%.

## 8. Moat and competitive judgment

Utilities are regulated natural monopolies, and their moat comes from **the franchise and the regulatory relationship** rather than market competition. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Service territory franchise | Exclusive territory with no competitive entry | Pressure for municipalization or competitive retail |
| Quality of regulatory environment | Good past rate case results, short lag, forward-looking test year | Frequent cuts, long lag, strong political intervention |
| Service territory economy | Growing population/load, good customer credit, ample affordability | Population loss; bills are a high share of income |
| Recovery mechanism | Automatic fuel/capital adjustment clauses; CWIP counted in rate base | Case-by-case applications; uncertain recovery |
| Capital deployment ability | A record of delivering large projects on budget and on time | Repeated project overruns and delays |
| Balance sheet resilience | Comfortable rating; funding cost below peers | Near the downgrade threshold; relies on equity funding |
| Energy transition position | Transition capital expenditure gets regulatory support and enters rate base | High stranded asset risk; unclear recovery of decommissioning cost |

A qualitative judgment must be cross-checked with financial evidence: if "a friendly regulatory environment" is claimed while earned ROE is persistently more than 150bp below allowed, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- The capex plan is raised but regulatory approval lags, so investment comes before certainty of recovery.
- Earned ROE is persistently well below allowed ROE and management has no clear path to improve it.
- AFUDC and regulatory assets push up book profit while operating cash flow worsens.
- Dividend growth relies on continued share issuance rather than operating cash flow.
- Customer bills grow significantly faster than inflation and household income.
- Large projects (nuclear, offshore wind, transmission) are repeatedly delayed and over budget.
- FFO/Debt is near the downgrade threshold but the capital plan is not adjusted.
- Wildfire, environmental or nuclear decommissioning liabilities are under-provisioned or their recovery mechanism is unclear.
- Data center load has only letters of intent, with no interconnection contract, date or customer credit support.
- "Adjusted EPS" is often used to exclude items that recur.

### Disconfirming-evidence checklist

Every utilities report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Earned ROE is below allowed ROE by more than a set number of bp for N quarters.
- A major rate case ruling comes in below the requested amount by more than a set percentage.
- A large project overruns its budget by more than a set share or is delayed beyond a set period.
- FFO/Debt falls below the rating agency's downgrade threshold.
- Annual equity funding exceeds a set amount, or dilution exceeds a set percentage.
- Customer bills grow year over year by more than a threshold, triggering a regulatory or political backlash.

### Common misjudgments

- **Treating allowed ROE as the actual return** while ignoring the gap from lag and disallowed cost.
- Treating high capex as high growth while ignoring that value per share may fall rather than rise after equity dilution.
- Treating AFUDC-driven book profit as true earnings while ignoring the lack of cash inflow.
- Judging undervaluation by a high dividend yield while ignoring dividend sustainability and stalled growth.
- Treating data center load intent as locked-in demand.
- Treating the group average allowed ROE as the state of every jurisdiction while ignoring the drag from weak ones.
- Applying the stable multiple of regulated businesses to merchant generation.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a utilities report must add the following tables or paragraphs:

### Jurisdiction regulatory map

| Jurisdiction | Rate base | Share | Allowed ROE | Earned ROE | Equity layer | Regulatory lag | Next rate case |
|---|---:|---:|---:|---:|---:|---|---|

### Rate-base / ROE bridge

| Item | Opening | Change | Closing | Notes |
|---|---:|---|---:|---|
| Rate base | | capex − depreciation + other | | |
| Earned ROE | | Lag / overruns / weather / cost | | |
| EPS | | Rates / rate base / funding / weather / one-offs | | |

### Capital project schedule

| Project | Budget | Spent | Regulatory approval status | In-service date | Recovery mechanism | Overrun risk |
|---|---:|---:|---|---|---|---|

### Load, rates and funding table

| Metric | Latest value | YoY | Trend | Source and definition |
|---|---:|---:|---|---|
| Weather-normalized load | | | | |
| Data center/electrification load (contracted) | | | | |
| Average customer bill and growth | | | | |
| FFO / Debt and rating | | | | |
| Annual equity funding and dilution | | | | |
| Dividend coverage | | | | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Rate base growth | | | | |
| Earned ROE | | | | |
| Annualized equity dilution | | | | |
| Cost of equity (COE) | | | | |
| Terminal P/E or P/B | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this period's EPS, but whether rate base can grow X% over the next N years while earned ROE holds at Y% and equity dilution stays within Z%."
- "The rate-base growth and earned ROE implied by the current price are ...; against past rulings in the company's jurisdictions, this implied requirement is reasonable/aggressive/conservative."
- "If any core metric among earned ROE / project overruns / regulatory lag / FFO-Debt / dilution / customer bill triggers the following thresholds, I will lower my long-term assumptions: ..."
