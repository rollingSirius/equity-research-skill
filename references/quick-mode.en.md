# Quick Mode

Quick mode answers one question on one page: **what does the current price require of the company, and is that demanding compared with what it has done recently?** The result is a preliminary lean, not a rating. It helps the user decide soon whether full research is worth doing; it does not replace full research.

## 1. When to use it

- Use it only when the user explicitly asks for something quick, for example "quick look", "quick take", "preliminary view" or "one-page view". "Is NVDA worth buying?" does not ask for speed, so it still gets full research by default.
- Also use it when the user asks for a quick look at results: say only what the latest period changed, and state that no deep earnings analysis was done.
- Once full research or deep earnings mode has started, do not switch to quick mode on your own because of time or missing data.
- In this mode, the discipline in Part 1 of `workflow.en.md` still applies, except the rule that the conclusion must give intrinsic value, trading direction and investment action together, which the preliminary lean replaces; Parts 2 to 4 are not carried out, and this file replaces them. Do not build a packet, register forecasts or run the `--delivery` check, and never write "passed the checks".

## 2. Steps

**2.1 Confirm the security.** Confirm the company, ticker and listing venue. If the name fits several companies, ask one short question first; if it is listed in several places and the user named none, choose the most actively traded one and say on the page which one you chose.

**2.2 Collect the minimum facts.** Look only for the items below, and stop when you have them. Record the source and date of each; write "Not obtained" for what you cannot find.

| Fact | Source requirement |
|---|---|
| Current price, quote time, currency | Quote source; a price more than 7 days old cannot be used |
| Latest share count, net debt or net cash | Latest company filing |
| Revenue for the last 4 fiscal years; operating cash flow, capital expenditure, stock compensation and net income for the last 3 fiscal years | Annual report or company results release; data aggregators may help you find it but cannot be the only source |
| Year-over-year revenue in the latest period, and the main change | Latest quarterly or half-year report |
| Revenue growth from company guidance or consensus | Company filing preferred; for consensus, state the provider and date |
| Date of the next results or other major event | Company announcement; write "expected" for an unconfirmed date |

If the original filing cannot be opened, two independent secondary sources with the same number may be used; state "not checked against the original filing" on the page. For A-shares, Hong Kong stocks and US-listed Chinese companies, also read sections 1, 2 and 8 of `markets-cn-hk.en.md`; give a VIE or ADR structure one sentence under risks.

**2.3 Check three warning signs.** Look only at whether each is present; do not assign an earnings-credibility grade:

1. Cumulative operating cash flow over the last 3 fiscal years is below 80% of cumulative net income. Not applicable to banks and insurers; check instead whether the latest capital or solvency ratio is close to the regulatory minimum.
2. Receivables in the latest period grew at least 15 percentage points faster than revenue, year over year. Not applicable to banks and insurers; check instead whether the non-performing loan ratio or reserves clearly worsened.
3. In the last 12 months there was a restatement, an auditor resignation, a modified audit opinion, or a regulator's investigation into financial reporting.

Give the number and source for any sign that is present; where no data was found, write "Not checked", never "no problem".

**2.4 Solve for what the price implies.** Do only one solve, and give no fair value, target price or upside.

- **Ordinary companies**: run `python scripts/dcf.py --config quick.json --language en`, using `implied_growth` to find the single revenue growth rate the price requires for 10 years in a row; the format is in section 3.
- **Banks and insurers**: implied ROE = g + price-to-book × (cost of equity − g). For banks prefer tangible book value (P/TBV), and compare with ROTCE; the two must use the same basis.
- **Equity REITs**: implied long-term growth in dividends per share = cost of equity − dividend yield. Compare it with recent growth in AFFO per share, and state the share of AFFO paid out as dividends.
- **Other cases**: for negative free cash flow, pharma companies without profits, miners and oil and gas producers, companies at a cyclical peak or trough, and holding groups that one cash flow cannot describe, write "Cannot tell", give the reason and suggest full research. Do not force a formula just to reach a conclusion.

Take the discount rate from section 2 of `cost-of-capital.en.md`, and compute once at each end of the range in the same currency; for Hong Kong stocks and ADRs of mainland businesses, replace the high end with the upper end of the HKD/USD range converted to RMB by the inflation gap, because low onshore rates alone make "Leans cheap" too easy to reach. g must not exceed the risk-free rate in the same currency. Compute the formulas for banks, insurers and REITs with one line of code, not in your head, and put the inputs on the page.

**2.5 Derive the lean by rule.** There are two reference values: what the company actually achieved over the last 3 years, and company guidance or consensus. Compare revenue growth for ordinary companies, ROE for banks and insurers, and growth in AFFO per share for REITs.

| Preliminary lean | Condition (top to bottom; the first match wins) |
|---|---|
| Cannot tell | Price, share count or cash flow data is missing, or it is one of the "other cases" in 2.4 |
| Leans expensive | The low end of the implied range is above both reference values |
| Leans cheap | The high end of the implied range is below both reference values, 2.3 shows no warning sign, and all three were checked; for ordinary companies the high end of implied revenue growth must also be ≤10%; for banks and insurers, ROE in the latest fiscal year must also not be lower than two years earlier |
| No clear lean | Everything else |

With only one reference value, "Leans cheap" and "Leans expensive" are not allowed; write "No clear lean" and say which value is missing. The 10% limit is this guide's judgment: high growth usually fades quickly, and fast recent growth does not show that it can last. The ROE condition for banks and insurers is also judgment and has not been tested on history: the solve gives a long-run ROE, and when ROE is falling, the recent level overstates the long-run one. Compare the latest year and two years earlier on the same basis; when the figure for two years earlier is missing, or this condition is what fails, write "No clear lean" and say why.

## 3. Config for the solve

The numbers below are synthetic and only show the format. Choose any unit for amounts, but use the same one throughout; `price` is in the quote currency and everything else in the statement currency, and when the two differ, add `fx_to_reporting` as in section 4 of `research-contract.en.md`.

```json
{
  "cash_flow_type": "FCFF",
  "price": 50.0, "currency": "USD", "price_currency": "USD",
  "shares": 2.0, "net_debt": 8.0,
  "wacc": 0.085, "terminal_g": 0.03,
  "rate_check": {"alternative": 0.10, "basis": "upper end of the US large-cap range", "risk_free": 0.05},
  "implied_growth": {"base_revenue": 40.0, "fcf_margins": [0.125, 0.15], "years": 10}
}
```

- `risk_free`: the risk-free rate in the same currency; the script stops when g is above it. The number in the example is not a current rate.
- `fcf_margins`: two values, the lowest and the highest free cash flow margin of the last 3 fiscal years.
- `base_revenue`: revenue of the latest fiscal year. The script assumes a constant free cash flow margin and perpetual growth at g after 10 years, with no margin change and no gradual slowdown.
- Free cash flow = operating cash flow − capital expenditure. When stock compensation exceeds 5% of revenue, also deduct it and say so on the page; otherwise the price looks cheaper than it is.

## 4. Page format

Reply in the conversation in Markdown, without a PDF; make a file only when the user asks, and keep "Preliminary" in its title and name. The page is at most 400 words in English, not counting the sources line. A Chinese page is at most 500 characters.

```markdown
# <Company> (<Ticker>): Preliminary Quick Look

> **Preliminary lean: <No clear lean>** · This is a quick look, not full research, and not a recommendation to buy or sell.
> <One sentence: what the price requires, and what the company has done recently.>

**Price <price>** (<time>) · Market cap <value> · Latest results <period>

| | Implied by the price (for 10 years) | Actual, last 3 years | Guidance or consensus |
|---|---|---|---|
| <Yearly revenue growth> | <a% to b%> | <c%> | <d%, period, source and date> |

**Strongest reason to like it**: <one, with a number>
**Biggest risk**: <one, with a number>
**Warning signs**: <for each of the three: not present / present, with the number / not checked>
**What would change this lean**: <one indicator, threshold and date>

**Not done**: fair value range, scenarios, earnings-credibility grade, peer comparison, <other important gaps>.
**Sources**: <name, date, link>

Shall I go on to the full research? It adds everything listed above, with a valuation range and an investment action.
```

- When the user asks "should I buy it?", say directly that quick mode does not answer buy or sell and gives only a preliminary lean. Do not write buy, sell, a target price, "undervalued" or "overvalued" on the page; those words belong to full research.
- Implied growth is a range; do not write a single number. When the lean depends on the discount rate, say so.
- Mark inference as "My view", apart from facts.

## 5. Moving on to full research

Once the user agrees, go back to Step 0 of `workflow.en.md` and carry out every step of full mode from the start.

- Sources already opened may be used again, but fetch the price again and recheck every number to the standard of full mode.
- The quick look does not count as a previous report or as a registered forecast. Treat the full research as first coverage.
- The preliminary lean must not influence the assumptions of the full research. If the two conclusions differ, explain why in one sentence in chapter one.
