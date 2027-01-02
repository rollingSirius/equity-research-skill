# SaaS Industry Deep Research Appendix

Scope: subscription software, cloud-native applications, platform B2B software, vertical SaaS, consumer subscription software, and mixed software companies whose core is subscription revenue. If the company also has hardware, services, advertising, transaction commissions or cloud infrastructure, first split revenue and gross profit, then apply this appendix only to the subscription/software part.

## Contents

1. Principles of use
2. Sources and fairness mechanism
3. SaaS value-driver tree
4. Core KPI dictionary
5. Financial model structure
6. Valuation methods
7. Focus in earnings mode
8. Moat and competitive judgment
9. Red flags, disconfirming evidence and common misjudgments
10. Report output requirements

## 1. Principles of use

- First determine whether the company is really SaaS: revenue must come mainly from renewable subscriptions, usage subscriptions or long-term software contracts. One-off licenses, consulting implementation and hardware bundles cannot take SaaS multiples directly.
- Do not look only at revenue growth. The core of SaaS research is "growth quality": retention, expansion, acquisition efficiency, gross margin, cash flow, SBC dilution and competitive intensity together determine value.
- Distinguish enterprise, SMB, developer tools, vertical SaaS, consumer subscription and platform SaaS. Churn, sales cycle, gross margin, S&M efficiency and valuation centers differ by customer group.
- Every company-defined KPI must go back to the definition in the original disclosure; forcing a comparison across companies with different definitions is not allowed.
- Split reported growth into the contributions of organic growth, M&A, FX, price, seat expansion, usage expansion and churn.
- For highly valued SaaS, the valuation chapter preferably uses reverse DCF to show the ARR, FCF margin, Rule of 40 and terminal market share implied by the current price.

## 2. Sources and fairness mechanism

### Source priority

1. **Regulatory filings**: 10-K/10-Q/20-F/S-1/F-1/annual reports. Used to confirm revenue recognition, RPO, deferred revenue, customer concentration, risk factors, SBC, M&A and segment definitions.
2. **Company earnings materials**: earnings release, shareholder letter, investor presentation, supplemental metrics. Used for ARR, NRR, RPO, customer count, ACV, guidance and management definitions.
3. **Call transcripts**: used to track changes in management's wording on demand, pipeline, seat expansion, AI monetization, pricing, churn and macro headwind.
4. **Peer disclosure**: used to build the peer set and reasonable KPI ranges. Prefer companies with the same customer group, sales model, product category and growth stage.
5. **Third-party and sell-side research**: supplementary opinion only; it must not replace primary disclosure. State the date and definition when citing it.

### Fairness mechanism

- **Definition first**: write the company's definition when each KPI first appears. If the company has not disclosed one, write "company definition not obtained"; do not substitute the industry's customary definition for fact.
- **Align definitions before comparing peers**: before comparing NRR, ARR, RPO, billings or FCF margin, explain the differences in definition and what is not comparable.
- **Growth alongside quality**: any conclusion of "high growth" must also give the quality constraints from retention, acquisition efficiency, gross margin, FCF or SBC dilution.
- **Write counter-evidence first**: every bullish claim must give evidence that could overturn it. For example, "AI drives expansion" must be tied to AI attach rate, ARPU, gross retention or usage growth, not only to management's description.
- **Avoid survivorship bias**: include high-quality, high-growth, mature and pressured companies among the comparables; do not choose only peers with high multiples.
- **Separate cycle from structure**: budget freezes, longer sales cycles and seat contraction may be the macro cycle or falling product competitiveness. They must be judged with evidence from renewals, expansion, pipeline conversion and customer cohorts.

## 3. SaaS value-driver tree

The intrinsic value of SaaS can be split into:

```text
Enterprise value =
  serviceable market size
  × share obtainable over the long run
  × pricing power / ARPU
  × retention and expansion quality
  × steady-state gross margin
  × steady-state sales and marketing efficiency
  × R&D and administrative expense leverage
  × after-tax FCF conversion
  ÷ risk-adjusted discount rate
  − dilution and capital-allocation losses
```

The report answers at least:

- Does growth come from new customers, expansion of existing customers, price, usage, module attach or M&A?
- Does growth need continued high S&M spending to last?
- Is customer retention enough to prove the product is a workflow system of record rather than a replaceable tool?
- Are gross margin and FCF margin already close to those of mature software companies, or still held down by infrastructure, support, services or AI inference costs?
- Do SBC and share dilution swallow the value of free cash flow?

## 4. Core KPI dictionary

| KPI | Calculation/definition | Research use | Common traps |
|---|---|---|---|
| ARR | Annualized recurring revenue; the company's definition prevails | Baseline for subscription revenue and leading indicator of forward revenue | Some companies use ending ARR, others run-rate revenue; acquired ARR must be removed |
| Revenue growth | reported / organic / constant currency | Top-line growth rate | Distorted by M&A, FX, price and one-off migration revenue |
| NRR / DBNRR | Revenue retention and expansion at period end of the customer group at period start | Expansion of existing customers and product stickiness | Check whether the definition includes churn, downgrades, price, acquired customers and expansion of very large customers |
| Gross retention | Revenue retention excluding expansion | How irreplaceable the product is | When only NRR is disclosed and not gross retention, upsell may be hiding churn |
| Churn | Rate of customer or revenue loss | Demand resilience and competitive pressure | Logo churn and revenue churn mean different things |
| RPO / cRPO | Remaining performance obligations and the part recognizable within 12 months | Signed contracts and revenue visibility | Distorted by large multi-year deals, contract term changes and consumption contracts |
| Billings | revenue + deferred revenue change | Order/collection trend | Affected by annual/monthly payment changes, contract terms and prepayments |
| Customer count | Number of paying customers, often by ACV tier | Customer acquisition and upside | Growth in low-value customers is not high-quality ARR |
| ACV / ARPA | Annual contract value / revenue per account | Customer quality and upside | A shift in mix to enterprise customers raises it but lowers customer growth |
| Net new ARR | Newly added ARR | Growth momentum | Strongly seasonal; look at 4Q rolling |
| CAC payback | Months to recover acquisition cost | S&M efficiency | Gross margin-adjusted ARR is more conservative |
| Magic number | Net new ARR × 4 × gross margin / prior-quarter S&M | Sales efficiency | Sensitive to seasonality, large enterprise deals and price changes |
| Rule of 40 | Revenue growth rate + FCF margin or operating margin | Balance of growth and profit | The definition must be consistent; do not mix non-GAAP operating margin and unlevered FCF |
| Gross margin | gross profit / revenue | Software economics | Lowered by professional services, hosting and AI inference cost |
| S&M / Revenue | Sales and marketing expense ratio | Intensity of growth investment | A high ratio in a high-growth stage is not necessarily bad; read it with new ARR |
| R&D / Revenue | R&D expense ratio | Product reinvestment | List capitalized software, SBC and platform migration separately |
| SBC / Revenue | Stock compensation / revenue | Shareholder dilution | Non-GAAP profit often excludes SBC, but valuation cannot ignore it |
| FCF margin | FCF / revenue | Cash generation | Disturbed by annual prepayments, layoffs, capex, leases and collection cycles |

The 8 metrics that must be disclosed first: ARR or subscription revenue, revenue growth, NRR or gross retention, RPO/cRPO, gross margin, S&M efficiency, FCF margin, SBC/revenue.

## 5. Financial model structure

### Revenue model

Choose drivers from the highest to the lowest available level of data:

1. `ARR beginning + new ARR + expansion ARR - churned ARR = ARR ending`
2. `number of customers × ARPA`
3. `number of seats × price per seat × attach rate`
4. `usage volume × price per unit`
5. When disclosure is insufficient, forecast subscription revenue and service revenue separately; forecasting only a total revenue CAGR is not allowed.

Minimum forecast requirements:

- At least 3 years and 8 quarters of history; this also applies to first coverage in earnings mode.
- Explicit forecast for the next 5 years, with revenue growth fading year by year toward a mature level.
- List subscription revenue, professional services/implementation revenue, and hardware or other non-subscription revenue separately.
- List organic growth and the effect of M&A separately; if they cannot be split, write "split not obtained" and lower confidence in the conclusion.

### Cost and margin model

- Gross margin: separate subscription and services gross margin. If AI inference, cloud hosting, payment channel or third-party data costs are significant, discuss the steady-state pressure separately.
- S&M: drive it by sales efficiency; do not lower it mechanically as a share of revenue. Enterprise SaaS must consider the sales cycle and quota capacity.
- R&D: a high-growth company cannot be assumed to reach mature margins too early. During platform rebuilds or AI product investment, R&D leverage should be released more slowly.
- G&A: can fall with scale, but public-company compliance, M&A integration and internationalization set a floor.
- SBC: enters both diluted shares and the discussion of true economic cost; Non-GAAP margin cannot replace FCF.
- FCF: explain it from operating cash flow, capex, capitalized software, leases and the change in deferred revenue, not just by pasting a margin. When AI inference, model training, data centers or platform migration raise capex/capitalized software, you must split maintenance capex from growth capex; judge maintenance FCF and the return path of growth investment separately.

### Limits on steady-state assumptions

- Mature high-quality SaaS can have a high gross margin and high FCF margin, but these must be supported by retention, pricing power, low churn and expense leverage.
- If NRR falls, gross retention is low and CAC payback lengthens, you cannot also give high growth, a high steady-state margin and a low discount rate.
- If SBC/revenue stays high and buybacks only offset dilution, lower equity value or add share dilution explicitly.

## 6. Valuation methods

### Mandatory

1. **Reverse DCF**: solve back from the current price for the required steady-state ARR/revenue, FCF margin, years of growth and terminal market share. It answers "what has the market already priced in".
2. **Three-scenario DCF**: bear/base/bull each set revenue growth, FCF margin, dilution rate and terminal value; the probabilities sum to 1, with a stress test on adverse probabilities.
3. **Relative valuation**: EV/Revenue, EV/ARR, EV/FCF or P/FCF. EV/Revenue can be used in the loss-making high-growth stage, but it must be corrected with the Rule of 40 and growth quality.
4. **Growth capex / AI cost bridge**: when AI-related infrastructure, training/inference cost or capitalized software is significant, give the conversion between maintenance FCF, growth investment, the unit inference cost trend and new ARR/usage; a short-term drop in FCF margin alone cannot disprove growth quality.

### Optional

- **SOTP**: use for platform companies, product lines that differ widely, or companies that also have a cloud marketplace, data, advertising, payments or professional services.
- **EPV**: usable for mature profitable SaaS, but unsuitable as the main valuation for early loss-making, high-SBC or high-reinvestment companies. If EPV is used, normalized earnings must deduct real SBC or reflect it through dilution.
- **Unit economics valuation**: when disclosure is sufficient, cross-check the long-term FCF margin with LTV/CAC, gross retention and CAC payback.

### Peer set rules

Choose 5-10 comparable companies and state why each was chosen:

- Product category: CRM, ERP, security, observability, data, collaboration, vertical SaaS and so on.
- Customer group: enterprise, mid-market, SMB, developer, consumer.
- Sales model: sales-led, PLG, channel-led, marketplace-led.
- Growth stage: loss-making high growth, balanced at the Rule of 40, mature cash cow, pressured and in transition.
- Geography and FX: share of revenue from the US, Europe, China and global markets.

Exclusions must be explained: if a company looks like a peer but its business model, gross margin structure, customer group or growth stage clearly differs, it should not be forced into the same multiple table.

## 7. Focus in earnings mode

Earnings mode must answer "what did these results change", not just list beats/misses.

| Module | Must-ask questions |
|---|---|
| Surprise | Where do revenue, ARR, billings, cRPO, operating margin and FCF differ from consensus and company guidance? |
| Growth quality | Did the beat come from new customers, expansion, price, usage, early recognition, M&A or FX? |
| Retention | Did NRR/gross retention/churn improve? If not disclosed, did management's language change? |
| RPO/cRPO | Do new contracts and renewals support revenue for the next 12 months? Are contract term changes distorting it? |
| Sales efficiency | Does S&M spending match net new ARR? Is CAC payback improving, or is growth being sacrificed for profit? |
| Margins | Which of gross margin, S&M, R&D, G&A, SBC and FCF margin drove the change in profit? |
| Guidance | Does guidance for revenue, operating margin, FCF, RPO or ARR change the long-term model? |
| Call | Did the wording on demand, pipeline, budget scrutiny, AI monetization, pricing, seat expansion and churn get stronger or weaker? |
| Valuation bridge | How do the new results change the future revenue path, steady-state FCF margin, dilution rate, WACC or scenario probabilities? |
| Market trading direction | Over the next 1–3 months, is the market more likely to trade AI monetization, usage growth, RPO/cRPO, margin recovery, or FCF/capex pressure? |

Remove market and peer performance from the price reaction after results: if the company rises 8% but the SaaS peer basket rises 5% the same day, the company-specific reaction is about +3%.

## 8. Moat and competitive judgment

A SaaS moat cannot just be "high switching costs". Score at least the following dimensions:

| Dimension | Strong evidence | Weak evidence/counter-evidence |
|---|---|---|
| Workflow depth | Becomes the system for a core business process; stopping it would affect revenue, compliance or production | Only a dashboard, plug-in or replaceable tool |
| Data moat | Customer data, past workflows and model feedback build a cumulative advantage | Data is easy to export and switching to a rival is cheap |
| Ecosystem | API, marketplace, partners and developers form an ecosystem | Ecosystem revenue is weak; integration is only a sales line |
| Multi-product expansion | Attach of several modules raises NRR and ARPA | Relies on a single hit; little evidence of cross-sell |
| Scale efficiency | S&M efficiency improves with scale and gross retention is stable | Growth comes entirely from piling on sales |
| Pricing power | Churn stays low after years of price rises and NRR is stable | Price rises lead to downgrades, seat contraction or logo churn |
| AI defensibility | AI features raise retention, ARPU, efficiency or the data barrier | AI is only feature parity, lowering prices or raising inference cost |

A qualitative moat must be cross-checked with financial evidence: if "a strong moat" is claimed while gross retention is low, NRR is falling, CAC payback is lengthening and SBC is high, the contradiction must be explained.

## 9. Red flags, disconfirming evidence and common misjudgments

### Red flags

- NRR falls for consecutive periods and the company stops disclosing it or changes the definition.
- ARR and revenue growth diverge, and contract terms, M&A or FX cannot explain it.
- RPO grows through longer contract terms while cRPO or billings weaken.
- The share of services revenue rises and subscription gross margin falls, suggesting the business is less software-like than the story.
- S&M efficiency worsens while management still maintains long-term high growth.
- Non-GAAP profit looks good, but SBC/revenue is high and the share count keeps being diluted.
- FCF improvement comes mainly from collection timing, layoffs or delayed capex, not operating leverage.
- "AI products" only lift the story, with no evidence in attach rate, ARPU, retention or gross margin.
- M&A contributes growth, but organic growth is undisclosed or clearly slowing.
- High customer concentration or exposure to government/single-industry budgets, valued on ordinary SaaS multiples.

### Disconfirming-evidence checklist

Every SaaS report lists at least 3 evidence thresholds that could overturn the main conclusion:

- NRR below a threshold or falling for N consecutive quarters.
- cRPO / billings growth drops below revenue growth.
- CAC payback lengthens beyond a reasonable range.
- FCF margin improves but SBC/revenue does not fall.
- AI/new products do not convert into ARPU, attach rate or retention.
- A major peer's price war or product substitution lowers the win rate.

### Common misjudgments

- Reading a low EV/Revenue as cheap while ignoring low retention, low gross margin or poor growth quality.
- Treating the Rule of 40 as a sufficient condition while ignoring whether margins can keep rising after growth slows.
- Treating a high NRR as perpetual expansion while ignoring that early expansion of very large customers cannot last.
- Treating deferred revenue growth as strong demand while ignoring changes in billing terms and prepayments.
- Treating margin gains after layoffs as operating leverage while ignoring underinvestment in product and sales.

## 10. Report output requirements

Translate the table names, fields and required conclusion sentences in this section fully into the report language; do not mix Chinese and English.

In addition to the main template, a SaaS report must add the following tables or paragraphs:

### SaaS KPI table

| Metric | Latest value | YoY/QoQ | 8-quarter trend | Position vs. peers | Source and definition |
|---|---:|---:|---|---|---|
| ARR / subscription revenue | | | | | |
| Revenue growth | | | | | |
| NRR / gross retention | | | | | |
| RPO / cRPO | | | | | |
| Gross margin | | | | | |
| S&M efficiency / CAC payback | | | | | |
| Rule of 40 | | | | | |
| FCF margin | | | | | |
| SBC / revenue | | | | | |

### Valuation assumptions table

| Assumption | Bear | Base | Bull | Basis |
|---|---:|---:|---:|---|
| 5-year revenue CAGR | | | | |
| Steady-state FCF margin | | | | |
| Annual share dilution | | | | |
| Terminal EV/FCF or exit multiple | | | | |
| Scenario probability | | | | |

### Required conclusion sentences

- "My view: what this company's current valuation depends on most is not this quarter's revenue, but whether over the next N years it can sustain growth of about X% and raise FCF margin to Y%."
- "If any core metric among NRR / cRPO / CAC payback / SBC triggers the following thresholds, I will lower my long-term assumptions: ..."
- "The ARR, FCF margin and terminal share implied by the current price are ...; I consider this implied requirement reasonable/aggressive/conservative because ..."
