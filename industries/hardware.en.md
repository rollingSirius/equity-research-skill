# Hardware/Consumer Electronics/AI Server Industry Deep Research Appendix

Applies to consumer electronics, PCs/phones, wearables, network equipment, servers, storage systems, ODM/EMS and companies centered on selling hardware systems. For the value of the chips themselves use `industries/semiconductors.en.md`; for subscription software and services use `industries/saas.en.md`; for industrial equipment use `industries/industrials.en.md`. Split mixed companies into hardware, services and financing first, then apply each framework.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Hardware value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **First locate who holds pricing power**; profit pools of brand owners, ODMs and component makers in the same device are completely different:
  - **Branded consumer electronics**: replacement cycle, ASP, ecosystem services, channel inventory.
  - **AI servers/rack systems**: accelerator allocation, BOM pass-through share, delivery and acceptance, working capital. **Revenue scale does not equal added value**.
  - **Enterprise servers/storage/networking**: orders, backlog, software and maintenance attach, customer capital expenditure cycle.
  - **ODM/EMS**: processing fees, turnover, customer concentration and ROIC; a low gross margin is not necessarily bad, slow capital turnover is the problem.
  - **Peripherals/smart hardware/IoT**: new product success rate, channel costs, after-sales and speed of commoditization.
- **Revenue must be split into units, ASP, mix, channel inventory, FX and M&A**. An AI or new product story cannot replace the bridge of shipments and unit gross profit.
- **Separate sell-in, sell-through and activations**. Channel restocking recognizes revenue early and does not create end demand.
- **Look at gross profit dollars and return on working capital, not only gross margin**. Passing through expensive components mechanically lowers gross margin and also ties up large inventory funding.
- Value one-time equipment separately from high-margin services, consumables and software; revenue counts as recurring only when the installed base is truly active and keeps paying.
- Tariffs, export controls and consumer subsidies directly change cost, addressable markets and demand timing and must enter the scenarios.

## 2. Sources and fairness mechanism

### Source priority

1. **Company regulatory filings and notes**: segment/product revenue, inventory composition, purchase commitments, customer and supplier concentration, warranty reserves, supplier finance, receivable transfers.
2. **First-hand disclosure up and down the chain**: original disclosure of capital expenditure by accelerator, memory, panel, foundry and cloud customers, used to cross-check shipments and delivery pace.
3. **Original official trade and regulatory texts**: customs imports and exports, tariff notices, BIS rules, MIIT network access and production statistics, NDRC subsidy documents.
4. **Third-party shipment and retail data**: IDC, Counterpoint, Omdia, TrendForce, GfK, AVC and so on; state whether it is sell-in, sell-through or activations.
5. **Teardowns, channel checks and supply-chain news**: range evidence only; must be reconciled with company gross margin and supplier disclosure.

### Fairness mechanism

- **Define AI revenue first**: is it the whole machine, the rack, the full amount including GPUs, or only the company's value added? Restate when the definition changes.
- **State the denominator of share**: shipments vs value, brand vs contract manufacturing, with or without white-box; conclusions may be opposite.
- **Third-party data has errors**: different firms may show shipments moving in different directions for the same quarter; compare at least two and explain the difference.
- **Layer the orders**: separate paid, non-cancellable, cancellable and framework intent. Total investment announced by a customer is not the company's order.
- **Write counter-evidence first**: for example, "AI server demand is strong" must be tied to delivery and acceptance, gross profit dollars, inventory aging and customer concentration, not only to backlog.
- **Avoid survivorship bias**: the peer set must include companies that missed a replacement cycle, were replaced by white-box makers or wrote down inventory.

## 3. Hardware value-driver tree

```text
hardware revenue  = shipments × ASP × product/region mix (sell-in basis)
end demand        = activations or sell-through = sell-in − increase in channel inventory
unit gross profit = ASP − BOM − manufacturing/testing − logistics/tariffs − warranty − channel incentives
service revenue   = active installed base × attach rate × ARPU × retention
ROIC              = operating margin × invested capital turnover × (1 − tax rate)

Enterprise value =
  through-cycle free cash flow of the hardware business
  + service/software cash flow from the active installed base
  − excess inventory and non-cancellable purchase commitments
  − customer financing, warranty and channel rebate liabilities
  − risks from tariffs, export controls and customer concentration (scenarios)
```

The report answers at least:

- Does growth come from shipments, ASP, pass-through of higher component prices, product mix or restocking?
- Does each additional device or rack add revenue, or gross profit dollars the company keeps?
- Do inventory and purchase commitments match locked-in orders, forecast demand or supply assurance?
- If the top five customers delay by one quarter, how much are revenue, inventory and cash each affected?
- Does service revenue growth come from the active installed base, price increases or one-time licenses?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to | Common traps |
|---|---|---|---|
| Shipments | Quantity sent to channels or customers | All | Third-party data may be estimated sell-in |
| Sell-through / activations | Sold to end users or first activated | Consumer electronics | Activations include cross-region resale, distorting regional figures |
| ASP | Hardware revenue / shipments | All | High-end mix and FX can pass for pricing power |
| Replacement cycle | Active installed base / annual replacements | Phones, PCs | Used phones and multi-device users distort the denominator |
| Weeks of channel inventory | Channel inventory / recent average weekly sell-through | Consumer electronics | Pre-launch stocking should be compared with the same period in the past |
| BOM / cost per unit | Key components and manufacturing cost | All | Teardown estimates exclude R&D, yield and software licenses |
| Component pass-through share | Customer-specified or expensive components / revenue | AI servers, ODM | Gross/net treatment differs by company; restate before comparing |
| Unit gross profit dollars | Gross profit per device/per rack | All | **Gross margin down but gross profit dollars up may still create value, and vice versa** |
| Racks delivered/accepted | Systems delivered and accepted | AI servers | Shipment is not customer acceptance or revenue recognition |
| Backlog / RPO | Undelivered orders / remaining performance obligations | Enterprise equipment | Cancellable orders and contract obligations are not the same thing |
| Book-to-bill | New orders / revenue | Networking, storage | Easing delivery lowers the ratio; it is not necessarily weak demand |
| Inventory days | Average inventory / average daily cost of sales | All | Expensive GPUs in transit make days swing sharply |
| Inventory composition | Share of raw materials/WIP/finished goods | All | **A build-up of finished goods is more dangerous than more raw materials** |
| Purchase commitment coverage | Non-cancellable commitments / cost for the next 12 months | All | Off-balance-sheet commitments are not in reported inventory |
| Cash conversion cycle | DSO + DIO − DPO | All | Supplier finance stretches DPO and hides real borrowing |
| Customer concentration | Revenue share of the top five customers | AI servers, ODM | Selling through integrators hides the final customer |
| Supplier concentration | Purchase share of the top five suppliers | All | Qualification time for substitutes matters more than the number of names |
| Warranty expense ratio | Warranty provisions / product revenue | All | New product failures show late; accounting presentation differs |
| Active installed base | Devices in actual use | Ecosystem | Cumulative sales are not the active installed base |
| Service attach / ARPU | Paid penetration / revenue per user | Equipment + services | Free bundled periods should not count as paid |
| ROIC | After-tax operating profit / invested capital | ODM, AI systems | Squeezing inventory at quarter-end overstates turnover |

The 8 metrics that must be disclosed first: shipments and ASP, sell-through and channel inventory, BOM and unit gross profit, inventory composition and days, purchase commitments, customer/supplier concentration, cash conversion cycle, active installed base and service attach.

## 5. Financial model structure

### Revenue model

1. **Consumer electronics**: `active users ÷ replacement cycle × share + new users`, then × ASP; layer by price band and region, and list channel inventory changes separately.
2. **AI servers**: `accelerators available ÷ configuration per server/rack × system ASP × acceptance rate`, taking the tightest constraint among supply allocation, power/liquid cooling readiness and customer acceptance.
3. **Enterprise equipment/networking**: new orders, executable backlog, delivery lead time, refresh cycle; separate hardware from maintenance/software performance obligations.
4. **ODM/EMS**: customer end sales × share × processing value per unit; list buy-sell and consignment separately.
5. **Services**: active installed-base cohort × attach × ARPU × retention, not cumulative shipments.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history, covering one destocking phase; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years, stating assumptions on product generations, penetration, component prices and share.
- List volume, price, mix, channel inventory, FX and M&A separately; when they cannot be split, write "split not obtained" and lower confidence.
- For AI systems you must forecast revenue, gross profit dollars, working capital and operating cash flow together; a revenue curve alone is not allowed.

### Cost, working capital and cash model

- **BOM bridge**: split at least core compute, memory, networking, screen/optics, power/cooling, chassis manufacturing, tariffs and logistics, and warranty; run ±10% sensitivity on key components and state the pass-through ratio and lag.
- **Example of pass-through dilution**: system price 100, cost 90, gross profit 10 (gross margin 10%); if component cost rises by 20 and is passed on at cost, the price is 120, gross profit is still 10 and gross margin falls to 8.3%. Revenue growth of 20% created no extra gross profit but ties up more funding.
- **Inventory bridge**: opening + purchases/production − cost of shipments − write-downs = closing; separate inventory in transit, under acceptance and without orders.
- **Purchase commitment bridge**: inventory + non-cancellable purchase commitments + inventory held by contract manufacturers, compared with executable orders to calculate risk exposure.
- **Working capital stress**: delayed customer acceptance, supplier prepayment demands and concentrated receivables may all happen at once; run a separate cash gap scenario.

**Example (for calibration, not an industry median)**: in FY2026 Supermicro's net sales rose from USD 22.0 billion to USD 39.1 billion, gross margin fell from 11.1% to 10.8%, inventory rose from USD 4.68 billion to USD 12.90 billion, and operating cash flow went from +USD 1.66 billion to −USD 6.81 billion ([company results release](https://s204.q4cdn.com/707617056/files/doc_financials/2026/q4/FQ426-SMCI-Press-Release.pdf)); one supplier accounted for 63.1% of purchases that year ([10-K](https://fortune.com/company-assets/1918/quartr/annual-report-10-k-0d5ee400dfc286376d237b2b0cd63881-2026-08-31-18-22-23.pdf)). This shows that revenue, gross profit dollars and cash must be verified together.

### Accounting traps

- **Gross vs net presentation**: judge whether the company controls the goods before transfer, considering primary responsibility, inventory risk and pricing discretion together. In A-share contract processing done in the form of purchase and sale contracts, if the processor does not obtain control of the raw materials, processing fees should be recognized net ([CSRC accounting guidance No. 1](https://www.csrc.gov.cn/csrc/c100038/c1570917/content.shtml)). When peers treat this differently, compare on gross profit dollars, processing fees or net revenue.
- **Warranty presentation**: China's Interpretation No. 18 of Accounting Standards for Business Enterprises, issued on 2024-12-31 ([Yicai](https://www.yicai.com/news/102427152.html)), requires assurance-type warranties to be included in cost of sales; amounts previously in selling expenses must be restated retrospectively ([text of the standard](https://szfb.sz.gov.cn/attachment/1/1532/1532505/11936629.pdf)). Use restated figures before comparing gross margins; otherwise you will misread the change as a deterioration.
- **Reversal of inventory write-downs**: IFRS (IAS 2) and Chinese standards allow reversal when net realizable value recovers; US GAAP does not allow written-down cost to be restored. Exclude gross profit from reversals and from sales of written-down inventory.
- **Supplier finance**: US GAAP requires buyers to disclose confirmed unpaid amounts and an annual roll-forward ([Deloitte on ASU 2022-04](https://dart.deloitte.com/USDART/home/publications/deloitte/heads-up/2022/fasb-asu-supplier-finance-programs)). Add payables that are financing in substance back to net debt and recalculate DPO and operating cash flow.
- **Channel rebates and price protection**: these are variable consideration and should reduce revenue; under-provisioning quarter-end rebates overstates both revenue and gross profit.
- **Bill-and-hold and acceptance**: when goods have not left the warehouse or systems have not been accepted, check the conditions for transfer of control and later collections.
- **Government grants and VAT refunds**: A-share companies often present them in "other income"; their contribution and sustainability must be listed separately from core operating profit.

### Limits on steady-state assumptions

- If products are commoditized, customers are concentrated and key components are allocated by a single supplier, you cannot also give high share, a high gross margin and low working capital.
- ASP and gross margin in a shortage must come back down after supply normalizes; the terminal value uses through-cycle gross margin and inventory turnover.
- A shorter replacement cycle needs evidence from features, end of system updates or subsidies, and demand pulled forward by subsidies must be deducted later.
- Over the long run, service revenue growth must not detach from the joint ceiling of active installed base, paid penetration and ARPU.

## 6. Valuation methods

### Mandatory

1. **Reverse DCF**: solve back from the current price for implied shipments, share, unit gross profit and steady-state ROIC; for AI systems you must also derive the customer capital expenditure required.
2. **Through-cycle DCF**: include changes in inventory, purchase commitments and customer payment terms explicitly. When growth is high but operating cash flow is negative, do not replace free cash flow with EBITDA.
3. **Normalized P/E or EV/EBITDA**: use through-cycle gross margin and inventory levels; do not apply a mid-range multiple to peak profit from new products or shortages.
4. **Three scenarios**: cover at least demand timing, component price pass-through, share, customer delays, trade policy and inventory write-downs.

### Optional

- **SOTP**: list hardware, services/software, customer financing and investments separately; the service multiple must be supported by the active installed base and retention.
- **EV/gross profit**: better than EV/revenue for comparing ODMs and AI servers with very different pass-through shares, but working capital and capex must still be checked.
- **ROIC-growth matrix**: for low-margin, high-turnover EMS judge quality by ROIC relative to WACC, not gross margin.
- **Net cash adjustment**: deduct supplier finance, accrued rebates, obligations matching customer prepayments and seasonal cash.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Value-chain position: brands, ODM/EMS, networking/storage and AI systems cannot be mixed.
- Revenue recognition: first unify gross/net and buy-sell/consignment.
- Source of demand: consumers, enterprises, cloud providers, governments.
- Customer and supplier concentration, and whether they depend on the same accelerator platform.
- Product cycle, inventory position and share of service profit.

Exclusions must be explained: if a company earns most of its profit from a service ecosystem, it should not be in the same multiple table as pure assemblers.

### US / Hong Kong / A-share differences

The following policies were verified on 2027-01-01; recheck for updates when using them.

| Dimension | US | Hong Kong | A-share |
|---|---|---|---|
| Key disclosure | 10% customers, purchase commitments and supplier concentration in the 10-K; fiscal years often differ from calendar years | HKFRS/IFRS segment notes; year-ends vary, and main board companies are not required to publish quarterly reports | Top five customers/suppliers, production, sales and inventory volume in the annual report; most interim data is unaudited |
| Income statement basis | Function-of-expense method; non-GAAP often excludes SBC | HKFRS 18 applies to periods beginning on or after 2027-01-01, adding income and expense categories, subtotals and disclosure of management performance measures ([HKICPA](https://www.hkicpa.org.hk/en/Thought-leadership/Major-standard-setting-projects/HKFRS-18)); YoY on "operating profit" must use restated figures | Look at net profit excluding non-recurring items, and list other income, FX and impairment separately; warranty is in cost of sales since Interpretation No. 18 |
| Policy variables | Section 232 imposes a 25% tariff on certain advanced computing chips and articles containing them, with technical thresholds; uses such as US data centers are exempt ([CBP guidance](https://content.govdelivery.com/accounts/USDHSCBP/bulletins/4047318)) | Production, revenue and funding cross borders; build a tariff/FX matrix by place of production and sale | In 2026 phones, tablets, watches and bands, and smart glasses get a subsidy of 15% of the price ([Beijing Daily](https://xinwen.bjd.com.cn/content/s6953a998e4b0687a288f0bab.html)); reports say phones, refrigerators and TVs are no longer included in 2027 ([Sina Tech](https://finance.sina.com.cn/tech/roll/2026-12-30/doc-inkfwqek9382519.shtml), [text of the notice](https://www.h2o-china.com/news/366168.html)); check local subsidies separately |
| Value-chain position | Mainly brands, systems and cloud customers; strong customer bargaining power | Brands, ODMs and parts makers coexist; related-party purchases and parent-subsidiary transactions must be split out | High share of components, ODM and contract manufacturing; customer wins and annual price-downs decide profit |
| Valuation reference | Group by product cycle and service share | Discounts for liquidity, distributability of net cash and customer concentration | Shenwan industry percentiles are only a reference; a theme premium must be verified with orders and gross profit dollars; conclude separately for A and H shares |

When subsidies end, compare "average volume before the policy — excess volume during the subsidy — gap after it ends"; volume in 2026 cannot be used directly as the steady-state base.

## 7. Focus in earnings mode

After results you must build four bridges: a **revenue bridge** (units/ASP/mix/channel), a **unit gross profit bridge** (price/BOM/tariffs/warranty), an **inventory and commitment bridge** and a **cash conversion bridge**.

| Module | Must-ask questions |
|---|---|
| Surprise | Which of revenue, gross profit dollars, operating profit and cash flow beat expectations? Was it only higher component prices? |
| Volume/price | How much did shipments, ASP, mix and FX each contribute? |
| Channel | How large is the gap between sell-in and sell-through? At what percentile are weeks of channel inventory? |
| AI systems | Does revenue come from shipment or acceptance? Any delay across quarters? Did rack configuration change? |
| Gross margin | Does dilution come from pass-through, competition, ramp yield or tariffs? What happened to unit gross profit dollars? |
| Inventory | Is the increase in raw materials, WIP, in transit or finished goods? What share was delivered after period-end? |
| Commitments | Are non-cancellable purchases growing faster than executable orders? How did supplier prepayments change? |
| Concentration | Whose demand is behind a new 10% customer? How large is the effect if a single customer delays? |
| Cash | Do receivable transfers and supplier finance flatter operating cash flow? |
| Services | Which of active installed base, attach, ARPU and retention drove growth? |
| Guidance | What does guidance assume for supply, subsidies, tariffs and new product timing? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade new products, AI deliveries, gross margin, inventory or policy? |

Remove market and peer performance from the price reaction after results: if the company rises 9% while the hardware index rises 4% the same day, the company-specific reaction is about +5%.

## 8. Moat and competitive judgment

Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Ecosystem lock-in | Growing active installed base, cross-device use and high paid retention | Users buy only for subsidies or low prices |
| Brand pricing | Long-term premium at the same configuration with stable share | Needs constant promotion to hold volume |
| System engineering | Measurable advantage in power, cooling, reliability and deployment time | Uses a reference design that rivals copy quickly |
| Supply chain priority | Qualified on several platforms, stable allocation and good return on capital | Relies only on one supplier's allocation in a shortage |
| Scale and turnover | Low cost per unit; inventory turnover and ROIC consistently lead | Scale is piled up from low-margin orders |
| Customer integration | Joint design, software management and certification make switching expensive | Customers multi-source and rebid every generation |
| Channel and after-sales | Coverage, repair speed and resale value form an advantage | High rebates hold the channel; after-sales costs rise |
| Software/services | Renewed independently with a verifiable margin | Bundled in the first year; renewal undisclosed |

A qualitative moat must be cross-checked with financial evidence: if "AI system leadership" is claimed while gross profit dollars, ROIC and share have not improved, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- Sell-in grows while activations, sell-through or end share fall.
- Finished goods inventory keeps growing faster than revenue while the company loosens payment terms or rebates.
- Inventory and purchase commitments far exceed executable orders, with weak cancellation protection.
- AI revenue grows fast but gross profit dollars stall and operating cash flow stays negative.
- Customers delay acceptance, receivable aging lengthens or later collections are weak.
- Key customers, suppliers or related parties act as buyer, contract manufacturer and financier at once.
- Definitions of AI revenue, shipments or active installed base change often.
- The warranty ratio falls while returns, complaints or recalls rise.
- Supplier finance pushes up payables while the net cash story does not disclose it.
- Product launches become more frequent while R&D capitalization and promotion costs rise together.

### Disconfirming-evidence checklist

Every report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Sell-through stays below sell-in for N consecutive quarters, with channel inventory above a set number of weeks.
- Gross profit dollars per device or rack fall by more than a set amount and pass-through cannot explain it.
- Inventory days or the finished goods share exceed a historical percentile.
- Any of the top three customers delays more than a set share of its orders.
- Key component share, certification or allocation is below the model assumption.
- Service attach or paid retention stays below a threshold.

### Common misjudgments

- Treating revenue growth from higher component prices as share gains.
- Treating every gross margin decline as worse competition, or explaining all of it as pass-through, without checking gross profit dollars.
- Treating shipments as end demand, and cumulative sales as the active installed base.
- Treating backlog as locked-in revenue while ignoring cancellation and acceptance terms.
- Applying a long-term P/E to peak shortage profit.
- Treating a customer's total capital expenditure as the company's TAM while ignoring the shares of chips, construction and power.
- Treating low EV/revenue as cheap while ignoring gross presentation and low gross margin.
- Treating consumption pulled forward by subsidies as a permanently shorter replacement cycle.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a hardware report must add the following tables or paragraphs, stating the reason for any that do not apply:

### Shipments-ASP-BOM bridge (required)

| Product | Shipments | ASP | Revenue | BOM/unit cost | Unit gross profit dollars | Gross margin | YoY drivers | Source |
|---|---:|---:|---:|---:|---:|---:|---|---|

### End demand and channel table (required for consumer electronics)

| Product/region | Sell-in | Sell-through/activations | Weeks of channel inventory | Same period in the past | Policy pull-forward/payback | Source |
|---|---:|---:|---:|---:|---|---|

### Inventory and concentration table (required)

| Metric | Latest value | YoY | Historical percentile | Risk threshold | Source |
|---|---:|---:|---:|---:|---|
| Company inventory days / channel inventory | | | | | |
| Finished goods share of inventory | | | | | |
| Share of top five customers | | | | | |
| Share of top five suppliers | | | | | |
| Non-cancellable purchase commitments / cost for the next 12 months | | | | | |
| Cash conversion cycle (adjusted for supplier finance) | | | | | |

### AI system delivery table (required where applicable)

| Platform/customer type | Executable orders | Delivered | Accepted | Component pass-through share | Unit gross profit dollars | Delay risk |
|---|---:|---:|---:|---:|---:|---|

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| End shipment growth and share | | | | |
| ASP / component pass-through rate | | | | |
| Through-cycle unit gross profit | | | | |
| Steady-state inventory days | | | | |
| Service attach and ARPU | | | | |
| Steady-state ROIC | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: shipments, ASP, mix and channel inventory each contributed ... to revenue growth, and BOM/supply chain changes made unit gross profit dollars ...."
- "The shipments, share, steady-state unit gross profit and ROIC implied by the current price are ...; against history and peers this is reasonable/aggressive/conservative; end demand and channel inventory will be verified on ...."
- "If any core metric among sell-through / inventory / customer acceptance / unit gross profit / purchase commitments triggers the following thresholds, I will adjust my long-term assumptions: ...."
