# Healthcare Services/Devices/CRO-CDMO Industry Deep Research Appendix

Applies to hospitals and clinics, healthcare service platforms, medical devices, in vitro diagnostics (IVD), CRO and CMO/CDMO. For development and commercialization of drug assets use `industries/pharma.en.md`; for health insurance and businesses that bear claims risk use `industries/insurance.en.md`. Split mixed companies by segment, and apply only the matching driver model to each segment.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. Healthcare services and devices value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- **First map the relationship between payer, user and decision maker**. Patient need does not mean someone pays, approval does not mean hospital entry, and hospital entry does not mean continued use.
- **Split by sub-industry first, then choose KPIs**:
  - **Hospitals/clinics**: same-facility volume, net revenue per case, payer mix, labor cost, bed and physician capacity.
  - **Devices (equipment + consumables)**: installed base, use per system, consumable ASP, procedure penetration, hospital capital budgets.
  - **Implants/high-value consumables**: procedure volume, share, volume-based procurement price, channel inventory and service fees.
  - **IVD**: test volume, menu, output per installed system, reagent price and laboratory consolidation.
  - **CRO**: net orders, cancellation rate, backlog conversion, productivity per head and pass-through costs.
  - **CDMO**: molecule stage, capacity utilization, commercial orders, quality audits and customer concentration.
- **Reimbursement price is an exogenous variable**. Build price scenarios from payment policy; do not extrapolate past price increases directly.
- **Capacity has ramp-up and regulatory constraints**. For new hospitals, plants and equipment, depreciation and staff arrive first and revenue later.
- **Quality and compliance can take revenue to zero**. Recalls, import bans, warning letters, payer audits and license penalties must enter the event scenarios.
- When M&A is frequent, organic growth, acquired growth, synergies and amortization of intangibles must be listed separately.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory databases**: FDA 510(k)/PMA, recalls, MAUDE, 483s and warning letters; NMPA registration and unannounced inspections; EMA/national notified bodies. MAUDE reports alone cannot prove causation or incidence.
2. **Original payer texts**: CMS IPPS, OPPS/ASC and the physician fee schedule; DRG/DIP, volume-based procurement and price governance documents of China's national and provincial healthcare security administrations; Hong Kong Hospital Authority procurement and public-private partnership materials.
3. **Company filings and operating supplements**: same-facility volume, payer mix, installed base, orders, backlog, customer and supplier concentration, quality events.
4. **Procurement and clinical evidence**: tender award results, hospital procurement notices, peer-reviewed studies, registries and guidelines.
5. **Upstream/downstream cross-checks**: device makers' procedure volume and hospital volume, biotech funding and CRO orders, pharma pipelines and CDMO capacity. Channel checks are only an aid.

### Fairness mechanism

- **Unify the comparable basis**: same-facility scope, working days, flu/pandemic base, case complexity, payer mix, FX and M&A.
- **Use net prices**: for hospitals use revenue after contractual discounts and implicit price concessions; for devices use the net ex-factory price, not the end-tender price.
- **State the approval level accurately**: 510(k) substantial equivalence, PMA approval, breakthrough designation and China class II/III registration certificates are not the same level of evidence.
- **Layer the orders**: separate signed contracts, the cancellable part, minimum purchase commitments and letters of intent; list pass-through costs on their own.
- **Write counter-evidence first**: for example, "domestic substitution is accelerating" must be tied to procedure share, awarded volume and physician use, not only to a count of registration certificates.
- **Avoid survivorship bias**: the peer set must include companies hit by procurement price cuts, recalls, idle capacity and payer losses.

## 3. Healthcare services and devices value-driver tree

```text
hospital revenue = equivalent admissions/outpatient volume × case complexity × net revenue per case × collectability
hospital profit = revenue − labor − consumables and drugs − physician fees − facility costs
device revenue = new installations × equipment ASP + active installed base × use per system × net consumable price
implant consumables = indicated population × procedure penetration × share × units per case × net price
CRO revenue = opening backlog × current conversion rate + current conversion of new orders (list service fees and pass-through costs separately)
CDMO revenue = effective capacity × utilization × price per batch/unit × pass rate

Enterprise value =
  sustainable volume growth × net price × capacity efficiency
  × normalized margin and return on invested capital
  − reimbursement/procurement price cuts − quality and litigation losses
  − new capacity ramp, M&A integration and minority interests
```

The report answers at least:

- Does growth come from patient/procedure volume, penetration, share, net price, case mix or M&A?
- Who is the payer? On what date is the next price or contract reset?
- After capacity utilization rises, is the incremental profit shared by the company, physicians, payers or employees?
- Does the installed base bring lasting consumables? Does revenue per system fall as new models are added?
- How much backlog can be executed within 12 months, how much can be cancelled, and how much is only pass-through cost?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Applies to | Common traps |
|---|---|---|---|
| Same-facility equivalent admissions | Admissions adjusted by the outpatient revenue ratio | Hospitals | Affected by relative price increases; not real visits |
| Net revenue per case | Net patient revenue / equivalent volume | Hospitals | Raised by supplemental payments and case complexity |
| Payer mix | Revenue share of commercial, government and self-pay | Hospitals, labs | A small drop in commercial share can amplify the profit effect |
| Bed/physician utilization | Actual workload / available capacity | Hospitals, clinics | With empty beds but too few nurses, nominal capacity means nothing |
| Revenue per bed | Revenue / open beds | Hospitals | Diluted early in an expansion; use open rather than licensed beds |
| Pay and contract nursing share | Labor cost / net revenue | Hospitals | Contract physician fees may sit in other expenses |
| Initial denial rate / collection days | Share of denied claims / DSO | Hospitals, labs | Initial denials differ from final write-offs |
| Procedure volume | Number of procedures using the product | Devices | Channel inventory sits between product revenue and procedures |
| Installed base and use per system | Active systems / annual procedures or tests per system | Equipment, IVD | Free placement inflates the quality of the installed base |
| Consumable pull-through | Consumable revenue / active installed base | Equipment, IVD | New installations dilute it temporarily during ramp-up |
| Awarded volume and net price in procurement | Agreed volume × ex-factory price | High-value consumables, IVD | **The cut in the award price is not the cut in the ex-factory price** |
| Months of channel inventory | Distributor inventory / average monthly end use | Devices | Returns, exchanges and price compensation around procurement switches |
| Net orders / book-to-bill | New orders − cancellations; net orders / revenue | CRO, equipment | Whether pass-through costs are included and the window differ |
| Backlog conversion rate | Amount executable in the next 12 months / backlog | CRO, CDMO | Long projects make backlog look safe |
| Cancellation rate | Cancelled amount / opening backlog or new orders | CRO, CDMO | Delays are not always counted as cancellations |
| Capacity utilization | Effective output / qualified available capacity | CDMO, devices | Definitions of validation batches, changeovers and idle lines differ |
| Project stage distribution | Number of molecules and revenue from preclinical to commercial | CDMO | Project count growth is not commercial revenue |
| Customer concentration | Share of the top five customers/single molecule | CRO, CDMO | A list of big customers hides single-molecule risk |
| Quality events | Recall class, 483s, warning letters, time to close | All | Read the count with severity and revenue share |
| Organic growth | Excluding M&A, FX and working days | All | Newly opened and acquired hospitals should not all count as same-facility |

The 8 metrics that must be disclosed first: same-facility volume or procedure volume, net price and reimbursement, payer/customer mix, capacity utilization, unit economics, net orders and backlog conversion (where applicable), quality events, organic growth.

## 5. Financial model structure

### Revenue model

1. **Hospitals/clinics**: three cohorts of mature, new and acquired; `equivalent volume × case mix × net price by payer`, capped by the tightest constraint among physicians, nurses, beds and operating rooms.
2. **Equipment + consumables**: opening active installed base + new − retired = closing; build usage curves by installation year, with equipment, consumables and maintenance separate.
3. **Procured consumables**: end procedure volume × awarded share × net ex-factory price; list separately destocking before the switch, price compensation, the execution period and the renewal period.
4. **CRO**: opening backlog + new orders − cancellations ± FX/scope changes − recognized revenue = closing backlog; two lines for service fees and pass-through costs.
5. **CDMO**: list available capacity, validation time, utilization, batches and pass rate by plant/line; separate clinical and commercial projects.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history, judging the trend only after removing abnormal public health demand; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years, stating item by item payment policy, procurement renewals, capacity additions and expiry of major contracts.
- List volume, price, mix and M&A separately; when they cannot be split, write "split not obtained" and lower confidence.
- For CRO/CDMO, give separate scenarios for the customer funding environment, cancellation rate and loss of a single molecule.

### Cost, capacity and capital model

- **Labor**: list wage rates, hourly productivity, outsourcing share and physician fees separately; wage increases cannot all be assumed to be passed on.
- **Ramp-up**: model new hospitals/plants by pre-opening costs, breakeven utilization, maturity period and cumulative cash investment.
- **Device gross margin**: split equipment, consumables, maintenance, product mix and procurement; high-margin consumables must deduct depreciation of placed equipment.
- **Quality cost**: separate recalls, retesting, shutdowns, customer audits and litigation reserves.
- **Capital bridge**: list maintenance and expansion capex, leases, minority distributions and M&A earn-outs separately. If hospital EBITDA includes facilities that are not wholly owned, the value or cash flow belonging to minority shareholders should be deducted as well.

**Example (for calibration)**: in 2025 HCA's same-facility equivalent admissions grew 2.4%, revenue per equivalent admission grew 4.1%, and distributions to minority shareholders were USD 827 million ([company results release](https://investor.hcahealthcare.com/news/news-details/2026/HCA-Healthcare-Reports-Fourth-Quarter-2025-Results-and-Provides-2026-Guidance/default.aspx)); disclosed revenue related to Medicaid supplemental and state directed payments was about USD 6.2 billion, against total revenue of USD 75.6 billion ([10-K](https://fortune.com/company-assets/1660/quartr/annual-report-10-k-a2d8c-2026-02-10-09-08-29.pdf)). So how much of the price increase came from supplemental payments must be listed separately.

At the end of 2024 IQVIA's R&D solutions backlog was USD 31.1 billion, and it **includes reimbursed expenses**; the company expected about USD 7.9 billion of it to convert in the next 12 months ([results release](https://www.iqvia.com/newsroom/2025/02/iqvia-reports-fourth-quarter-and-full-year-2024-results)), or about 25%. The whole backlog cannot be treated as near-term revenue.

### Accounting traps

- **Implicit price concessions**: US hospitals usually deduct the self-pay amount they do not expect to collect directly from revenue, rather than booking bad debt expense; unify the ASC 606 basis before comparing revenue growth and bad debt rates.
- **Timing of supplemental payments**: revenue for several periods may be recognized once a state program is approved. Remove amounts for earlier periods from the current run rate.
- **CRO pass-through costs**: reimbursable expenses such as investigator payments can enter both revenue and cost, changing growth, margin and backlog while contributing almost no profit. Calculate margin on service fee revenue.
- **Progress of performance**: when long studies recognize revenue by the input method, an upward revision of budgeted total cost triggers a cumulative adjustment; check contract assets, unbilled receivables and expected loss contracts.
- **Placed equipment**: bundles of equipment and reagents may contain an operating lease, finance lease or sale; peers treat revenue, depreciation and capex differently.
- **Channel price compensation and returns**: when procurement cuts prices, compensation for distributor inventory should be deducted from revenue; under-provisioning overstates profit before execution.
- **Capitalized R&D**: IFRS/Chinese standards capitalize development spending once conditions are met, while under US GAAP most internal R&D is expensed. Restate to cash R&D spending for comparison.
- **Leases**: IFRS 16 splits lessee cost into depreciation and interest, while a US GAAP operating lease is usually a single straight-line rent ([KPMG](https://kpmg.com/us/en/articles/2022/lease-accounting-ifrs-standards-us-gaap.html)). For hospital comparisons use EBITDAR, or EBITDA and net debt on a unified lease basis.
- **Goodwill and customer relationships**: for serial acquirers give ROIC with amortization, without amortization and on a cash basis; do not look only at adjusted EPS.

### Limits on steady-state assumptions

- When reimbursement is cut, wages rise and utilization does not improve, you cannot also assume margin expansion.
- Volume growth after procurement must be capped by procedure penetration and hospital execution; do not let "volume for price" automatically offset the price cut.
- CRO backlog conversion must be constrained by study sites, patient enrollment and customer funding.
- Peak CDMO utilization cannot be used directly as the steady state; leave room for validation, maintenance, changeovers and customer cancellations.

## 6. Valuation methods

### Mandatory

1. **DCF by business**: for mature services use same-facility volume, net price and labor; for devices installed-base cohorts; for CRO backlog conversion; for CDMO capacity and project stage.
2. **Reverse valuation**: solve back from the current price for implied volume growth, net price, utilization, steady-state margin and ROIC.
3. **Normalized EV/EBITDA or P/E**: exclude one-off supplemental payments, pandemic demand and capacity ramp; unify leases, minority interests and capitalized R&D.
4. **Policy and event scenarios**: handle reimbursement, procurement, quality shutdowns, customer loss and geopolitical restrictions with scenario probabilities.

### Optional

- **SOTP**: list hospitals, equipment, diagnostics, CRO and CDMO separately, deducting head office costs and cross-holdings.
- **rNPV**: only for devices not yet commercialized or major new indications; the probability of success must be explained from the device evidence path and cannot copy drug stage probabilities.
- **Value per bed/per hospital**: only as a transaction cross-check, adjusted for bed type, property ownership, payer and maturity.
- **Capacity replacement cost**: can set a reference floor for a CDMO at the cycle bottom, but idle or unqualified capacity cannot be priced at book value.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Sub-industry: services, equipment, implant consumables, IVD, CRO and CDMO cannot be mixed.
- Payer and region: exposure to commercial, government, self-pay and volume-based procurement.
- Recurrence: share of consumables/services, contract length and cancellation terms.
- Maturity: same-facility, ramping and M&A shares, and capacity utilization.
- Capital intensity: leases, property, placed equipment and construction in progress.

Exclusions must be explained: if a company's main value comes from unapproved drugs or medical insurance, move it to the matching appendix.

### US / Hong Kong / A-share differences

The following policies were verified on 2027-01-01; recheck for updates when using them.

| Dimension | US | Hong Kong | A-share |
|---|---|---|---|
| Payment and price | FY2027 inpatient (IPPS) rates rise 2.3% ([CMS](https://www.cms.gov/newsroom/fact-sheets/fy-2027-hospital-inpatient-prospective-payment-system-long-term-care-hospital-prospective-payment)); CY2027 outpatient (OPPS) and ASC rates both rise 2.3%, and items continue to be removed from the inpatient-only list ([CMS](https://www.cms.gov/newsroom/fact-sheets/calendar-year-2027-hospital-outpatient-prospective-payment-system-opps-ambulatory-surgical-center-0)) | Most Chinese healthcare companies' revenue is still affected by mainland reimbursement and procurement; for local private care look at self-pay, insurance and physician networks | The DRG/DIP 3.0 grouping plan was released in September 2026, raising DRG subgroups from 634 to 825 ([Xinhua](https://www.news.cn/health/20260903/ea7b6d9ba3d749f48b8fb45003949e1f/c.html)); execution dates and rates depend on the pooling area |
| Policy tail | Existing state directed payments are cut by 10 percentage points a year from 2028 until they reach the cap, and the provider tax safe harbor in expansion states falls each year from 2028-10-01 ([AMA summary](https://www.ama-assn.org/system/files/medicaid-financing-changes-summary.pdf)) | Also check mainland policy, FX, cross-border data and restrictions on overseas customers | The first round of coronary stents cut the average price from about CNY 13,000 to about CNY 700 ([Xinhua](https://www.xinhuanet.com/politics/2020-11/07/c_1126710481.htm)); the sixth batch of high-value consumables introduced an anchor price to curb low-price competition ([Xinhua](https://www.news.cn/fortune/20260115/c21d1a980a4b490caf5b68e36f2f704d/c.html)). The first-round cut must not be applied to every category |
| Regulatory quality | The FDA's new quality system rule took effect on 2026-02-02, incorporating ISO 13485:2016; management review, internal audit and supplier audit reports are no longer exempt from inspection ([FDA](https://www.fda.gov/medical-devices/quality-management-system-regulation-qmsr/quality-management-system-regulation-frequently-asked-questions)) | Look at regulation where the product is actually sold; a Hong Kong listing does not change registration requirements | NMPA registration, unannounced inspections, the healthcare anti-corruption campaign and insurance fund oversight together affect revenue |
| Listing and disclosure | Same-facility volume, payer mix and backlog are disclosed in more detail, but the company decides the definitions | Chapter 18A allows pre-profit biotech companies to list, with a market value threshold of HKD 1.5 billion ([BDO](https://www.bdo.com.hk/getmedia/22731071-ac2e-44db-bcfe-5618d000c6ed/(Eng)HK-listing-regime-chart_Jan26.pdf)); a core device must be class II or above and have completed at least one human clinical trial ([HKEX guidance archive](https://www.hkex.com.hk/-/media/HKEX-Market/Listing/Rules-and-Guidance/Archive/Guidance-Letters/GL92_18.pdf)) | Look at production and sales volume, capitalized R&D, the distributor model, receivables and contract liabilities; quarterly revenue is affected by procurement switches and tender timing |
| Valuation reference | For services look at normalized EV/EBITDA and free cash flow; for devices the quality of organic growth | For pre-profit companies look at cash runway, lock-up expiry and funding dilution; revenue multiples alone are not enough | Split profit before and after procurement, and read profit excluding non-recurring items together with goodwill impairment; conclude separately for A and H shares |

**BIOSECURE scenario**: the act became law on 2025-12-18, but the ban needs a list and procurement rules to take effect; in August 2026 a court suspended the effect of WuXi AppTec's 1260H designation, and the order does not bind OMB's separate designation path ([Greenberg Traurig](https://www.gtlaw.com/en/insights/2026/9/biosecure-act-update-court-enjoins-wuxi-apptecs-1260h-designation-but-strategic-and-compliance-clocks-keep-running)). As of 2026-12-20, trade media said OMB's first list had still not been published ([CleanRoom Insight](https://cleanroom-insight.com/en/articles/us-biosecure-bcc-list-delay-2026-12)). For affected CRO/CDMO you must recheck the list and separate two effects: "statutory ban" and "customers moving orders early".

## 7. Focus in earnings mode

After results you must build a **volume/price bridge**, **profit bridge** and **cash bridge**; add a **backlog bridge** for CRO/CDMO and an **installed-base cohort bridge** for devices.

| Module | Must-ask questions |
|---|---|
| Surprise | How far do organic revenue, profit and cash flow differ from consensus? How much came from supplemental payments or M&A? |
| Volume | Is growth in same-facility, procedure, test or batch volume adjusted for working days and weather? |
| Price | Does it come from contract increases, reimbursement, case mix or payments for earlier periods? |
| Payers | How did commercial, government and self-pay mix change? Did denials and collections worsen? |
| Labor | Are wage rates, outsourcing, turnover and physician fees slowing? |
| Capacity | Is utilization of new hospitals/plants on target by cohort? |
| Devices | Are new installations, use per system, consumable prices and channel inventory consistent? |
| Orders | How much are net new orders, cancellations, delays and pass-through costs? |
| Customers | Are biotech funding and big pharma budgets reflected in order conversion? |
| Quality | How much revenue do new recalls, 483s, warning letters and remediation deadlines affect? |
| Cash | Do contract assets, receivables, capital expenditure and minority distributions diverge from profit? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade reimbursement, procedure volume, procurement, orders or regulation? |

Remove market and peer performance from the price reaction after results: if the company rises 8% while the healthcare services or device index rises 3% the same day, the company-specific reaction is about +5%.

## 8. Moat and competitive judgment

Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Regional density | Hospital network, physicians and referrals form local scale; net price is stable after negotiation | Share is bought by paying up for physicians; payers can go around it |
| Clinical evidence | Hard endpoints, long follow-up and guidelines support continued use | Only surrogate endpoints or a short learning curve |
| Workflow integration | Training, data and equipment compatibility make switching costly | Several platforms used in parallel; consumables interchangeable |
| Installed-base and consumable loop | Active installed base, use per system and repurchase grow together | Free placement; revenue per system falling |
| Cost position | Still has reasonable cash profit and stable supply after procurement | Wins with ultra-low prices; quality or supply suffers |
| Quality system | Good inspection record across several plants; quick remediation | High single-plant exposure; similar defects recur |
| Project stickiness | Molecules stay from early stage to commercial; high customer renewal | Customers dual-source; low transfer cost |
| Scarce capacity | Qualified capacity is short and contracts have minimum purchases | The industry expands at the same time; orders can be cancelled at no cost |

A qualitative moat must be cross-checked with financial evidence: if "strong physician stickiness" is claimed while use per system, share or net price is falling, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- Revenue growth comes from price increases or supplemental payments while patient/procedure volume falls.
- Receivables and contract assets grow faster than revenue, and collection days keep rising.
- The installed base hits a new high but consumable pull-through, test volume or active systems fall.
- Heavy channel stocking before procurement, then a surge of returns and price compensation after execution.
- Backlog growth comes from pass-through costs, FX or multi-year letters of intent.
- The cancellation rate is low but delays rise clearly, and the company does not disclose the executable part.
- New capacity keeps expanding while utilization is too low, with depreciation about to hit the income statement.
- Similar quality defects recur and remediation deadlines slip.
- Related distributors, physician shareholdings or abnormal promotion costs cannot be explained.
- Continuous M&A while organic growth, cash ROIC and the goodwill safety margin decline.

### Disconfirming-evidence checklist

Every report lists at least 3 evidence thresholds that could overturn the main conclusion:

- Same-facility or procedure volume growth stays below a set rate for N consecutive quarters.
- Reimbursement/procurement affects net price by more than a set percentage.
- The labor cost ratio rises by more than a set number of bp and contract price increases cannot cover it.
- Use per system or consumable pull-through falls below a set level.
- Net book-to-bill is below 1, the cancellation rate is above a threshold or the 12-month conversion rate falls.
- Utilization does not reach breakeven by a set date.
- A key plant or product is shut down, recalled or loses access.

### Common misjudgments

- Treating the pandemic, release of delayed procedures or restocking as long-term growth.
- Treating registration approval as reimbursement, hospital entry and physician adoption.
- Treating the procurement award price as the company's ex-factory price, or assuming volume must make up for the price cut.
- Treating total backlog as revenue for the next 12 months.
- Treating nominal beds or reactor volume as effective capacity.
- Treating equipment placement revenue as a high-quality installed base.
- Using adjusted EBITDA while ignoring leases, minority interests and capex on placed equipment.
- Writing list risk simply as orders going to zero at once, or giving it zero probability because it is not yet in force.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a healthcare services/devices/CRO-CDMO report must add the following tables or paragraphs, stating the reason for any that do not apply:

### Volume, price and utilization table (required)

| Business | Patient/procedure/batch volume | YoY | Net price | Utilization | Unit gross profit | Reimbursement/payer change | Source and definition |
|---|---:|---:|---:|---:|---:|---|---|

### Payer and policy table (required)

| Payer/category | Revenue share | Current price or contract | Next reset date | Bear/Base/Bull effect | Source |
|---|---:|---|---|---|---|

### Installed-base cohort table (required for equipment and IVD)

| Installation year | Opening active | New/retired | Use per system | Consumable revenue/system | Retention | Source |
|---|---:|---:|---:|---:|---:|---|

### Order and backlog quality table (required for CRO/CDMO)

| Metric | Service fee basis | Basis including pass-through | YoY | Notes |
|---|---:|---:|---:|---|
| Opening backlog | | | | |
| New / cancelled / delayed | | | | |
| Net book-to-bill | | | | |
| Closing backlog | | | | |
| Convertible in the next 12 months | | | | |
| Share of largest customer/molecule | | | | |

### Quality and capacity table

| Plant/hospital/line | Effective capacity | Current utilization | Breakeven | Quality events | Remediation/validation date |
|---|---:|---:|---:|---|---|

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| Organic volume growth | | | | |
| Net price/reimbursement | | | | |
| Steady-state utilization | | | | |
| Labor or unit cost | | | | |
| Backlog conversion/output per system | | | | |
| Steady-state margin and ROIC | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: real end volume, net price/reimbursement, mix and utilization each contributed ... to growth, of which the most sustainable is ...."
- "The volume growth, net price and steady-state margin implied by the current price are ...; against history and payment policy this is reasonable/aggressive/conservative; the earliest validation date is ...."
- "If any metric among volume / utilization / order conversion / reimbursement / quality triggers the following thresholds, I will adjust my long-term assumptions: ...."
