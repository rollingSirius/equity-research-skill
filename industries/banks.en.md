# Banking Industry Deep Research Appendix

Applies to commercial banks, retail banks, investment/transaction banks, regional banks, digital banks and bank holding companies. A bank's liabilities are operating raw material, so industrial-company EV/EBITDA or ordinary FCF cannot be applied mechanically. If the company also has large insurance, asset management or non-bank consumer finance businesses, first split profit and capital usage by segment, then apply this appendix only to the banking part.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Bank value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- First determine whether this is really a bank: revenue must come mainly from the deposit-loan spread and licensed banking business. Institutions centered on trading, asset management, payments or consumer credit should use the matching appendix, with capital usage handled separately.
- The core of bank research is not profit growth but **whether the risk-adjusted return on capital can be sustained through the cycle**. A high ROE that comes from high leverage, low provisions or aggressive underwriting is not value.
- Distinguish retail banks, corporate banks, regional banks, universal banks, investment-banking-led banks and digital banks. Deposit structure, sensitivity to the credit cycle, cost structure and valuation centers are completely different.
- Accounting and regulatory definitions must be bridged. The provisioning logic of IFRS 9's three stages differs from US CECL; explain the difference before comparing across markets.
- Every asset-quality conclusion must rest on **migration evidence** (past due → special mention → non-performing → charge-off), not only on a point-in-time NPL ratio.
- Credit cost in the income statement is an estimate, not a fact. Any "profit improved" conclusion must first answer whether provisions are adequate.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory filings and capital disclosure**: Pillar 3 reports, annual/interim reports, prospectuses. Used to confirm RWA composition, capital adequacy, leverage ratio, liquidity metrics, large exposures and related-party transactions.
2. **Regulatory databases**: for the US use FFIEC Call Reports, FDIC BankFind and Federal Reserve Y-9C; for Europe the EBA transparency exercise and SSM disclosure; for China CBIRC/PBOC statistics; for Hong Kong HKMA. For global capital definitions refer to the BIS Basel Framework.
3. **Bank results and supplements**: earnings release, supplemental financial information, investor presentation. Used for the NIM bridge, deposit volume and price, loan classification, provision roll-forward and guidance.
4. **Call transcripts**: track changes in management's wording on deposit competition, credit migration, CRE exposure, regulatory capital and buybacks.
5. **Peer disclosure and third parties**: used to build the peer set and reasonable ranges; sell-side research is only a supplement and must not replace primary disclosure.

### Fairness mechanism

- **Definition first**: banks calculate NIM, NPLs, provision coverage and CET1 differently (whether bills are included, whether off-balance-sheet items are included, whether average balances are used). Write the definition at first use; if undisclosed, write "company definition not obtained".
- **Keep regulatory and accounting definitions apart**: accounting provisions, regulatory expected loss and economic loss are three different things. Cross-market comparisons must state which set is used.
- **Profit alongside risk**: any "ROE improved" conclusion must also give the constraints from asset quality, capital adequacy and deposit stability.
- **Write counter-evidence first**: for example, "credit cost is normalizing" must be tied to past-due rates, special-mention migration, coverage ratio or forward-looking macro assumptions, not only to management guidance.
- **Avoid survivorship bias**: the peer set must include high-quality banks, cyclically pressured banks and peers that have already run into trouble; do not choose only high-ROTCE names.
- **Separate cycle from structure**: NIM compression may be the rate cycle or an erosion of the deposit franchise. It must be judged with evidence from deposit beta, deposit mix migration and market share.

## 3. Bank value-driver tree

The intrinsic value of a bank can be split into:

```text
Equity value =
  tangible book value (TBV)
  × premium of sustainable ROTCE over the cost of equity
  × through-cycle internal capital generation
  × deposit franchise quality (cost, stability, duration)
  × asset-side pricing and risk selection ability
  × operating leverage on expenses
  − credit-cycle losses (through-cycle average, not the current period)
  − regulatory capital constraints and compliance costs
  − dilution, M&A losses and goodwill impairment
```

The report answers at least:

- Does the spread come from asset-side pricing power, or is it only a passive result of the rate environment?
- Are deposits low-cost, sticky, diversified core deposits, or price-sensitive wholesale/large deposits?
- Where is current credit cost relative to the through-cycle average? If it reverts to the average, how much profit is left?
- Is excess capital truly distributable, or does it rest on optimistic stress-test assumptions?
- Is ROTCE consistently above the cost of equity? If not, growth is destroying value.

## 4. Core KPI dictionary

| KPI | Calculation/definition | Research use | Common traps |
|---|---|---|---|
| NIM | Net interest income / average interest-earning assets | Core earning power | Whether average balances are used and whether bills and interbank are included differ by bank |
| Asset yield | Yield on interest-earning assets | Asset-side pricing power | Mix changes (mortgages vs cards) hide real pricing |
| Deposit beta | Change in deposit cost / change in policy rate | Rate transmission and deposit stickiness | Upward beta and downward beta are asymmetric; measure them separately |
| Cost of funds | Cost rate of interest-bearing liabilities | Funding pressure | List wholesale funding and deposits separately |
| Loan/deposit ratio | Loans / deposits | Liquidity and room to grow | A high loan/deposit ratio amplifies liquidity risk under stress |
| NPL / NPA ratio | Non-performing loans / total loans | Point-in-time asset quality | A point-in-time figure hides migration; charge-offs can push it down artificially |
| Stage 2 share | Share of loans in the second IFRS 9 stage | Forward-looking sign of deterioration | US CECL has no such staging; not directly comparable across markets |
| Net charge-off rate | Net charge-offs / average loans | Realized losses | Management controls the timing of charge-offs; read it with migration |
| Provision / avg loans | Credit cost rate | Intensity of current provisioning | Only meaningful against the through-cycle average |
| Coverage ratio | Provisions / NPLs | Thickness of the buffer | A high coverage ratio is distorted if NPL recognition is loose |
| ACL / loans | Allowance balance / loans | Existing buffer | Under CECL it is heavily affected by macro forecast assumptions |
| Efficiency ratio | Expenses / operating revenue | Cost control | Revenue swings make this ratio misleading |
| CET1 ratio | Common equity tier-one capital / RWA | Capital safety margin | Check whether RWA density has been optimized |
| RWA density | RWA / total assets | Aggressiveness of risk measurement | Internal models can lower it substantially; compare with the standardized approach |
| LCR / NSFR | Liquidity coverage ratio / net stable funding ratio | Ability to survive stress | Disclosure is not mandatory in every market |
| Uninsured deposit share | Share of deposits above the insurance limit | Vulnerability to a run | The core metric of the 2023 regional bank crisis |
| ROTCE | Net income / average tangible common equity | True return on capital | For banks with large goodwill, ROE and ROTCE differ significantly |
| TBVPS | Tangible book value per share | Baseline for value compounding | Add back cumulative dividends to see true compounding |

The 8 metrics that must be disclosed first: NIM, deposit beta, loan mix, Stage 2/past-due migration, credit cost rate, coverage ratio, CET1, ROTCE and TBVPS growth.

## 5. Financial model structure

### Balance sheet and revenue model

Choose drivers from the highest to the lowest available level of data:

1. `average interest-earning assets × asset yield − average interest-bearing liabilities × cost of funds = net interest income`
2. Model the loan book by pool: commercial real estate (office/multifamily/retail), C&I, mortgages, credit cards, autos, other consumer; give growth, yield and credit cost for each pool.
3. List non-interest income separately: fees, wealth management, investment banking, trading, card interchange, mortgage servicing. Trading revenue is volatile and must not be extrapolated linearly.
4. When disclosure is insufficient, split at least retail/corporate; forecasting only a total asset CAGR is not allowed.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years, including a rate path assumption (state which curve is used).
- List organic growth and M&A effects separately; when they cannot be split, write "split not obtained" and lower confidence.
- Split the loan book at least into commercial real estate, C&I, mortgages, credit cards, autos and other consumer; list LTV, region, maturity and risk rating.

### Credit cost and expense model

- **Provision roll-forward**: must build `opening allowance + provision − net charge-offs + recoveries = closing allowance`, separating accounting provisions, regulatory capital requirements and economic losses.
- **Credit cost**: do not extrapolate the current actual figure; use the through-cycle average adjusted for cycle position. Credit cost in a recession scenario must refer to the bank's own historical peak and peers' peaks.
- **Securities portfolio**: check AFS/HTM unrealized gains and losses, duration, hedges and the ability to pledge for funding. **HTM losses cannot be treated as non-existent because they do not go through OCI**: forced sales under stress realize them immediately.
- **Deposits**: look at retail/corporate, non-interest-bearing/interest-bearing, insured/uninsured, concentration and deposit beta. Deposit growth cannot be judged only at quarter-end; daily or monthly averages must be used.
- **Expenses**: list technology spending, compliance cost, deferred compensation and branch network changes separately. Operating leverage must be verified as revenue growth minus expense growth, not only by the efficiency ratio.
- **Capital bridge**: the change in CET1 must be split into earnings, RWA change, OCI, dividends, buybacks and regulatory transition effects.

### Limits on steady-state assumptions

- A high-quality bank can keep ROTCE above the cost of equity for a long time, but this must be supported by low-cost core deposits, stable asset quality and expense leverage.
- If deposit costs rise, Stage 2 migration worsens and CET1 nears the regulatory minimum, you cannot also give high growth, low credit cost and high dividends.
- Growth creates value only when `ROTCE > COE` and capital can support it. Growth without enough capital dilutes value per share.
- Stress tests must include: recession, rising unemployment, falling house prices/CRE, sharp rate rises and falls, and deposit outflow scenarios.

## 6. Valuation methods

### Mandatory

1. **P/TBV crossed with sustainable ROTCE**: the core method. `warranted P/TBV ≈ (ROTCE − g) / (COE − g)`. You must state that through-cycle rather than peak ROTCE is used.
2. **Residual income / dividend discount**: a bank's free cash flow is constrained by capital, so discounting distributable earnings (after the retention needed to keep capital adequate) is more reasonable.
3. **Reverse valuation**: solve back from the current price for the long-term ROTCE, credit cost and cost of equity the market implies, answering "what has the market already priced in".
4. **Normalized P/E**: use normalized earnings restored with through-cycle credit cost, not current earnings.

### Optional

- **SOTP**: use when a universal bank has retail, corporate, investment banking, asset management and insurance together; give each segment its own capital usage and multiple.
- **Liquidation/revaluation value**: when deeply discounted or when asset quality is in doubt, set a floor with adjusted TBV (after HTM unrealized losses, the provision gap and goodwill).
- **M&A view**: check goodwill, the earn-back period for dilution of TBV per share and the track record of delivering cost synergies.

**Do not use ordinary corporate FCF / EV-EBITDA as the main valuation for a bank**: liabilities are operating raw material, and the concept of enterprise value does not apply.

### Peer set rules

Choose 5-10 comparable banks and state why each was chosen:

- Business model: retail-led, corporate-led, universal, investment-banking-led, digital bank.
- Asset size and regulatory tier: G-SIBs, regional banks and community banks face different capital requirements.
- Geography and rate environment: the local central bank's policy cycle, intensity of deposit competition, position in the property cycle.
- Position in the asset-quality cycle: credit cost at a low, normalizing or being cleared.
- Capital status: how much excess CET1 there is and the capacity for dividends and buybacks.

Exclusions must be explained: if a bank looks like a peer but its asset mix, regulatory framework or capital requirements clearly differ, it should not be forced into the same P/TBV table.

## 7. Focus in earnings mode

Earnings mode must answer "what did these results change", not just list beats/misses.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do net interest income, non-interest income, credit cost, expenses and EPS differ from consensus and guidance? |
| NII/NIM bridge | Does the change in spread come from asset repricing, funding cost peaking, balance-sheet growth or mix change? |
| Deposit volume/price bridge | Are deposits flowing in or out? How much did cost rise? Is the share of non-interest-bearing deposits still falling? |
| Loans and credit migration | Did past due, special mention and Stage 2 rise before NPLs? Which loan pool is deteriorating? |
| Provision/charge-off bridge | Does higher provisioning reflect a macro assumption change, a few large exposures or broad deterioration? |
| Capital bridge | How much did earnings, RWA, OCI, and dividends and buybacks each contribute to the CET1 change? |
| Expenses | Is expense growth inflation, technology investment or one-off items? Is operating leverage positive or negative? |
| Guidance | Does guidance for NII, credit cost, expenses or capital return change the long-term model? |
| Call | Did the wording on deposit competition, CRE, underwriting standards, regulatory capital and buybacks weaken? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade the NIM turning point, credit cost, capital return or deposit stability? |

Remove market and peer performance from the price reaction after results: if the bank rises 6% but the bank stock index rises 4% the same day, the company-specific reaction is about +2%.

Compare period-end with quarterly average figures to guard against window dressing (quarter-end deposit dressing, quarter-end loan pushes).

## 8. Moat and competitive judgment

The core of a bank moat is the **deposit franchise**; it cannot just be "a good brand". Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Deposit franchise | High share of low-cost core deposits; deposit beta well below peers in a hiking cycle | Deposits gathered with high rates; beta close to or above peers |
| Deposit granularity | Small average balances, high insured share, diversified industries | Concentrated in large/uninsured/single-industry deposits |
| Primary bank relationship | Corporate settlement, cash management and loans bundled; high switching costs | Only a single lending relationship, lost as soon as price competition starts |
| Risk selection | Through-cycle credit cost consistently below peers, and not through low-risk low-yield assets | High-yield assets, but loss rates jump in the cycle |
| Expense efficiency | Efficiency ratio consistently better than peers and not from cutting investment | A low cost ratio from underinvestment in technology |
| Scale and network | Branch/digital channels form a customer acquisition cost advantage | Redundant network that costs more than it earns |
| Internal capital generation | Earnings can support growth, dividends and capital accumulation at once | Growth depends on external funding or thinner capital buffers |

A qualitative moat must be cross-checked with financial evidence: if "a high-quality deposit base" is claimed while the share of non-interest-bearing deposits keeps falling and deposit beta is above peers, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- High loan growth together with low provisions, especially late in the credit cycle.
- Leading NPL indicators (past due, special mention, Stage 2) worsen while charge-offs and provisioning do not move.
- A high share of uninsured or large deposits concentrated in a single industry (such as technology, crypto or CRE).
- Large HTM unrealized losses out of line with the capital buffer.
- Rapid rise in wholesale funding, FHLB borrowing or brokered deposits.
- Clear quarter-end dressing of deposits/loans, with daily averages diverging from period-end.
- Buybacks resting on optimistic stress-test assumptions, or continuing when CET1 nears the regulatory minimum.
- Frequent M&A hides weak organic growth, and goodwill keeps accumulating.
- Adjusted profit excludes "one-off" compliance, litigation or restructuring costs for years, though they occur every year.
- RWA density under internal models is well below peers and asset mix cannot explain it.

### Disconfirming-evidence checklist

Every bank report lists at least 3 evidence thresholds that could overturn the main conclusion:

- NIM narrows for N consecutive quarters and deposit beta is above the upper end of peers.
- Stage 2 / past-due rate rises quarter over quarter by more than a threshold.
- Credit cost rate exceeds a multiple of the through-cycle average.
- CET1 falls below management's target range or the regulatory requirement plus buffer.
- Share of non-interest-bearing deposits or the core deposit balance falls below a threshold.
- LTV, occupancy or the refinancing gap of CRE (especially office) exposure worsens.

### Common misjudgments

- Treating low P/TBV as cheap while ignoring that a low valuation is reasonable when ROTCE is below the cost of equity.
- Treating the current low credit cost as normal and ignoring the cycle position, which overstates normalized earnings.
- Treating a high coverage ratio as safe while ignoring whether NPL recognition is loose.
- Treating deposit growth as a better franchise while ignoring that it was bought with high-rate products.
- Treating HTM unrealized losses as non-existent while ignoring that liquidity stress would force them to be realized.
- Treating NIM expansion in a hiking cycle as a structural ability while ignoring the symmetric squeeze in a cutting cycle.
- Treating EPS accretion from M&A as value creation while ignoring dilution of TBV per share and the earn-back period.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a bank report must add the following tables or paragraphs:

### Bank KPI table

| Metric | Latest value | YoY/QoQ | 8-quarter trend | Position vs. peers | Source and definition |
|---|---:|---:|---|---|---|
| NIM / asset yield | | | | | |
| Deposit beta / deposit cost | | | | | |
| Loan growth and mix | | | | | |
| Past due / Stage 2 migration | | | | | |
| Credit cost rate | | | | | |
| Coverage ratio | | | | | |
| Efficiency ratio | | | | | |
| CET1 / RWA density | | | | | |
| ROTCE / TBVPS growth | | | | | |

### Balance sheet and risk structure table

| Item | Amount/share | Key risk parameters | Source |
|---|---:|---|---|
| Loan book pools (CRE/C&I/mortgage/cards/consumer) | | LTV, region, rating, maturity | |
| Deposit mix (retail/corporate, non-interest/interest-bearing, insured/uninsured) | | Concentration, beta | |
| Securities portfolio (AFS/HTM) | | Duration, unrealized gains/losses, hedges | |
| Wholesale funding and liquidity | | LCR/NSFR, available collateral | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Through-cycle ROTCE | | | | |
| Cost of equity (COE) | | | | |
| Through-cycle credit cost rate | | | | |
| Long-term TBV growth g | | | | |
| Warranted P/TBV | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this bank's current valuation depends on most is not this quarter's profit, but whether through-cycle ROTCE can stay above X%, and how much profit is left once credit cost reverts to the average."
- "If any core metric among NIM / deposit beta / Stage 2 / credit cost / CET1 triggers the following thresholds, I will lower my long-term assumptions: ..."
- "The long-term ROTCE and credit cost implied by the current price are ...; I consider this implied requirement reasonable/aggressive/conservative because ..."
