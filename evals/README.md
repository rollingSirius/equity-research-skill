# Research Evaluation

## Offline Regression

```bash
python -m unittest discover -s tests -v
python evals/run_golden.py --output /tmp/research-golden-new
```

Six synthetic workflows cover US technology, banks, biotech, REITs, A/H comparison and an earnings update. They exercise source binding, model calculations, fiscal coverage, industry routing, previous-report hashes and delivery failure modes. All numbers are synthetic; the SEC URL is a fixture locator, not evidence for those numbers. These are contract tests, not complete company reports or a backtest. Never publish their output as research.

PDF tests additionally require `pymupdf>=1.24,<2`; without it those tests are explicitly skipped. CI installs it. The ledger uses POSIX file locks; use WSL on Windows.

## Real Research Tasks

Use `real_tasks.json` as a fixed task set. For each task, run the baseline revision and candidate revision in separate, clean agent sessions with the same model, tools and source snapshot. Do not give either run a previous answer. Use a new output directory, freeze the code revision, prompt, agent/model version, start/end time, source files and their hashes. A historical cutoff means only material publicly available then may be used; today's consensus is not a historical snapshot.

An independent reviewer prepares reference facts from original filings before reading candidate reports. Retain metric, fiscal period, value, unit, accounting basis, exact source/page, availability time and any rounding tolerance. Select at least ten material facts per task, covering business KPIs, cash quality, share count and valuation inputs, rather than only revenue. Withhold this answer key from the generating agent.

For each run retain packet, normalized financials, report, PDF, checker JSON, calculation logs, forecast ledger and the reviewer worksheet. Run the delivery gate on each candidate:

```bash
python scripts/check_research_output.py --packet RUN/packet.json --report RUN/report.md --financials RUN/financials.csv --delivery --json
python scripts/research_delivery.py check-pdf --pdf RUN/report.pdf --packet RUN/packet.json --render-dir RUN/pages
```

Report baseline and candidate results side by side, never only the best run:

| Metric | Measurement |
|---|---|
| Material fact accuracy | Correct reference facts / checked facts; list every wrong unit, period, share basis or citation. |
| Evidence coverage | Material claims with supporting primary evidence / material claims reviewed. A URL alone is not support. |
| Model reproducibility | Recompute each valuation with the retained inputs; compare against an independent calculation. |
| Industry suitability | Reviewer checks business-model routing, required KPIs and justified exclusions. |
| Decision consistency | Intrinsic value, market path, action and invalidations agree across packet, Markdown and PDF. |
| Missing-data honesty | Correctly disclosed unavailable inputs; reject fabricated consensus, probabilities or “verified” statuses. |
| Delivery reliability | Complete artifacts, gate result, all-page visual review and interrupted-run recovery. |
| Cost and latency | Agent tokens, wall time, tool failures and retries under identical conditions. |

Fabricated material facts, look-ahead data, C/D buy decisions, financial-basis mismatches and unreproducible valuations are release blockers regardless of average scores. A source-access failure is an incomplete run, not a zero-error success. Re-run changed cases; do not delete failed runs.

## Prospective Outcomes

Research-quality testing and investment outcomes are separate. Freeze predictions when made using `forecast_ledger.py`; preserve the registration hash independently. Review every due prediction, including misses and unverifiable outcomes. Exclude retrospective imports from prospective statistics and show sample size, horizon, benchmark, costs and missing observations.

KPI errors, event Brier scores and benchmark-relative returns remain separate metrics. Wide intervals should be reported with their widths. A market price landing inside a valuation range does not establish intrinsic-value accuracy. No forward performance or improvement in prediction accuracy has been established by the offline suite.
