# Capital Markets Infrastructure Industry Deep Research Appendix

Applies to asset managers (traditional and alternative), exchanges and clearing houses, securities brokers/investment banks, rating agencies and market data/index providers. For licensed deposit-taking banks use `industries/banks.en.md`; for payment networks and consumer credit platforms use `industries/payments-fintech.en.md`. For brokerage and asset management segments inside a bank holding group, first split profit and capital usage, then apply this appendix only to that segment.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Capital markets value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **Split the business model first, then choose KPIs and multiples**. Within "capital markets", capital-light fee businesses and capital-heavy risk-taking businesses cannot share a valuation framework:
  - **Traditional asset management**: average AUM × management fee rate. The core question is whether net inflows can offset fee compression and a product mix moving down.
  - **Alternative asset management**: look at fee-paying AUM, fee-related earnings (FRE) and the share of permanent capital; carried interest (carry) is volatile, is realized through exits and must be separated from FRE.
  - **Exchanges/clearing houses**: trading volume × capture rate, plus recurring revenue from data, listing and technology. Open interest in derivatives is usually harder to move than spot trading.
  - **Brokers/investment banks**: the five lines of brokerage, margin/client financing, investment banking, asset management and proprietary trading differ completely in capital usage and volatility. **The proprietary share decides whether it is more like a fee platform or a leveraged fund**.
  - **Ratings/indices/data**: transaction-based rating revenue moves with issuance; surveillance, subscription and index licensing fees are more stable.
- **Separate market beta from structural growth**. AUM lifted by asset prices, trading lifted by volatility and client cash spreads lifted by high rates are not gains in share or customer value.
- **Regulatory capital, client asset segregation and liquidity are first-order constraints for brokers**. Most cash on the balance sheet belongs to clients or is locked by regulation and cannot be treated as distributable.
- **Regulation can change prices and market structure directly**. Fee caps, trading rules and stamp duty are model inputs; handle them with scenarios, not only in the risk section.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory filings and statutory capital disclosure**: 10-K/10-Q, annual reports, broker net capital and risk control reports, periodic fund reports. Used to confirm fee rates, capital usage, consolidated funds and performance fee terms.
2. **Original exchange and clearing house statistics**: turnover, contract volume (ADV), open interest, listings, margin balances. Exchanges usually publish daily or monthly, which is the best high-frequency evidence before results.
3. **Monthly company operating data**: monthly AUM of asset managers, client assets and net new assets of retail brokers, monthly exchange turnover. First check whether definitions changed.
4. **Regulator statistics**: SEC IAPD (Form ADV), FINRA margin balances, CFTC positions; statistics of the Hong Kong SFC and HKEX; statistics of the CSRC, the Securities Association of China, the Asset Management Association of China and the Shanghai, Shenzhen and Beijing exchanges.
5. **Industry data vendors**: Dealogic, LSEG, Morningstar, Wind and so on for investment banking fee pools, fund flows and share; state definitions and dates.

### Fairness mechanism

- **AUM changes must be split into four items**: market, FX, net flows, M&A/reclassification. When the company gives only the closing figure, write "split not obtained"; the difference must not be called net inflow.
- **Disclose net flows by layer**: separate long-term funds from money market funds/cash management, and active from passive; organic growth rate = annualized net flows / opening AUM.
- **Unify the share definition**: same product, region, asset class, unit (value, contracts, one-sided/two-sided) and period. A-share turnover and the "stock and fund trading volume" companies disclose may differ by a factor of two between one-sided and two-sided counting; convert before comparing.
- **Use net revenue**: deduct rebates, liquidity incentives, pass-through regulatory fees and advisor payouts before calculating the capture rate and margin.
- **Write counter-evidence first**: for example, "client assets are growing fast" must also give net new assets, activity, cash share and revenue per unit of client assets.
- **Avoid survivorship bias**: the peer set must include active managers with persistent outflows, exchanges losing share and brokers whose proprietary losses eroded capital.

## 3. Capital markets value-driver tree

```text
asset management revenue = average fee-paying AUM × effective management fee rate + performance fees/carry (listed separately)
exchange revenue = ADV × trading days × capture rate + data + listing/technology + investment income on margin deposits
broker revenue   = client turnover × net commission rate + client financing balance × spread + client cash × spread
                 + investment banking fee pool × share + asset management + proprietary investment income
ratings revenue  = ratable issuance × coverage × fee rate + surveillance/subscription/data

Equity value =
  recurring fee profit × sustainable growth and operating leverage
  + through-cycle normalized profit from cyclical revenue
  + net assets of capital-based businesses × (premium of through-cycle ROE over the cost of equity)
  + truly distributable excess capital
  − risk of fee compression and regulated pricing (scenarios)
  − talent incentives, equity dilution and minority payouts
```

The report answers at least:

- How much of this period's revenue growth came from market moves, turnover/volatility and interest rates? How much structural growth is left?
- Does the fee rate decline come from repricing existing assets, product mix, channel concessions or a regulatory cap? Has it bottomed?
- If turnover or AUM returns to the through-cycle average, how much does profit fall? How high is the fixed cost share?
- Of the cash on the balance sheet, how much is client money, clearing margin, minimum regulatory capital and distributable?
- Does growth need a proportional increase in net capital? If so, is incremental ROE above the cost of equity?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to | Common traps |
|---|---|---|---|
| AUM (closing/average) | Assets under management | Asset management | **Using closing AUM to calculate the fee rate** distorts it in one-way markets |
| Fee-paying AUM | Assets that have started to earn fees | Alternative managers | Committed but uninvested capital may not earn fees yet |
| Organic net flow rate | Annualized net flows / opening AUM | Asset and wealth management | Money market inflows hide outflows from high-fee products |
| Effective management fee rate | Management fees / average AUM | Asset management | Separate mix shift from like-for-like price cuts |
| Benchmark outperformance | Share of AUM beating the benchmark over 1/3/5 years | Active managers | Closed products disappear, causing survivorship bias |
| FRE / FRE margin | Fee-related earnings and margin | Alternative managers | Companies deduct equity compensation differently |
| Unrealized carry | Accrued but unrealized carried interest | Alternative managers | Can be clawed back; employee share must be deducted |
| ADV / open interest | Average daily volume / outstanding contracts | Exchanges | Volatility peaks are not permanent; trading days affect YoY |
| Capture rate | Net trading revenue / contracts or turnover | Exchanges | Rebates not netted; tiered prices for large clients |
| Recurring revenue share | Data, subscription, index etc. / total revenue | Exchanges, ratings | Index fees linked to AUM still carry market beta |
| Client assets / net new assets | Existing client assets / inflows excluding market value changes | Brokers | **Client asset growth is mostly market appreciation** |
| Net commission rate | Net brokerage revenue / turnover | Brokers | Definitions differ on one/two-sided counting and seat leasing |
| Margin financing balance | Margin loans to clients | Brokers | Pro-cyclical in bull markets; collateral concentration rises too |
| Rate sensitivity | Effect of rate changes on net interest income | Brokers | Client cash moves with rates; static extrapolation is not valid |
| Client cash share | Low-yield client cash / client assets | Brokers | Cash sorting squeezes the spread |
| Investment banking share | Company fees / comparable fee pool | Investment banks | Deal recognition timing makes a single quarter's share meaningless |
| Proprietary revenue share | Investment income and fair value changes / revenue | Brokers | Directional gains cannot get a fee-business multiple |
| Net capital / risk coverage ratio | Statutory net capital relative to requirements | Brokers | Consolidated group capital is not capital available to the licensed entity |
| Compensation ratio | Compensation / net revenue | Brokers, asset managers | Deferred bonuses and equity awards make current expense lag |
| Transaction share of ratings revenue | New-issue rating revenue / ratings revenue | Ratings | Early refinancing draws down future issuance |

The 8 metrics that must be disclosed first: average AUM or trading volume, net flows or net new assets, effective fee rate/capture rate, recurring revenue share, rate sensitivity, proprietary share, net capital and regulatory buffer, compensation ratio.

## 5. Financial model structure

### Revenue model

Choose drivers by business line; do not extrapolate one total revenue growth rate:

1. **Traditional asset management**: list `average AUM × fee rate` separately for active equity, passive, fixed income, multi-asset and money market; the AUM bridge is `opening + market + FX + net flows + M&A = closing`.
2. **Alternative asset management**: list by fund vintage fundraising, deployment, the switch of fee basis (committed → invested) and exits; forecast FRE and carry as two sets.
3. **Exchanges/clearing**: list `ADV × trading days × capture rate` by asset class; data/technology as subscription base × price increases; investment income on margin deposits as balance × retained spread.
4. **Brokers**: model brokerage, financing, client cash, investment banking, asset management and proprietary trading one by one. Proprietary trading uses only a through-cycle return, not the current period extrapolated.
5. **Ratings/indices**: derive issuance from the maturity wall, net new financing and spread scenarios; list subscription and index licensing fees separately.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history, covering one downturn in turnover or markets; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years; bear/base/bull each state market return, trading activity and the rate path.
- Forecast volume, price and mix separately; when they cannot be split, write "split not obtained" and lower confidence.
- Give the profit contribution of recurring revenue and market-sensitive revenue separately.

### Cost, capital and balance sheet model

- **Operating leverage**: separate fixed platform costs, variable clearing/distribution costs and flexible compensation. Test profit elasticity with a stress scenario of revenue down 20%; do not assume bull-market incremental margins are symmetric.
- **Net interest income**: model client cash balances, migration rate, asset duration and funding cost; when rate cuts and client cash outflows happen together, counting only one is not allowed.
- **Client asset segregation**: client money and clearing margin inflate both assets and liabilities. Remove them before calculating net cash, leverage and ROA.
- **Regulatory capital bridge**: opening net capital + earnings − dividends/buybacks + subordinated debt − growth in risk usage = closing buffer; check each licensed entity, not only the consolidated figure.
- **Liquidity stress**: funding tenor, reliance on repo, collateral haircuts, single-day margin calls; list cash needs on a crisis day.

### Accounting traps

- **Gross-up from consolidated funds**: when a manager consolidates funds it controls, fund assets, liabilities and investment gains and losses enter the accounts, mostly belonging to outside holders. Restate revenue, leverage and cash flow on the basis attributable to the manager.
- **Timing of performance fees**: IFRS 15 / ASC 606 constrain variable consideration to amounts for which a significant reversal is "highly unlikely"; accrued carry can still be clawed back. Separate realized, unrealized and employee share.
- **Investments in other equity instruments (FVOCI)**: under IFRS 9 and Chinese standards, dividends on designated equity instruments go through profit or loss, price changes go through other comprehensive income, and disposal gains are not recycled to profit or loss. High-dividend holdings may show "stable profit" while net assets swing, so comprehensive income must be read.
- **Gross presentation inflates revenue**: rebates, pass-through regulatory fees and commodity trading at futures subsidiaries can raise revenue and lower the margin. Compare on net revenue.
- **Deferred compensation and retention bonuses**: retention costs after M&A or a bull market are not "one-off"; count them in normalized cost over the service period.
- **Reclassified definitions**: whether AUM includes advisory assets, and whether associates count at 100% or by ownership share, differs by company; history must be restated when the definition changes.

### Limits on steady-state assumptions

- If passive investing, channel concessions and regulated fee cuts are still advancing, you cannot also give a stable fee rate, high net inflows and margin expansion.
- Turnover, financing balances and proprietary returns must revert to through-cycle levels; **peak bull-market profit must not enter the terminal value**.
- Long-term growth of a capital-based business must not exceed `ROE × retention ratio`, unless dilution from new shares is counted explicitly.
- Client cash spreads must normalize with the policy rate; do not make net interest income from a high-rate period perpetual.

## 6. Valuation methods

### Mandatory

1. **Reverse valuation**: solve back from the current price for implied AUM/turnover, fee rate, normalized margin or ROE, and compare with the historical bull and bear ranges.
2. **Normalized earnings × multiple by business**: first adjust turnover, market level and rates to through-cycle, then use P/E. **A high P/E at the trough and a low P/E at the peak are normal in this industry**.
3. **Choose the main method by capital intensity**: for capital-light asset managers, exchanges and ratings use DCF and P/E; for capital-heavy brokers use P/B or P/TBV with through-cycle ROE and residual income, `warranted P/B ≈ (ROE − g) / (COE − g)`.
4. **Three scenarios**: scenario variables include at least market return, trading activity, fee rate, interest rates and regulatory outcome.

### Optional

- **SOTP**: for alternative managers use FRE (fee multiple) + normalized carry (low multiple) + own investments (discount to net value); for integrated brokers split by fees, financing and proprietary trading. Deduct head office costs, regulatory capital shortfalls and double leverage.
- **EV/EBITDA**: applies only to exchanges and data vendors without large client money or financing businesses; remove client margin first.
- **P/AUM**: only for M&A cross-checks, and fee rates and margins must be compared as well.
- **Dividend and buyback yield**: must be supported by cash that licensed entities can upstream.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Revenue type: management fees, trading fees, subscriptions, spreads and proprietary gains cannot be mixed.
- Capital intensity and leverage: separate tables for risk-taking brokers and capital-light platforms.
- Products and clients: active/passive, retail/institutional, cash/derivatives.
- Regulatory jurisdiction: fee controls, capital rules and transaction taxes differ.
- Cycle position: turnover rate and valuation percentile of the home market.

Exclusions must be explained: if a company's proprietary share or reliance on client cash spreads is significantly different, it should not be forced into the same P/E table.

### US / Hong Kong / A-share differences

The following rules were verified on 2027-01-01; recheck for updates when using them.

| Dimension | US | Hong Kong | A-share |
|---|---|---|---|
| Broker capital rules | SEC Rule 15c3-1: under the basic method aggregate indebtedness may not exceed 1500% of net capital; under the alternative method net capital must be at least the higher of USD 250,000 or 2% of aggregate debit items ([eCFR](https://www.ecfr.gov/current/title-17/chapter-II/part-240/subject-group-ECFRc8401dcba174f73/section-240.15c3-1)) | Required liquid capital is the higher of a fixed floor and a variable requirement (5% of the total of adjusted liabilities and other items); the floor depends on the license type ([Hong Kong SFC training material](https://www.sfc.hk/sfc/doc/EN/legislation/securities/others/sfo_training/financial_resources.pdf), older, must be checked against current rules) | Risk coverage ratio ≥100%, capital leverage ratio ≥8%, liquidity coverage ratio and net stable funding ratio ≥100%; for minimum-type metrics the warning line is 120% of the standard ([CSRC measures](https://www.csrc.gov.cn/csrc/c106256/c1653957/content.shtml)); the new calculation standard applies from 2025-01-01 ([SSE](https://www.sse.com.cn/home/component/news/c/c_20240920_10762150.shtml)) |
| Trading costs and fees | The Rule 611 order protection rule has been rescinded, effective 2027-06-21 ([Federal Register](https://www.federalregister.gov/documents/2026/12/23/2026-26206/the-trade-through-rule-and-locked-and-crossed-markets-provisions-of-regulation-nms)); the lower access fee cap is postponed to November 2027 ([SEC](https://www.sec.gov/newsroom/speeches-statements/atkins-statement-minimum-pricing-increments-access-fee-caps-061126)) | Trading fee 0.00565% per side, stamp duty 0.1% each for buyer and seller ([HKEX](https://www.hkex.com.hk/Services/Rules-and-Forms-and-Fees/Fees/Securities-(Hong-Kong)/Trading/Transaction?sc_lang=en)); stamp duty is not exchange revenue | Stamp duty halved from 2023-08-28 ([report on the announcement](https://news.sina.cn/gn/2023-08-27/detail-imzirrzx6458510.d.html)); the Shanghai and Shenzhen exchanges are not listed, so investable names are brokers, shareholders of asset managers and data vendors |
| Asset management fees | Priced by market competition; look at fee mix and passive share | Mostly regional platforms or subsidiaries of Chinese groups; look at channels and cross-border money | For newly registered active equity products the caps on management and custody fees are 1.2% and 0.2% ([2023 reform](https://www.thepaper.cn/newsDetail_forward_23778455)); new rules on sales fees apply from 2026-01-01 ([CSRC](https://www.csrc.gov.cn/csrc/c100028/c7606047/content.shtml)), with subscription and purchase fees of active equity funds no higher than 0.8% ([Xinhua](https://www.news.cn/20260105/6c4d3fa290e54bc7aca29c3b26d3d43c/c.html)) |
| Focus of profit structure | Client cash spread, advisory assets, buybacks | Turnover and southbound money, the IPO cycle, investment income on margin deposits | High proprietary and margin shares, large swings in turnover; investment income from fund company stakes must be listed separately |
| Valuation reference | P/E for fee platforms, P/TBV-ROTCE for investment banks | Separate the scarcity of the exchange from the H-share discount of Chinese brokers | Mainly P/B-ROE; for A/H dual listings conclude by market under `markets-cn-hk.en.md` |

The effect of rescinding Rule 611 does not point one way: small exchanges may lose order flow brought by mandatory connection, and large exchanges may face more direct price competition. Without routing share data, only run scenarios; do not write it as a certain positive.

## 7. Focus in earnings mode

After results you must build four bridges: an **AUM/client asset bridge**, a **volume/price bridge**, a **net interest bridge** and a **regulatory capital bridge**.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do net revenue, recurring revenue, compensation and EPS differ from consensus? How much came from proprietary trading or carry? |
| AUM bridge | How much did market, FX, net flows and M&A each contribute? Are long-term funds flowing in? |
| Fee rate | Does the effective fee rate change come from price cuts, mix or waivers? Is the averaging basis consistent? |
| Turnover and capture rate | Did higher volume come with a lower capture rate? Did rebates and large-client discounts rise? |
| Client cash and rates | Has the cash share stabilized? Was rate-cut sensitivity updated? |
| Investment banking | Do fees come from completed deals or the pipeline? Can the pipeline convert? |
| Proprietary trading | Do gains come from directional bets, market making or client hedging? Do comprehensive income and net income diverge? |
| Capital | Do the net capital buffer, funding tenor and dividends/buybacks match? |
| Compensation and expenses | Is a lower compensation ratio better efficiency or deferred bonuses? |
| Regulation | When do changes in fee, capital and trading rules reach revenue? |
| Guidance | What market level and interest rate does guidance assume? Is there an upgrade without them? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade turnover, rates, net flows or regulation? |

The part already public in monthly or daily data is not an earnings surprise; focus on the capture rate, expenses and capital return.

Remove market and peer performance from the price reaction after results: if the broker rises 7% while the broker index rises 5% the same day, the company-specific reaction is about +2%.

## 8. Moat and competitive judgment

Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Liquidity network | Concentrated open interest and the tightest spreads; hard to move even when rivals cut prices | The same security trades in many venues; orders route by fee |
| Clearing and collateral efficiency | Large cross-product margin offsets; high cost of moving | Third-party clearing is interoperable |
| Embedded benchmark/rating | Written into contracts, investment guidelines or regulation | Clients can replace the index; fee rates fall in negotiation |
| Distribution and client relationships | Net new assets consistently lead; high advisor retention | Inflows bought with high rebates or subsidies |
| Investment ability | Repeatable over several cycles, after fees and across teams | Relies on one star manager or one style |
| Permanent/long-lock capital | Long fee-paying tenor with clear redemption limits | Semi-liquid products hit redemption caps under stress |
| Low-cost platform | Cost per client consistently below peers; ROE still meets the target after price cuts | Low prices depend on cross-subsidy from client cash spreads |
| License and capital | Scarce license with return on capital above COE | The license only ties up capital, with no pricing power |

A qualitative moat must be cross-checked with financial evidence: if "a strong network effect" is claimed while the capture rate and share both fall, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- AUM hits a new high but long-term funds see persistent net outflows, or inflows concentrate in low-fee products.
- Client assets grow while net new assets, activity or revenue per unit falls.
- Proprietary leverage, position concentration or Level 3 assets rise while management still tells a fee-platform story.
- Short-term repo funds illiquid or long-duration assets.
- Buybacks and dividends are close to or above the cash licensed entities can upstream, and the regulatory buffer narrows.
- Unrealized carry is a large share of profit and exits keep being delayed.
- Redemption requests in semi-liquid products rise and hit limits, or valuations stay unchanged for long while public markets move.
- Regulators penalize client asset segregation, anti-money laundering, suitability or system outages.
- Data revenue growth comes from M&A or price increases while the number of clients falls.
- The definition of AUM or client assets changes without restatement.

### Disconfirming-evidence checklist

Every report lists at least 3 evidence thresholds that could overturn the main conclusion:

- The organic flow rate of long-term funds is negative for N consecutive quarters.
- The effective fee rate or capture rate falls below a set number of bp, and mix cannot explain it.
- When turnover returns to a historical percentile, profit is still above or below the model forecast.
- The client cash share falls below a threshold, cutting net interest income by more than a set amount.
- The net capital buffer falls to the internal floor or the regulatory warning line.
- Fee caps, trading rules or capital rules take effect and affect revenue by more than a set share.

### Common misjudgments

- Treating bull-market AUM, volatility-driven turnover or high-rate spreads as normalized earnings.
- Using the low P/E on peak profit to argue that a broker is cheap.
- Counting client money and clearing margin as net cash.
- Equating growth in closing AUM directly with next period's management fee growth.
- Giving carry and management fees the same multiple.
- Looking only at falling commission rates while ignoring overall monetization of client cash, financing and advice.
- Writing data revenue growth from M&A as organic growth.
- Judging a fee cut as negative at once without testing how far scale, channel costs and share offset it.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a capital markets report must add the following tables or paragraphs, stating the reason for any that do not apply:

### Activity and asset bridge (required)

| Metric | Opening | Market/FX | Net flows or organic change | M&A/reclassification | Closing | Average | Source and definition |
|---|---:|---:|---:|---:|---:|---:|---|
| AUM / client assets | | | | | | | |
| Average daily turnover / contracts | | | | | | | |

### Revenue quality and capital table (required)

| Business | Volume | Unit fee/spread | Net revenue | Cyclical/recurring | Capital usage | Through-cycle normalized assumption |
|---|---:|---:|---:|---|---:|---|
| Management fees / trading fees | | | | | | |
| Market data / subscriptions | | | | | | |
| Client financing and cash spread | | | | | | |
| Investment banking | | | | | | |
| Proprietary trading / carry | | | | | | |

### Regulatory capital and liquidity table (required for brokers and clearing houses)

| Licensed entity | Net capital or statutory resources | Regulatory requirement | Buffer | Warning line | Cash that can be upstreamed | Source date |
|---|---:|---:|---:|---:|---:|---|

### Market sensitivity table

| Shock | Revenue effect | Profit effect | Capital effect | Basis of calculation |
|---|---:|---:|---:|---|
| Stock market −20% | | | | |
| Turnover −30% | | | | |
| Policy rate −100bp | | | | |
| Effective fee rate −10% | | | | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Through-cycle growth of AUM or volume | | | | |
| Effective fee rate / capture rate | | | | |
| Normalized margin or ROE | | | | |
| Cost of equity | | | | |
| Distributable excess capital | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: market beta, interest rates or volatility contribute about ... of current earnings; sustainable structural growth is ...."
- "The AUM/trading activity, fee rate and normalized margin or ROE implied by the current price are ...; against the through-cycle range this is reasonable/aggressive/conservative; the earliest metric and date that can verify these assumptions are ...."
- "If any core metric among net flows / fee rate / client cash / proprietary risk / net capital triggers the following thresholds, I will adjust my long-term assumptions: ...."
