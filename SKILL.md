---
name: equity-research
description: >-
  研究具名上市公司、估值或深度分析财报，覆盖美股、港股、A股及 A/H、VIE/ADR。
  Use for single-stock research, valuation, earnings deep dives, and updates to a prior investment thesis.
  只要出现公司名或股票代码加投研意图就应触发，例如“帮我看看 NVDA 值不值得买”、估值/护城河/目标价/多空逻辑、
  财报/业绩会/指引，或 "is this stock a buy", fair value, price target, 10-Q/10-K, earnings call。
  Also gives a one-page preliminary look, only when the user asks for a quick one (“快速看一下”, "quick take").
  Produces source-bound research, deterministic valuations and reviewable forecasts in Chinese or English.
  Not for quote-only requests, portfolio allocation, macro-only commentary or trade execution.
---

# 个股投资研究报告 · Equity Research

中文和英文各有一套完整的流程与指南，内容相同。本文件只用来选语言，不含研究规则。
The full workflow and guides exist in Chinese and in English, with the same content. This file only selects the language; it holds no research rules.

| 报告语言 Report language | 现在完整读取 Read in full now | 其余指南 Other guides |
|---|---|---|
| 中文（简体或繁体） | `references/workflow.md` | `references/<name>.md`、`industries/<slug>.md` |
| English, and every other language | `references/workflow.en.md` | `references/<name>.en.md`, `industries/<slug>.en.md` |

1. **按报告语言选，不按公司或市场选。** 用户指定了报告语言就用它；没有指定，就用用户提问或当前对话的语言。
   **Choose by report language, not by company or market.** Use the report language the user names; otherwise use the language of the request or the conversation.
2. **每份报告只加载一套。** 不要打开另一种语言的同名文件。用户中途更换报告语言时，重新读取另一套。
   **Load only one set per report.** Do not open the same file in the other language. If the user changes the report language midway, read the other set from the start.
3. **读不到 workflow 文件时，停下并告诉用户。** 不要只凭本文件写研报。
   **If the workflow file cannot be read, stop and tell the user.** Do not write a report from this file alone.
