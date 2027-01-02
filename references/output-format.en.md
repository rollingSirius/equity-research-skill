# Output Format and Readability Rules

Goal: deep does not mean hard to read. The readability of institutional research comes from **conclusions first, layered information, number conventions and visual anchors**. This file is required reading before writing the main text.

## 1. Report header (three parts)

In order: verdict box → tearsheet → expectations-gap table. Within 60 seconds the reader should have everything needed for the decision.

**Report language**: by default use the language of the user's request; if it is unclear, use the language the user and agent normally use in this conversation. When the user names a language, follow it. Titles, chapter names, missing-data markers, fact/judgment markers, disclaimers and chart notes must all use one language; an English report uses "My view", "Not obtained" and "Sources and timestamps". When a Chinese-speaking user writes in Traditional Chinese, the whole text and the packet's claims use Traditional; the checker accepts both scripts, and bound figures and conclusions switch to Traditional automatically.

**Verdict box** (a block quote, on the first screen after the title):

> **Intrinsic value view: Undervalued** | **1–3 month market trading direction: Upward bias** | **Investment action: Buy in tranches**
>
> (Valuation label from the calibration rule | Earnings credibility A | Confidence: Medium-high)
>
> One-sentence thesis: The market prices X as Y, but evidence Z shows...
>
> Fair value range $L–$H (current price $P, implied upside +a% ~ +b%) | Upside invalidation: ... | Downside invalidation: ...

**Tearsheet** (one-page table): price/market cap/52-week range/key multiples/moat/earnings credibility/Top1 catalyst/Top1 upside invalidation/Top1 downside invalidation, each row with source + timestamp.

**Direction discipline**: the intrinsic value view answers "what is it worth", the market trading direction answers "which variable is the market most likely to trade first over the next 1–3 months", and the investment action answers "what to do given the current odds and uncertainty". The three may differ, but must not be blended into one conclusion.

## 2. Writing chapters

- First line of every chapter: **"Key takeaways:" + ≤2 sentences of conclusion**. Give the answer before the argument, so a reader can scan the whole report from the takeaways alone.
- Paragraphs ≤5 lines; beyond that, split them or use a table. Be wary of 3 paragraphs in a row without a number; they are mostly empty talk.
- Separate "facts" and "My view" explicitly with markers; a judgment cites its evidence number or data.
- Keep charts and tables close: a table follows the discussion that cites it, not piled up at the end of the chapter.

## 3. Number conventions

- Use thousands separators; declare the currency symbol + unit once ("all figures in $B unless noted"); percentages keep 1 decimal place, and per-share valuations keep whole numbers or 1 decimal.
- **Precision matches uncertainty**: write DCF output as "$185–$240", not "$212.47". Pretending to be precise is false rigor.
- Use +/− signs for year-over-year/quarter-over-quarter changes; do not put negative numbers in parentheses.
- Every table has a "source/time" column or a table note.

## 4. Visuals (rendered as text, readable directly in Markdown)

**Football field valuation chart** (required in the valuation summary chapter):

```text
Reverse DCF (test)  │──market-implied──│
Scenario DCF           ▓▓▓▓▓▓▓▓▓ 170———225
Three-factor/EPV    ▓▓▓▓▓▓ 150———195
Relative valuation     ▓▓▓▓▓▓▓▓ 165———215
EVA/residual income   ▓▓▓▓▓▓▓ 160———205
Fair range   [L———————H]        price P ▼
```

Draw it to scale in a monospaced code block with ▓/─ characters; mark the current price with ▼. If the output is .docx/.xlsx, real charts may be used instead.

**Sensitivity heat marking**: in a 3×3 table, bold the cells above the current price, so that "under which assumptions is the price fair" is visible at a glance.

**Bridge tables** (revenue bridge/fair-value bridge): start → each driver (+/−) → end, one driver per row.

## 5. Deliverables

**Principle: the user receives only the report file itself**; all intermediate products (JSON, script output, CSV) are internal records and stay out of the delivery list.

| Product | Role | Notes |
|---|---|---|
| Nine-chapter report **PDF** | **Deliverable (default)** | Always deliver a PDF when the user has not named a format; convert from the .md source (pdf skill or md→PDF toolchain), and confirm the fonts and tables render for the report language |
| Report .md / .docx / .xlsx workbook | Deliverable (only when the user asks) | The xlsx workbook has four sheets: assumptions/DCF/scenarios/outputs (xlsx skill) |
| Tearsheet | Deliverable (embedded) | Embedded in the report header, not a separate file |
| Valuation assumptions JSON / packet | Internal record | DCF or industry model inputs, source facts, conclusion bindings and report_sha256; see research-contract.en.md for fields |
| Checker output | Internal record | A summary of the results goes in the report appendix |
| Financial CSV / raw script output | Internal record | Provided only when the user asks |

Before delivery, run `check_research_output.py --delivery --packet ... --report ... --financials ...`. After generating the PDF, use `research_delivery.py check-pdf` to check the text and conclusion and render all pages, then check fonts/tables/overlap page by page; the visual review record must be bound to the PDF's hash. When PDF tools are missing, state the limitation and deliver Markdown; do not claim the PDF passed. When the host has no attachment tool, give a link with the report's absolute path.

## 6. Length and density discipline

- Depth = information density × completeness of coverage, not word count. Check each chapter: "Which paragraph could go without loss to the reader?" If it can go, delete it.
- Reference size: full mode 6,000–12,000 Chinese characters (about the same content in English) + 15–25 tables; earnings mode 4,000–8,000 Chinese characters. Going over the limit usually means restating data instead of analyzing it.
- Put long raw data tables in the appendix; the main text holds only numbers used in the argument.

## 7. Confidence self-assessment (required at the end of chapter nine)

| Dimension | Score (high/medium/low) | Notes |
|---|---|---|
| Data completeness | | Share of key data obtained, Tier 1 coverage |
| Valuation convergence | | How far the methods' ranges overlap |
| Clarity of the expectations gap | | Whether the variant view is falsifiable |
| Earnings credibility | A/B/C/D | Output of the forensic module |
| **Overall confidence** | | Low confidence + a good label ≠ a large position |

## 8. Forecast traceability

- Every core forecast uses a range and a specific validation date; do not use sentences such as "positive in the long run" that can never come due.
- Record operating KPIs, the catalyst path, valuation multiples and share price/total return separately; a wrong price direction does not automatically mean the operating judgment was wrong, and the reverse also holds.
- When updating a report, keep old forecasts and their original timestamps, and only append the actual result, hit status, error attribution and model write-back.
- Keep records with `forecast_ledger.py freeze/review/due/verify`; definitions are in `market-path.en.md`. Keep retrospective imports and prospective registrations apart; do not compute a "true-value hit rate" for valuation ranges, and score trading direction by the same-period benchmark, costs and the complete price path.
- Use only these hit statuses: hit, partial hit, miss, not verifiable; "not verifiable" must explain the missing data or the postponed event.
