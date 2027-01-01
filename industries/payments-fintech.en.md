# Payments/Fintech Industry Deep Research Appendix

Applies to card networks, merchant acquiring, digital wallets, cross-border remittance, BNPL, brokerage/trading platforms and banking technology. **Licensed bank entities are excluded; for those use `industries/banks.en.md`**. Credit-type businesses (BNPL, consumer loans) must also apply the asset quality framework in banks.en.md.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Payments and fintech value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Identify the business model first**; KPIs and sources of risk are completely different:
  - **Card networks**: pure network effect + fee-rate model, almost no credit risk. Look at volume, cross-border mix and client incentives (contra revenue).
  - **Acquiring/gateways**: look at TPV, **net take rate** (gross vs net revenue is the biggest trap) and merchant mix (large merchants pay lower rates).
  - **Wallets/super apps**: look at the funnel MAU → payment penetration → financial services monetization.
  - **BNPL/credit type**: **in essence a credit company**; the asset quality framework must be used (vintage loss rate, funding cost, duration mismatch).
  - **Brokerage/trading platforms**: transaction revenue (cyclical) and interest/subscription revenue (structural) must be separated; look at client assets and the monetization rate.
- **The revenue definition is the first trap in this industry**. An acquirer's gross revenue includes pass-through interchange and can be several times net revenue. All take rates must use the net basis.
- In a credit business **high growth hides bad debts that show up late**. Any growth conclusion must come with vintage loss curves.
- **Regulation is a first-order source of risk**, not a footnote. Fee controls (such as the Durbin amendment), license requirements and data localization must be handled with scenarios.
- Transaction revenue (PFOF, trading commissions, crypto trading) is strongly cyclical and **must not be made perpetual at bull-market levels**.

## 2. Sources and fairness mechanism

### Source priority

1. **Results and regulatory filings**: 10-K/10-Q/annual reports, license documents, notes on segments and definitions. The definition of revenue (gross vs net) is in the notes.
2. **Central bank payment statistics**: Federal Reserve payments study, PBoC payment system report, BIS Red Book. Used to confirm industry totals and the progress of cash substitution.
3. **Public operating data of card networks**: Visa/Mastercard operational performance disclosure, the high-frequency baseline of industry volume.
4. **Industry statistical reports**: Nilson Report, FIS/Worldpay global payments report and so on; state definitions and publication dates.
5. **Third-party app data**: downloads and activity are only leads; cross-check with company disclosure.

### Fairness mechanism

- **The revenue definition must be stated**: gross (including pass-through interchange and network fees) or net (only what the company keeps). **Take rate is always calculated on the net basis**, with the definition of the TPV denominator explained.
- **List client incentives separately**: card network incentives are contra revenue, and when they grow faster than revenue they eat into apparent growth. The incentive rate trend must be given.
- **Credit metrics must be disclosed by vintage**: the overall loss rate is diluted by new loans, so only vintage curves by origination year/quarter show true asset quality.
- **Write counter-evidence first**: for example, "the take rate is stable" must be tied to evidence on merchant mix, product mix and competitive pricing, not only to consolidated numbers.
- **Separate cycle from structure**: falling transaction revenue may be the market cycle (volume) or a loss of share or fee rate. They must be separated with a volume/price split.
- **Avoid survivorship bias**: the peer set must include peers hit by fee controls and peers that already have credit problems.

## 3. Payments and fintech value-driver tree

```text
payment value  = TPV × net take rate × operating leverage − fraud/compliance cost
credit value   = earning assets × NIM − through-cycle loss rate − funding cost
platform value = client assets × monetization rate + interest revenue − acquisition cost

Enterprise value =
  volume growth (cash substitution + e-commerce penetration + GDP)
  × sustainability of the net take rate
  × operating leverage (spreading fixed costs)
  × mix upgrade to cross-border/value-added services
  ÷ risk-adjusted discount rate
  − risk of regulated fee controls (scenarios)
  − credit losses (credit type)
  − compliance and fraud cost
```

The report answers at least:

- Does volume growth come from cash substitution, e-commerce penetration, share gains or inflation (higher ticket)?
- What is the trend in net take rate? Does the decline come from merchant mix, competitive price cuts or product mix?
- Are client incentives growing faster than revenue?
- Are the vintage loss curves of the credit business getting worse? Has higher funding cost been passed on?
- Is the TPV share implied by the current price possible against total global payments (which have a physical ceiling)?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to | Common traps |
|---|---|---|---|
| TPV / GDV | Total payment/transaction value | Acquiring, wallets | Whether P2P, top-ups and internal transfers are included |
| Number of transactions | Transactions processed | Networks, acquiring | Read apart from value to judge ticket changes |
| Net take rate | Net revenue / TPV | Acquiring, wallets | **The gross basis inflates it several times** |
| Gross vs net revenue | Whether pass-through interchange is included | Acquiring | **Switching the basis is a major red flag** |
| Cross-border share | Cross-border TPV / total TPV | Networks, remittance | Cross-border rates are well above domestic; mix matters a lot |
| Client incentives | Rebates to issuers/merchants | Card networks | Contra revenue; fast growth eats into growth |
| Incentive rate | Incentives / gross revenue | Card networks | The trend matters more than the level |
| Merchant mix | Share of large vs small and medium merchants | Acquiring | Large merchants pay low rates but also churn less |
| Attrition / churn | Merchant loss rate | Acquiring | High churn needs high acquisition spending |
| MAU / payment penetration | Active users and payment usage | Wallets | The first layer of the monetization funnel |
| ARPU | Revenue per user | Wallets, platforms | Separate payment and financial services contributions |
| Client assets (AUC) | Client assets under custody | Brokerage platforms | Decides the room for interest and monetization |
| Monetization rate | Revenue / client assets | Brokerage platforms | High in bull markets; needs normalization |
| Transaction revenue share | Commissions/PFOF as a share of revenue | Brokerage platforms | **Extremely cyclical; cannot be made perpetual** |
| Interest revenue share | Share of net interest revenue | Brokerage, BNPL | Moves with the rate cycle |
| Vintage loss rate | Cumulative loss by origination period | BNPL, credit | **The overall loss rate is diluted by new loans** |
| Repeat borrowing rate | Share of repeat loans | BNPL | A high rate may hide new loans repaying old ones |
| Funding cost | Cost rate of funding | BNPL, credit | Squeezes the spread significantly when rates rise |
| Fraud loss rate | Fraud losses / TPV | All types | A rise means risk control is failing |
| Compliance fines | Frequency and amount of penalties | All types | Higher frequency signals systemic problems |
| Reserve funds/client money | Balance of client reserve funds | Wallets, platforms | Any sign of misuse is a fatal red flag |

The 8 metrics that must be disclosed first: TPV and transactions, net take rate (five-year trend), explanation of the revenue definition, client incentive rate, cross-border share, vintage loss curves (credit type), transaction revenue share, compliance and fraud cost.

## 5. Financial model structure

### Revenue model

Choose drivers by model:

1. **Card networks**: `number of transactions × value per transaction × fee rate − client incentives`, listing cross-border and domestic separately (rates differ widely).
2. **Acquiring**: `TPV × net take rate`, layered by merchant size (large merchants low rate high retention, small and medium merchants high rate high churn).
3. **Wallets**: `MAU × payment penetration × TPV per user × take rate` + financial services monetization (credit, wealth management, insurance).
4. **BNPL/credit**: `earning assets × yield − funding cost − credit losses`; must be modeled by vintage.
5. **Brokerage platforms**: transaction revenue (volume × fee rate/PFOF), interest revenue (client cash × spread) + subscription revenue, all three listed separately.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; the take rate trend assumption and its basis must be given explicitly.
- Volume and price must be forecast separately; forecasting only a revenue CAGR is not allowed.
- Credit types must build a separate credit loss model, using a through-cycle rather than current loss rate.

### Cost, credit and compliance model

- **Operating leverage**: the marginal cost of a payment network is very low and economies of scale are significant. But separate true leverage from underinvestment.
- **Client incentives**: model separately as contra revenue; growth is tied to newly signed issuer/merchant contracts.
- **Credit losses (credit type)**: build cumulative loss curves by vintage, separating early indicators (first payment default) from final losses. **New loans dilute the overall loss rate, so it must be observed by vintage**.
- **Funding cost**: sources of funding for BNPL and credit businesses (own funds, ABS, bank lines), their cost, and the pass-through lag when rates rise.
- **Fraud and compliance**: fraud loss rate, compliance spending, history of fines. Compliance cost is a rigid upward item when regulation tightens.
- **Reserve fund management**: whether client money is segregated, whether it earns interest revenue and whether there is a risk of misuse.

### Limits on steady-state assumptions

- Long-term pressure on the take rate is an industry rule (scale benefits pass to merchants). **Assuming a stable or rising take rate over the long term needs a structural reason**.
- If merchant mix shifts to large merchants, competition intensifies and regulation limits fees, you cannot also give high TPV growth and a stable take rate.
- Transaction revenue must be normalized to a through-cycle level; **the valuation discount late in a bull market is not optional**.
- The steady-state loss rate of a credit business must use data from a full credit cycle; the low loss rate of an expansion must not be used.

## 6. Valuation methods

### Mandatory

1. **Networks/acquiring: three-stage DCF + EV/EBITDA relative valuation**. A **penetration ceiling test** must be done: cash substitution follows an S-curve by country; judge whether the room for growth is already priced in.
2. **Credit type: post-provision ROE × P/B framework**, normalized with a through-cycle loss rate.
3. **Reverse DCF**: solve back from the current price for the implied TPV scale or share and test it **against the physical ceiling of total global payments**.
4. **Regulatory scenarios**: handle fee controls, license limits and data localization with **scenario probabilities**; do not hide them in WACC.

### Optional

- **SOTP**: value super apps or multi-business fintechs by payments, credit, wealth management and insurance segments.
- **Client asset method**: brokerage platforms can be cross-checked with `client assets × comparable monetization multiple`.
- **EV/Revenue**: use only when growth is high and profit has not yet come through, and it must be on net revenue.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Model: networks, acquiring, wallets, credit and brokerage cannot be mixed.
- Credit risk exposure: valuation frameworks are completely different without credit risk (networks) and with it (BNPL).
- Region and regulation: degree of fee control, license barriers, progress of cash substitution.
- Customer mix: large merchants, small and medium merchants or consumers.
- Growth stage and profit status.

Exclusions must be explained: if a company looks like a peer but its credit risk exposure or revenue definition clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

| Module | Must-ask questions |
|---|---|
| Surprise | Where do net revenue, TPV, take rate, EPS and guidance differ from consensus? |
| Volume/price split | Does growth come from transactions, value per transaction (inflation) or the fee rate? |
| Take rate | Why did the net take rate change? Merchant mix, product mix or competitive price cuts? |
| Revenue definition | Was there a gross/net switch? Was history restated? |
| Client incentives | What is the incentive rate trend? Is it growing faster than revenue? |
| Cross-border | How did the recovery and share of cross-border transactions change? (Rates are significantly higher) |
| Credit quality | **Marginal change in the vintage loss curves** (first priority for credit types)? First payment default rate? |
| Funding cost | Has higher funding cost been passed on in pricing? How much was the spread squeezed? |
| Transaction revenue | What is the transaction revenue share of a brokerage platform? Where is it in the bull/bear cycle? |
| Compliance | Any new fines, license problems or regulatory investigations? |
| Guidance | Does guidance for revenue, take rate and loss rate change the long-term model? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade consumer spending, take rate pressure, the credit cycle or regulatory outcomes? |

Remove market and peer performance from the price reaction after results: if the company rises 8% but the fintech sector rises 5% the same day, the company-specific reaction is about +3%.

## 8. Moat and competitive judgment

The moat in payments is the **two-sided network and switching costs**; credit types have almost none. Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Two-sided network effect | Cardholders and merchants reinforce each other; hard for new entrants to cold-start | One-sided scale, or multi-homing is common |
| Acceptance network coverage | Global acceptance network, deeply tied to merchants and issuers | A regional network easily replaced by local schemes |
| Switching costs | Deeply embedded in merchants' ERP/POS/reconciliation | A pure payment pipe that can be switched with one click |
| Data and risk control | Transaction data scale turns into a measurable fraud-rate advantage | Relies on third-party risk control; fraud rate above peers |
| License and compliance barrier | Licenses in several regions form an entry threshold | Licenses are easy to get or at risk of withdrawal |
| Economies of scale | Processing cost per transaction well below peers | Insufficient scale to spread fixed costs |
| Value-added services | Risk control, data and marketing services raise the take rate | A pure pipe with fees that keep falling |
| Funding cost advantage (credit) | Diverse funding channels at a cost below peers | Relies on a single funder or expensive funding |

A qualitative moat must be cross-checked with financial evidence: if "a strong network effect" is claimed while the net take rate keeps falling and merchant churn rises, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- **The net take rate keeps falling without a reasonable explanation**.
- **The revenue definition switches between gross and net** without restating history.
- Client incentives keep growing faster than revenue.
- A credit company loosens its bad debt recognition policy (such as more overdue days before recognition, or looser restructuring criteria).
- BNPL grows fast but vintage loss curves get worse with each generation.
- The repeat borrowing rate is abnormally high; new loans may be repaying old ones.
- Client reserve funds are mixed with own funds, or there are signs of misuse.
- Compliance fines become more frequent, or several regions investigate at once.
- A brokerage platform gives guidance in a bull market that makes current transaction revenue perpetual.
- The fraud loss rate rises but spending on risk control does not.
- Key merchant or issuer contracts are about to expire and renewal is uncertain.

### Disconfirming-evidence checklist

Every payments/fintech report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Net take rate falls below a threshold or declines for N consecutive quarters.
- TPV growth falls below industry growth by a set number of percentage points (share loss).
- The client incentive rate exceeds a set level.
- The vintage cumulative loss rate exceeds a threshold, or first payment default keeps worsening.
- Funding cost rises by more than a set number of bp and cannot be passed on.
- Regulators introduce a fee cap or license restriction.

### Common misjudgments

- **Calculating take rate on gross revenue**, which completely distorts the view of profitability.
- Treating a stable overall loss rate as good asset quality while ignoring dilution from new loans.
- Valuing BNPL as a technology company while ignoring that it is in essence a lender bearing credit risk.
- Making bull-market transaction revenue perpetual.
- Treating TPV growth as value creation while ignoring a falling take rate.
- Ignoring client incentives and overstating the real revenue growth of card networks.
- Stuffing regulatory risk into the discount rate instead of modeling it explicitly with scenarios.
- Extrapolating the room for cash substitution linearly while ignoring the saturated part of the S-curve.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a payments/fintech report must add the following tables or paragraphs:

### Five-year take rate trend table (required)

| Year | TPV | Transactions | Gross revenue | Net revenue | **Net take rate** | Reason for change |
|---|---:|---:|---:|---:|---:|---|

### Volume, price and mix table

| Metric | Latest value | YoY | 8-quarter trend | Position vs. peers | Source and definition |
|---|---:|---:|---|---|---|
| TPV | | | | | |
| Number of transactions | | | | | |
| Value per transaction | | | | | |
| Cross-border share | | | | | |
| Client incentive rate | | | | | |
| Merchant mix (large/small and medium) | | | | | |

### Vintage loss curves (required for credit types; if unavailable state "not obtained")

| Origination period | 3-month cumulative loss | 6 months | 12 months | 24 months | Trend judgment |
|---|---:|---:|---:|---:|---|

### Regulatory scenario table

| Scenario | Probability | Effect on take rate / loss rate | Effect on valuation |
|---|---:|---|---|

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| TPV growth rate | | | | |
| Steady-state net take rate | | | | |
| Steady-state operating margin | | | | |
| Through-cycle credit loss rate (credit type) | | | | |
| Normalized level of transaction revenue (platforms) | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this quarter's TPV, but whether the net take rate can stay at X, and whether operating leverage can push the margin to Y."
- "The TPV scale or share implied by the current price is ...; against total global payments and the country's position on the cash substitution S-curve, this implied requirement is reasonable/aggressive/conservative."
- "If any core metric among net take rate / TPV share / incentive rate / vintage losses / funding cost triggers the following thresholds, I will lower my long-term assumptions: ..."
