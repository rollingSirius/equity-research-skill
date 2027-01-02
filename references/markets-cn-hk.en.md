# Handbook for Non-US Markets: A-Shares / Hong Kong / A+H Dual Listings

Applies when the stock is listed on the Shanghai Stock Exchange (SSE), Shenzhen Stock Exchange (SZSE) or Hong Kong Exchange (HKEX). US stocks still follow the main handbook `data-sources.en.md`; this file covers only the differences. **Dual-listed (A/H) stocks get a side-by-side comparison and separate conclusions for each market by default**, unless the user clearly wants only one side.

Contents:
1. Ticker, market and quote source validation
2. Primary disclosure sources
3. Morningstar and third-party data
4. Fiscal year and accounting basis
5. A/H premium module (mandatory for dual listings)
6. Market differences in valuation and conclusions
7. Checklist of common pitfalls

---

## 1. Ticker, market and quote source validation

**Ticker rules**: A-shares have 6 digits (600xxx/601xxx/603xxx = Shanghai Main Board, 000xxx/001xxx = Shenzhen Main Board, 002xxx = former SME Board, 300xxx = ChiNext, 688xxx = STAR Market); Hong Kong stocks have 4–5 digits (such as 0700, 2050, 9988). The same company has different A and H codes (example: Sanhua Intelligent Controls 002050.SZ and 2050.HK); confirm the primary listing, currency, share count and quote separately on each side, and do not assume one query resolves both.

**Quote source priority**: exchange and statutory disclosure platforms > authorized professional quote/data terminals > available broker connectors > cross-check of two public quote pages. For A-shares, check the Shanghai, Shenzhen and Beijing exchanges and mainstream professional data platforms; for Hong Kong stocks, check HKEX, professional data platforms and public quote pages. Label every price with time, currency, intraday/close and delay status.

If using IBKR or another broker connector, validate as follows:
- Hong Kong stocks/H-shares: `country_code` is `HK` (or the description contains HKEX/SEHK), `exchange` is normally `SEHK`, currency HKD.
- A-shares (international accounts through the northbound Stock Connect channel): `exchange` is often a Connect channel code such as `SEHKNTL` (Shanghai Connect) / `SEHKSZSE` (Shenzhen Connect); **rely on what `search_contracts` returns, and do not hard-code from memory**; currency CNH/CNY.
- The traps are the same as for US stocks: different companies with the same name, duplicate GDR/ADR listings (some A-share companies have Swiss/London GDRs or US ADRs), and leveraged products around popular stocks. The conversion ratio between ADRs and ordinary shares (such as 1 ADR = n shares) must be converted explicitly when comparing prices.
- If the connector cannot resolve an A-share contract or the account has no northbound access, switch directly to the exchange, a professional data platform or a public quote page; do not ask the user to install IBKR, and do not stop because a broker connection is missing.

**Quote basis**: A-shares have ±10%/±20% daily price limits and T+1; Hong Kong has no price limits, T+0 trading and T+2 settlement; note these differences when comparing intraday volatility and liquidity. Convert turnover to one currency before comparing.

## 2. Primary disclosure sources

| Market | Statutory disclosure platform | Key documents |
|---|---|---|
| A-shares | CNINFO cninfo.com.cn (statutorily designated); exchange sites sse.com.cn / szse.cn | Annual/semi-annual/quarterly reports, earnings previews and flash reports, prospectuses, replies to inquiry letters, equity incentive and share-reduction announcements |
| Hong Kong | HKEXnews (hkexnews.hk) | Annual/interim reports, profit warnings, circulars, disclosure of interests (DI), prospectuses |

**Sourcing order for Hong Kong stocks** (move to the next item only when the previous one cannot be obtained, and state in the source list which item was used):

1. Results announcement PDF on HKEXnews: `www1.hkexnews.hk/listedco/listconews/sehk/year/monthday/number.pdf`. This is the statutory original, with segments, share count and cash flow. A search engine can find the direct link with "company name + year + results announcement + hkexnews"; first confirm the file belongs to the target company, because companies in one group (such as a holding company and its listed subsidiary) are easily confused.
2. Annual/interim report PDF on HKEXnews: the notes on commitments, contractual arrangements (VIE), segment assets and shareholding details are normally missing from the results announcement. The file is long, and web tools often keep only the first part; if the notes cannot be read, write that they were not obtained, and do not pass off a second-hand account as checked.
3. The same document on the company's IR site. PDFs or dynamic pages on some IR sites come back empty; an empty result does not mean it was not disclosed, so switch to items 1 and 2.
4. The newswire version of the company's press release (such as PR Newswire Asia): suitable for KPIs and Non-GAAP reconciliation; it cannot replace the notes.
5. Aggregators are for cross-checking only.

**Hong Kong share count**: take the current share count from the latest Next Day Disclosure Return or Monthly Return (in the "announcements" category on HKEXnews), not an aggregator's old number. Shares bought back but not yet cancelled still count in the return's closing balance ([HKEX form notes](https://www.hkex.com.hk/-/media/HKEX-Market/Listing/Rules-and-Guidance/Other-Resources/Annotated-Next-Day-Disclosure-Return/annotnddr.pdf)); deduct them separately for valuation, then add back options and share awards on a diluted basis.

**Hong Kong disclosure deadlines** (Main Board): annual results within 3 months of the year-end, annual report within 4 months; interim results within 2 months of the period-end, interim report within 3 months ([HKEX](https://www.hkex.com.hk/Listing/Explore-By-Role/Listed-Issuers/Equity-Securities?sc_lang=en)). Quarterly results are mostly voluntary and usually unaudited.

Key differences:
- A-shares have an **earnings preview/flash report** system (an important forward signal before the formal results, with no US equivalent); Hong Kong has a **profit warning** system. Both must be checked for the catalyst chapter.
- Segments and customer concentration: for A-shares, read "discussion and analysis of operations" in the annual report + notes to the audited statements; Hong Kong annual reports follow the HKFRS/IFRS segment note. Hong Kong interim reports are often less detailed than annual reports.
- Shareholders and governance: for A-shares, read the top ten shareholders/free-float shareholders (quarterly) and pledge announcements; for Hong Kong, read HKEXnews disclosure of interests (5% line) and changes in directors' holdings (the role Form 4 plays in the US).
- Results calls: most A-share companies have no English transcript; search for the Chinese minutes or record of the results briefing; large Hong Kong companies usually have Chinese and English results materials (company IR page).

## 3. Morningstar and third-party data

- The exchange segment of a Morningstar URL uses the MIC code: Hong Kong `xhkg`, Shanghai `xshg`, Shenzhen `xshe`. Example: `morningstar.com/stocks/xhkg/00700/quote`.
- **Coverage warning**: Morningstar's analyst coverage of A-shares/Hong Kong stocks is far thinner than for US stocks; many have only a Quantitative Rating and no analyst fair value. The two mean different things, and the report must state which one it is; if there is neither, the fair-value anchor is missing: write "Not obtained" and fill in with other methods, without forcing it.
- For analyst consensus, prefer platforms that show the number of analysts and the statistics date, such as FactSet, LSEG, Bloomberg, S&P Capital IQ, Visible Alpha, Wind and Choice; without access, use East Money/Tonghuashun summaries for A-shares, and aastocks, Futu public pages and ET Net for Hong Kong stocks. Cross-check at least two aggregators.
- To cross-check financial data, use Wind, Choice, Tonghuashun, Lixinger, East Money, aastocks, Futu and others; **the original filings on CNINFO/the exchanges/HKEXnews always prevail**.

## 4. Fiscal year and accounting basis

- A-shares: the calendar year is mandatory (12-31 year-end), so there is no US-style fiscal-year mismatch trap; but note that **quarterly reports are unaudited and semi-annual reports are generally unaudited**, so data reliability varies.
- Hong Kong: no mandatory year-end. 12-31 is the most common, and **3-31 is also common** (such as Lenovo); companies such as Hang Seng/HSBC have their own conventions. Always check the year-end before doing year-over-year comparisons and annualizing for valuation.
- Standards: A-shares use CAS (largely converged with IFRS but with differences, such as financial instruments and the presentation of government grants); Hong Kong uses HKFRS/IFRS. A and H reports under the same framework have broadly the same consolidated basis, but **the A-share and H-share annual reports may differ in disclosure detail and segment definitions**; reconcile against the more detailed one.
- Currency: A-share statements are in CNY; mainland companies listed in Hong Kong mostly report in CNY and trade in HKD; for valuation, convert at the reporting-date exchange rate and label it.

## 5. A/H premium module (mandatory for dual listings)

**Definition of the premium**: `A/H premium = A-share price × (CNY→HKD rate) ÷ H-share price − 1`. Positive means the A-share is more expensive.

Four things are mandatory:
1. **Current premium + historical percentile**: calculate the current premium and compare it with the distribution of this stock's own premium since listing (percentile); for the overall market level, use the **Hang Seng Stock Connect China AH Premium Index (HSAHP)** as the reference, and judge whether the premium is "stock-specific" or "market level".
2. **Attribute it to structural causes**: liquidity differences (average daily turnover in both markets), investor structure (retail share in A-shares vs. institutions/southbound in Hong Kong), capital controls (arbitrage cannot be fully executed, so the premium can persist; **do not treat the premium as an arbitrage that must converge**), and inclusion in Stock Connect (after inclusion, southbound money usually compresses the premium).
3. **Dividend tax adjustment**: mainland individuals holding H-shares through Stock Connect pay 20% dividend tax (red chips have another basis); non-residents holding H-shares directly generally pay 10%. For high-dividend stocks, compare after-tax dividend yields; part of the H-share's "cheapness" will be eroded, so quantify it.
4. **Separate conclusions for each market**: the chapter nine conclusion must list them separately (example: "H-share undervalued → buy; A-share at X% premium, a historical high → avoid, and existing holders may consider switching from A to H"). Giving one vague "the company is undervalued" is prohibited.

A/H comparison table skeleton (placed at the end of chapter six of the report):

| Item | A-share | H-share | Notes |
|---|---|---|---|
| Ticker / exchange | | | |
| Current price (local currency) | | | Timestamp |
| Premium after conversion | (A to H: ___%) | — | State the rate and when it was taken |
| Historical percentile of the premium | | — | Since listing / last 5 years |
| Average daily turnover (same currency) | | | Liquidity difference |
| Eligible for Stock Connect | — | | |
| After-tax dividend yield | | | Includes dividend tax adjustment |
| **Conclusion by market** | | | |

## 6. Market differences in valuation and conclusions

- Use separate reference groups for relative valuation: compare A-shares with all A-shares/the Shenwan industry median, and Hong Kong stocks with the Hang Seng Index/industry and international peers; the two markets have long had different multiple centers, and **mixing reference groups is a common error**.
- DCF parameters: the discount rate follows the main place of business (RMB cash flows from mainland business use the CNY risk-free rate + the China ERP, regardless of listing venue; a reference range in HKD/USD must be converted first, see section 2 of `cost-of-capital.en.md`); for A/H, use one company-level DCF to obtain the enterprise value, then **convert the per-share value for each market and compare it with each price**: one intrinsic value, two prices.
- Hong Kong liquidity discount: small-cap/low-turnover Hong Kong stocks normally trade at a discount; treat it as a risk item in the conclusion rather than cutting fair value directly (unless liquidity is poor enough to affect exit).
- Sell-side target prices: Hong Kong has more foreign broker coverage and more comparable targets; A-share sell-side "buy" ratings are so common that the rating distribution carries little information, so focus on the direction of earnings revisions rather than the rating.

## 7. Checklist of common pitfalls

- Comparing P/E directly as if the H-share were "the US dollar version of the A-share": currency, dividend tax and investor structure are all unaligned.
- Missing filings on CNINFO because of a changed short name or former name: fall back to searching by stock code.
- Risk of Hong Kong stocks with frequent "share consolidations/rights issues" that dilute minorities: the governance chapter must check the history of capital operations (rights issues, consolidations, large placings).
- Treating northbound/southbound holding percentages as the whole of "foreign/mainland sentiment": they are only the visible part.
- The rhythm of goodwill and impairments in A-shares, and property revaluation gains and losses in Hong Kong: non-recurring items distort "operating profit"; remove them before reading the five-year trend table.

## 8. Structural risks of US- and Hong Kong-listed Chinese companies: VIE / ADR (mandatory)

Clear the structure first, before valuation: structural risk is a coefficient applied to the whole valuation, not one line in the risk list.

**Five mandatory checks**:
1. **VIE structure**: shareholders hold a Cayman shell with **contractual control** over the VIE, not equity. Check: which business revenue/profit flows through the VIE (licensed businesses usually all do), that the enforceability of the contracts has never been fully tested in a Chinese court, and how the wording of the VIE section in the 10-K/annual report risk chapter changes year by year.
2. **Cash channel**: every step of profit from the onshore entity → WFOE → Cayman → shareholders (service-fee transfers, dividend withholding tax, foreign exchange controls); disclose layer by layer "in which entity, in what currency, and whether it can leave the country" for cash on the books. Consolidated group cash ≠ cash available for buybacks/dividends.
3. **Delisting and regulation**: HFCAA audit inspection status and PCAOB inspection compliance; whether a dual primary listing (Hong Kong) is complete (convertibility = delisting hedge); the business's exposure to China's data security/overseas listing review.
4. **Governance**: dual-class shares, the gap between the founder's control and economic interest, and how weak minority remedies in a Cayman company really are.
5. **ADR mechanics**: ADR ratio, custody fees, and the price gap and conversion friction against the Hong Kong ordinary shares.

**Handling rule**: price structural risk explicitly with **scenario probabilities** (such as giving a probability to "contractual control fails/delisting cannot be hedged" as a tail scenario), or apply an explicit discount to the fair value range and state the percentage and basis; mentioning it once in the risk chapter while giving full valuation is prohibited. For companies that have completed a dual primary listing in Hong Kong and hold their cash mainly in distributable entities, the discount can narrow markedly; the reason must be written down all the same.
