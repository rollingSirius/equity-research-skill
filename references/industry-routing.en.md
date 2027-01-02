# Industry Appendix Selection and Execution Rules

This file is the only human-readable entry point for industry classification. First locate the company's main profit pool in the value chain, then read the matching appendix; do not choose mechanically from a company label or GICS name.

## 1. Selection protocol

1. Choose one primary appendix by value contribution over the next 3–5 years, judged jointly by revenue share, normalized profit, invested capital and valuation weight.
2. Load a secondary appendix only when that business would change the KPIs, cash-flow model or valuation method; usually one.
3. For multi-business groups (three or more segments each worth roughly 10% or more of the valuation, or a holding company), value by segment (SOTP), using the matching appendix for each important segment, with at most three secondary appendices. Smaller segments are only explained in the text, with no further appendix. Write `manifest.secondary_industries` in the packet; the checker verifies the KPIs of each one. Net debt, minority interests and outside stakes all go in `equity_bridge`; see section 7 of `valuation-methods.en.md`.
4. When nothing matches fully, choose the appendix whose economic model is closest, and state in the report how it was adapted and what it does not cover.
5. Table names, field names and required conclusion sentences in the industry appendices are semantic requirements. Translate them fully into the report language; Chinese template labels must not remain in an English report, or the reverse.

## 2. Routing matrix

| Primary appendix | Scope | Main valuation methods | Required KPIs | Common secondary appendices |
|---|---|---|---|---|
| [SaaS](../industries/saas.en.md) | Subscription or usage-based software | Reverse DCF, DCF, EV/ARR | NRR/RPO, acquisition efficiency, Rule of 40 | Internet/platforms, hardware |
| [Semiconductors](../industries/semiconductors.en.md) | Chips, foundry, equipment, materials, EDA/IP, packaging and test | Through-cycle DCF, EV/EBITDA, P/E | Inventory cycle, ASP/units, yield/utilization | Hardware, industrials |
| [Banks](../industries/banks.en.md) | Licensed banks that take deposits and bear credit risk | Residual income, P/TBV-ROTCE | NIM, deposit beta, credit cost, CET1 | Payments/fintech, capital markets |
| [Insurance](../industries/insurance.en.md) | P&C, life, health, reinsurance | P/B-ROE, P/EV, residual income | combined ratio/VNB, reserves, solvency | Capital markets |
| [Pharma](../industries/pharma.en.md) | Centered on drug development and commercialization | Per-asset rNPV, SOTP | PoS, catalysts, LOE, cash runway | Healthcare services |
| [Healthcare services/medtech/CRO-CDMO](../industries/healthcare-services.en.md) | Hospitals, clinics, devices, diagnostics, outsourced R&D and manufacturing | DCF, EV/EBITDA, SOTP | Volume/utilization, reimbursement, orders/unit economics | Pharma, industrials |
| [Consumer](../industries/consumer.en.md) | Brands, retail, restaurants, consumer goods | DCF, P/E, EV/EBITDA | Volume and price/mix, same-store sales, sell-through, inventory | Internet/platforms, hardware |
| [Energy](../industries/energy.en.md) | Upstream oil and gas, midstream, refining and integrated energy | Asset NAV, cycle DCF | Reserves/decline, full-cycle cost, hedging | Utilities, chemical-type industrials |
| [Utilities](../industries/utilities.en.md) | Regulated water, power and gas, competitive generation, long-term contracted infrastructure | rate-base, DDM, DCF | allowed/earned ROE, funding, customer bills | Energy, REIT |
| [Internet/platforms](../industries/internet-platform.en.md) | Advertising, e-commerce, local services, platform internet companies | Segment SOTP, DCF | User engagement, monetization rate, GMV/take rate | Payments, SaaS, media and gaming |
| [Payments/fintech](../industries/payments-fintech.en.md) | Card networks, merchant acquiring, wallets, BNPL, trading platforms | DCF, EV/revenue, P/E | TPV, net take rate, loss vintage | Banks, capital markets |
| [Capital markets infrastructure](../industries/capital-markets.en.md) | Asset managers, exchanges, brokers, rating agencies | DCF, P/E, AUM/volume-driven | AUM/net flows or trading volume, fee rates, capital | Banks, payments |
| [Real estate/REIT](../industries/reits.en.md) | Equity REITs, mREITs, developers | NAV, P/AFFO, DDM | FFO/AFFO, same-store NOI, cap rate, debt-maturity wall | Utilities, banks |
| [Industrials/machinery](../industries/industrials.en.md) | Equipment, automation, aerospace, engineered manufacturing | Mid-cycle DCF, EV/EBITDA | Orders, book-to-bill, backlog, aftermarket | Semiconductors, hardware |
| [Telecom](../industries/telecom.en.md) | Mobile/fixed operators, towers, satellite communications | DCF, SOTP, dividend yield | ARPU/churn, capex, spectrum, dividend coverage | REIT, media |
| [Autos/EV](../industries/autos-ev.en.md) | Vehicle makers and companies built around vehicle economics | Cycle DCF, SOTP | Per-vehicle economics, breakeven volume, inventory/runway | Hardware, consumer |
| [Metals/mining](../industries/metals-mining.en.md) | Miners and explorers/developers | Per-mine NAV, option methods | AISC/cost curve, reserves, mine life | Industrials, energy |
| [Airlines/transport](../industries/transport.en.md) | Airlines, airports, rail, shipping, express and logistics | Cycle DCF, NAV, EV/EBITDA | Unit revenue/cost, load factor, capacity orderbook | Utilities, REIT |
| [Gaming/media/content IP](../industries/media-gaming.en.md) | Games, film and TV, music, publishing, streaming, IP licensing | IP SOTP, DCF, EV/subscriber | Users/audience, payers, content ROI, amortization | Internet/platforms, consumer |
| [Hardware/consumer electronics/AI servers](../industries/hardware.en.md) | Equipment, devices, servers and hardware systems | Cycle DCF, EV/EBITDA, SOTP | units/ASP/BOM, inventory, customer and supplier concentration | Semiconductors, SaaS, industrials |

## 3. Usable primary data entry points

These entry points help locate original data quickly. For a specific company, local regulatory filings, company IR and notes with complete definitions still come first.

| Industry | Official or primary entry point |
|---|---|
| General company filings | [SEC EDGAR](https://www.sec.gov/edgar/search/) · [HKEXnews](https://www.hkexnews.hk/) · [CNINFO](https://www.cninfo.com.cn/) |
| SaaS / internet / consumer / hardware | Company IR and regulatory filings; user or channel data is supporting evidence only |
| Semiconductors | [WSTS](https://www.wsts.org/) · [SIA](https://www.semiconductors.org/) · [SEMI](https://www.semi.org/en/market-data) |
| Banks / payments | [FDIC BankFind Suite](https://banks.data.fdic.gov/bankfind-suite/) · [FFIEC CDR](https://cdr.ffiec.gov/public/) · [BIS payments](https://www.bis.org/statistics/payment_stats.htm) · [People's Bank of China](https://www.pbc.gov.cn/) |
| Insurance | [NAIC](https://content.naic.org/industry/financial-data) · [EIOPA statistics](https://www.eiopa.europa.eu/tools-and-data/insurance-statistics_en) · [National Financial Regulatory Administration (China)](https://www.nfra.gov.cn/) |
| Pharma / healthcare | [ClinicalTrials.gov](https://clinicaltrials.gov/) · [FDA databases](https://www.fda.gov/drugs/drug-approvals-and-databases) · [CMS datasets](https://data.cms.gov/) · [NMPA](https://www.nmpa.gov.cn/) |
| Energy / utilities | [EIA](https://www.eia.gov/) · [FERC eLibrary](https://elibrary.ferc.gov/eLibrary/search) · [NERC](https://www.nerc.com/) |
| Capital markets | [SEC Investment Adviser Public Disclosure](https://adviserinfo.sec.gov/) · [FINRA statistics](https://www.finra.org/rules-guidance/guidance/reports-studies) · [CFTC market data](https://www.cftc.gov/MarketReports/index.htm) |
| Real estate / REIT | Company supplemental packages · [Nareit data](https://www.reit.com/data-research) · local land and property registration data |
| Telecom | [FCC reports and data](https://www.fcc.gov/reports-research) · [Ofcom data](https://www.ofcom.org.uk/research-and-data/) · [MIIT statistics (China)](https://www.miit.gov.cn/gxsj/index.html) |
| Autos | [NHTSA](https://www.nhtsa.gov/data) · [ACEA](https://www.acea.auto/figure/) · [China Association of Automobile Manufacturers](https://www.caam.org.cn/) |
| Metals / mining | [USGS mineral statistics](https://www.usgs.gov/centers/national-minerals-information-center) · [LME market data](https://www.lme.com/en/market-data) · [CME metals](https://www.cmegroup.com/markets/metals.html) |
| Airlines / transport | [IATA economics](https://www.iata.org/en/publications/economics/) · [BTS](https://www.bts.gov/) · [State Post Bureau of China](https://www.spb.gov.cn/) |
| Gaming / media | [Steamworks statistics](https://store.steampowered.com/stats/) · [FCC media data](https://www.fcc.gov/media) · local publishing, broadcasting and film regulators |

Paid databases or trade media can help find leads, but must not replace original sources that can be obtained. For every citation, record the URL, publication date, data period, definition and retrieval date.

## 4. Forecast registration and review

Industry conclusions must be written as trackable forecasts, not broad opinions. Record at least the following for each core forecast:

| Field | Requirement |
|---|---|
| Forecast object | A specific KPI, price, margin, event or valuation variable |
| Baseline and cutoff date | State the current value, period and source |
| Forecast range and horizon | Give a range, direction and specific validation date |
| Drivers and leading indicators | 2–4 observable variables with thresholds |
| Invalidation conditions | Define upside and downside invalidation separately |
| Review result | Hit / partial hit / miss / not verifiable |
| Error attribution | Data, timing, model, exogenous shock or wrong thesis |
| Model write-back | Adjust assumptions, scenario probabilities or data sources; the original forecast must not be rewritten afterwards |

When updating a report, keep old forecasts and their timestamps and add review rows. A share price change is only one of the market outcomes and cannot by itself prove an operating forecast right or wrong; operating KPIs, the catalyst path, valuation multiples and total return must be reviewed separately.
