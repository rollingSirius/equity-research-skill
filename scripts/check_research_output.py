#!/usr/bin/env python3
"""equity-research skill · 财务/估值一致性检查器

用法：
    python scripts/check_research_output.py --report report.md --assumptions valuation.json
    python scripts/check_research_output.py --financials financials.csv
    python scripts/check_research_output.py --demo

输入都是可选的；脚本会检查已提供文件中可复算的内容。仅使用 Python 标准库。
"""

import argparse
import csv
import json
import math
import os
import re
import sys
import tempfile
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple
from financial_periods import period_key, previous, validate_periods, gaps
from report_contract import tables, populated, report_problems, validate_packet, clause_labels, verdict_labels
from research_common import read_json, timestamp, iso_date, source_url, reporting_price
from dcf import validate_config
from industry_valuation import calculate as industry_calculate


SEVERITY_RANK = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
MISSING_DATA_MARKERS = ["未获取到", "not obtained", "not available", "unavailable", "not disclosed", "not found"]
JUDGMENT_MARKERS = ["我的判断", "my view", "my judgment", "my assessment", "assessment:"]
SOURCE_MARKERS = ["数据来源", "来源", "sources and timestamps", "data sources", "sources", "source:"]
CAPEX_SPLIT_MARKERS = [
    "维护性 capex", "维护性资本开支", "成长性 capex", "成长性资本开支", "维护性/成长",
    "maintenance capex", "maintenance capital expenditure", "growth capex", "growth capital expenditure",
    "maintenance/growth", "maintenance / growth", "maintenance and growth cap", "maintenance versus growth", "maintenance vs. growth",
]
INDUSTRY_RULES_PATH = os.path.join(os.path.dirname(__file__), "..", "references", "industry-rules.json")
ZH_TEMPLATE_MARKERS = ["本章要点", "我的判断", "未获取到", "数据来源与时间戳", "必写结论句", "估值假设表"]
EN_TEMPLATE_MARKERS = ["key takeaways:", "my view:", "not obtained", "sources and timestamps", "disclaimer: not investment advice"]


@dataclass
class Issue:
    severity: str
    code: str
    message: str
    detail: str = ""
    file: str = ""

    def line(self) -> str:
        loc = f" [{self.file}]" if self.file else ""
        detail = f"\n    {self.detail}" if self.detail else ""
        return f"[{self.severity}] {self.code}{loc}: {self.message}{detail}"


def add(issues: List[Issue], severity: str, code: str, message: str, detail: str = "", file: str = "") -> None:
    issues.append(Issue(severity, code, message, detail, file))


def load_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def load_json(path: str) -> Dict:
    return read_json(path)


def norm_key(value: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", value.strip().lower())


def parse_number(value) -> Optional[float]:
    if value is None:
        return None
    if isinstance(value, bool): return None
    if isinstance(value, (int, float)):
        if not math.isfinite(value):
            return None
        return float(value)
    s = str(value).strip()
    if not s or s in {"-", "—", "N/A", "NA", "n/a", "未获取到", "not obtained", "not available"}:
        return None
    mult = 1.0
    if s.endswith("%"):
        mult = 0.01
        s = s[:-1]
    s = s.replace(",", "").replace("$", "").replace("￥", "").replace("¥", "")
    s = s.replace("倍", "").replace("x", "").replace("X", "")
    if s.startswith('(') and s.endswith(')'): s = '-' + s[1:-1]
    m = re.fullmatch(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?", s)
    if not m:
        return None
    value = float(m.group(0)) * mult
    return value if math.isfinite(value) else None


def pct(value: float) -> str:
    return f"{value:.1%}"


def close_enough(a: float, b: float, rel_tol: float = 0.015, abs_tol: float = 0.02) -> bool:
    return abs(a - b) <= max(abs_tol, rel_tol * max(abs(a), abs(b), 1.0))




def has_any(text: str, patterns: Sequence[str]) -> bool:
    lower = text.lower()
    return any(pattern.lower() in lower for pattern in patterns)


def normalize_terms(text: str) -> str:
    """Lower case, one space for hyphens/whitespace, US spelling for -isation/-ise words used in KPI names."""
    text = re.sub(r"[\s\-‐‑–]+", " ", text.lower())
    return re.sub(r"(amort|capital|util|monet|normal)is(?=ation|e|ing)", r"\1iz", text)


def has_term(text: str, terms: Sequence[str]) -> bool:
    """Whole-word match for Latin terms ("tac" must not hit "contact"); substring match for Chinese terms."""
    haystack = normalize_terms(text)
    for term in terms:
        term = normalize_terms(term)
        left = r"(?<![a-z0-9])" if re.match(r"[a-z0-9]", term) else ""
        right = r"(?:s|es)?(?![a-z0-9])" if re.search(r"[a-z0-9]$", term) else ""
        if re.search(left + re.escape(term) + right, haystack):
            return True
    return False


SOURCE_HEADING = re.compile(r"(?:来源|sources?)(?:与|和|及| and | &|清单|列表|复核| check| list|\s*$)", re.I)
SOURCE_COLUMN = re.compile(r"来源|出处|\bsources?\b", re.I)


def without_source_sections(text: str) -> str:
    """Drop source lists: a source title that mentions a KPI is not evidence that the KPI is reported."""
    kept, skip_level, fenced = [], 0, False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        heading = None if fenced else re.match(r"(#+)\s+(.*)", line)
        if heading:
            level = len(heading[1])
            if skip_level and level <= skip_level:
                skip_level = 0
            if not skip_level and SOURCE_HEADING.search(heading[2].strip()):
                skip_level = level
        if not skip_level:
            kept.append(line)
    return "\n".join(kept)


def bare_missing(cell: str) -> bool:
    """True for an unexplained "not obtained". "Not disclosed" or added words already say why."""
    plain = re.sub(r"[*_`]", "", cell).strip(" .。").lower()
    return not populated(cell) or plain in {"not obtained", "not available", "unavailable", "not found", "未获取到"}


def kpi_group_status(parsed_tables, terms: Sequence[str]) -> str:
    """reported (a value, or a gap with its reason) / unexplained (named, no value or reason) / absent."""
    named = False
    for header, rows in parsed_tables:
        for row in rows:
            if len(row) != len(header):
                continue
            # A KPI name inside a source column is a citation; its text can still explain a gap.
            named_at = [i for i, (h, c) in enumerate(zip(header, row)) if not SOURCE_COLUMN.search(h) and has_term(c, terms)]
            cells = [c for h, c in zip(header, row) if has_term(h, terms)]
            cells += [c for i, c in enumerate(row) if named_at and i != named_at[0]]
            if any(not bare_missing(c) for c in cells):
                return "reported"
            named = named or bool(cells)
    return "unexplained" if named else "absent"


def load_industry_rules() -> Dict[str, Dict]:
    with open(INDUSTRY_RULES_PATH, "r", encoding="utf-8") as f:
        payload = json.load(f)
    return payload["industries"]


def normalize_industry_args(values: Optional[Sequence[str]]) -> List[str]:
    industries: List[str] = []
    for value in values or []:
        for item in value.split(","):
            slug = item.strip().lower()
            if slug and slug not in industries:
                industries.append(slug)
    return industries


def detect_declared_industries(text: str, rules: Dict[str, Dict]) -> List[str]:
    matches = re.findall(r"(?:行业附录|industry append(?:ix|ices))\s*[:：]\s*([^\n]+)", text, flags=re.I)
    declared = " ".join(matches).lower()
    if not declared:
        return []
    declared_words = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", declared)
    declared_compact = declared_words.replace(" ", "")
    found: List[str] = []
    for slug, rule in rules.items():
        candidates = [slug, rule.get("name_zh", ""), rule.get("name_en", "")] + rule.get("aliases", [])
        normalized = [re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", candidate.lower()).strip() for candidate in candidates if candidate]
        if any(candidate in declared_words or candidate.replace(" ", "") in declared_compact for candidate in normalized):
            found.append(slug)
    return found


def detect_report_language(text: str) -> Optional[str]:
    if re.search(r"^# .+(?:Equity Research Report|Earnings Deep Dive)\s*$", text, flags=re.I | re.M):
        return "en"
    if re.search(r"^# .+(个股投资研究报告|财报深度分析)\s*$", text, flags=re.M):
        return "zh"
    return None


def check_language_consistency(text: str, language: str, path: str, issues: List[Issue]) -> None:
    resolved = detect_report_language(text) if language == "auto" else language
    if not resolved:
        add(issues, "P2", "REPORT_LANGUAGE_UNDETERMINED", "无法从标题判定报告语言；请使用 --language zh 或 --language en。", file=path)
        return
    conflicting = ZH_TEMPLATE_MARKERS if resolved == "en" else EN_TEMPLATE_MARKERS
    found = [marker for marker in conflicting if marker.lower() in text.lower()]
    if found:
        add(
            issues,
            "P1",
            "REPORT_LANGUAGE_MIXED",
            "报告含与目标语言不一致的模板标记。",
            detail=f"language={resolved}; conflicting_markers={', '.join(found)}",
            file=path,
        )


def check_industry_requirements(
    text: str,
    requested: Optional[Sequence[str]],
    path: str,
    issues: List[Issue],
) -> None:
    rules = load_industry_rules()
    parsed_tables = tables(without_source_sections(text))
    slugs = normalize_industry_args(requested)
    if "auto" in slugs:
        slugs = [slug for slug in slugs if slug != "auto"] + detect_declared_industries(text, rules)
    if not slugs:
        slugs = detect_declared_industries(text, rules)
    if not slugs:
        add(
            issues,
            "P2",
            "REPORT_NO_INDUSTRY_DECLARATION",
            "报告未声明主/次行业附录，无法执行行业特定 KPI 检查。",
            detail="在报告中写“行业附录: saas”或运行检查器时传入 --industry saas。",
            file=path,
        )
        return
    for slug in dict.fromkeys(slugs):
        rule = rules.get(slug)
        if not rule:
            add(issues, "P1", "REPORT_UNKNOWN_INDUSTRY", f"未知行业规则：{slug}。", file=path)
            continue
        for group in rule.get("required_groups", []):
            terms = group.get('terms', [])
            status = kpi_group_status(parsed_tables, terms)
            if status == "unexplained":
                add(
                    issues,
                    "P2",
                    "REPORT_INDUSTRY_KPI_NOT_OBTAINED",
                    f"{rule['name_zh']}必备 KPI 组已列出但未取得数值，也未写原因：{group['label']}。",
                    file=path,
                )
            elif status == "absent":
                add(
                    issues,
                    "P1",
                    "REPORT_INDUSTRY_KPI_MISSING",
                    f"{rule['name_zh']}报告的表格缺少必备 KPI 组：{group['label']}。",
                    detail=f"accepted_terms={', '.join(group.get('terms', []))}",
                    file=path,
                )


def text_mentions_ai_capex(text: str) -> bool:
    lower = text.lower()
    return (has_term(text, ["ai", "cloud"]) or "人工智能" in text or "云" in text) and (
        "capex" in lower or "资本开支" in text or "数据中心" in text
    )


def calibrate(price: float, lo: float, hi: float) -> str:
    if price < lo * 0.50:
        return "显著低估"
    if price < lo * 0.85:
        return "低估"
    if price <= hi * 1.15:
        return "合理"
    if price <= hi * 1.50:
        return "高估"
    return "显著高估"


def load_csv(path: str) -> Tuple[List[Dict[str, str]], Dict[str, str]]:
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    aliases = {norm_key(k): k for k in (reader.fieldnames or [])}
    return rows, aliases


def pick(aliases: Dict[str, str], names: Sequence[str]) -> Optional[str]:
    for name in names:
        key = norm_key(name)
        if key in aliases:
            return aliases[key]
    return None


def row_num(row: Dict[str, str], col: Optional[str]) -> Optional[float]:
    return parse_number(row.get(col)) if col else None


def check_report(
    path: str,
    assumptions: Optional[Dict],
    issues: List[Issue],
    industries: Optional[Sequence[str]] = None,
    language: str = "auto",
) -> None:
    text = load_text(path)
    lower = text.lower()

    check_language_consistency(text, language, path, issues)
    check_industry_requirements(text, industries, path, issues)
    for code, detail in report_problems(text):
        add(issues, 'P1', code, detail, file=path)
    is_dcf = not assumptions or assumptions.get('method', 'dcf') == 'dcf'

    if not has_any(text, SOURCE_MARKERS):
        add(issues, "P1", "REPORT_NO_SOURCE_SECTION", "报告未发现来源清单或来源说明。", file=path)
    if not re.search(r"20\d{2}[-年/.]\d{1,2}", text):
        add(issues, "P2", "REPORT_NO_TIMESTAMP", "报告未发现明确日期或时间戳。", file=path)
    if not has_any(text, MISSING_DATA_MARKERS):
        add(issues, "P3", "REPORT_NO_MISSING_DATA_MARKER", "报告未出现缺失数据标记（如“未获取到”或“Not obtained”）；若确无缺失数据可忽略。", file=path)
    if not has_any(text, JUDGMENT_MARKERS):
        add(issues, "P2", "REPORT_NO_JUDGMENT_MARKER", "报告未显式标注判断（如“我的判断”或“My view”），事实与判断可能混在一起。", file=path)
    if "dcf.py" not in lower and 'industry_valuation.py' not in lower:
        add(issues, "P2", "REPORT_NO_DCF_SCRIPT_EVIDENCE", "报告未说明 DCF/EPV 由脚本执行。", file=path)
    if is_dcf and "反向 dcf" not in lower and "反向DCF" not in text and "reverse dcf" not in lower and not has_any(text, ['市场隐含', 'market-implied']):
        add(issues, "P2", "REPORT_NO_REVERSE_DCF", "报告未发现反向 DCF 框架。", file=path)
    if is_dcf and "情景" not in text and "scenario" not in lower:
        add(issues, "P2", "REPORT_NO_SCENARIO_VALUATION", "报告未发现情景估值或概率加权讨论。", file=path)
    if not has_any(text, ["预测登记", "预测与验证", "forecast register", "forecast tracking"]):
        add(issues, "P2", "REPORT_NO_FORECAST_REGISTER", "报告未发现带验证期限的预测登记。", file=path)
    if not has_any(text, ["验证日期", "验证时点", "validation date", "review date"]):
        add(issues, "P2", "REPORT_NO_FORECAST_REVIEW_DATE", "报告预测未发现明确验证日期。", file=path)

    has_decision_triad = (
        has_any(text, ["内在价值判断", "intrinsic value view", "intrinsic value judgment"])
        and has_any(text, ["未来 1–3 个月市场交易方向", "1-3 month market trading direction", "1–3 month market trading direction"])
        and has_any(text, ["投资动作", "action:", "investment action"])
    )
    if not has_decision_triad:
        add(
            issues,
            "P2",
            "REPORT_NO_DECISION_TRIAD",
            "报告未发现决策三分法：内在价值判断 / 未来 1–3 个月市场交易方向 / 投资动作。",
            file=path,
        )

    has_upside = has_any(text, ["上行证伪", "踏空", "上修证伪", "upside invalidation", "upside disconfirmation", "upside risk"])
    has_downside = has_any(text, ["下行证伪", "下修证伪", "破坏本报告乐观", "downside invalidation", "downside disconfirmation", "downside risk"])
    if has_any(text, ["证伪信号", "invalidation signal", "disconfirmation signal"]) and not (has_upside and has_downside):
        add(
            issues,
            "P2",
            "REPORT_DISCONFIRMATION_DIRECTION_AMBIGUOUS",
            "报告出现“证伪信号”，但未同时区分上行证伪与下行证伪。",
            file=path,
        )
    waits = has_any(text, ["观望", "wait and see", "hold off", "watch"]) or re.search(r"investment action[*_]*\s*:\s*[*_]*wait\b", lower)
    if waits and not has_upside:
        add(
            issues,
            "P2",
            "REPORT_WAIT_NO_UPSIDE_DISCONFIRMATION",
            "报告含“观望”动作，但未发现上行证伪/踏空条件。",
            file=path,
        )

    if has_any(text, ["未来 1–3 个月市场交易方向", "1-3 month market trading direction", "1–3 month market trading direction"]) and not has_any(text, ["市场最可能", "先交易", "再定价", "重定价", "market is most likely", "trade first", "repricing", "re-rating"]):
        add(
            issues,
            "P3",
            "REPORT_MARKET_PATH_UNEXPLAINED",
            "报告写了未来 1–3 个月市场交易方向，但未解释市场最可能先交易的变量。",
            file=path,
        )

    if text_mentions_ai_capex(text) and not has_any(text, CAPEX_SPLIT_MARKERS):
        add(
            issues,
            "P2",
            "REPORT_AI_CAPEX_NOT_SPLIT",
            "报告讨论 AI/cloud/data center capex，但未拆分维护性 capex 与成长性 capex 或说明无法获取拆分。",
            file=path,
        )

    if assumptions:
        try:
            price = reporting_price(assumptions) if "price" in assumptions else None
        except ValueError:
            price = None  # already reported by check_assumptions
        lo = parse_number(assumptions.get("range_low"))
        hi = parse_number(assumptions.get("range_high"))
        if price is not None and lo is not None and hi is not None and hi >= lo:
            expected = calibrate(price, lo, hi)
            verdicts = verdict_labels(text)
            if not verdicts:  # prose such as "内在价值判断为合理"
                verdicts = [found for line in text.splitlines()
                            if has_any(line, ['内在价值判断', 'intrinsic value view', 'intrinsic value judgment', 'intrinsic value judgement'])
                            for found in [clause_labels(line)] if found]
            if not verdicts or any(found != [expected] for found in verdicts):
                add(
                    issues,
                    "P1",
                    "REPORT_VALUATION_LABEL_MISMATCH",
                    f"报告结论的估值标签与规则不符；每一处内在价值判断都应为：{expected}。",
                    f"price={price:g} {assumptions.get('currency', '')}, range=[{lo}, {hi}], report_labels={verdicts or 'none'}",
                    path,
                )


def check_assumptions(path: str, issues: List[Issue]) -> Dict:
    cfg = load_json(path)
    try:
        if cfg.get('method', 'dcf') != 'dcf':
            industry_calculate(cfg)
            if "price" in cfg:
                reporting_price(cfg)
            return cfg
        validate_config(cfg)
    except (ValueError, KeyError, TypeError, IndexError, OverflowError) as exc:
        add(issues, 'P0', 'VALUATION_INPUT_INVALID', str(exc), file=path)
        return cfg
    price = parse_number(cfg.get("price"))
    shares = parse_number(cfg.get("shares"))
    wacc = parse_number(cfg.get('wacc' if cfg['cash_flow_type'] == 'FCFF' else 'cost_of_equity'))
    g = parse_number(cfg.get("terminal_g"))
    lo = parse_number(cfg.get("range_low"))
    hi = parse_number(cfg.get("range_high"))

    for key, value in [("price", price), ("shares", shares), ("wacc", wacc), ("terminal_g", g)]:
        if value is None:
            add(issues, "P2", "ASSUMPTION_MISSING_CORE_FIELD", f"估值假设缺少核心字段 `{key}`。", file=path)

    if wacc is not None and g is not None:
        if wacc <= g:
            add(issues, "P0", "DCF_WACC_NOT_ABOVE_G", "WACC 必须大于永续增长率 g。", f"wacc={wacc}, terminal_g={g}", path)
        if not 0.03 <= wacc <= 0.20:
            add(issues, "P2", "DCF_WACC_UNUSUAL", "WACC 超出常见区间，请确认口径。", f"wacc={pct(wacc)}", path)
        if not -0.02 <= g <= 0.05:
            add(issues, "P2", "DCF_TERMINAL_G_UNUSUAL", "永续增长率 g 超出常见区间，请确认长期名义增长锚。", f"g={pct(g)}", path)

    if shares is not None and shares <= 0:
        add(issues, "P0", "SHARES_NON_POSITIVE", "股本必须为正数。", f"shares={shares}", path)
    if lo is not None and hi is not None:
        if lo > hi:
            add(issues, "P0", "VALUATION_RANGE_INVERTED", "综合估值区间下限高于上限。", f"range_low={lo}, range_high={hi}", path)

    scenarios = cfg.get("scenarios") or []
    if not scenarios:
        add(issues, "P1", "DCF_NO_SCENARIOS", "估值假设未包含 scenarios，无法检查三情景概率加权 DCF。", file=path)
    else:
        prob_sum = 0.0
        seen = set()
        for idx, sc in enumerate(scenarios):
            name = str(sc.get("name") or f"scenario_{idx}")
            name_key = norm_key(name)
            if name in seen:
                add(issues, "P2", "DCF_DUPLICATE_SCENARIO", "情景名称重复。", name, path)
            seen.add(name)
            prob = parse_number(sc.get("prob"))
            if prob is None:
                add(issues, "P1", "DCF_SCENARIO_MISSING_PROB", "情景缺少概率。", name, path)
            else:
                prob_sum += prob
                if prob < 0 or prob > 1:
                    add(issues, "P0", "DCF_SCENARIO_PROB_OUT_OF_RANGE", "情景概率必须在 0 到 1 之间。", f"{name}: prob={prob}", path)
            evidence = str(sc.get("evidence_strength") or sc.get("evidence") or "").strip().lower()
            if not evidence:
                add(issues, "P3", "DCF_SCENARIO_NO_EVIDENCE_STRENGTH", "情景未标注当前证据强度（弱/中/中强/强）。", name, path)
            elif prob is not None and ("bull" in name_key or "bear" in name_key or "牛" in name or "熊" in name):
                strong_evidence = evidence in {"中强", "强", "medium-high", "high", "strong"}
                if strong_evidence and prob < 0.25:
                    add(
                        issues,
                        "P2",
                        "DCF_STRONG_EVIDENCE_LOW_PROBABILITY",
                        "非基准情景已有中强/强证据，但概率仍低于 25%；需提高概率或解释为什么仍是尾部情景。",
                        f"{name}: prob={prob}, evidence_strength={evidence}",
                        path,
                    )
            if "fcf" not in sc:
                revenue = sc.get("revenue")
                margin = sc.get("fcf_margin")
                if not isinstance(revenue, list) or not isinstance(margin, list):
                    add(issues, "P1", "DCF_SCENARIO_NO_FCF_OR_DRIVERS", "情景必须提供 fcf，或 revenue + fcf_margin。", name, path)
                elif len(revenue) != len(margin):
                    add(issues, "P0", "DCF_DRIVER_LENGTH_MISMATCH", "revenue 与 fcf_margin 长度不一致。", f"{name}: revenue={len(revenue)}, fcf_margin={len(margin)}", path)
            dilution = parse_number(sc.get("annual_dilution", 0))
            if dilution is not None and (dilution < -0.20 or dilution > 0.20):
                add(issues, "P2", "DCF_DILUTION_UNUSUAL", "年化股本变化超出常见区间，请确认。", f"{name}: annual_dilution={pct(dilution)}", path)
        if abs(prob_sum - 1.0) > 0.005:
            add(issues, "P1", "DCF_PROBABILITY_SUM_NOT_ONE", "情景概率之和不等于 1。", f"prob_sum={prob_sum:.4f}", path)

    epv = cfg.get("epv")
    if epv:
        e = parse_number(epv.get("normalized_earnings"))
        coc = parse_number(epv.get("coc"))
        epv_shares = parse_number(epv.get("shares"))
        if e is None or coc is None or epv_shares is None:
            add(issues, "P1", "EPV_MISSING_CORE_FIELD", "EPV 块缺少 normalized_earnings / coc / shares。", file=path)
        if coc is not None and coc <= 0:
            add(issues, "P0", "EPV_COC_NON_POSITIVE", "EPV 资本成本必须为正。", f"coc={coc}", path)
        growth = epv.get("growth") or {}
        gg = parse_number(growth.get("g"))
        roiic = parse_number(growth.get("roiic"))
        if gg is not None and coc is not None and gg >= coc:
            add(issues, "P1", "EPV_G_NOT_BELOW_COC", "franchise 成长公式要求 g < 资本成本；否则需说明使用兜底简化式。", f"g={gg}, coc={coc}", path)
        if roiic is not None and coc is not None and roiic < coc:
            add(issues, "P2", "EPV_ROIIC_BELOW_COC", "ROIIC 低于资本成本，增长可能毁灭价值。", f"roiic={pct(roiic)}, coc={pct(coc)}", path)

    return cfg


def check_ratio(
    issues: List[Issue],
    path: str,
    row_label: str,
    row: Dict[str, str],
    numerator_col: Optional[str],
    denominator_col: Optional[str],
    provided_col: Optional[str],
    code: str,
    name: str,
    tolerance: float = 0.006,
) -> None:
    if not numerator_col or not denominator_col or not provided_col:
        return
    num = row_num(row, numerator_col)
    den = row_num(row, denominator_col)
    provided = row_num(row, provided_col)
    if num is None or den in (None, 0) or provided is None:
        return
    expected = num / den
    if abs(expected - provided) > tolerance:
        add(
            issues,
            "P1",
            code,
            f"{row_label} 的{name}与原始数值不一致。",
            f"expected={pct(expected)}, provided={pct(provided)}, numerator={num}, denominator={den}",
            path,
        )


def check_growth(
    issues: List[Issue],
    path: str,
    rows: List[Dict[str, str]],
    period_col: Optional[str],
    value_col: Optional[str],
    provided_col: Optional[str],
    lag: int,
    code: str,
    name: str,
) -> None:
    if not value_col or not provided_col or not period_col:
        return
    by_period = {period_key(row[period_col]): row for row in rows}
    for idx in range(len(rows)):
        key = period_key(rows[idx][period_col])
        prior_key = previous(key, 'yoy' if lag == 4 else 'qoq')
        prior_row = by_period.get(prior_key)
        if prior_row is None:
            if row_num(rows[idx], provided_col) is not None:
                add(issues, 'P3', 'GROWTH_NOT_CHECKED', f'{rows[idx][period_col]}: no matching comparison period', file=path)
            continue
        cur = row_num(rows[idx], value_col)
        prev = row_num(prior_row, value_col)
        provided = row_num(rows[idx], provided_col)
        label = rows[idx].get(period_col, f"row {idx + 2}") if period_col else f"row {idx + 2}"
        if cur is None or prev in (None, 0) or provided is None:
            continue
        expected = cur / prev - 1
        if abs(expected - provided) > 0.015:
            add(
                issues,
                "P1",
                code,
                f"{label} 的{name}与序列计算不一致。",
                f"expected={pct(expected)}, provided={pct(provided)}, current={cur}, prior={prev}",
                path,
            )




def growth_rate(cur, prev):
    if cur is None or prev in (None, 0):
        return None
    return cur / prev - 1


def check_forensics(rows, aliases, path, issues) -> None:
    """财报质量核查检查：应计质量 / 现金转化 / DSO与递延背离 / Beneish M-Score。
    列名要求见 references/forensic-accounting.md 第 7 节；缺列自动跳过对应项。"""
    ni = pick(aliases, ["net_income", "netincome", "净利润"])
    cfo = pick(aliases, ["cfo", "operating_cash_flow", "cash_from_operations", "经营现金流"])
    ta = pick(aliases, ["total_assets", "totalassets", "总资产"])
    rev = pick(aliases, ["revenue", "sales", "收入", "营收"])
    rec = pick(aliases, ["receivables", "accounts_receivable", "应收账款", "应收"])
    dfr = pick(aliases, ["deferred_revenue", "contract_liabilities", "递延收入", "合同负债"])
    gp = pick(aliases, ["gross_profit", "grossprofit", "毛利"])
    ppe = pick(aliases, ["ppe", "net_ppe", "固定资产"])
    ca = pick(aliases, ["current_assets", "流动资产"])
    dep = pick(aliases, ["depreciation", "折旧"])
    sga = pick(aliases, ["sga", "sg_a", "销售管理费用"])
    tl = pick(aliases, ["total_liabilities", "totalliabilities", "总负债"])

    # -- 应计比率与现金转化（逐行 + 趋势） --
    conv_series = []
    for idx, row in enumerate(rows):
        label = row.get(pick(aliases, ["period", "fiscal_period", "date", "财期", "期间"]) or "", f"row {idx + 2}")
        ni_v, cfo_v, ta_v = row_num(row, ni), row_num(row, cfo), row_num(row, ta)
        if ni_v is not None and cfo_v is not None and ta_v not in (None, 0):
            accr = (ni_v - cfo_v) / ta_v
            if accr > 0.10:
                add(issues, "P1", "FORENSIC_HIGH_ACCRUALS", f"{label} 总应计比率 {accr:.1%} > 10%，盈利质量红旗。",
                    f"net_income={ni_v}, cfo={cfo_v}, total_assets={ta_v}", path)
            elif accr > 0.05:
                add(issues, "P2", "FORENSIC_ELEVATED_ACCRUALS", f"{label} 总应计比率 {accr:.1%} 偏高（5–10%）。", "", path)
        if ni_v not in (None, 0) and cfo_v is not None and ni_v > 0:
            conv_series.append((label, cfo_v / ni_v))
    if len(conv_series) >= 3:
        last = conv_series[-1][1]
        declining = all(conv_series[i][1] >= conv_series[i + 1][1] for i in range(len(conv_series) - 3, len(conv_series) - 1))
        if last < 0.8 and declining:
            add(issues, "P2", "FORENSIC_CASH_CONVERSION_DECLINING",
                f"现金转化率降至 {last:.0%}（<80% 且连续下滑），利润与现金背离。",
                ", ".join(f"{l}={v:.0%}" for l, v in conv_series[-3:]), path)

    # -- DSO / 递延收入 与收入增速背离（末两行） --
    if len(rows) >= 2 and rev:
        r_g = growth_rate(row_num(rows[-1], rev), row_num(rows[-2], rev))
        if rec:
            rec_g = growth_rate(row_num(rows[-1], rec), row_num(rows[-2], rec))
            if r_g is not None and rec_g is not None and rec_g - r_g > 0.15:
                add(issues, "P2", "FORENSIC_DSO_DIVERGENCE",
                    f"应收增速 {rec_g:.0%} 超收入增速 {r_g:.0%} 逾 15pp，警惕塞货/放宽信用/提前确认。", "", path)
        if dfr:
            d_g = growth_rate(row_num(rows[-1], dfr), row_num(rows[-2], dfr))
            if r_g is not None and d_g is not None and r_g > 0 and d_g < 0:
                add(issues, "P2", "FORENSIC_DEFERRED_DIVERGENCE",
                    f"收入增长 {r_g:.0%} 而递延收入下降 {d_g:.0%}，订阅型公司此为透支未来信号。", "", path)

    # -- Beneish M-Score（末两行，需全列） --
    needed = [rev, rec, gp, ppe, ca, dep, sga, tl, ta, ni, cfo]
    if len(rows) >= 2 and all(needed):
        t, p = rows[-1], rows[-2]
        try:
            def v(row, col):
                x = row_num(row, col)
                if x is None:
                    raise ValueError(col)
                return x
            dsri = (v(t, rec) / v(t, rev)) / (v(p, rec) / v(p, rev))
            gmi = (v(p, gp) / v(p, rev)) / (v(t, gp) / v(t, rev))
            aqi_t = 1 - (v(t, ca) + v(t, ppe)) / v(t, ta)
            aqi_p = 1 - (v(p, ca) + v(p, ppe)) / v(p, ta)
            if not aqi_p: raise ValueError('prior asset quality denominator is zero')
            aqi = aqi_t / aqi_p
            sgi = v(t, rev) / v(p, rev)
            depi = (v(p, dep) / (v(p, dep) + v(p, ppe))) / (v(t, dep) / (v(t, dep) + v(t, ppe)))
            sgai = (v(t, sga) / v(t, rev)) / (v(p, sga) / v(p, rev))
            tata = (v(t, ni) - v(t, cfo)) / v(t, ta)
            lvgi = (v(t, tl) / v(t, ta)) / (v(p, tl) / v(p, ta))
            m = (-4.84 + 0.92 * dsri + 0.528 * gmi + 0.404 * aqi + 0.892 * sgi
                 + 0.115 * depi - 0.172 * sgai + 4.679 * tata - 0.327 * lvgi)
            detail = (f"M={m:.2f} | DSRI={dsri:.2f} GMI={gmi:.2f} AQI={aqi:.2f} SGI={sgi:.2f} "
                      f"DEPI={depi:.2f} SGAI={sgai:.2f} TATA={tata:.3f} LVGI={lvgi:.2f}")
            if m > -1.78:
                add(issues, "P1", "FORENSIC_MSCORE_FLAG",
                    f"Beneish M-Score = {m:.2f} > -1.78，落入盈余操纵可疑区，逐项手工核查。", detail, path)
            else:
                add(issues, "P3", "FORENSIC_MSCORE_INFO", f"Beneish M-Score = {m:.2f}（阈值 -1.78，未越限）。", detail, path)
        except (ValueError, ZeroDivisionError):
            add(issues, "P2", "FORENSIC_MSCORE_SKIPPED", "M-Score not_checked：所需列存在但含缺失/零值，不能计算。", "", path)


def check_financials(path: str, issues: List[Issue], industry: Optional[str] = None) -> None:
    rows, aliases = load_csv(path)
    if not rows:
        add(issues, "P1", "FINANCIALS_EMPTY", "财务 CSV 没有数据行。", file=path)
        return

    period = pick(aliases, ["period", "fiscal_period", "date", "财期", "期间"])
    revenue = pick(aliases, ["revenue", "sales", "收入", "营收"])
    gross_profit = pick(aliases, ["gross_profit", "grossprofit", "毛利"])
    operating_income = pick(aliases, ["operating_income", "operatingincome", "ebit", "营业利润", "经营利润"])
    net_income = pick(aliases, ["net_income", "netincome", "净利润"])
    cfo = pick(aliases, ["cfo", "operating_cash_flow", "cash_from_operations", "经营现金流"])
    capex = pick(aliases, ["capex", "capital_expenditure", "capitalexpenditure", "资本开支"])
    fcf_other = pick(aliases, ["fcf_other_deductions", "其他自由现金流扣减"])
    fcf_definition = pick(aliases, ["fcf_definition", "自由现金流定义"])
    fcf = pick(aliases, ["fcf", "free_cash_flow", "freecashflow", "自由现金流"])
    shares = pick(aliases, ["shares", "diluted_shares", "share_count", "股本", "稀释股数"])
    eps = pick(aliases, ["eps", "diluted_eps", "每股收益"])
    cash_begin = pick(aliases, ["cash_begin", "beginning_cash", "期初现金"])
    cash_end = pick(aliases, ["cash_end", "ending_cash", "期末现金"])
    cfi = pick(aliases, ["cfi", "investing_cash_flow", "投资现金流"])
    cff = pick(aliases, ["cff", "financing_cash_flow", "融资现金流"])
    gross_margin = pick(aliases, ["gross_margin", "grossmargin", "毛利率"])
    operating_margin = pick(aliases, ["operating_margin", "operatingmargin", "营业利润率", "经营利润率"])
    net_margin = pick(aliases, ["net_margin", "netmargin", "净利率"])
    fcf_margin = pick(aliases, ["fcf_margin", "fcfmargin", "自由现金流率"])
    yoy_revenue = pick(aliases, ["revenue_yoy", "yoy_revenue", "营收同比"])
    qoq_revenue = pick(aliases, ["revenue_qoq", "qoq_revenue", "营收环比"])

    if not period:
        add(issues, "P1", "FINANCIALS_NO_PERIOD_COLUMN", "财务 CSV 未发现期间列。", file=path)
        return
    try:
        keys = validate_periods(rows, period)
    except ValueError as exc:
        add(issues, 'P1', 'FINANCIAL_PERIOD_INVALID', str(exc), file=path)
        return
    for gap in gaps(keys):
        add(issues, 'P2', 'FINANCIAL_PERIOD_GAP', gap, file=path)
    for field in ('currency', 'unit', 'accounting_basis', 'vintage'):
        values = {row.get(field) for row in rows if row.get(field)}
        if len(values) > 1:
            add(issues, 'P1', 'FINANCIAL_BASIS_MIXED', f'{field}: {sorted(values)}; normalize before checking', file=path)
    if not revenue:
        add(issues, "P1", "FINANCIALS_NO_REVENUE_COLUMN", "财务 CSV 未发现收入列，很多比率无法复核。", file=path)

    for idx, row in enumerate(rows):
        label = row.get(period, f"row {idx + 2}") if period else f"row {idx + 2}"
        numeric_cols = [revenue, gross_profit, operating_income, net_income, cfo, capex, fcf, fcf_other, shares, eps,
                        gross_margin, operating_margin, net_margin, fcf_margin, yoy_revenue, qoq_revenue]
        for col in numeric_cols:
            if col and row.get(col, '').strip() and parse_number(row[col]) is None and row[col].strip().lower() not in {'n/a', '-', '未获取到', 'not obtained'}:
                add(issues, 'P1', 'FINANCIAL_NUMBER_INVALID', f'{label}: {col}={row[col]}', file=path)
        check_ratio(issues, path, label, row, gross_profit, revenue, gross_margin, "GROSS_MARGIN_MISMATCH", "毛利率")
        check_ratio(issues, path, label, row, operating_income, revenue, operating_margin, "OPERATING_MARGIN_MISMATCH", "经营利润率")
        check_ratio(issues, path, label, row, net_income, revenue, net_margin, "NET_MARGIN_MISMATCH", "净利率")
        check_ratio(issues, path, label, row, fcf, revenue, fcf_margin, "FCF_MARGIN_MISMATCH", "自由现金流率")

        cfo_v = row_num(row, cfo)
        capex_v = row_num(row, capex)
        fcf_v = row_num(row, fcf)
        if cfo_v is not None and capex_v is not None and fcf_v is not None:
            expected = cfo_v - abs(capex_v) if capex_v >= 0 else cfo_v + capex_v
            other_v = row_num(row, fcf_other)
            if other_v:
                expected -= abs(other_v)
                if not (fcf_definition and (row.get(fcf_definition) or "").strip()):
                    add(issues, "P2", "FCF_DEFINITION_MISSING", f"{label} 的 FCF 含其他扣减项，但未在 fcf_definition 写明公司定义。", f"fcf_other_deductions={other_v}", path)
            if not close_enough(expected, fcf_v):
                hint = "" if other_v else "；若公司定义另有扣减（如内容付款、租赁付款），填写 fcf_other_deductions 与 fcf_definition 后须能勾稽"
                add(issues, "P1", "FCF_RECONCILIATION_MISMATCH", f"{label} 的 FCF 与 CFO/Capex 不一致{hint}。", f"expected={expected}, provided={fcf_v}, cfo={cfo_v}, capex={capex_v}, other={other_v or 0}", path)

        net_income_v = row_num(row, net_income)
        shares_v = row_num(row, shares)
        eps_v = row_num(row, eps)
        if net_income_v is not None and shares_v not in (None, 0) and eps_v is not None:
            expected = net_income_v / shares_v
            if not close_enough(expected, eps_v, rel_tol=0.025, abs_tol=0.03):
                add(issues, "P2", "EPS_RECONCILIATION_MISMATCH", f"{label} 的 EPS 与净利润/股本不一致，请确认单位。", f"expected={expected}, provided={eps_v}, net_income={net_income_v}, shares={shares_v}", path)

        if cash_begin and cash_end and cfo and cfi and cff:
            cb = row_num(row, cash_begin)
            ce = row_num(row, cash_end)
            cfo_v = row_num(row, cfo)
            cfi_v = row_num(row, cfi)
            cff_v = row_num(row, cff)
            if None not in (cb, ce, cfo_v, cfi_v, cff_v):
                expected = cb + cfo_v + cfi_v + cff_v
                if not close_enough(expected, ce):
                    add(issues, "P1", "CASH_FLOW_ROLL_FORWARD_MISMATCH", f"{label} 的现金流量表勾稽不一致。", f"expected_ending_cash={expected}, provided={ce}", path)

    check_growth(issues, path, rows, period, revenue, yoy_revenue, 4, "REVENUE_YOY_MISMATCH", "营收同比")
    check_growth(issues, path, rows, period, revenue, qoq_revenue, 1, "REVENUE_QOQ_MISMATCH", "营收环比")

    annual = [row for row, key in zip(rows, keys) if key[0] == 'FY']
    if industry in {'banks', 'insurance'}:
        add(issues, 'P3', 'FORENSIC_INDUSTRY_NOT_APPLICABLE', 'Industrial-company accrual/M-Score thresholds not applied to banks/insurance; packet must contain sourced industry checks.', file=path)
    elif len(annual) >= 2 and period_key(annual[-1][period])[1] - period_key(annual[-2][period])[1] == 1:
        check_forensics(annual, aliases, path, issues)
        groups = {
            'accruals': [net_income, cfo, pick(aliases, ['total_assets', '总资产'])],
            'cash_conversion': [net_income, cfo],
            'receivables': [revenue, pick(aliases, ['receivables', 'accounts_receivable', '应收账款'])],
            'm_score': [revenue, net_income, cfo, gross_profit] + [pick(aliases, [k]) for k in ['receivables', 'ppe', 'current_assets', 'depreciation', 'sga', 'total_liabilities', 'total_assets']],
        }
        for name, cols in groups.items():
            complete = all(cols) and all(row_num(row, col) is not None for row in annual[-2:] for col in cols)
            add(issues, 'P3' if complete else 'P2', 'FORENSIC_CHECK_STATUS',
                f'{name}: {"inputs_available (see individual results)" if complete else "not_checked: missing inputs"}', file=path)
    else:
        add(issues, 'P2', 'FORENSIC_PERIOD_NOT_CHECKED', 'Annual forensic model requires two consecutive full fiscal years; quarterly/YTD/TTM rows are not silently substituted.', file=path)


def sort_issues(issues: Iterable[Issue]) -> List[Issue]:
    return sorted(issues, key=lambda x: (SEVERITY_RANK.get(x.severity, 9), x.code, x.file))


def print_report(issues: List[Issue], as_json: bool = False) -> None:
    ordered = sort_issues(issues)
    if as_json:
        print(json.dumps([issue.__dict__ for issue in ordered], ensure_ascii=False, indent=2))
        return
    if not ordered:
        print("财务/估值一致性检查通过：未发现可复算异常。")
        return
    counts = {}
    for issue in ordered:
        counts[issue.severity] = counts.get(issue.severity, 0) + 1
    summary = " ".join(f"{sev}={counts.get(sev, 0)}" for sev in ["P0", "P1", "P2", "P3"])
    print(f"财务/估值一致性检查发现 {len(ordered)} 项：{summary}\n")
    for issue in ordered:
        print(issue.line())


def run(args) -> int:
    issues: List[Issue] = []
    packet_path = getattr(args, 'packet', None)
    packet = None
    industries = args.industry
    if packet_path:
        try:
            packet = load_json(packet_path)
            industry = packet['manifest']['industry']
            if industry not in load_json(INDUSTRY_RULES_PATH)['industries']:
                raise ValueError('unknown manifest industry')
            requested = normalize_industry_args(industries)
            if requested and industry not in requested:
                raise ValueError('CLI industry differs from manifest')
            industries = list(dict.fromkeys([industry] + list(packet['manifest'].get('secondary_industries', [])) + requested))
        except (ValueError, KeyError, TypeError, OSError) as exc:
            add(issues, 'P1', 'PACKET_INVALID', str(exc), file=packet_path)
    assumptions = None
    if args.assumptions:
        assumptions = check_assumptions(args.assumptions, issues)
    if args.report:
        check_report(args.report, assumptions, issues, industries, args.language)
    if args.financials:
        requested = normalize_industry_args(industries)
        check_financials(args.financials, issues, requested[0] if requested else None)
        if assumptions and isinstance(assumptions.get("currency"), str):
            rows, aliases = load_csv(args.financials)
            column = pick(aliases, ["currency", "币种"])
            found = {row[column].strip() for row in rows if column and (row.get(column) or "").strip()}
            if found - {assumptions["currency"]}:
                add(issues, "P1", "VALUATION_FINANCIALS_CURRENCY_MISMATCH", "估值配置的报表币种与财务 CSV 不一致。",
                    f"valuation={assumptions['currency']}, financials={sorted(found)}", args.financials)
    delivery = getattr(args, 'delivery', False)
    if delivery and not all([packet_path, args.report, args.financials]):
        add(issues, 'P1', 'DELIVERY_INPUTS_MISSING', '--delivery requires --packet, --report and --financials')
    if packet_path and packet:
        try:
            status = validate_packet(packet, os.path.dirname(packet_path), args.report)
            if status['status'] == 'partial':
                add(issues, 'P2', 'PACKET_PARTIAL', 'Required checks remain not_checked; report is partial')
            # Economic warning flags may be reported after explicit adjudication, unlike data errors.
            risk_codes = {'FORENSIC_HIGH_ACCRUALS', 'FORENSIC_ELEVATED_ACCRUALS', 'FORENSIC_CASH_CONVERSION_DECLINING',
                          'FORENSIC_DSO_DIVERGENCE', 'FORENSIC_DEFERRED_DIVERGENCE', 'FORENSIC_MSCORE_FLAG'}
            if args.report and packet['decision']['credibility'] in {'C', 'D'}:
                report_text = load_text(args.report)
                responses = {r['code']: r for r in packet.get('risk_responses', [])}
                for issue in issues:
                    response = responses.get(issue.code)
                    if (issue.code in risk_codes and response and response.get('interpretation') and
                        response.get('action_impact') and response['interpretation'] in report_text and
                        response['action_impact'] in report_text):
                        issue.detail = f'Disclosed risk, original severity {issue.severity}. ' + issue.detail
                        issue.severity = 'P3'
            if args.financials:
                rows, aliases = load_csv(args.financials)
                col = pick(aliases, ['period', 'fiscal_period', '期间', '财期'])
                keys = validate_periods(rows, col)
                financial_by_period = dict(zip(keys, rows))
                sources = {s['id']: s for s in packet['sources']}
                for fact in packet['facts']:
                    field = fact.get('financial_column')
                    if not field: continue
                    row = financial_by_period.get(period_key(fact['period']))
                    actual = parse_number(row.get(field)) if row else None
                    if actual is None or not math.isclose(actual, fact['value'], rel_tol=1e-6, abs_tol=1e-8):
                        add(issues, 'P1', 'FACT_FINANCIAL_MISMATCH', fact['id'])
                    elif (fact['basis'] != row['accounting_basis'] or
                          fact['unit'] != row['unit'] + ' ' + row['currency'] or
                          sources[fact['source_id']]['url'] != row['source_url']):
                        add(issues, 'P1', 'FACT_FINANCIAL_BASIS_MISMATCH', fact['id'])
                years, quarters = sum(k[0]=='FY' for k in keys), sum(k[0]=='Q' for k in keys)
                initiation = packet['manifest']['coverage'] == 'initiation'
                need_years = 5 if packet['manifest']['mode']=='full' else 3
                if initiation and (years < need_years or quarters < 8):
                    waiver = packet.get('coverage_exception', {})
                    if not waiver.get('reason') or not waiver.get('impact') or packet['decision']['action']=='buy':
                        add(issues, 'P1', 'COVERAGE_INSUFFICIENT', f'Require {need_years} FY and 8 quarters, or reason+impact and non-buy action')
                for row in rows:
                    for field in ('currency', 'unit', 'accounting_basis'):
                        if row.get(field) != packet['manifest'][field]:
                            add(issues, 'P1', 'FINANCIAL_MANIFEST_MISMATCH', field)
                            break
                    try:
                        cutoff = timestamp(packet['manifest']['data_cutoff'])
                        end = iso_date(row['period_end'])
                        available = timestamp(row['available_at'])
                        source_url(row['source_url'])
                        if available > cutoff or end > available.date():
                            raise ValueError('financial data not available at cutoff or published before period end')
                    except (KeyError, ValueError) as exc:
                        add(issues, 'P1', 'FINANCIAL_TIMELINE_INVALID', str(exc))
        except (ValueError, KeyError, TypeError, OSError) as exc:
            add(issues, 'P1', 'PACKET_INVALID', str(exc), file=packet_path)
    if not any([args.report, args.assumptions, args.financials, packet_path]):
        add(issues, "P1", "NO_INPUT", "请至少提供 --report、--assumptions 或 --financials 之一。")
    print_report(issues, args.json)
    fail_levels = {"P0", "P1"} if not args.strict and not delivery else {"P0", "P1", "P2"}
    return 1 if any(issue.severity in fail_levels for issue in issues) else 0


def write_demo_files(tmp: str) -> Tuple[str, str, str]:
    report = os.path.join(tmp, "demo_report.md")
    assumptions = os.path.join(tmp, "demo_assumptions.json")
    financials = os.path.join(tmp, "demo_financials.csv")
    with open(report, "w", encoding="utf-8") as f:
        f.write(
            "# Demo（DEMO）个股投资研究报告\n\n"
            "截至 2026-07-21，来源 [SEC](https://www.sec.gov/)。我的判断：公司合理。本例为合成测试数据。\n\n"
            "行业附录: saas。\n\n"
            "| NRR | RPO | Rule of 40 |\n|---:|---:|---:|\n| 110% | 100 | 35% |\n\n"
            "> 内在价值判断：合理｜未来 1–3 个月市场交易方向：中性｜投资动作：观望。\n"
            "> 市场最可能先交易收入增速和 FCF 修复；上行证伪：增长显著加速；下行证伪：FCF 继续恶化。\n\n"
            "估值由 scripts/dcf.py 运行，包含反向 DCF、情景 DCF、EPV / 盈利能力价值。\n\n"
            "预测登记：收入增长 10%–15%，验证日期 2026-10-31。\n\n"
            "数据来源与时间戳：Demo 2026-07-21。未获取到：无。\n"
            + '\n'.join(f'\n## {i}. 测试章节\n合成报告结构测试，不作为投资研究样例。\n' for i in range(1, 10))
        )
    with open(assumptions, "w", encoding="utf-8") as f:
        json.dump(
            {
                "cash_flow_type": "FCFF",
                "price": 100.0,
                "currency": "USD",
                "price_currency": "USD",
                "shares": 10.0,
                "net_debt": 5.0,
                "wacc": 0.09,
                "terminal_g": 0.03,
                "range_low": 80.0,
                "range_high": 110.0,
                "scenarios": [
                    {"name": "bear", "prob": 0.3, "evidence_strength": "中", "revenue": [100, 105], "fcf_margin": [0.10, 0.11]},
                    {"name": "base", "prob": 0.5, "evidence_strength": "中", "revenue": [100, 115], "fcf_margin": [0.12, 0.14]},
                    {"name": "bull", "prob": 0.2, "evidence_strength": "弱", "revenue": [100, 130], "fcf_margin": [0.15, 0.18]},
                ],
                "epv": {
                    "earnings_basis": "NOPAT",
                    "normalized_earnings": 12.0,
                    "coc": 0.09,
                    "shares": 10.0,
                    "net_debt": 5.0,
                    "growth": {"g": 0.03, "roiic": 0.18},
                },
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
    with open(financials, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["period", "revenue", "gross_profit", "gross_margin", "cfo", "capex", "fcf", "fcf_margin"])
        writer.writerow(["2026Q1", "100", "60", "60%", "30", "10", "20", "20%"])
        writer.writerow(["2026Q2", "110", "66", "60%", "33", "11", "22", "20%"])
    return report, assumptions, financials


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", help="Markdown 报告路径")
    ap.add_argument("--assumptions", help="估值假设 JSON 路径，建议使用 dcf.py 的 config")
    ap.add_argument("--financials", help="历史/预测财务 CSV 路径")
    ap.add_argument('--packet', help='Structured research packet JSON')
    ap.add_argument('--delivery', action='store_true', help='Require packet/report/financials and fail on incomplete P2 checks')
    ap.add_argument("--industry", action="append", help="行业规则 slug，可重复或逗号分隔；传 auto 读取报告中的行业附录声明")
    ap.add_argument("--language", choices=["auto", "zh", "en"], default="auto", help="报告语言；auto 从标准标题判定")
    ap.add_argument("--list-industries", action="store_true", help="列出可用行业 slug 后退出")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出检查结果")
    ap.add_argument("--strict", action="store_true", help="P2 也返回非零退出码")
    ap.add_argument("--demo", action="store_true", help="运行内置示例")
    args = ap.parse_args()
    if args.list_industries:
        for slug, rule in load_industry_rules().items():
            if args.language == 'en':
                print(f"{slug}\t{rule['name_en']}\t{rule['appendix'].replace('.md', '.en.md')}")
            else:
                print(f"{slug}\t{rule['name_zh']}\t{rule['appendix']}")
        return
    if args.demo:
        with tempfile.TemporaryDirectory() as tmp:
            report, assumptions, financials = write_demo_files(tmp)
            args.report, args.assumptions, args.financials = report, assumptions, financials
            sys.exit(run(args))
    sys.exit(run(args))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, OSError, IndexError, OverflowError) as exc:
        print(f'[P0] INPUT_INVALID: {exc}', file=sys.stderr)
        sys.exit(2)
