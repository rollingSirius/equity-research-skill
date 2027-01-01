# NVIDIA (NVDA) Equity Research Report

**Report date: 2026-07-17 | Data cutoff: 2026-07-17 13:16 BST | Exchange: NASDAQ | Reporting currency: USD**
Industry appendix: semiconductors

> This report separates facts from **my view**. Facts are cited with source and timestamp wherever possible. Model-based valuation is scenario analysis, not a deterministic result. This report is for research reference only and does not constitute personalized investment advice.

> **Revision note (2027-01-01):** This sample was rebuilt to the skill's current report rules. The price and the data cutoff are unchanged, and nothing disclosed after the cutoff is used. **The conclusion changed:** the earlier version said "moderately undervalued, staged buying." Under the calibration rule the price falls in the "fairly valued" band, including on the earlier $235-$285 range, and the earnings-quality review caps the action at wait and see.

---

> **Intrinsic value view: Fairly valued, near the bottom of the range** | **1-3 month market trading direction: Range-bound with a slight upward bias** | **Action: Wait and see; existing holders can hold**
> (Label from the calibration rule: fair value range [$230, $280] vs. current price $201.55 | Earnings credibility **C**, from a Beneish M-Score breach | Confidence: Medium-low)
> **One-sentence thesis:** If revenue follows my base case for five years, about 30% a year, the price leaves almost no growth after that. My only difference from the market is how long growth lasts beyond year five, and that cannot be tested soon enough to justify a purchase.
> **Why the three differ:** Value sits modestly above the price, but the market is most likely to trade delivery of the $91B Q2 guide and the Rubin start first. Strong evidence on demand supports a slight upward bias; it does not settle the long-run question.
> **Upside invalidation:** Q2 revenue above $95B with gross margin at or above 75%. **Downside invalidation:** Data Center growth below 30% for two quarters, or gross margin below 70% for two quarters.
> **Biggest risk to this conclusion:** AI infrastructure demand stays supply-constrained through 2028, and waiting costs more than it protects.

## 1. Executive Summary

**Key takeaways:** Exceptional business, demanding price. Probability-weighted value is $232 per share, 15% above the price, but the upside/downside ratio is only 0.7.

NVIDIA has evolved from a GPU chip designer into a data-center-scale AI infrastructure platform. It sells compute capacity through GPUs/CPUs, NVLink, InfiniBand/Ethernet networking, full systems, and the CUDA software stack. The scarce asset is no longer a single chip, but the ability to deliver usable AI compute in large-scale clusters.

| Item | Value | Source / time |
|---|---:|---|
| Current price | **$201.55**, pre-market -2.82% | IBKR, 2026-07-17 13:16 BST |
| Estimated market cap | **$4.88T** | Current price x 24.22B shares; share count from StockAnalysis / S&P Global, 2026-07-15 |
| 52-week range | **$164.04-$236.54** | IBKR, 2026-07-17 |
| YTD return | **+8.08%** | IBKR, 2026-07-17 |
| Current valuation | TTM P/E about **30.6x**; P/S about **19.3x**; EV/EBITDA about **29.2x** | Recalculated from IBKR price and latest TTM data |
| FY2027 consensus P/E | **about 22.4x** | $201.55 / FY2027 consensus EPS $8.98 |
| Morningstar | Fair value **$280**; **4 stars**; **wide moat**; uncertainty "very high" | Morningstar, 2026-05-21 |
| Comprehensive fair value | **$230-$280**, midpoint about **$255** | Weighted across four methods, Section 6 |
| Share of price paid for growth (PVGO) | **71%** | `scripts/dcf.py`, Section 6 |
| Moat | **Wide**; EPV / net assets 7.5x | Sections 3 and 6 |
| Earnings credibility | **C** by rule: M-Score -1.16 is above the -1.78 threshold | Section 5 |
| Top catalyst | Q2 FY2027 earnings, expected 2026-08-26 | Section 8 |
| Top upside invalidation | Q2 revenue above $95B with gross margin at or above 75% | Section 9 |
| Top downside invalidation | Data Center growth below 30% for two consecutive quarters | Section 9 |
| One-line conclusion | **Fairly valued; wait and see, existing holders can hold** | My view |

### Expectations Gap Table

| Key driver | Market-implied (reverse DCF / consensus) | My expectation | Base-rate percentile | Basis for the difference | Validation signal and timing |
|---|---|---|---|---|---|
| Revenue CAGR, 6 years from TTM $253.5B | 22-28%, depending on steady-state margin; 24% at a 42% margin | 27% base (to $1,041B in FY2032); 10% bear; 30% bull | Above the 90th percentile for both. Sustained growth at this scale is almost without precedent | None for the first five years, because the reverse DCF uses my base case cash flows for that period. The structural reason for accepting it is contracted supply and the company's stated $1T Blackwell and Rubin revenue visibility through calendar 2027 | Data Center growth each quarter |
| Growth after year 5 | About flat in year 6 at a 42% margin, then 3% | 12% fading to 6% over five more years | Above the 80th percentile | This is the whole gap, and it cannot be observed before 2031 | Inference demand and customer-designed chip share |
| Steady-state FCF margin | 42% gives the 24% CAGR above | 44% base, 34% bear, 46% bull | Near the company's own peak (TTM 47%) | Small; competition argues for a lower number | Gross margin each quarter |
| ROIIC | Not directly priced | About 62%, FY2026 to TTM | Far above WACC of 9.5%; only 40-50% of top-quartile companies stay there after 10 years | One period only, so a weak estimate | Annual update |
| PVGO | 71% of the price | - | Above the 50% level that requires scrutiny | Growth must come from hyperscale, neocloud, and sovereign AI budgets | Customer capex guidance |
| **Net direction** | **Slightly positive, but not testable in the near term** | | | | |

Base rates are the approximate ranges in `references/base-rates.md`, not exact statistics.

**Market trading variable:** the market is most likely to trade Q2 delivery against the $91B guide first, then Rubin timing.

### Core Bull Case

1. **Growth has not slowed yet.** Q1 FY2027 revenue was $81.6B, up 85% YoY; Data Center revenue was $75.2B, up 92%. Q2 guidance is $91B, about 11.5% above the prior quarter.
2. **The moat is full-stack.** CUDA's developer ecosystem, GPUs, NVLink/NVSwitch, Spectrum-X/InfiniBand, and full systems reinforce each other. Competitors must overcome hardware, networking, software, and developer-migration barriers at the same time.
3. **Cash generation and balance sheet strength are exceptional.** TTM FCF is about $119.1B. As of 2026-04-26, cash, cash equivalents, and marketable securities were about $80.6B, with debt carrying value of about $8.5B.

### Core Bear Case

1. **Customer and end-demand capex are highly concentrated.** In Q1 FY2027, three direct customers accounted for 21%, 17%, and 16% of revenue, or 54% combined. If hyperscale AI capex slows, NVIDIA's earnings sensitivity will cut the other way.
2. **Product cadence and supply-chain tolerance are low.** Delays in TSMC manufacturing, advanced packaging, HBM, networking, or liquid cooling could push out system revenue. Rumors in July 2026 about Rubin Ultra / Kyber delays were denied by the company, but execution risk remains something to verify.
3. **The long-term profit pool will not belong only to NVIDIA.** AMD, Broadcom and customer-designed ASICs, Google TPU, Amazon Trainium, and other alternatives will continue competing for training and inference workloads. China revenue is structurally constrained by export controls.

**My view:** At $201.55, the market is paying for a five-year boom and little after it. That is a fair price for an outstanding company, not a bargain. Very high uncertainty, customer concentration, and the M-Score breach all argue against a new position now.

## 2. Business Overview

**Key takeaways:** Data Center is 92% of revenue. Hyperscale and other AI customers are now almost equal in size, which spreads demand, but three direct customers still make up 54% of revenue.

### Business Model

NVIDIA is a fabless semiconductor and systems platform company. Its main revenue sources are:

- GPUs, CPUs, DPUs, networking chips, and full-system / rack-scale system sales;
- AI Enterprise, CUDA-X, and other software and support services;
- cloud services, licensing, and automotive software platforms.

Hardware still accounts for the vast majority of revenue. Software and services strengthen lock-in, increase system value, and add stability. NVIDIA keeps design, software, and system architecture in-house, while relying on partners such as TSMC for manufacturing, packaging, and part of system assembly.

### Latest Revenue Mix

| Market platform | Q1 FY2027 revenue | Share | YoY growth | Notes |
|---|---:|---:|---:|---|
| Data Center | $75.246B | **92.2%** | +92% | Blackwell 300, InfiniBand, Spectrum-X, NVLink |
| - Hyperscale | $37.869B | 46.4% | +115% | Public cloud and major internet companies |
| - AI Clouds, Industrial & Enterprise | $37.377B | 45.8% | +74% | Neocloud, enterprise, industrial, sovereign AI |
| Edge Computing | $6.369B | 7.8% | +29% | PC, workstations, gaming, autos, robotics, etc. |
| **Total** | **$81.615B** | **100%** | **+85%** | As of 2026-04-26 |

Sources: [NVIDIA Q1 FY2027 earnings release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx) and [SEC 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000052/nvda-20260426.htm), 2026-05-20.

### Customer and Value-Chain Position

- **Upstream:** TSMC wafer manufacturing and advanced packaging, SK hynix / Micron / Samsung HBM, substrates, power, optical/copper interconnects, liquid cooling, and ODMs.
- **NVIDIA:** chip architecture, system design, interconnects, software stack, and ecosystem orchestration. It is the center of value capture and standard setting.
- **Downstream:** CSPs, consumer internet companies, AI model companies, neoclouds, sovereign AI, enterprises, and research institutions.
- **Concentration:** Three direct customers accounted for 54% of Q1 FY2027 revenue. These direct customers may be ODMs, system integrators, or cloud providers, so they should not be mechanically equated with end demand, but concentration risk is real.

### Value-Chain Position and Semiconductor KPIs

NVIDIA is a fabless designer of accelerators, networking, and full systems.

| KPI | Latest value | Change | Source and definition |
|---|---:|---:|---|
| Units / ASP split | Not disclosed | - | The company gives neither shipments nor average prices, so growth cannot be split into volume, price, and mix |
| Data Center compute / networking revenue | $60.4B / $14.8B | Networking +199% YoY | [Q1 FY2027 CFO commentary](https://s201.q4cdn.com/141608511/files/doc_financials/2027/Q127/Q1FY27-CFO-Commentary.pdf), 2026-05-20 |
| Share of AI accelerators | Not obtained | - | No source with a clear denominator was found |
| Gross margin | 74.9% | Q2 guide 74.9% +/- 0.5pp | Same source. The year-earlier quarter carried a $4.5B H20 charge |
| Wafer cost and yield | Not disclosed | - | Manufacturing is outsourced |
| Capex / D&A, TTM | $6.6B / $3.2B | - | Calculated from the [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000052/nvda-20260426.htm) and [FY2026 results](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026) |
| Maintenance / growth capex split | Not obtained | - | The company does not disclose it. Customers' data-center capex matters far more to the case than NVIDIA's own |
| Customer concentration | 21%, 17%, and 16% of revenue | Top three were 64% of receivables | 10-Q, as of 2026-04-26 |
| China Data Center compute | No Hopper shipments; $4.6B a year earlier | Excluded from Q2 guidance | CFO commentary, 2026-05-20. I treat it as lost, not delayed |

| Inventory and supply cycle | Level | Direction | Source |
|---|---:|---|---|
| Inventory cycle position | Expansion (restocking) | Raw materials building | My judgment from the rows below; customer stock is not visible |
| Company inventory days | 115 | Flat; 114 the quarter before | Calculated: $25.8B / $20.5B quarterly cost of revenue x 91 days |
| Finished goods | $9.2B of $25.8B | +5% QoQ; raw materials +75% QoQ | 10-Q. Raw materials rising faster than finished goods fits a build for Rubin, not unsold stock |
| Customer / channel inventory | Not obtained | - | Main blind spot in judging the inventory cycle |
| Supplier capacity utilization | Not obtained | - | Management expects to be supply-constrained through the life of Vera Rubin ([call](https://s201.q4cdn.com/141608511/files/doc_financials/2027/q1/NVDA-Q1-2027-Earnings-Call-20-May-2026-5_00-PM-ET.pdf)) |
| Supply commitments | $119B | $95B due in the rest of FY2027 | 10-Q. A cushion while demand holds, a liability if it turns |

My view: the evidence points to the expansion phase of the inventory cycle, with earnings well above any past average. FY2023 operating margin was 15.7%, against 64.0% now.

| Product | Timing | Yield | Customer adoption | Risk |
|---|---|---|---|---|
| Vera Rubin | Production shipments from Q3 FY2027, ramping in Q4 | Not disclosed | System vendors and research institutions announced systems in June 2026 | Supply limits |
| Rubin Ultra / Kyber | 2027 | Not disclosed | Not obtained | Delay rumors in July 2026, denied by the company |

## 3. Business and Competitive Analysis

**Key takeaways:** The moat is wide and shows up in returns: EPV is 7.5x net assets. The main long-run threat is customer-designed chips, not AMD.

### Industry Opportunity and Growth Drivers

NVIDIA management expects annual global AI infrastructure spending to reach $3T-$4T by 2030. This figure is management's long-term vision, not an independently verified TAM, and should be discounted. More verifiable near- and medium-term drivers include:

1. Large-model training continues to move toward higher parameter counts, more modalities, and longer context windows.
2. Inference is shifting from simple Q&A toward agentic AI, raising tokens and compute per task.
3. Data-center networking, storage, CPU, DPU, power, and cooling expand along with GPU clusters.
4. Sovereign AI, industrial, robotics, and automotive applications broaden the customer base beyond a small number of cloud giants.

### Competitive Landscape

- **AMD:** MI products keep narrowing the hardware gap and are price-competitive, but software, networking, and large-scale delivery ecosystem remain weaker than NVIDIA's.
- **Customer-designed ASICs:** Google TPU, Amazon Trainium, and internal chips from Meta / Microsoft may be more cost-efficient on fixed workloads. This is the main long-term share-eroding force.
- **Broadcom / Marvell:** Benefit from custom ASICs and networking as customers seek supplier diversification.
- **Traditional CPU / edge vendors:** Compete for AI server host value, edge inference, and automotive workloads.

### Moat Scorecard

| Moat source | Present? | Strength | Basis |
|---|---|---|---|
| Intangible assets | Yes | Strong | CUDA, compilers, libraries, system architecture, patents, and brand |
| Switching costs | Yes | Strong | Code, models, operations tooling, talent, and cluster architectures are costly to migrate |
| Network effects | Partial | Medium-strong | Developers, cloud services, software libraries, and hardware supply reinforce each other |
| Cost advantage | Partial | Medium | Scale spreads R&D and improves procurement, but manufacturing is outsourced and not structurally lowest-cost |
| Scale economies | Yes | Strong | Product cadence, supply lock-in, system validation, and channel reach |
| **Overall view** | **Yes** | **Wide** | Consistent with Morningstar's "Wide Moat" |

### Key Invalidation Points

- Data Center growth falls below 30% YoY quickly, and the decline is not only a base effect.
- Gross margin falls below 70% for two consecutive quarters while inventory and purchase commitments rise.
- Software ecosystems outside CUDA or customer-designed chips materially reduce NVIDIA share in mainstream inference.
- Vera Rubin / Rubin Ultra is delayed by more than one product-cycle phase.
- AI cloud customer financing worsens, causing order cancellations, slower collections, or channel inventory build.

## 4. Management, Governance, and Capital Allocation

**Key takeaways:** Founder-led, stable, and well aligned. Capital allocation scores well, but buybacks are now large at a high point in earnings.

### Core Management Team

Jensen Huang has served as CEO and director since founding the company in 1993. His technical judgment, product cadence, and organizational culture provide unusual continuity. CFO Colette Kress has served since 2013, and operations leader Ajay Puri since 2009. The core team is stable.

### Ownership and Incentives

- As of 2026-03-23, Jensen Huang beneficially owned about **870.6M shares**, or **3.58%**.
- **96% of FY2026 CEO target pay was tied to company performance**. The economic incentive from founder ownership is far larger than annual cash compensation.
- FY2026 CEO total compensation was about $36.3M, small relative to the value of his shareholding.

Source: [NVIDIA 2026 DEF 14A](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000036/nvda-20260512.htm), 2026-05-12.

### Capital Allocation

- In Q1 FY2027, NVIDIA repurchased 108.3M shares for $20.2B, at an average price of about $184.6.
- On 2026-05-18, the board authorized an additional $80B buyback.
- Quarterly dividend was raised from $0.01 to $0.25, implying about 0.50% annual yield at the current price.
- Morningstar explicitly rates capital allocation as **Exemplary**. This is confirmed in its [2025-11-20 report](https://invest.firstrade.com/ms/equity_reports/sr/2025/0P000003RE_20251119_RT.pdf); the 2026-03-18 report used originally could not be re-opened.

**My view:** R&D and supply-chain reinvestment come first, buybacks second, and dividends remain symbolic. The positive is that buybacks have more than offset equity-compensation dilution, with current share count down about 1.1% YoY to 24.22B. The risk is that large buybacks could consume cash near a cycle peak, but current net cash and FCF are sufficient.

**Capital allocation scorecard:**

| Dimension | Record | Score | Basis |
|---|---|---|---|
| Buybacks | $20.2B in Q1 FY2027 at about $184.6 | Good | Below this report's range, but made on peak earnings |
| M&A | Goodwill $20.9B at 2026-04-26 | Watch | Return on acquisitions not obtained |
| Reinvestment | ROIIC about 62%, FY2026 to TTM | Excellent | Same basis as Section 6 |
| Dividends | $0.25 per quarter | Medium | Covered many times by FCF |
| Dilution | SBC 2.4% of revenue; share count down about 1.1% YoY | Good | Buybacks exceed issuance |
| **Overall** | | **Good** | |

### Governance Red Flags

- Founder-CEO dominance creates key-person risk.
- The CEO's children are employed by the company. The proxy discloses this and says they do not report directly to the CEO, but related-party governance should be monitored.
- Q1 FY2027 stock-based compensation was $1.93B, about 2.4% of revenue. The absolute amount is rising quickly, but buybacks currently cover it.

## 5. Financial Analysis and Earnings Quality

**Key takeaways:** Growth and margins are exceptional and net cash is large. Earnings credibility is C under the skill's preset rule because the M-Score is above its threshold. I found no evidence of manipulation, but the rule still limits the action.

### Five-Year Trend

Amounts in $B; margins and ROIC are GAAP / standardized.

| Metric | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | TTM to 2026-04 |
|---|---:|---:|---:|---:|---:|---:|
| Revenue | 26.9 | 27.0 | 60.9 | 130.5 | 215.9 | 253.5 |
| Revenue growth | 61.4% | 0.2% | 125.9% | 114.2% | 65.5% | 70.7% |
| Gross margin | 64.9% | 56.9% | 72.7% | 75.0% | 71.1% | 74.2% |
| Operating margin | 37.3% | 15.7% | 54.1% | 62.4% | 60.4% | 64.0% |
| Free cash flow | 8.1 | 3.8 | 27.0 | 60.9 | 96.7 | 119.1 |
| ROIC | 65.6% | 23.4% | 119.7% | 191.2% | 145.8% | 117.4% |

Sources: FY2026/FY2025/FY2024 primarily from [SEC FY2026 10-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm); five-year and TTM series cross-checked with [StockAnalysis/Fiscal.ai](https://stockanalysis.com/stocks/nvda/financials/) and its [cash-flow statement](https://stockanalysis.com/stocks/nvda/financials/cash-flow-statement/), updated through 2026-05-20. FY2026 FCF = operating cash flow $102.718B minus capex and related intangible purchases $6.042B.

### Latest Quarter and Earnings Quality

Q1 FY2027:

- Revenue $81.615B, gross margin 74.9%, operating income $53.536B.
- GAAP net income $58.321B, GAAP EPS $2.39.
- Non-GAAP net income $45.548B, EPS $1.87.
- Operating cash flow $50.344B.

**Important reconciliation:** "Other income, net" was about $15.929B this quarter, mainly from mark-to-market gains on equity securities. This made GAAP net income higher than operating income. Therefore TTM GAAP P/E of about 30.6x appears low but should not be fully treated as sustainable operating earnings. Relative valuation should rely more on adjusted EPS, future EPS, and FCF.

### Earnings Quality Review

Calculated with `scripts/check_research_output.py --financials` on FY2025 and FY2026 figures from the [FY2026 results](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026).

| Check | Result | Assessment | Evidence |
|---|---|---|---|
| Beneish M-Score, FY2026 | **-1.16**, above the -1.78 threshold | **Breach** | DSRI 1.01, GMI 1.06, AQI 1.52, SGI 1.65, DEPI 1.06, SGAI 0.79, TATA 0.084, LVGI 0.83 |
| Accruals / ending total assets | FY2025 7.9%, FY2026 8.4%, TTM 13.1% | **Red flag** on TTM | Net income $159.6B vs. operating cash flow $125.6B, TTM. Equity gains, receivables, and inventory explain much of the gap |
| Cash conversion (CFO / net income) | FY2025 88%, FY2026 86%, TTM 79% | Warning | Falling, and now below 80%. Against operating profit after tax it is 93% |
| Revenue recognition | DSO 45 days, down from 51 | Pass | Helped by collection timing; management expects the mid-50s in Q2 |
| Expense capitalization | Capex 2.0x D&A, TTM | Pass, monitor | Small against revenue |
| Governance / audit | CEO's children are employed by the company, disclosed | Pass, monitor | 2026 proxy statement. A full search for auditor or regulator issues was not obtained |
| **Credibility grade** | **C** | | The rule assigns C when the M-Score is breached |

**My view:** This is probably a false alarm. The main drivers are 65% revenue growth, accruals, and a jump in long-term assets other than property, such as investments and goodwill. But the score would still be -1.74, just over the threshold, with no revenue growth at all, so growth alone does not explain it. The rule is therefore applied as written: **the action can be no higher than wait and see.** The grade should be reviewed with the FY2027 annual report.

### Balance Sheet

As of 2026-04-26:

| Item | Value |
|---|---:|
| Cash and cash equivalents | $13.237B |
| Marketable debt securities | $37.098B |
| Marketable equity securities | $30.237B |
| Debt carrying value | $8.470B |
| Traditional net cash: cash + debt securities - debt | about $41.9B |
| Net financial assets including marketable equity securities | about $72.1B |

The company has no meaningful leverage pressure. However, $30.2B of marketable equity securities will introduce volatility into net income and book value.

### Peer Comparison

Metrics are as of around 2026-07-15. Fiscal-year definitions differ and the table is for cross-sectional reference only.

| Company | TTM gross margin | Operating margin | ROIC | TTM P/E | Forward P/E | EV/EBITDA |
|---|---:|---:|---:|---:|---:|---:|
| **NVIDIA** | **74.2%** | **64.0%** | **about 117%** | **about 30.6x** | **about 20-22x** | **about 29x** |
| Broadcom | 76.3% | 44.2% | 24.2% | 64.8x | 24.7x | 45.4x |
| AMD | 53.1% | 11.8% | 7.8% | 176.5x | 60.3x | 115.0x |
| TSMC | Not obtained in the same snapshot | Not obtained in the same snapshot | about 53% | 32.9x | 22.4x | 21.2x |

Sources: [NVIDIA](https://stockanalysis.com/stocks/nvda/statistics/), [Broadcom](https://stockanalysis.com/stocks/avgo/statistics/), [AMD](https://stockanalysis.com/stocks/amd/statistics/), [TSMC](https://stockanalysis.com/stocks/tsm/statistics/), S&P Global Market Intelligence, 2026-07-15. NVIDIA multiples recalculated using the IBKR price on 2026-07-17.

## 6. Valuation

**Key takeaways:** If the first five years match my base case, the price implies almost no growth after them. Methods that allow for growth give $216-$293; methods that allow for little or none give $42-$115. The gap shows how much of the value depends on growth lasting. The range is **$230-$280**.

All DCF, EPV, and EVA figures were calculated with `scripts/dcf.py`. WACC is 9.5% throughout, kept from the original report; its component build-up was not recorded. Normalized NOPAT is $134.7B: TTM operating income of $162.3B taxed at 17%, the middle of the company's 16-18% guidance for FY2027.

### Reverse DCF and PVGO: What the Price Assumes

Inputs: WACC 9.5%, terminal growth 3%, and FCF of $165B, $224B, $286B, $345B, and $398B over five years, which is the base case path.

- The price implies **steady-state FCF of about $388B a year**, against TTM FCF of $119B.
- At a 42% FCF margin this needs revenue of $924B, a **24% CAGR from TTM revenue** over the six years to the first steady-state year. At 34% it needs $1,141B (28%), and at 46% it needs $843B (22%). My base case already reaches $929B in year five.
- **Base rate:** this is above the 90th percentile. Fewer than about 3% of companies growing above 20% keep that pace for ten years, and large companies do so even less often.
- **PVGO:** the no-growth value is $5.56 / 9.5% = $59 per share. **71% of the price, $143, pays for growth that has not happened yet.**
- Summary: **the market is not pricing a chip company at the top of its cycle. It is pricing five more years of AI infrastructure build-out, then a plateau.**

The biggest valuation variable is not next quarter's revenue. It is the 2028-2031 AI infrastructure growth rate and NVIDIA's steady-state margin. All results below should be read as ranges.

### Method 1: Relative Valuation

Market consensus for FY2027 is revenue of about $392.8B and EPS of $8.98. Considering:

- FY2027 revenue is still expected to grow more than 80%;
- margins, ROIC, and balance sheet are materially better than key peers;
- growth will decelerate from a high base, and customer concentration plus export restrictions deserve a discount;

my justified FY2027 P/E range is **24-30x**, implying **$216-$269/share**. That implies **+7% to +34%** upside from the current price.

### Method 2: 10-Year DCF, Base Case

**Model assumptions:**

- FY2027 revenue $392.8B, equal to market consensus.
- FY2028-FY2036 revenue growth: 35%, 27%, 20%, 15%, 12%, 10%, 8%, 7%, 6%.
- Revenue reaches $929B in FY2031 and $1,403B in FY2036. This is above the 90th base-rate percentile and is the most fragile assumption in the report.
- FCF margin gradually moves from 42% in FY2027 to 44%.
- Base WACC 9.5%, terminal growth 3.0%.
- Net cash $41.9B (cash plus debt securities minus debt); share count 24.22B. The earlier version used $40.4B, which changes the result by less than $0.1 per share.
- Unrealized gains on marketable equity securities are not capitalized separately to avoid double counting.

Base DCF value is **$261/share**.

#### WACC x Terminal Growth Sensitivity (per share, USD)

| WACC \ g | 2.0% | 3.0% | 4.0% |
|---|---:|---:|---:|
| 8.5% | 280 | 315 | 364 |
| 9.5% | 238 | **261** | 293 |
| 10.5% | 206 | 222 | 243 |

The range at a 9.5% WACC is **$238-$293**. The extreme sensitivity range is $206-$364, showing that long-term assumptions matter a great deal.

#### Near-Term Growth Offset x Steady-State FCF Margin

"Growth offset" means FY2028-FY2031 revenue growth is shifted up or down by 5 percentage points versus the base case. WACC 9.5%, g 3%.

| Growth offset \ Steady-state FCF margin | 42% | 44% | 46% |
|---|---:|---:|---:|
| -5 pct | 216 | 225 | 233 |
| Base | 251 | **261** | 271 |
| +5 pct | 291 | 302 | 314 |

### Probability-Weighted Scenarios

| Scenario | Probability | Key assumptions | Value per share | vs. $201.55 | Current evidence strength |
|---|---:|---|---:|---:|---|
| Bear | 25% | AI spending pauses: FY2028 +15%, FY2029 -15%, FY2030 flat, then 8% fading to 4%. FCF margin falls to 34% | **$93** | -54% | Medium: 54% of revenue from three customers; $119B of supply commitments; rising use of customer-designed chips |
| Base | 50% | Method 2 path; FCF margin 42% to 44% | **$261** | +30% | Medium: matches FY2027 consensus, but the long tail is unproven |
| Bull | 25% | Growth 5 points higher in FY2028-FY2031; FCF margin reaches 46% | **$314** | +56% | Medium-high: Data Center +92%; guide of $91B; supply-constrained |
| **Weighted** | | | **$232** | **+15%** | |

Bull stays at 25% despite medium-high evidence because that evidence covers the next four to six quarters, while the scenario needs ten years. At 40% Bear / 40% Base / 20% Bull the weighted value is $204, about equal to the price, so **the apparent upside depends on the probabilities**.

Terminal checks: implied exit P/FCF is 15.8x in all three cases, and terminal value is 55-64% of the total, below the 80% warning level. Terminal growth of 3% is below long-run nominal GDP growth.

### EPV / Three-Factor Value

- EPV: $134.7B / 9.5% plus net cash of $41.9B = $1,460B, or **$60 per share**.
- **Moat check:** EPV is **7.5x** net assets of $195.5B, which supports the wide-moat view. No multi-year trend is shown, because profits have grown too fast for it to be informative.
- With 5% growth and a 62% ROIIC, the growth-adjusted value is **$115 per share**. The price is well above it, so it pays for growth far beyond 5%.

### EVA / Residual Income

Invested capital is about $115B, derived from the 117% ROIC in Section 5. With the excess return fading to zero over 15 years and no NOPAT growth, value is **$42 per share**. This is a floor, not a central estimate.

Consistency check: reinvestment rate 29% x ROIIC 62% = about 18% self-funded growth. The base case grows faster than that through FY2030, so it needs returns on new capital to stay above 62% or reinvestment to rise. ROIIC here compares FY2026 with TTM: NOPAT up $24.0B on invested capital up about $38.8B.

### Method 3: Mid-Cycle Earnings

Market consensus for FY2028 EPS is about $12.79. To avoid simply making high-growth-period earnings permanent, I use a **20-25x mid-cycle P/E**, giving 2028 value of $256-$320. Discounted back about 1.5 years at 9.5%, current value is about **$223-$279**.

The risk in this method is that the FY2028 consensus itself may change materially with AI capex and product cadence.

### Method 4: Morningstar Anchor

Morningstar raised its fair value estimate from $260 to **$280** on 2026-05-21 and rates NVIDIA 4 stars, wide moat, with very high uncertainty. Relative to $201.55, that implies about **+39%** upside.

**Data conflict note:** Morningstar's dynamic quote page search snippets showed clearly anomalous figures such as $791 / $968, likely due to parsing or split-adjustment issues. This report uses the dated analyst article from 2026-05-21 with explicit fair value of $280, not the dynamic-page anomaly.

Source: [Morningstar 2026-05-21 analysis](https://global.morningstar.com/en-gb/stocks/nvidia-earnings-massive-ai-adoption-remains-track-shares-undervalued).

### Valuation Summary

| Method | Fair value range | Implied upside vs. $201.55 | Weight | Notes |
|---|---:|---:|---:|---|
| FY2027 relative valuation | $216-$269 | +7% to +34% | 30% | 24-30x x EPS $8.98 |
| Scenario DCF | $232-$293 | +15% to +45% | 35% | Low end is the weighted value; high end is the base case at g 4% |
| FY2028 mid-cycle earnings | $223-$279 | +11% to +38% | 20% | 20-25x, discounted 1.5 years |
| Morningstar | $280 | +39% | 15% | 2026-05-21 |
| EPV / growth-adjusted | $60-$115 | -70% to -43% | Floor only | Little or no growth |
| EVA | about $42 | -79% | Floor only | Excess return fades over 15 years |
| **Comprehensive view** | **$230-$280** | **+14% to +39%** | **100%** | Weighted low $233 and high $281, rounded |

```text
$ per share               50   100  150  200  250  300
EVA                      |                           42
EPV / growth-adjusted      ######                    60-115
Relative valuation                        #####      216-269
Scenario DCF                                ######   232-293
Mid-cycle earnings                         ######    223-279
Morningstar                                      |   280
Comprehensive range                         #####    230-280
Current price                            ^ 201.55
```

**Calibration:** 0.85 x $230 = $195.5, and $201.55 is above it, so the label is **Fairly valued**. The label becomes "undervalued" below about $195. The earlier $235-$285 range gives the same label, with a cut-off at $199.75.

## 7. Analyst View Summary

**Key takeaways:** The sell side is more optimistic. The average target is about 51% above the price and 19% above my midpoint.

| Item | Value | Source / time |
|---|---:|---|
| Buy / strong buy / hold / sell | 48 / 2 / 3 / 0 | MarketBeat, 2026-07-17; not re-confirmed |
| Target price range | $218-$500 | MarketBeat, 2026-07-17; not re-confirmed |
| Average target price | $304.26 | MarketBeat, 2026-07-17 |
| Median target price | Not obtained | - |
| Another source | 61 analysts, average $301.62 | StockAnalysis / S&P Global, 2026-07-15 |

Sources: [MarketBeat](https://www.marketbeat.com/stocks/NASDAQ/NVDA/forecast/) and [StockAnalysis](https://stockanalysis.com/stocks/nvda/statistics/).

**Definition reconciliation:** The two platforms use different analyst counts, 53 vs. 61, but average target prices are close, about $302-$304, so the direction is consistent. Sell-side targets usually reflect 12-month growth realization and should not be treated as intrinsic value.

**My difference from the market:** The sell-side average target is about 19% above my comprehensive midpoint. My midpoint is lower because:

1. I am more conservative on growth deceleration after FY2028.
2. I do not treat Q1 FY2027 equity-investment gains as core earnings.
3. I apply a larger discount for customer concentration, export restrictions, and long-term erosion from customer-designed ASICs.

## 8. Recent News and Catalysts

**Key takeaways:** Q2 earnings are the next real test. Rubin timing is the second.

| Timing | Event | Bull / bear | Impact logic |
|---|---|---|---|
| 2026-05-20 | Q1 FY2027 revenue $81.6B; Q2 guidance $91B | Bullish | Growth accelerated even on a high base and excluded China data-center compute revenue |
| 2026-05/06 | Vera Rubin entered production ramp | Bullish | Extends annual product cadence and lifts value across GPU, CPU, networking, and full systems |
| 2026-06-22 | Multiple system vendors and research institutions announced Vera Rubin systems | Bullish | Customer validation and ecosystem expansion |
| 2026-07-06 to 07-15 | Rumors of Rubin Ultra / Kyber delays; company said roadmap intact and Rubin is in production | Two-way | Need to distinguish 2026 Rubin from 2027 Rubin Ultra rack systems; the latter still needs verification |
| Expected 2026-08-26 | Q2 FY2027 earnings, not yet officially confirmed by the company | Two-way | Watch delivery of $91B guidance, Q3 guidance, gross margin, and Rubin orders |
| 2026 H2 | Vera Rubin cloud instances and full-system deployment | Bullish | On-time delivery would validate product cadence and supply-chain execution |

Sources: [NVIDIA Q1 FY2027](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx), [Vera Rubin production announcement](https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory), [Vera Rubin scientific systems](https://nvidianews.nvidia.com/news/nvidia-vera-rubin-delivers-world-class-supercomputers-for-science), [Rubin delay coverage and company response](https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-huang-vows-to-deliver-giant-amounts-of-vera-rubin-company-says-that-our-roadmap-is-intact), [expected earnings date](https://www.benzinga.com/quote/NVDA/earnings).

### Forecast Register

These forecasts were recorded in the 2027-01-01 revision, using only information available at the 2026-07-17 cutoff. They illustrate the format and are not a track record: results after the cutoff were not used and are not scored here. Ranges are my view unless marked as guidance.

| Forecast | Baseline / data cutoff | Range or direction | Validation date | Leading indicators and thresholds | Upside / downside invalidation | Status |
|---|---|---|---|---|---|---|
| Q2 FY2027 revenue | $81.6B in Q1; guide $91B +/- 2% | $91B to $95B | Q2 earnings, expected 2026-08-26 | Supplier sales; customer capex | Up: above $95B. Down: below $89.2B, the low end of guidance | Open at cutoff |
| Gross margin, Q2 and Q3 FY2027 | 74.9% in Q1 | 74% to 76% | Q3 earnings, about 2026-11-30 | Rubin start-up costs; inventory provisions | Up: above 76%. Down: below 70% for two quarters | Open at cutoff |
| DSO, Q2 FY2027 | 45 days in Q1 | 50 to 58 days; management expects the mid-50s | Q2 earnings, expected 2026-08-26 | Receivables growth vs. revenue | Up: below 50. Down: above 60 | Open at cutoff |
| Data Center growth through Q4 FY2027 | +92% YoY in Q1 | Above +50% YoY each quarter | Q4 earnings, about 2027-02-28 | Hyperscale capex guides; Rubin shipments | Up: above +92%. Down: below +30% for two quarters | Open at cutoff |
| P/E on FY2027 consensus EPS | 22.4x | 19x to 26x | 2026-10-17 | EPS revisions | Up: above 26x. Down: below 19x | Open at cutoff |

## 9. Investment Conclusion, Counter-Case, and Position Sizing

**Key takeaways:** Fairly valued; wait and see. A better price or a better credibility grade would each improve the case, and a new purchase needs both.

### 9.1 Conclusion

**Intrinsic value view: Fairly valued, near the bottom of the range. 1-3 month market trading direction: Range-bound with a slight upward bias. Action: Wait and see; existing holders can hold without adding.**

The action follows from three rules: the label is "fairly valued," Morningstar rates uncertainty "very high," and credibility grade C allows nothing above wait and see.

**If this were cash today, would I buy?** No. I would review the decision if the price falls below $195 and the earnings-quality grade improves to B, or if the upside invalidation is triggered. A lower price alone is not enough while the grade is C.

**Independent-view test:**

1. *Largest difference from consensus:* I expect growth to slow more after FY2028.
2. *Why the market may be wrong:* it may be extending a supply-constrained period too far.
3. *Earliest sign that I am wrong:* Q2 earnings, expected 2026-08-26, through the Q3 guide and Rubin orders.

### 9.2 Counter-Case: Three Ways This Call Fails Within a Year

| Failure | Mechanism | Current evidence strength | Monitoring signal | Timing |
|---|---|---|---|---|
| **Waiting misses the rise** (attacks the core thesis) | Demand stays above supply, estimates rise, and the price follows earnings | **Medium-high**: +85% revenue growth, $91B guide, supply-constrained. This is why the trading direction has an upward bias and Bull is 25% | Q2 revenue; Q3 guide | 2026-08-26 |
| The M-Score is a false alarm | The grade blocks a purchase for a reason that later proves empty | Medium: DSO fell and the growth is real | Accruals; cash conversion back above 90% | FY2027 annual report |
| Holding was wrong: AI spending pauses | Three customers cut orders while $119B of supply is committed | Medium: no sign in reported numbers | Hyperscale capex guides; inventory days above 130 | Each quarter |

### 9.3 Position Sizing

Probability-weighted expected return is **+15%**. The average upside of the Base and Bull scenarios is +38% and the Bear downside is -54%, an **upside/downside ratio of 0.7**, below the 1.5 needed to open a position. In the scenario set, the probability that value is below the price is 25%. Monte Carlo was not run, so no fuller loss distribution is given. The Kelly-lite formula alone would allow its 15% cap, but the ratio and grade C override it: **no new position**. This is a guide to scale, not an allocation recommendation.

### 9.4 ### Monitoring Indicators

| Indicator | Current level | Threshold / signal | Meaning |
|---|---:|---|---|
| Data Center growth | Q1 FY2027 +92% YoY | Below +30% for two consecutive quarters without a base-effect explanation | Risk that AI capex or share has peaked |
| Gross margin | 74.9% | Below 70% for two consecutive quarters | Product mix, supply cost, or competition worsening |
| ACIE growth and share | +74%; 45.8% of revenue | Growth stays above Hyperscale | Customer diversification and lower hyperscaler concentration |
| Inventory / receivables vs. revenue | Inventory $25.8B; receivables $40.7B | Growth materially above revenue, worsening DSO | Channel buildup or collection risk |
| Rubin / Rubin Ultra cadence | Rubin production ramp | Key cloud deployments or rack deliveries delayed by more than two quarters | Product-cycle and competitive-position risk |
| Valuation | About 22.4x FY2027 EPS | >30x while consensus stops rising | Worse risk/reward; <20x with stable fundamentals becomes more attractive |

Upside invalidation: Q2 revenue above $95B with gross margin at or above 75%. Downside invalidation: either of the first two thresholds above.

### 9.5 Confidence Scorecard

| Dimension | Score | Explanation |
|---|---|---|
| Data completeness | Medium | Filings cover the financials. Units, prices, share, and channel inventory are missing |
| Valuation convergence | Low | $42 to $314 across methods and scenarios |
| Expectations-gap clarity | Low | The gap is growth after year five, which cannot be tested soon |
| Earnings credibility | C | M-Score breach, probably a false alarm |
| **Overall confidence** | **Medium-low** | Firm on "not a clear bargain," less so on exact value |

---

## Appendix

### Sources and Timestamps

| Data item | Source | Time |
|---|---|---|
| Real-time price, 52-week high/low, YTD, historical price | Interactive Brokers | 2026-07-17 13:16 BST |
| Q1 FY2027 financials and guidance | [NVIDIA IR](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx) | 2026-05-20 |
| Q1 FY2027 10-Q, customer concentration, balance sheet | [SEC](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000052/nvda-20260426.htm) | As of 2026-04-26 |
| FY2026 10-K, annual financials | [SEC](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm) | As of 2026-01-25 |
| Ownership, executive compensation, governance | [SEC 2026 Proxy](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000036/nvda-20260512.htm) | 2026-05-12 |
| Morningstar fair value / moat | [Morningstar](https://global.morningstar.com/en-gb/stocks/nvidia-earnings-massive-ai-adoption-remains-track-shares-undervalued) | 2026-05-21 |
| TTM financials, share count, peer multiples | [StockAnalysis / S&P Global](https://stockanalysis.com/stocks/nvda/statistics/) | Around 2026-07-15 |
| Sell-side consensus | [MarketBeat](https://www.marketbeat.com/stocks/NASDAQ/NVDA/forecast/) | 2026-07-17 |
| DSO, supply commitments, China, Q2 outlook, tax guidance | [Q1 FY2027 CFO commentary](https://s201.q4cdn.com/141608511/files/doc_financials/2027/Q127/Q1FY27-CFO-Commentary.pdf) | 2026-05-20 |
| Supply limits, Rubin timing, $1T visibility | [Q1 FY2027 earnings call](https://s201.q4cdn.com/141608511/files/doc_financials/2027/q1/NVDA-Q1-2027-Earnings-Call-20-May-2026-5_00-PM-ET.pdf) | 2026-05-20 |
| FY2025 and FY2026 statements for the M-Score | [NVIDIA Q4 FY2026 results](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026) | As of 2026-01-25 |
| Vera Rubin product updates | [NVIDIA Newsroom](https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory) | 2026-05/06 |

### Data Quality Notes

1. NVIDIA's fiscal year is not the calendar year. FY2027 Q1 ended 2026-04-26, and FY2026 ended 2026-01-25.
2. Current valuation multiples are recalculated using the IBKR real-time quote and may differ from aggregation-site closing-price snapshots from 2026-07-15/16.
3. The IBKR snapshot showed dividend yield of 0.14%, inconsistent with the new annual dividend of $1.00/share after 2026-05-18. I treat this as a stale field and use the company announcement, which implies about 0.50% at the current price.
4. Morningstar's dynamic page showed anomalous parsed values. This report uses only the dated 2026-05-21 fair value of $280 with explicit analyst text.
5. Analyst target-price coverage differs by platform. This report keeps those differences visible.

### Source Check (2027-01-01)

| Figure | Result |
|---|---|
| Customer share of revenue: 21%, 17%, 16% | Three articles that cite the 10-Q give the same figures ([example 1](https://www.navnoorbawaresearch.com/p/nvidias-credit-book-outgrew-its-cash), [example 2](https://www.mexc.com/en-GB/learn/article/nvidia-customer-concentration-explained-hyperscalers-ai-clouds-and-the-risk-behind-data-center-growth/1)). The passage in the 10-Q itself could not be opened |
| CEO ownership: 870.6M shares, 3.58% | Matches [a summary citing the proxy](https://fourweekmba.com/ai-nvidia-ceo-holds-3-58-of-shares-with-no-super-voting-class/); the proxy table itself could not be opened |
| CEO pay: $36.3M total; 96% of target pay tied to performance | Total matches [Bloomberg](https://bloomberg.com/news/articles/2026-05-12/nvidia-ceo-pay-package-shrinks-27-on-smaller-stock-awards). The 96% matches only [an AI-generated summary](https://www.panabee.com/news/nvidia-ceo-salary); the readable part of the proxy says "over 90%" for recent years |
| CEO's children: employed, not reporting to him | Matches [press coverage of the proxy](https://www.gadgetreview.com/2-5-million-for-jensen-huangs-kids-the-nvidia-filings-that-are-lighting-up-wall-street) |
| Morningstar: $280, raised from $260, 4 stars, wide moat, very high uncertainty | Confirmed on Morningstar's own page; that page shows no date |
| Price and 52-week range | The price equals the [2026-07-16 close of $207.40](https://www.teslastock.in/2026/07/nvidia-stock-analysis-july-2026-crash.html) less 2.82%. That source shows the same high and a low of $164.07. The quote time is before the US market opened, so the move is now labelled pre-market |
| MarketBeat ratings and targets; StockAnalysis average; FY2027 and FY2028 consensus | **Not confirmed.** These pages are overwritten daily and no July 2026 copy was found |

### Key Valuation Assumptions and Checker Summary

- **Inputs to `scripts/dcf.py`:** price $201.55; 24.22B shares; net cash $41.9B; WACC 9.5%; terminal growth 3%; FY2027 revenue $392.8B; no share-count change.
- **Base:** growth 35%, 27%, 20%, 15%, 12%, 10%, 8%, 7%, 6%; FCF margin rises evenly from 42% to 44%.
- **Bull:** growth 40%, 32%, 25%, 20%, then as Base; margin rises evenly from 42% to 46%.
- **Bear:** growth 15%, -15%, 0%, 8%, 8%, 7%, 6%, 5%, 4%; margin 42%, 40%, then 34%.
- **Correction:** an earlier version of this sample stated the reverse-DCF growth rates as five-year figures of 27-35%. The required revenue falls in year six, so the rates are 22-28% over six years. The upside/downside ratio now uses probability-weighted averages, 0.7 instead of 1.0. The values and the conclusion are unchanged.
- **EPV and EVA:** NOPAT $134.7B; net assets $195.5B; invested capital $115B; growth 5%; ROIIC 62%; 15-year fade.
- **Checker, `--report` with the assumptions file:** no issues.
- **Checker, `--financials`:** one P1 (M-Score) and two P2 (accruals). They are disclosed in Section 5 and limit the action.

> Disclaimer: not investment advice. The author is not a licensed investment adviser. Valuation models depend on assumptions, and actual outcomes may differ materially. Please make independent decisions based on your own financial position, tax situation, time horizon, and risk tolerance.
