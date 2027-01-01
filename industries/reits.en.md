# Real Estate/REIT Industry Deep Research Appendix

Applies to equity REITs (retail/office/industrial logistics/data center/residential/healthcare/self-storage etc.), mortgage REITs (mREIT) and developers. **Core principle: net income is meaningless; look at FFO/AFFO and NAV; leverage and rate sensitivity are first-order variables.**

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. REIT value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Net income is meaningless for REITs**. Depreciation and amortization are accounting constructs, while quality property is actually appreciating. Always use FFO/AFFO and NAV as the basis of analysis.
- **Equity REITs must be separated by property type**. Lease duration, capital expenditure intensity and cycle drivers are completely different:
  - **Data centers** ≈ the technology capital expenditure cycle, highly correlated with AI demand.
  - **Industrial logistics** ≈ driven by e-commerce penetration.
  - **Office** ≈ structurally impaired (remote work); assess the long-term downward shift in demand.
  - **Retail** ≈ diverging (neighborhood centers hold up, department-store types are hit by e-commerce).
  - **Residential/self-storage** ≈ short leases with fast inflation pass-through.
  - **Healthcare** ≈ population aging + operator credit risk.
- **An mREIT is in essence a leveraged spread fund**; analyze it with net interest spread + duration mismatch, and **never share multiples with equity REITs**.
- **Developers (especially Chinese property)**: look at land bank quality, sell-through rate, funding channels and debt structure. **The liquidity judgment takes priority over the valuation judgment**.
- Interest rates are a first-order variable for REITs: they affect both the cap rate (valuation denominator) and funding cost (cash flow). Sensitivity must be run.

## 2. Sources and fairness mechanism

### Source priority

1. **Supplemental package**: **this is the core source for REIT research**. Property detail, lease expiry schedule, same-store breakdown, debt detail and NOI breakdown are here, not in the main accounts.
2. **10-K/annual report and notes**: lease accounting, capitalization policy, related-party transactions, guarantees and commitments.
3. **Industry and market data**: NAREIT industry statistics, Green Street (the authoritative source for cap rates, mostly paid), market reports of CBRE/JLL/Cushman (vacancy, new supply, rents).
4. **Transaction comparables**: cap rates of recent large transactions in similar properties are a direct input to NAV.
5. **Additionally for Chinese developers**: policy on supervised presale funds, commercial paper disclosure, trust and non-standard funding information, local land sale data.

### Fairness mechanism

- **FFO/AFFO definitions must be aligned**: use the NAREIT definition as the baseline and list every company-defined adjustment. **AFFO adjustments that swell year by year are a common way to dress up results**.
- **Same-store definition**: the same-store pool changes every year, and the assets removed are often the weak ones. Changes in the pool must be checked.
- **Cap rate definition**: using TTM NOI or forward NOI can differ by tens of basis points. It must be stated.
- **Rent spread definition**: for new and renewal spreads state whether they are on a cash basis (cash spread) or straight-line; the latter is flattered by rent-free periods.
- **Write counter-evidence first**: for example, "rent growth is strong" must be tied to changes in occupancy, rent spread, rent-free periods and TI (tenant improvement allowances), not only to straight-line rent.
- **Separate cycle from structure**: whether higher office vacancy is cyclical or a structural shock from remote work leads to completely different judgments.

## 3. REIT value-driver tree

```text
NAV per share = (Σ each property portfolio NOI ÷ market cap rate + other assets − net debt) ÷ shares

AFFO = FFO − recurring maintenance capex − straight-line rent adjustment − stock compensation etc.

organic growth =
  same-store NOI growth (= occupancy change + rent spread + expense control)
  + value added from development/redevelopment projects
  + accretion from acquisitions (acquisition cap rate > cost of capital)
  − dilution from equity funding
  − higher cost of refinancing maturing debt
```

The report answers at least:

- Does same-store NOI growth come from higher occupancy, rent increases or expense savings? How sustainable is it?
- Are rent spreads on new and renewal leases positive or negative? What is the trend in rent-free periods and TI allowances?
- In which years is the debt maturity wall? How much would interest expense rise if refinanced at current rates?
- Does growth come from within (same-store NOI) or from continual share issuance to fund acquisitions? The latter destroys value when the share price is below NAV.
- What is the AFFO payout ratio? Is the dividend safe?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to | Common traps |
|---|---|---|---|
| FFO | Net income + depreciation and amortization − gains on sale | Equity REIT | Definitions differ slightly; align with NAREIT |
| **AFFO / CAD** | FFO − recurring maintenance capex − straight-line rent adjustment | Equity REIT | **Understating maintenance capex is the most common way to flatter it** |
| Same-store NOI growth | Organic growth excluding acquisitions | Equity REIT | **The "same-store" pool changes every year; check its composition** |
| Occupancy | Leased area / leasable area | Equity REIT | Separate signed but not commenced (leased vs occupied) |
| Rent spread | New/renewal rent relative to expiring rent | Equity REIT | Rent-free periods and TI allowances sit outside the figure |
| Rent-free period / TI | Tenant incentives | Equity REIT | The straight-line method spreads incentives and hides true cash rent |
| Cap rate | NOI ÷ property value | Equity REIT | **TTM vs forward NOI makes a big difference** |
| NAV / NAV per share | Property value − net debt | Equity REIT | Highly dependent on the cap rate assumption |
| P/NAV | Share price / NAV per share | Equity REIT | Compare with the historical premium/discount range |
| AFFO payout ratio | Dividend / AFFO | Equity REIT | **> 90% needs caution about a cut** |
| Net debt/EBITDA | Leverage level | All types | REITs are generally highly leveraged; compare with the same type |
| Fixed-rate share | Share of fixed-rate debt | All types | **A high floating share = amplified rate sensitivity** |
| Debt maturity wall | Amount maturing each year | All types | Concentrated maturities are a liquidity risk |
| Weighted average cost of debt | Blended funding cost | All types | The gap to new-issue rates decides the refinancing hit |
| Weighted average lease term (WALE) | Remaining lease years | Equity REIT | Long leases resist declines but pass inflation through slowly |
| Tenant concentration | Share of the top ten tenants | Equity REIT | The shock from a single tenant's bankruptcy |
| Development pipeline | Size and yield of projects under construction | Equity REIT | The spread between development yield and cap rate is the source of added value |
| Net interest spread | Asset yield − funding cost | mREIT | Core earnings metric |
| Duration gap | Difference between asset and liability duration | mREIT | Amplifies rate swings |
| Sell-through rate | Sold/available for sale | Developers | Decides how fast cash comes back |
| Land bank quality | Share of tier-one and tier-two cities, cost | Developers | Land in lower-tier cities may be impaired |

The 8 metrics that must be disclosed first: FFO and AFFO (with detail of adjustments), same-store NOI growth, occupancy and rent spread, cap rate and NAV per share, AFFO payout ratio, net debt/EBITDA and fixed-rate share, debt maturity wall, tenant concentration.

## 5. Financial model structure

### Revenue and NOI model

Model each property portfolio separately:

1. **Same-store NOI**: `occupancy change × rent level × (1 + rent spread) − operating expenses`. By property type and region.
2. **Non-same-store**: list contributions of acquisitions, development deliveries and disposals separately.
3. **Development pipeline**: model projects under construction by expected delivery date, stabilized NOI and development yield. **The spread between development yield and market cap rate is the real source of added value**.
4. **mREIT**: `earning assets × asset yield − funding liabilities × funding cost`, plus duration mismatch and prepayment assumptions.
5. **Developers**: `saleable value × sell-through rate × price − land cost − construction − funding`; cash flow takes priority over profit.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; it must include rate assumptions for refinancing maturing debt.
- Forecast FFO and AFFO separately; AFFO needs an explicit maintenance capex assumption.
- List organic growth (same-store) and external growth (acquisitions/development) separately.

### Capital, debt and dividend model

- **AFFO bridge**: from FFO deduct item by item recurring maintenance capex, straight-line rent adjustment, stock compensation and amortization of leasing incentives. **"Adjustments" that swell year by year must be examined separately**.
- **Debt maturity wall**: list the amount maturing each year and the gap between the current rate and market new-issue rates, and calculate the refinancing hit to AFFO.
- **Rate sensitivity**: floating-rate debt share × rate change = the direct change in interest expense; at the same time a higher cap rate compresses NAV.
- **Equity funding**: REITs rely on external funding to grow. **If the share price is below NAV and shares are still issued for acquisitions, it destroys value** and must be identified.
- **Dividend sustainability**: AFFO payout ratio, retained cash, and limits on dividends from debt covenants.
- **Extra checks for developers**: debt disguised as equity, guarantees for off-balance-sheet joint ventures and associates, overdue commercial paper, usable share of supervised presale funds.

### Limits on steady-state assumptions

- Long-term same-store NOI growth should not be significantly above inflation unless there is evidence of a structural supply-demand imbalance (such as data centers or logistics).
- If occupancy falls, rent spreads turn negative and rent-free periods lengthen, you cannot also assume high same-store NOI growth.
- The cap rate assumption must be consistent with the rate environment: assuming cap rate compression while the risk-free rate rises needs a very strong reason.
- Office assets need an assessment of the structural downward shift in demand; simply assuming a return to pre-pandemic levels is not allowed.

## 6. Valuation methods

### Mandatory

1. **NAV (core method)**: `Σ each property portfolio NOI ÷ market cap rate + other assets − net debt = NAV per share`. **±50bp sensitivity must be run on the cap rate assumption**, compared with the historical P/NAV premium/discount range.
2. **P/AFFO**: compare with its own history and REITs of the same property type. Also check the **risk of a dividend cut when the AFFO payout ratio is > 90%**.
3. **Dividend discount model (DDM)**: suits types with long leases and steady growth (such as net lease).
4. **Rate scenarios**: give the double effect on NAV and AFFO in rising/falling rate scenarios.

### Optional

- **DCF**: usable, but **the cash flow must be AFFO**. In `scripts/dcf.py` enter the AFFO path directly as fcf.
- **Replacement cost**: in markets with constrained new supply, replacement cost can be a value floor.
- **Private market comparison**: cap rates of recent large transactions directly calibrate NAV.
- **mREIT: P/B framework** + analysis of net interest spread and duration; do not use FFO.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- **Property type**: office, retail, logistics, data center, residential, healthcare and self-storage **must never be mixed**.
- Region and market: cap rates and growth differ widely between core cities and second-tier markets.
- Lease structure: long leases (net lease) and short leases (residential, self-storage) differ in inflation sensitivity.
- Leverage and rate exposure: fixed-rate share, maturity structure.
- Growth model: organic vs acquisition-driven.

Exclusions must be explained: if a REIT looks like a peer but its property type or lease structure clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

**The supplemental package matters more than the main accounts**: property detail, lease expiry and the same-store breakdown are all in it.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do FFO/AFFO, same-store NOI, occupancy and guidance differ from consensus? |
| Same-store NOI | Does growth come from occupancy, rent or expenses? Did the composition of the same-store pool change? |
| Occupancy | What is the marginal change? How large is the gap of signed but not commenced (leased vs occupied)? |
| Rent spread | Are new and renewal spreads positive or negative? Cash basis or straight-line? |
| Tenant incentives | Did rent-free periods and TI allowances lengthen/increase? (True rent may be falling) |
| AFFO quality | Are AFFO adjustments swelling? Is the maintenance capex assumption reasonable? |
| Debt | Refinancing cost this period vs existing rates? Is the maturity wall near? |
| Rate exposure | Did the floating-rate share change? When do hedges expire? |
| Acquisitions/disposals | What is the spread between acquisition cap rate and cost of capital? Are shares issued below NAV? |
| Development pipeline | Delivery progress, stabilized yield, overruns? |
| Dividend policy | AFFO payout ratio? Did management's wording on the dividend change? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade rates, same-store NOI, asset values or dividend safety? |

Remove market and peer performance from the price reaction after results: if the REIT rises 6% but the REIT index rises 4% the same day, the company-specific reaction is about +2%.

## 8. Moat and competitive judgment

A REIT's moat comes from **location scarcity and supply constraints**, not management ability. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Location scarcity | Core locations, high entry barriers, constrained new supply | Suburbs or markets with elastic supply |
| Supply constraints | Zoning limits, scarce land, long construction time | New supply keeps pouring in |
| Tenant quality | Investment-grade tenants, long leases, diversified | Weak or highly concentrated tenants |
| Lease structure | Built-in rent escalators, triple-net structure | Fixed rent, or frequent renegotiation needed |
| Pricing power | Renewal rent spreads consistently positive and above inflation | Needs rent-free periods and TI to hold occupancy |
| Cost of capital advantage | High rating; funding cost below peers | High leverage, rating under pressure, reliance on high-yield debt |
| Development ability | Development yield well above acquisition cap rates | Development overruns or yields below market |
| Scale and operating platform | Scale brings an operating expense ratio advantage | Insufficient scale; expense ratio above peers |

A qualitative moat must be cross-checked with financial evidence: if "scarce core assets" is claimed while occupancy falls and rent spreads turn negative, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- **AFFO adjustments swell year by year** and definitions keep loosening.
- The recurring maintenance capex assumption is clearly below similar REITs or history.
- **The share of capitalized interest rises**, moving funding cost into assets.
- **Frequent share issuance dilutes holders to fund acquisitions**: growth comes from issuing shares rather than from within, especially when the share price is below NAV.
- Related-party property transactions are priced without an independent valuation.
- Occupancy is held by longer rent-free periods and higher TI while cash rent actually falls.
- The same-store pool changes to remove weak assets.
- Debt matures together while current rates are far above existing rates.
- The AFFO payout ratio stays above 90%, or funding/disposal proceeds support the dividend.
- Office assets are still valued on pre-pandemic demand assumptions.

**For Chinese developers also check**: debt disguised as equity, guarantees for off-balance-sheet joint ventures and associates, overdue commercial paper, and supervised presale funds misused or unusable.

### Disconfirming-evidence checklist

Every REIT report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Same-store NOI growth falls below a threshold or turns negative.
- Occupancy falls below a set level, or rent spreads stay negative.
- The AFFO payout ratio exceeds a set percentage.
- Net debt/EBITDA exceeds the covenant threshold, or the fixed-rate share falls below a set level.
- Refinancing cost rises above existing rates by more than a set number of bp.
- The market cap rate rises by more than a set number of bp (directly compressing NAV).

### Common misjudgments

- **Analyzing a REIT with net income or P/E**: depreciation and amortization badly distort net income.
- Judging dividend safety with FFO instead of AFFO, ignoring maintenance capex.
- Ignoring rent-free periods and TI and treating straight-line rent as true cash rent.
- Treating acquisition-driven FFO growth as value creation while ignoring dilution from share issuance.
- Ignoring the leverage of the cap rate on NAV (with NOI unchanged, a cap rate 50bp higher can cut NAV by a double-digit percentage).
- Treating a high dividend yield as undervaluation while ignoring an excessive payout ratio and the risk of a cut.
- Assuming a cyclical rebound for office assets while ignoring the structural downward shift in demand.
- Valuing an mREIT on FFO multiples as if it were an equity REIT.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a REIT report must add the following tables or paragraphs:

### Lease expiry wall (required)

| Year | Expiring area | Share | Expiring rent | Current market rent | Expected rent spread |
|---|---:|---:|---:|---:|---:|

### Debt maturity wall (required)

| Year | Amount maturing | Share | Existing rate | Current market rate | Refinancing effect (AFFO) |
|---|---:|---:|---:|---:|---:|

### FFO / AFFO bridge

| Item | Amount | Notes |
|---|---:|---|
| Net income | | |
| Plus: depreciation and amortization | | |
| Less: gains on sale | | |
| **FFO** | | |
| Less: recurring maintenance capex | | |
| Less: straight-line rent adjustment | | |
| Less: other adjustments (list each item) | | |
| **AFFO** | | |
| AFFO payout ratio | | |

### Property portfolio and operations table

| Property type/region | Share of NOI | Occupancy | Same-store NOI growth | New lease rent spread | WALE | Cap rate |
|---|---:|---:|---:|---:|---:|---:|

### NAV sensitivity table (required)

| Cap rate \ rent growth | −2% | 0% | +2% | +4% |
|---|---:|---:|---:|---:|
| Cap rate −50bp | | | | |
| Base cap rate | | | | |
| Cap rate +50bp | | | | |
| Cap rate +100bp | | | | |

### Required conclusion sentences

- "My view: what this REIT's current valuation depends on most is not this period's FFO, but the cap rate assumption X% and same-store NOI growth Y%; every 50bp rise in the cap rate lowers NAV per share by Z%."
- "Current P/NAV is ..., at ... of its historical range; the AFFO payout ratio is ..., and the dividend safety margin is ..."
- "If any core metric among same-store NOI / occupancy / rent spread / payout ratio / refinancing cost triggers the following thresholds, I will lower my long-term assumptions: ..."
