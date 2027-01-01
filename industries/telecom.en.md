# Telecom Industry Deep Research Appendix

Applies to mobile/fixed-line operators, towers and satellite communications. Features: capital-heavy + strong regulation + oligopoly competition + high dividends. **Value depends almost entirely on three things: how rational competition is, capital expenditure discipline and dividend sustainability.**

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Telecom value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Telecom is a local market business**. The competitive structure must be analyzed separately by country/market: **the valuations of 3 rational competitors and a 4-player price war are worlds apart**. Multinational groups always use SOTP.
- **Be skeptical of growth stories by default**. "New cycle" stories such as 5G, FTTH, IoT and edge computing have historically **mostly not turned into better ROIC**: capital expenditure went up and ARPU did not. Demand empirical evidence on ARPU and capex returns, not a description of technology prospects.
- **Value tower/infrastructure segments separately**: long-term contracts, CPI linkage and stable cash flow deserve a multiple significantly above the operating business.
- **FCF and dividend coverage are the core**, not EBITDA. Huge capex and spectrum spending sit between telecom EBITDA and FCF.
- **Spectrum fees are hidden capital expenditure** and must be counted in cash flow, not only mentioned in a note.
- Accounting standards (IFRS 16 leases) significantly lift EBITDA. Comparisons across periods and companies must use the after-lease (aL) basis.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulator statistics**: FCC (US), Ofcom (UK), MIIT (China) and national NRAs. They provide subscribers, market share, complaint rates, spectrum holdings and auction results: **this is the most objective source for judging competitive structure**.
2. **Company KPI packages**: operators usually disclose in great detail (postpaid/prepaid, ARPU, churn, capex detail).
3. **Industry data**: GSMA, Ericsson Mobility Report, national broadband penetration statistics.
4. **Spectrum auction documents**: auction rules, results, payment schedules and renewal terms.
5. **Competitor disclosure**: pricing and promotion by rivals in the same market is direct evidence of how rational competition is.

### Fairness mechanism

- **The subscriber definition must be stated**: whether postpaid and prepaid, IoT connections and wholesale (MVNO) users are counted. **IoT cards and prepaid can easily pad volume and hide real subscriber losses**.
- **ARPU definition**: whether it includes handset sales or wholesale revenue, and whether it is service ARPU. **Service revenue growth (excluding handsets) is the real operating metric**.
- **EBITDA definition**: must state whether it is after leases (aL). IFRS 16 moves operating leases out of expenses and artificially lifts EBITDA.
- **Write counter-evidence first**: for example, "5G lifts ARPU" must be tied to penetration by plan tier, actual change in service ARPU and capex returns, not only to the technology story.
- **Separate cycle from structure**: falling ARPU may be a promotion cycle or a worse competitive structure. They must be separated with rivals' pricing and share data.
- **Avoid survivorship bias**: the peer set must include operators in price-war markets; do not choose only companies in rational oligopoly markets.

## 3. Telecom value-driver tree

```text
operator value =
  subscribers × ARPU × EBITDA margin (aL)
  − maintenance capex − expansion capex
  − spectrum fees (auctions and renewals)
  − interest and lease payments
  = distributable free cash flow

Enterprise value =
  distributable FCF × sustainability
  × stability of competitive structure (number of players and rationality)
  + value of tower/infrastructure segments (separate multiple)
  − net debt (including spectrum installments and leases)
  − regulatory and spectrum renewal risk
```

The report answers at least:

- How many players are in this market? Is competition rational or a price war? Could there be a new entrant or an approved merger?
- What is service revenue growth (excluding handsets)? Does the ARPU change come from price, plan mix or promotions?
- Where in the cycle is capex/revenue? Has the 5G/FTTH investment peak passed?
- What is the coverage of dividend ÷ FCF (including spectrum spending)? Is the dividend held up by borrowing?
- Have tower assets been spun off, or could they be? What is the spin-off value?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Research use | Common traps |
|---|---|---|---|
| Postpaid net adds | Net increase in postpaid subscribers | **Core metric of subscriber quality** | Padding with prepaid/IoT cards hides postpaid losses |
| Churn | Monthly share of subscribers lost | Competitive intensity and stickiness | Separate voluntary from involuntary churn |
| ARPU | Average revenue per user | Monetization ability | Bundles reallocate between services and distort single-service ARPU |
| Service revenue growth | Revenue excluding handset sales | **Real operating metric** | Swings in handset sales hide falling service revenue |
| EBITDA margin (aL) | After-lease margin | Profitability | **IFRS 16 artificially lifts unadjusted EBITDA** |
| Capex / revenue | Capital intensity | Cycle position | Companies define "maintenance capex" differently |
| Maintenance vs expansion capex | Split of capital expenditure | True FCF | Expansion capex must be tied to evidence of returns |
| **FCF** | EBITDA − capex − spectrum − interest − tax | Basis of the dividend | Often hidden by EBITDA |
| **Dividend coverage** | FCF / dividend | Dividend safety | **< 100% means paying dividends with debt** |
| Net debt/EBITDA | Leverage | Rating and room for dividends | **Must include spectrum installments and lease liabilities** |
| Spectrum holdings and expiry | Bands, bandwidth, license expiry | Long-term right to operate | Renewal cost may be extremely high |
| Spectrum auction plans | Known auction dates and estimated spending | Hidden capex | Must enter the cash flow forecast |
| 5G/FTTH coverage | Network coverage ratio | Competitive position | Coverage is not monetization |
| Converged plan penetration | Share of mobile + broadband bundles | Stickiness | Bundles lower churn but also single-service ARPU |
| Wholesale/MVNO revenue | Network wholesale revenue | Capacity use | May nurture its own competitors |
| Towers and tenancy ratio | Tenants per tower | Value of tower assets | The tenancy ratio is the core of tower valuation |
| Market share | Share of revenue or subscribers | Competitive position | Look at it on a postpaid basis |
| Number of players | Number of operators in the market | **The largest single variable in valuation** | A 4→3 merger usually lifts industry returns significantly |

The 8 metrics that must be disclosed first: postpaid net adds and churn, service revenue growth, ARPU, EBITDA margin (aL), capex/revenue, FCF and dividend coverage, net debt/EBITDA including spectrum and leases, number of players and share in the market.

## 5. Financial model structure

### Revenue model

**Model each market separately**; multinational groups must not be forecast on a combined basis:

1. **Mobile**: `subscribers (postpaid/prepaid listed separately) × ARPU`, rolling postpaid forward with net adds and churn.
2. **Fixed/broadband**: `homes passed × penetration × ARPU`; any ARPU lift from FTTH upgrades needs empirical proof.
3. **Enterprise/wholesale**: contract revenue, including MVNO wholesale and enterprise leased lines.
4. **Handset sales**: list separately; **not counted in service revenue growth**.
5. **Towers/infrastructure**: `towers × tenants per tower × rent per tenant`, including CPI linkage clauses.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5–10 years (must cover a full capex cycle).
- Service revenue and handset revenue must be listed separately.
- ARPU changes must be broken down into the contributions of price, plan mix and promotions.

### Capital expenditure, spectrum and cash flow model

- **Capex cycle**: state whether the company is at the investment peak, plateau or decline. **Lower capex after the 5G/FTTH peak is the main source of FCF improvement**, but verify whether it is a true decline or a delay.
- **Maintenance vs expansion capex**: expansion spending must be tied to evidence of higher ARPU, share gains or cost savings; otherwise treat it as value destruction.
- **Spectrum**: count **known auction plans, payment schedules and license renewals** in full in cash flow. Spectrum is the huge expense most easily missed in telecom.
- **FCF bridge**: `EBITDA (aL) → less capex → less spectrum → less interest → less tax → less lease payments = distributable FCF`.
- **Net debt definition**: **must include spectrum installments and lease liabilities**. Sale and leaseback of towers creates an off-balance-sheet burden that must be restated.
- **Dividend sustainability**: dividend / distributable FCF. Coverage below 100% means dividends are held up by borrowing or asset disposals.

### Limits on steady-state assumptions

- **FCF in a capex trough year must not be made perpetual directly**. The terminal value must use the average capital intensity of the full capex cycle.
- If the market has a price war or a new entrant, you cannot also assume stable ARPU and margin improvement.
- Any assumption that 5G/new technology lifts ARPU must be supported by empirical penetration by plan tier.
- Spending on spectrum renewals and future auctions must be counted in cash flow before the terminal value and must not be assumed to be zero.

## 6. Valuation methods

### Mandatory

1. **Mainly EV/EBITDA (aL) + FCF yield**. The after-lease basis is the precondition for comparing companies.
2. **DCF with an explicit period covering a full capex cycle (7–10 years)**, **avoiding making FCF perpetual directly in a capex trough year**.
3. **Dividend discount (DDM)**: suits leaders in mature markets, but dividend coverage must be verified first.
4. **Competitive structure scenarios**: handle merger approval, new entrants and spectrum auction results with **scenario probabilities**. **This is the largest single variable in telecom valuation**: going from 4 players to 3 usually lifts industry returns significantly.

### Optional

- **SOTP**: value multinational groups by country market; give tower/infrastructure segments a higher separate multiple.
- **Stand-alone tower valuation**: `towers × value per tower` or EV/EBITDA (tower multiples are significantly above operators).
- **Replacement cost**: network replacement cost as a reference when extremely undervalued.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- **Market competitive structure**: rational 3-player markets and price-war markets with 4 or more players **must never be mixed**.
- Business mix: mobile only, converged (mobile + fixed), with tower assets.
- Market maturity: mature markets with saturated penetration vs emerging markets still growing.
- Capex cycle position: in the 5G investment peak vs past the peak.
- Leverage and dividend policy: mature high-payout operators vs operators reducing debt.

Exclusions must be explained: if a company looks like a peer but its market competitive structure or capex cycle position clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

| Module | Must-ask questions |
|---|---|
| Surprise | Where do service revenue, EBITDA (aL), FCF, net adds and guidance differ from consensus? |
| Subscriber quality | What are **postpaid net adds and churn**? Are prepaid and IoT padding volume to hide postpaid losses? |
| ARPU | Does the quarter-over-quarter change come from price, plan upgrades or promotions? What is the effect of converged bundles? |
| Service revenue | What is **service revenue growth excluding handsets**? How far does it differ from total revenue growth? |
| Competitive behavior | Did rivals start a price war? How intense are promotions? Is there a new entrant? |
| EBITDA quality | Is growth real operating improvement, or an accounting effect of IFRS 16/capitalization? |
| Capex | Did capex guidance change? Split between maintenance and expansion? Did the cycle position change? |
| Spectrum | Any new auction plans, payment obligations or renewal risk? |
| FCF and dividend | What share of the dividend does FCF cover? Did management's wording on dividend policy change? |
| Leverage | Is net debt/EBITDA including spectrum and leases worsening? Rating pressure? |
| Towers/asset disposals | Any spin-off or sale and leaseback plans? Consideration and later rent obligations? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade changes in competitive structure, a capex turning point, dividend safety or M&A? |

Remove market and peer performance from the price reaction after results: if the company rises 5% but the telecom sector rises 3% the same day, the company-specific reaction is about +2%.

## 8. Moat and competitive judgment

A telecom moat comes from **scarce licenses, network coverage and market structure**, and market structure often matters more than company ability. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| **Market structure** | 3 or fewer players, historically rational competition | 4 or more players, or an aggressive new entrant |
| Spectrum assets | Holds quality low bands (coverage advantage) and ample bandwidth | Insufficient spectrum, or near expiry with high renewal cost |
| Network coverage and quality | Coverage and speed consistently lead, verified by third-party tests | Coverage lags and needs heavy catch-up investment |
| Convergence ability | Mobile + broadband + TV bundles; churn well below peers | A single service, easily taken by converged plans |
| Scale and cost | Network cost per user well below peers | Insufficient scale to spread capex |
| Infrastructure assets | Own towers, fiber and data centers that can be monetized or lower cost | All sold and leased back; rent is now a rigid burden |
| Enterprise and wholesale | Sticky enterprise customers and wholesale contracts | Pure consumer business; price sensitive |
| Regulatory relationship | Stable regulation; predictable merger and spectrum policy | Regulators often intervene in pricing or force wholesale |

A qualitative judgment must be cross-checked with financial evidence: if "network leadership" is claimed while postpaid net adds are negative and ARPU falls, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- **Subscriber growth is bought with handset subsidies** while service revenue falls instead of rising.
- Postpaid net adds are negative but hidden with prepaid or IoT connections.
- **EBITDA growth comes entirely from accounting factors** (IFRS 16 lease reclassification, cost capitalization).
- **Dividend coverage is below 100% while leverage rises**: borrowing to pay dividends.
- Renewal risk on expiring spectrum licenses is not fully disclosed, or renewal costs far exceed expectations.
- Capex is cut sharply to hold FCF while network quality metrics fall too (drawing down the future).
- Towers are sold and leased back for one-time cash, leaving a long-term rigid rent burden.
- A new entrant obtains spectrum or regulatory approval, but the company still assumes an unchanged competitive structure.
- Years of 5G/FTTH investment with no improvement in ARPU and ROIC.
- Net debt excludes spectrum installments or lease liabilities, understating true leverage.

### Disconfirming-evidence checklist

Every telecom report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Postpaid net adds are negative for N consecutive quarters.
- Service revenue growth (excluding handsets) falls below a threshold or turns negative.
- ARPU falls year over year by more than a set amount.
- FCF dividend coverage falls below 100%.
- Net debt/EBITDA including spectrum and leases exceeds a threshold.
- A new entrant appears or a merger is blocked, worsening the competitive structure.

### Common misjudgments

- **Valuing on EBITDA while ignoring huge capex and spectrum spending**: the gap between telecom EBITDA and FCF is enormous.
- Making FCF perpetual in a capex trough year, systematically overestimating.
- Ignoring how IFRS 16 lifts EBITDA, distorting comparisons across periods or companies.
- Treating total revenue growth as better operations while ignoring swings in handset sales.
- Treating growth in total subscribers as better quality while ignoring postpaid losses.
- Believing the 5G/new technology story will lift ARPU without empirical support.
- Ignoring spectrum renewal and auction obligations and overstating long-term free cash flow.
- Judging undervaluation by a high dividend yield while ignoring insufficient coverage and the risk of a cut.
- Overlooking the number of players in the market, the largest determinant of telecom returns.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a telecom report must add the following tables or paragraphs:

### Share-ARPU-margin by market table (required)

| Market/country | Number of players | Company share | Postpaid net adds | Churn | ARPU | Service revenue growth | EBITDA margin (aL) |
|---|---:|---:|---:|---:|---:|---:|---:|

### FCF bridge (required)

| Item | Amount | Notes |
|---|---:|---|
| EBITDA (aL) | | |
| Less: maintenance capex | | |
| Less: expansion capex | | |
| Less: spectrum spending (auctions/renewals) | | |
| Less: interest | | |
| Less: tax | | |
| Less: lease payments | | |
| **Distributable FCF** | | |
| Total dividends | | |
| **Dividend coverage** | | |

### Spectrum and license table

| Band | Bandwidth | License expiry | Estimated renewal cost | Known auction plans |
|---|---:|---|---:|---|

### Leverage restatement table

| Item | Amount |
|---|---:|
| Reported net debt | |
| Plus: spectrum installments | |
| Plus: lease liabilities | |
| Plus: sale and leaseback obligations | |
| **Restated net debt** | |
| Restated net debt / EBITDA (aL) | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Service revenue growth | | | | |
| EBITDA margin (aL) | | | | |
| Cycle-average capex/revenue | | | | |
| Average annual spectrum spending | | | | |
| Competitive structure scenario (number of players) | | | | |
| Dividend policy sustainability | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this period's EBITDA, but whether the market's competitive structure can stay at X players, and whether FCF can recover to Y after the capex peak."
- "Dividend coverage is ...; my explicit judgment on dividend sustainability is [safe / under pressure / likely to be cut], because ..."
- "If any core metric among postpaid net adds / service revenue growth / ARPU / dividend coverage / restated leverage triggers the following thresholds, I will lower my long-term assumptions: ..."
