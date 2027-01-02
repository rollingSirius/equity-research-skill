#!/usr/bin/env python3
"""equity-research skill · 估值计算器 v2（禁止心算的替代物）

用法：
    python dcf.py --config assumptions.json        # 完整运行
    python dcf.py --demo                           # 内置示例自检
    python dcf.py --demo --language en             # English messages; fields: references/research-contract.en.md

模块：三阶段情景 DCF、概率加权、WACC×g 敏感性、反向 DCF、EPV/三要素、
EVA/剩余收益、PVGO 分解、蒙特卡洛、仓位思维（EV/不对称比/Kelly-lite）、
预注册标定标签。所有输入校验用显式异常（python -O 下依然生效）。

config JSON 顶层字段：cash_flow_type（FCFF 用 wacc，FCFE 用 cost_of_equity；必填）,
price, currency, price_currency, fx_to_reporting, shares, net_debt, wacc, cost_of_equity,
terminal_g, rate_check{},
scenarios[], sensitivity{}, reverse{}, epv{}, eva{}, pvgo{}, montecarlo{},
equity_bridge{}, range_low, range_high

快速模式（references/quick-mode.md）只含 implied_growth{}，不含 scenarios[]：只反推现价隐含增速，不给公允价值。

持股：非并表投资写入 equity_bridge.stakes，由脚本统一桥接到 DCF/EPV/EVA；不得再手工计入
net_debt。分部估值（industry_valuation.py 的 sotp）使用同一份 equity_bridge。

币种：price 用行情币种，其余金额（含 range_low/high）一律用报表币种 currency。给出 price 时
必须声明 currency 与 price_currency；两者不同须给 fx_to_reporting（每 1 单位行情币种折合
多少报表币种），脚本据此换算，不接受未声明的混用。
"""
import argparse, json, math, random, sys
import contextlib
import io
from research_common import number, positive, vector, integer, read_json, reporting_price, bridge_details, say, show_label, set_language, argv_language

LABELS = ["显著低估", "低估", "合理", "高估", "显著高估"]

def die(msg):
    raise ValueError(say(f"[配置错误] {msg}", f"[config error] {msg}"))

def need(d, key, ctx):
    if key not in d:
        die(say(f"{ctx} 缺少必需字段 `{key}`", f"{ctx} is missing required field `{key}`"))
    return d[key]


def apply_bridge(cfg):
    """Replace equity_bridge with the one net deduction every block uses."""
    if 'equity_bridge' not in cfg: return cfg
    if cfg.get('cash_flow_type') != 'FCFF': die('equity_bridge requires FCFF; FCFE is already an equity flow')
    deduction = bridge_details(cfg['equity_bridge'])['deduction']
    cfg = dict(cfg)
    for name in ('top', 'epv', 'eva'):
        block = cfg if name == 'top' else cfg.get(name)
        if not block: continue
        if block.get('net_debt') is not None or block.get('excess_cash'):
            die(f'{name}: omit net_debt/excess_cash when equity_bridge is given, or the same items are counted twice')
        if name != 'top':
            if name == 'epv' and block.get('earnings_basis', 'NOPAT') != 'NOPAT':
                die('epv: equity_bridge requires NOPAT; net income already includes stakes and interest')
            cfg[name] = dict(block, net_debt=deduction)
    cfg['net_debt'] = deduction
    return cfg


# Quick mode: what an implied_growth config may contain. Anything else belongs to a full valuation.
IMPLIED_GROWTH_FIELDS = {'cash_flow_type', 'price', 'currency', 'price_currency', 'fx_to_reporting', 'shares', 'net_debt',
                         'equity_bridge', 'wacc', 'terminal_g', 'implied_growth', 'rate_check'}


def implied_growth(ev, base_revenue, margin, rate, g, years):
    """The one yearly revenue growth rate, held for `years` before terminal growth g, that gives this enterprise value."""
    def value(x):
        flows = [base_revenue * margin * (1 + x) ** t / (1 + rate) ** t for t in range(1, years + 1)]
        return sum(flows) + flows[-1] * (1 + g) / (rate - g)
    low, high = -0.9, 1.0
    if not value(low) < ev < value(high):
        die(say('隐含增速不在 -90% 至 100% 之间，不能用这种方法', 'implied growth is outside -90% to 100%; this method does not fit'))
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if value(mid) < ev else (low, mid)
    return (low + high) / 2


def run_implied_growth(cfg):
    """What the price implies at each rate and margin, with no fair value. Returns {(rate, margin): growth}."""
    extra = set(cfg) - IMPLIED_GROWTH_FIELDS
    if extra: die(f'implied_growth runs alone; remove {sorted(extra)}')
    cfg = apply_bridge(cfg)
    if need(cfg, 'cash_flow_type', 'top level') != 'FCFF': die('implied_growth requires FCFF')
    price, block, g = reporting_price(cfg), cfg['implied_growth'], number(need(cfg, 'terminal_g', 'top level'), 'terminal_g', -0.999999)
    shares = positive(need(cfg, 'shares', 'top level'), 'shares')
    net_debt = number(need(cfg, 'net_debt', 'top level'), 'net_debt')
    base = positive(block.get('base_revenue'), 'implied_growth.base_revenue')
    margins = vector(block.get('fcf_margins'), 'implied_growth.fcf_margins')
    for m in margins: positive(m, 'implied_growth.fcf_margins')
    years = integer(block.get('years', 10), 'implied_growth.years', 1)
    check = cfg.get('rate_check') or {}
    rates = [positive(need(cfg, 'wacc', 'top level'), 'wacc')]
    if check:
        rates.append(positive(need(check, 'alternative', 'rate_check'), 'rate_check.alternative'))
        if not isinstance(check.get('basis'), str) or not check['basis'].strip():
            die('rate_check.basis must say where the alternative rate comes from and its currency')
        if 'risk_free' in check and g > number(check['risk_free'], 'rate_check.risk_free'):
            die('terminal_g must not exceed rate_check.risk_free')
    for rate in rates:
        if not g < rate < .5: die('discount rate must exceed terminal_g and stay below 50%')
    ev = price * shares + net_debt
    print(say(f"=== 现价隐含增速（不含公允价值） === 现价 {price:,.6g} {cfg['currency']} | EV {ev:,.1f} | 此后永续 g {g:.1%}",
              f"=== Growth implied by the price (no fair value) === Price {price:,.6g} {cfg['currency']} | EV {ev:,.1f} | Terminal g afterwards {g:.1%}"))
    if check: print(say(f"  对照折现率依据：{check['basis']}", f"  Basis of the alternative discount rate: {check['basis']}"))
    result = {}
    for rate in rates:
        for m in margins:
            x = result[rate, m] = implied_growth(ev, base, m, rate, g, years)
            print(say(f"  折现率 {rate:.2%}，自由现金流率 {m:.1%} → 营收每年 {x:+.1%}",
                      f"  Discount rate {rate:.2%}, FCF margin {m:.1%} → revenue {x:+.1%} a year"))
    print(say(f"  ── 隐含营收增速区间：{min(result.values()):.1%} 至 {max(result.values()):.1%}（连续 {years} 年）",
              f"  ── Implied revenue growth range: {min(result.values()):.1%} to {max(result.values()):.1%} (for {years} years)"))
    return result


def validate_config(cfg):
    """Return the config with any equity_bridge resolved into net_debt."""
    if not isinstance(cfg, dict):
        die('config must be an object')
    cfg = apply_bridge(cfg)
    basis = need(cfg, 'cash_flow_type', say('顶层', 'top level'))
    if basis not in {'FCFF', 'FCFE'}:
        die('cash_flow_type must be FCFF or FCFE')
    positive(need(cfg, 'shares', say('顶层', 'top level')), 'shares')
    number(cfg.get('net_debt', 0), 'net_debt')
    price = reporting_price(cfg) if 'price' in cfg else None
    for block in ('epv', 'pvgo'):
        nested = (cfg.get(block) or {}).get('price')
        if nested is not None and nested != cfg.get('price'):
            die(f'{block}.price must be omitted or equal the top-level price (same quote currency)')
    rate = positive(need(cfg, 'wacc' if basis == 'FCFF' else 'cost_of_equity', say('顶层', 'top level')), 'discount_rate')
    if rate >= .5: die('discount_rate must be below 50%; distressed cases require an explicit alternative model')
    g = number(need(cfg, 'terminal_g', say('顶层', 'top level')), 'terminal_g', -0.999999)
    if rate <= g: die('discount rate must exceed terminal_g')
    scenarios = cfg.get('scenarios')
    if not isinstance(scenarios, list) or not scenarios:
        die('DCF requires nonempty scenarios; use industry_valuation.py for other methods')
    names, probs = set(), []
    for sc in scenarios:
        if not isinstance(sc, dict) or not isinstance(sc.get('name'), str) or not sc['name'].strip():
            die('scenario name required')
        if sc['name'] in names: die('duplicate scenario name')
        names.add(sc['name'])
        probs.append(number(need(sc, 'prob', 'scenario'), 'prob', 0, 1))
        number(sc.get('annual_dilution', 0), 'annual_dilution', -0.999999)
        flows, _ = scenario_fcfs(sc, g)
        if flows[-1] <= 0: die('Gordon terminal value requires positive final FCF; use a finite-life industry model')
    if not math.isclose(sum(probs), 1, abs_tol=1e-6): die('scenario probabilities must sum to 1')
    for field in ('range_low', 'range_high'):
        if field in cfg: number(cfg[field], field)
    if 'range_low' in cfg and 'range_high' in cfg and cfg['range_low'] > cfg['range_high']:
        die('range_low > range_high')
    if cfg.get('reverse'):
        if basis != 'FCFF': die('reverse DCF currently requires FCFF')
        r = cfg['reverse']
        need(cfg, 'price', 'reverse')
        reverse_dcf(price, cfg['shares'], cfg.get('net_debt', 0), rate, g,
                    need(r, 'interim_fcf', 'reverse'), need(r, 'steady_margins', 'reverse'), r.get('base_revenue'))
    if cfg.get('rate_check'):
        c = cfg['rate_check']
        alternative = positive(need(c, 'alternative', 'rate_check'), 'rate_check.alternative')
        if not g < alternative < .5: die('rate_check.alternative must exceed terminal_g and stay below 50%')
        if not isinstance(c.get('basis'), str) or not c['basis'].strip():
            die('rate_check.basis must say where the alternative rate comes from and its currency')
        if 'risk_free' in c: number(c['risk_free'], 'rate_check.risk_free')
    if cfg.get('sensitivity'):
        s = cfg['sensitivity']
        if s.get('scenario') not in names: die('unknown sensitivity scenario')
        for w in vector(s.get('wacc'), 'sensitivity.wacc'):
            for tg in vector(s.get('g'), 'sensitivity.g'):
                if w <= 0 or tg <= -1 or w <= tg: die('invalid sensitivity rate/g')
    if cfg.get('epv'):
        e = cfg['epv']
        positive(e.get('shares'), 'epv.shares'); positive(e.get('coc'), 'epv.coc')
        number(e.get('normalized_earnings'), 'epv.normalized_earnings')
        if e.get('earnings_basis', 'NOPAT') not in {'NOPAT', 'NET_INCOME', 'FCFE'}:
            die('epv.earnings_basis must be NOPAT, NET_INCOME or FCFE; ambiguous FCF is not accepted')
        for k in ('net_debt', 'excess_cash'):
            number(e.get(k, 0), 'epv.' + k)
        if e.get('asset_value') is not None: positive(e['asset_value'], 'epv.asset_value')
        if e.get('growth'):
            growth = e['growth']
            if growth.get('mode', 'franchise') != 'franchise': die('unsupported EPV growth mode; no heuristic growth premium')
            gg = number(growth.get('g'), 'epv.growth.g', 0)
            roiic = positive(growth.get('roiic'), 'epv.growth.roiic')
            if gg >= e['coc'] or gg > roiic: die('EPV growth requires g < coc and g <= roiic')
        for row in e.get('asset_series', []):
            if not isinstance(row, list) or not 3 <= len(row) <= 5:
                die('asset_series requires [year, earnings, book_equity, net_debt?, excess_cash?] rows')
            number(row[1], 'asset_series.earnings'); positive(row[2], 'asset_series.book_equity')
            for value, field in zip(row[3:], ('net_debt', 'excess_cash')):
                if value is not None: number(value, 'asset_series.' + field)
    if cfg.get('eva'):
        e = cfg['eva']
        positive(e.get('invested_capital'), 'eva.invested_capital')
        number(e.get('nopat'), 'eva.nopat')
        integer(e.get('fade_years', 10), 'eva.fade_years', 1)
        number(e.get('nopat_growth', 0), 'eva.nopat_growth', -0.999999)
        positive(e.get('wacc', cfg.get('wacc')), 'eva.wacc')
        positive(e.get('shares', cfg['shares']), 'eva.shares')
        number(e.get('net_debt', cfg.get('net_debt', 0)), 'eva.net_debt')
        if e.get('reinvestment_rate') is not None: number(e['reinvestment_rate'], 'eva.reinvestment_rate', 0, 1)
        if e.get('roiic') is not None: positive(e['roiic'], 'eva.roiic')
    if cfg.get('pvgo'):
        p = cfg['pvgo']
        number(p.get('earnings_ps'), 'pvgo.earnings_ps')
        positive(p.get('r', cfg.get('cost_of_equity')), 'pvgo.r (equity cost required)')
        need(cfg, 'price', 'pvgo')
    if cfg.get('montecarlo'):
        c = cfg['montecarlo']
        integer(c.get('n', 2000), 'montecarlo.n', 2)
        integer(c.get('years', 5), 'montecarlo.years', 1)
        integer(c.get('fade_years', 5), 'montecarlo.fade_years')
        positive(c.get('base_revenue'), 'montecarlo.base_revenue')
        gm = number(c.get('growth_mean'), 'growth_mean')
        gs = number(c.get('growth_std'), 'growth_std', 0)
        if gm - 3 * gs <= -1: die('montecarlo growth support must be above -100%')
        ml, mm, mh = [number(c.get(k), k) for k in ('margin_low', 'margin_mode', 'margin_high')]
        if not ml <= mm <= mh or ml == mh: die('invalid triangular margins')
        wl, wh = c.get('wacc_low', rate - .01), c.get('wacc_high', rate + .01)
        positive(wl, 'wacc_low'); positive(wh, 'wacc_high')
        tg = number(c.get('terminal_g', g), 'montecarlo.terminal_g', -0.999999)
        if wl <= tg or wh < wl: die('montecarlo rates must exceed g; no silent clipping')
        number(c.get('annual_dilution', 0), 'montecarlo.annual_dilution', -0.999999)
    return cfg

# ---------- 核心计算 ----------

def scenario_fcfs(sc, terminal_g):
    """显式期+衰减期完整 FCF 序列与末年营收。"""
    name = sc.get("name", "?")
    if "fcf" in sc:
        if 'revenue' in sc or 'fcf_margin' in sc:
            die('choose either fcf or revenue + fcf_margin, not both')
        if not isinstance(sc["fcf"], list) or not sc["fcf"]:
            die(say(f"情景 {name}: fcf 必须是非空数组", f"scenario {name}: fcf must be a nonempty array"))
        fcfs = vector(sc["fcf"], 'fcf'); rev = None
    else:
        rev_path, m = need(sc, "revenue", say(f"情景 {name}", f"scenario {name}")), need(sc, "fcf_margin", say(f"情景 {name}", f"scenario {name}"))
        rev_path = vector(rev_path, 'revenue', 0)
        m = vector(m, 'fcf_margin')
        if len(rev_path) != len(m):
            die(say(f"情景 {name}: revenue({len(rev_path)}) 与 fcf_margin({len(m)}) 长度不等",
                    f"scenario {name}: revenue({len(rev_path)}) and fcf_margin({len(m)}) differ in length"))
        fcfs = [r * mm for r, mm in zip(rev_path, m)]
        rev = rev_path[-1]
    fade, g0 = sc.get("fade_years", 0), sc.get("fade_g_start", terminal_g)
    integer(fade, 'fade_years')
    number(g0, 'fade_g_start', -0.999999)
    mm_last = sc["fcf_margin"][-1] if "fcf_margin" in sc else None
    for k in range(fade):
        gr = g0 + (terminal_g - g0) * (k + 1) / fade
        if rev is not None:
            rev *= (1 + gr); fcfs.append(rev * mm_last)
        else:
            fcfs.append(fcfs[-1] * (1 + gr))
    return fcfs, rev

def dcf_value(sc, wacc, g, shares, net_debt, cash_flow_type='FCFF'):
    positive(wacc, 'discount_rate')
    number(g, 'terminal_g', -0.999999)
    number(net_debt, 'net_debt')
    positive(shares, 'shares')
    if cash_flow_type not in {'FCFF', 'FCFE'}:
        die('cash_flow_type must be FCFF or FCFE')
    if wacc <= g:
        die(say(f"WACC({wacc}) 必须大于永续增长 g({g})", f"WACC({wacc}) must be greater than terminal growth g({g})"))
    if shares <= 0:
        die(say(f"股本必须为正（shares={shares}）", f"share count must be positive (shares={shares})"))
    fcfs, _ = scenario_fcfs(sc, g)
    if fcfs[-1] <= 0:
        die('Gordon terminal value requires positive final FCF; use an explicit finite-life asset model')
    n = len(fcfs)
    pv = sum(f / (1 + wacc) ** (i + 1) for i, f in enumerate(fcfs))
    tv = fcfs[-1] * (1 + g) / (wacc - g)
    ev = pv + tv / (1 + wacc) ** n
    dilution = number(sc.get('annual_dilution', 0), 'annual_dilution', -0.999999)
    # Issuance uses a conservative terminal-share denominator, including fade years.
    # Buyback cash is not deducted from FCF, so shrinking the share count would count it twice.
    sh = shares * (1 + max(dilution, 0)) ** n
    tv_share = (tv / (1 + wacc) ** n) / ev if ev else 0.0
    equity = ev - net_debt if cash_flow_type == 'FCFF' else ev
    return {"ev": ev if cash_flow_type == 'FCFF' else equity + net_debt,
            "equity": equity, "per_share": equity / sh,
            "shares_end": sh, "terminal_fcf": fcfs[-1],
            "exit_pfcf": tv / fcfs[-1],
            "tv_share": tv_share}

def reverse_dcf(price, shares, net_debt, wacc, g, interim_fcf, steady_margins, base_revenue):
    positive(price, 'price'); positive(shares, 'shares')
    positive(wacc, 'wacc'); number(g, 'terminal_g', -0.999999)
    number(net_debt, 'net_debt')
    interim_fcf = vector(interim_fcf, 'interim_fcf')
    steady_margins = vector(steady_margins, 'steady_margins')
    if base_revenue is not None: positive(base_revenue, 'base_revenue')
    if wacc <= g:
        die(say(f"反向 DCF: WACC({wacc}) 必须大于 g({g})", f"reverse DCF: WACC({wacc}) must be greater than g({g})"))
    ev = price * shares + net_debt
    n = len(interim_fcf)
    pv_interim = sum(f / (1 + wacc) ** (i + 1) for i, f in enumerate(interim_fcf))
    tv_needed = (ev - pv_interim) * (1 + wacc) ** n
    fcf_req = tv_needed * (wacc - g)
    rows = []
    for m in steady_margins:
        if m <= 0:
            die(say(f"反向 DCF: steady_margin 必须为正（{m}）", f"reverse DCF: steady_margin must be positive ({m})"))
        rev_req = fcf_req / m
        cagr = (rev_req / base_revenue) ** (1 / (n + 1)) - 1 if base_revenue and rev_req > 0 else None
        rows.append({"margin": m, "revenue_required": rev_req, "implied_cagr": cagr})
    return {"ev": ev, "pv_interim": pv_interim, "fcf_required": fcf_req, "steady_year": n + 1, "rows": rows}

def calibrate(price, lo, hi):
    """预注册标定（与 check_research_output.py 及 valuation-methods.md §9 完全一致）。"""
    if lo > hi:
        die(say(f"标定: range_low({lo}) > range_high({hi})", f"calibration: range_low({lo}) > range_high({hi})"))
    if price < lo * 0.50: return "显著低估"
    if price < lo * 0.85: return "低估"
    if price <= hi * 1.15: return "合理"
    if price <= hi * 1.50: return "高估"
    return "显著高估"

# ---------- EPV / 三要素（Greenwald）----------

def epv_value(e, coc, basis='NOPAT', net_debt=0.0, excess_cash=0.0):
    if coc <= 0:
        die(say("EPV: coc 必须为正", "EPV: coc must be positive"))
    ev = e / coc
    if basis.upper() == 'NOPAT':
        return {'ev': ev, 'equity': ev - net_debt + excess_cash}
    return {'ev': None, 'equity': ev}

def franchise_growth_value(e, coc, g, roiic, basis='NOPAT', net_debt=0.0, excess_cash=0.0):
    if roiic is None or roiic <= 0 or not (coc > g):
        return None
    v = e * (1 - g / roiic) / (coc - g)
    if basis.upper() == 'NOPAT':
        return {'ev': v, 'equity': v - net_debt + excess_cash}
    return {'ev': None, 'equity': v}

def epv_asset_ratio(e, coc, asset_value, basis='NOPAT', net_debt=0.0, excess_cash=0.0):
    """护城河比率 = EPV 权益价值 ÷ 调整后净资产；单期与多年趋势共用此口径。"""
    return epv_value(e, coc, basis, net_debt, excess_cash)['equity'] / asset_value

def asset_series_ratios(series, coc, basis='NOPAT', net_debt=0.0, excess_cash=0.0):
    """逐年护城河比率，返回 [(年份, 比率, 是否沿用当期净债/过剩现金)]。

    每行为 [年份, 盈利, 净资产, 净债, 过剩现金]，后两项可省略或为 null；
    省略时沿用当期值，仅当该值非零且为 NOPAT 口径（即影响结果）时标记。
    """
    out = []
    for row in series:
        if not 3 <= len(row) <= 5:
            die(say(f"epv.asset_series 每行应为 [年份, 盈利, 净资产, 净债?, 过剩现金?]（{row}）",
                    f"each epv.asset_series row must be [year, earnings, net assets, net debt?, excess cash?] ({row})"))
        yr, e, av, nd, xc = list(row) + [None] * (5 - len(row))
        assumed = basis.upper() == 'NOPAT' and bool(
            (nd is None and net_debt) or (xc is None and excess_cash))
        nd = net_debt if nd is None else nd
        xc = excess_cash if xc is None else xc
        out.append((yr, epv_asset_ratio(e, coc, av, basis, nd, xc), assumed))
    return out

def moat_verdict(ratio):
    if ratio < 1.0:  return say('EPV<净资产 → 毁灭价值（ROIC<资本成本），规避', 'EPV < net assets → destroys value (ROIC < cost of capital); avoid')
    if ratio <= 1.3: return say('EPV≈净资产 → 无/弱护城河的辛苦生意', 'EPV ≈ net assets → a hard business with no moat or a weak one')
    return say('EPV≫净资产 → 护城河的财务度量（差额=特许经营价值）',
               'EPV ≫ net assets → financial measure of a moat (the gap = franchise value)')

def run_epv(c):
    basis = c.get('earnings_basis', 'NOPAT')
    e, coc = need(c, 'normalized_earnings', 'epv'), need(c, 'coc', 'epv')
    nd, xc = c.get('net_debt', 0.0), c.get('excess_cash', 0.0)
    sh, av, price = need(c, 'shares', 'epv'), c.get('asset_value'), c.get('price')
    print(say(f"\n=== 盈利能力价值 EPV === 口径 {basis} | 常态化盈利 {e} | 匹配口径的资本成本 {coc:.2%}",
              f"\n=== Earnings power value (EPV) === Basis {basis} | Normalized earnings {e} | Cost of capital on the same basis {coc:.2%}"))
    if basis.upper() != 'NOPAT':
        print(say("  [注] 退回净利润口径（coc 视作权益成本）",
                  "  [Note] Falls back to a net income basis (coc treated as cost of equity)"))
    ep = epv_value(e, coc, basis, nd, xc)
    epv_ps = ep['equity'] / sh
    print(say(f"  EPV 权益价值 {ep['equity']:,.1f} | 每股 {epv_ps:,.2f}",
              f"  EPV equity value {ep['equity']:,.1f} | Per share {epv_ps:,.2f}"))
    if av:
        ratio = epv_asset_ratio(e, coc, av, basis, nd, xc)
        print(say(f"  护城河验证：EPV/净资产 = {ratio:.2f}x → {moat_verdict(ratio)}",
                  f"  Moat check: EPV/net assets = {ratio:.2f}x → {moat_verdict(ratio)}"))
    if c.get('asset_series'):
        print(say("  EPV/净资产 多年趋势：", "  EPV/net assets, multi-year trend:"))
        trend = asset_series_ratios(c['asset_series'], coc, basis, nd, xc)
        for yr, rt, assumed in trend:
            print(f"    {yr}: {rt:.2f}x{' *' if assumed else ''}")
        if any(assumed for _, _, assumed in trend):
            print(say("    * 该行未提供当年净债/过剩现金，沿用当期值；历史年份请在 asset_series 补齐",
                      "    * This row gives no net debt/excess cash for its year, so the current value is used; fill in past years in asset_series"))
    growth_ps = None
    g = c.get('growth')
    if g:
        gg, roiic, mode = need(g, 'g', 'epv.growth'), g.get('roiic'), g.get('mode', 'franchise')
        fg = franchise_growth_value(e, coc, gg, roiic, basis, nd, xc) if mode == 'franchise' else None
        if fg is None:
            die('EPV growth requires valid franchise inputs; no heuristic growth premium')
        else:
            growth_ps = fg['equity'] / sh
            warn = say(' ⚠ ROIIC<coc，增长毁灭价值', ' ⚠ ROIIC<coc, growth destroys value') if roiic < coc else ''
            print(say(f"  成长价值（franchise 严格式，g={gg:.1%}，ROIIC={roiic:.1%}）：每股 {growth_ps:,.2f}{warn}",
                      f"  Growth value (strict franchise formula, g={gg:.1%}, ROIIC={roiic:.1%}): per share {growth_ps:,.2f}{warn}"))
    if av and price:
        asset_ps = av / sh
        print(say(f"  买点阶梯：底价 {asset_ps:,.2f}｜EPV {epv_ps:,.2f}",
                  f"  Buy-price ladder: floor {asset_ps:,.2f} | EPV {epv_ps:,.2f}") +
              (say(f"｜成长调整 {growth_ps:,.2f}", f" | growth-adjusted {growth_ps:,.2f}") if growth_ps else ""))
    return {"epv_ps": epv_ps, "growth_ps": growth_ps}

# ---------- EVA / 剩余收益 ----------

def run_eva(c, top):
    ic = need(c, 'invested_capital', 'eva')
    nopat = need(c, 'nopat', 'eva')
    wacc = c.get('wacc', top.get('wacc'))
    sh = c.get('shares', top.get('shares'))
    nd = c.get('net_debt', top.get('net_debt', 0.0))
    fade = c.get('fade_years', 10)
    growth = c.get('nopat_growth', 0.0)
    rr, roiic = c.get('reinvestment_rate'), c.get('roiic')
    if wacc is None or wacc <= 0: die(say("eva: 缺少有效 wacc", "eva: no valid wacc"))
    if ic <= 0: die(say("eva: invested_capital 必须为正", "eva: invested_capital must be positive"))
    roic = nopat / ic
    spread0 = roic - wacc
    print(say(f"\n=== EVA / 剩余收益 === NOPAT {nopat} | 投入资本 {ic} | ROIC {roic:.1%} | WACC {wacc:.2%} | 超额利差 {spread0:+.1%}",
              f"\n=== EVA / residual income === NOPAT {nopat} | Invested capital {ic} | ROIC {roic:.1%} | WACC {wacc:.2%} | Excess spread {spread0:+.1%}"))
    if rr is not None and roiic is not None:
        g_implied = rr * roiic
        print(say(f"  自洽检验：g = 再投资率 {rr:.0%} × ROIIC {roiic:.1%} = {g_implied:.1%}"
              f"（DCF 中假设的增速若高于此值，意味着需要外部资本或假设不自洽）",
                  (f"  Consistency check: g = reinvestment rate {rr:.0%} × ROIIC {roiic:.1%} = {g_implied:.1%}"
              f" (if the DCF assumes faster growth than this, it needs outside capital or the assumptions are inconsistent)")))
    pv_eva, ic_t, nopat_t = 0.0, ic, nopat
    for t in range(1, fade + 1):
        spread_t = spread0 * (1 - t / fade)          # 超额回报线性衰减至 0
        nopat_t = nopat_t * (1 + growth)
        ic_t = nopat_t / (wacc + spread_t) if (wacc + spread_t) > 0 else ic_t
        eva_t = spread_t * ic_t
        pv_eva += eva_t / (1 + wacc) ** t
    value = ic + pv_eva
    equity = value - nd
    print(say(f"  剩余收益价值：投入资本 {ic:,.1f} + PV(EVA, {fade}年衰减) {pv_eva:,.1f} = EV {value:,.1f}",
              f"  Residual income value: invested capital {ic:,.1f} + PV(EVA, {fade}-year fade) {pv_eva:,.1f} = EV {value:,.1f}"))
    if sh:
        print(say(f"  权益 {equity:,.1f} | 每股 {equity/sh:,.2f}", f"  Equity {equity:,.1f} | Per share {equity/sh:,.2f}"))
    if spread0 < 0:
        print(say("  ⚠ 当前 EVA 为负：公司未赚回资本成本，任何增长假设都在放大毁灭",
                  "  ⚠ Current EVA is negative: the company does not earn its cost of capital, and any growth assumption magnifies the destruction"))
    return {"per_share": equity / sh if sh else None}

# ---------- PVGO 分解 ----------

def run_pvgo(c, top):
    e = need(c, 'earnings_ps', 'pvgo')          # 每股常态化盈利（或 FCF/股）
    r = c.get('r', top.get('cost_of_equity'))
    price = c.get('price', top.get('price'))
    if r is None or r <= 0: die(say("pvgo: 缺少有效折现率 r", "pvgo: no valid discount rate r"))
    if not price: die(say("pvgo: 缺少 price", "pvgo: price is missing"))
    zg = e / r
    pvgo = price - zg
    pct = pvgo / price
    print(say(f"\n=== PVGO 分解 === 每股盈利 {e} ÷ r {r:.2%} = 零增长价值 {zg:,.2f}/股",
              f"\n=== PVGO split === Earnings per share {e} ÷ r {r:.2%} = zero-growth value {zg:,.2f}/share"))
    print(say(f"  现价 {price:,.6g} = 零增长 {zg:,.2f} + 增长期权 PVGO {pvgo:,.2f} → **现价的 {pct:.0%} 在为未来增长付费**",
              f"  Price {price:,.6g} = zero growth {zg:,.2f} + growth option PVGO {pvgo:,.2f} → **{pct:.0%} of the price pays for future growth**"))
    if pct > 0.5:
        print(say("  ⚠ PVGO>50%：报告必须回答“这些增长从哪来、谁买单”（对照 base-rates）",
                  "  ⚠ PVGO>50%: the report must answer “where does this growth come from, and who pays for it” (compare with base-rates)"))
    return {"pvgo_pct": pct}

# ---------- 蒙特卡洛 ----------

def run_montecarlo(c, top):
    n = c.get('n', 2000)
    rng = random.Random(c.get('seed', 42))
    years = c.get('years', 5)
    rev0 = need(c, 'base_revenue', 'montecarlo')
    gm, gs = need(c, 'growth_mean', 'montecarlo'), need(c, 'growth_std', 'montecarlo')
    ml, mm, mh = need(c, 'margin_low', 'montecarlo'), need(c, 'margin_mode', 'montecarlo'), need(c, 'margin_high', 'montecarlo')
    rate = top['wacc'] if top['cash_flow_type'] == 'FCFF' else top['cost_of_equity']
    wl, wh = c.get('wacc_low', rate - 0.01), c.get('wacc_high', rate + 0.01)
    g = c.get('terminal_g', top.get('terminal_g', 0.03))
    fade = c.get('fade_years', 5)
    shares, nd, price = top.get('shares'), top.get('net_debt', 0.0), top.get('price')
    if not shares: die(say("montecarlo: 顶层缺少 shares", "montecarlo: shares is missing at the top level"))
    vals = []
    for _ in range(n):
        gr = max(min(rng.gauss(gm, gs), gm + 3 * gs), gm - 3 * gs)   # 截断正态
        mg = rng.triangular(ml, mh, mm)
        wc = rng.uniform(wl, wh)
        rev, fcfs = rev0, []
        for _t in range(years):
            rev *= (1 + gr); fcfs.append(rev * mg)
        for k in range(fade):
            gr_f = gr + (g - gr) * (k + 1) / fade
            rev *= (1 + gr_f); fcfs.append(rev * mg)
        pv = sum(f / (1 + wc) ** (i + 1) for i, f in enumerate(fcfs))
        tv = fcfs[-1] * (1 + g) / (wc - g)
        ev = pv + tv / (1 + wc) ** len(fcfs)
        sh = shares * (1 + max(c.get('annual_dilution', 0), 0)) ** len(fcfs)
        vals.append((ev - nd if top['cash_flow_type'] == 'FCFF' else ev) / sh)
    vals.sort()
    q = lambda p: vals[min(int(p * n), n - 1)]
    mean = sum(vals) / n
    print(say(f"\n=== 蒙特卡洛（n={n}） === 公允价值分布（每股）",
              f"\n=== Monte Carlo (n={n}) === Fair value distribution (per share)"))
    print(say(f"  P10 {q(.10):,.1f} | P25 {q(.25):,.1f} | P50 {q(.50):,.1f} | P75 {q(.75):,.1f} | P90 {q(.90):,.1f} | 均值 {mean:,.1f}",
              f"  P10 {q(.10):,.1f} | P25 {q(.25):,.1f} | P50 {q(.50):,.1f} | P75 {q(.75):,.1f} | P90 {q(.90):,.1f} | Mean {mean:,.1f}"))
    out = {"p50": q(.50), "mean": mean}
    if price:
        p_loss = sum(1 for v in vals if v < price) / n
        out["p_value_below_price"] = p_loss
        print(say(f"  P(模型价值 < 现价 {price:,.6g}) = {p_loss:.0%}（仅在指定输入分布下；不是实际亏损概率）",
                  f"  P(model value < price {price:,.6g}) = {p_loss:.0%} (only under the given input distributions; not an actual probability of loss)"))
    return out

# ---------- 仓位思维 ----------

def run_position(results, cfg):
    price = cfg.get('price')
    scs = cfg.get('scenarios') or []
    if not price or not results or not scs:
        return
    pairs = [(sc.get('prob', 0.0), results[sc['name']]['per_share']) for sc in scs if sc['name'] in results]
    if not pairs: return
    ev_ret = sum(p * (v / price - 1) for p, v in pairs)
    ups = [(p, v / price - 1) for p, v in pairs if v > price]
    downs = [(p, 1 - v / price) for p, v in pairs if v <= price]
    p_up = sum(p for p, _ in ups); p_dn = sum(p for p, _ in downs)
    up_mag = sum(p * v for p, v in ups) / p_up if p_up else 0.0
    down_mag = sum(p * v for p, v in downs) / p_dn if p_dn else 0.0
    asym = up_mag / down_mag if down_mag > 0 else float('inf')
    print(say(f"\n=== 仓位思维 === 概率加权期望收益 EV = {ev_ret:+.0%}",
              f"\n=== Position sizing === Probability-weighted expected return EV = {ev_ret:+.0%}"))
    print(say(f"  条件平均上行 {up_mag:+.0%} | 条件平均下行 {-down_mag:.0%} | 不对称比 {asym:.1f}",
              f"  Conditional average upside {up_mag:+.0%} | Conditional average downside {-down_mag:.0%} | Asymmetry {asym:.1f}")
          + (say("（<1.5：赔率结构不支持重仓）", " (<1.5: the odds do not support a large position)") if asym < 1.5 else ""))
    p_up = sum(p for p, _ in ups); p_dn = sum(p for p, _ in downs)
    b = sum(p * v for p, v in ups) / p_up if p_up else 0.0
    a = sum(p * v for p, v in downs) / p_dn if p_dn else 0.0
    if a > 0 and b > 0:
        kelly = (p_up * b - p_dn * a) / (a * b)
        lite = max(0.0, min(kelly / 4, 0.15))
        size = say("标准", "standard") if lite >= 0.08 else (say("中", "medium") if lite >= 0.04 else (say("小", "small") if lite > 0 else say("零", "zero")))
        print(say(f"  Kelly-lite（¼Kelly，上限15%）≈ {lite:.0%} → 该赔率结构支持 **{size}仓位**（量级参考，非配置建议；仅在动作为买入时引用）",
                  f"  Kelly-lite (¼ Kelly, capped at 15%) ≈ {lite:.0%} → these odds support a **{size} position** (order of magnitude only, not an allocation recommendation; quote it only when the action is buy)"))

# ---------- 主流程 ----------

def weighted_value(cfg, rate):
    return sum(sc['prob'] * dcf_value(sc, rate, cfg['terminal_g'], cfg['shares'], cfg.get('net_debt', 0.0),
                                      cfg['cash_flow_type'])['per_share'] for sc in cfg['scenarios'])

def run_rate_check(cfg, rate, price):
    c = cfg['rate_check']; alt, g = c['alternative'], cfg['terminal_g']
    values = [(name, r, weighted_value(cfg, r)) for name, r in ((say('采用', 'Used'), rate), (say('对照', 'Alternative'), alt))]
    print(say(f"\n=== 折现率对照 === 对照依据：{c['basis']}",
              f"\n=== Discount rate comparison === Basis of the alternative: {c['basis']}"))
    for name, r, v in values:
        tail = say(f"（较现价 {v / price - 1:+.0%}；以该值单点标定：{calibrate(price, v, v)}）",
                   f" ({v / price - 1:+.0%} vs price; label calibrated on this single value: {show_label(calibrate(price, v, v))})") if price else ""
        print(say(f"  {name} {r:.2%} → 概率加权 {v:,.1f}/股{tail}",
                  f"  {name} {r:.2%} → probability-weighted {v:,.1f}/share{tail}"))
    if abs(rate - alt) > 0.01 + 1e-9:
        print(say("  ⚠ 两个折现率相差超过 1pp：报告须并列两个结果并解释差异来源",
                  "  ⚠ The two discount rates differ by more than 1pp: the report must show both results side by side and explain the difference"))
    if price and len({calibrate(price, v, v) for _, _, v in values}) > 1:
        print(say("  ⚠ 换用对照折现率后标签改变：结论取决于折现率，取更谨慎的动作并下调置信度",
                  "  ⚠ The label changes under the alternative rate: the conclusion depends on the discount rate; take the more cautious action and lower confidence"))
    if 'risk_free' in c and g > c['risk_free']:
        print(say(f"  ⚠ 永续 g {g:.2%} 高于同币种无风险利率 {c['risk_free']:.2%}：下调 g，或同步上调无风险利率并重算折现率",
                  f"  ⚠ Terminal g {g:.2%} is above the same-currency risk-free rate {c['risk_free']:.2%}: lower g, or raise the risk-free rate too and recompute the discount rate"))

def run(cfg):
    if isinstance(cfg, dict) and 'implied_growth' in cfg:
        run_implied_growth(cfg)
        return {}
    cfg = validate_config(cfg)
    quote_price, fx = cfg.get('price'), 1.0
    if quote_price:
        # Every block below works in the statement currency.
        price = reporting_price(cfg)
        fx = price / quote_price
        cfg = dict(cfg, price=price, **{k: dict(cfg[k], price=price) for k in ('epv', 'pvgo')
                                        if cfg.get(k) and 'price' in cfg[k]})
    shares = need(cfg, "shares", say("顶层", "top level"))
    nd = cfg.get("net_debt", 0.0)
    basis = cfg['cash_flow_type']
    wacc, g = cfg['wacc' if basis == 'FCFF' else 'cost_of_equity'], cfg['terminal_g']
    price = cfg.get("price")
    if shares <= 0: die(say("shares 必须为正", "shares must be positive"))
    if not (0 < wacc < 0.5): die(say(f"wacc={wacc} 不在合理范围 (0, 0.5)", f"wacc={wacc} is outside the reasonable range (0, 0.5)"))

    print(say(f"=== 输入 === 股本 {shares} | 净债 {nd} | {basis} 折现率 {wacc:.2%} | g {g:.2%}",
              f"=== Inputs === Shares {shares} | Net debt {nd} | {basis} discount rate {wacc:.2%} | g {g:.2%}")
          + (say(f" | 现价 {price:,.6g} {cfg['currency']}", f" | Price {price:,.6g} {cfg['currency']}") if price else ""))
    foreign = bool(price) and cfg['currency'] != cfg['price_currency']
    if foreign:
        print(say(f"  [币种] 行情价 {quote_price} {cfg['price_currency']} × {fx:g} = {price:,.4f} {cfg['currency']}；"
              f"以下每股值均为 {cfg['currency']}，除非另注",
                  (f"  [Currency] Quote {quote_price} {cfg['price_currency']} × {fx:g} = {price:,.4f} {cfg['currency']}; "
              f"per-share values below are in {cfg['currency']} unless noted")))

    if cfg.get('equity_bridge'):
        b = bridge_details(cfg['equity_bridge'])
        print(say(f"  [权益桥] 净债 {b['net_debt']:,.1f} + 少数股东 {b['minority_interest']:,.1f} − 持股 {b['stakes_net']:,.1f}"
              f"（折价前 {b['stakes_gross']:,.1f}）= 净扣减 {b['deduction']:,.1f}",
                  (f"  [Equity bridge] Net debt {b['net_debt']:,.1f} + minority interest {b['minority_interest']:,.1f} − stakes {b['stakes_net']:,.1f}"
              f" ({b['stakes_gross']:,.1f} before haircuts) = net deduction {b['deduction']:,.1f}")))
        print(say(f"    持股每股贡献 {b['stakes_net']/shares:,.2f}；不打折 {(b['stakes_gross']-b['stakes_net'])/shares:+,.2f}，"
              f"完全不计 {-b['stakes_net']/shares:+,.2f}（按当前股数）",
                  (f"    Stakes add {b['stakes_net']/shares:,.2f} per share; no haircut {(b['stakes_gross']-b['stakes_net'])/shares:+,.2f}, "
              f"no credit at all {-b['stakes_net']/shares:+,.2f} (at the current share count)")))

    weighted, probs, results = 0.0, 0.0, {}
    if cfg.get("scenarios"):
        print(say("\n=== 情景 DCF ===", "\n=== Scenario DCF ==="))
        if any(sc.get("annual_dilution", 0) < 0 for sc in cfg["scenarios"]):
            print(say("  [注] 净回购（负稀释率）按当前股数计算：FCF 未扣回购现金，再缩股会重复计算价值",
                      "  [Note] Net buybacks (negative dilution) use the current share count: FCF does not deduct buyback cash, so shrinking the share count too would count the value twice"))
        for sc in cfg["scenarios"]:
            r = dcf_value(sc, wacc, g, shares, nd, basis)
            results[sc["name"]] = r
            p = sc.get("prob", 0.0); probs += p; weighted += p * r["per_share"]
            tv_warn = " ⚠TV>80%" if r["tv_share"] > 0.80 else ""
            print(say(f"  {sc['name']:<8} p={p:.0%}  EV {r['ev']:>9,.0f} | 每股 {r['per_share']:>7,.1f} "
                  f"| 退出P/FCF {r['exit_pfcf']:.1f}x | TV占比 {r['tv_share']:.0%}{tv_warn} "
                  f"| 期末股本 {r['shares_end']:.2f}",
                      (f"  {sc['name']:<8} p={p:.0%}  EV {r['ev']:>9,.0f} | Per share {r['per_share']:>7,.1f} "
                  f"| Exit P/FCF {r['exit_pfcf']:.1f}x | TV share {r['tv_share']:.0%}{tv_warn} "
                  f"| Ending shares {r['shares_end']:.2f}")))
        if abs(probs - 1.0) > 1e-6:
            print(say(f"  [警告] 概率和 = {probs:.2f} ≠ 1，加权值不可用",
                      f"  [Warning] Probabilities sum to {probs:.2f} ≠ 1; the weighted value is unusable"))
        else:
            print(say(f"  ── 概率加权公允价值: {weighted:,.1f}/股", f"  ── Probability-weighted fair value: {weighted:,.1f}/share")
                  + (say(f"（较现价 {(weighted/price-1):+.0%}）", f" ({(weighted/price-1):+.0%} vs price)") if price else "")
                  + (f" = {weighted/fx:,.1f} {cfg['price_currency']}" if foreign else ""))

    if cfg.get('rate_check'): run_rate_check(cfg, wacc, price)

    sens = cfg.get("sensitivity")
    if sens and cfg.get("scenarios"):
        sc = next((s for s in cfg["scenarios"] if s["name"] == sens["scenario"]), None)
        if sc is None: die(say(f"sensitivity.scenario `{sens['scenario']}` 不在 scenarios 中",
                               f"sensitivity.scenario `{sens['scenario']}` is not in scenarios"))
        print(say(f"\n=== 敏感性（{sens['scenario']}，每股） ===", f"\n=== Sensitivity ({sens['scenario']}, per share) ==="))
        print("            " + "".join(f"g={gg:.1%}  " for gg in sens["g"]))
        for w in sens["wacc"]:
            cells = "".join(f"{dcf_value(sc, w, gg, shares, nd, basis)['per_share']:>7,.1f} " for gg in sens["g"])
            print(f"  WACC {w:.1%} {cells}")

    rev = cfg.get("reverse")
    if rev and price:
        r = reverse_dcf(price, shares, nd, wacc, g, need(rev, "interim_fcf", "reverse"),
                        need(rev, "steady_margins", "reverse"), rev.get("base_revenue"))
        print(say(f"\n=== 反向 DCF ===  EV {r['ev']:,.0f} | 建设期FCF现值 {r['pv_interim']:,.0f}",
                  f"\n=== Reverse DCF ===  EV {r['ev']:,.0f} | PV of build-out FCF {r['pv_interim']:,.0f}"))
        if any(s.get('annual_dilution', 0) > 0 for s in cfg['scenarios']):
            print(say("  [注] 反向 DCF 按当前股数、不含稀释计算；情景 DCF 含稀释，两者口径不同，报告须披露",
                      "  [Note] The reverse DCF uses the current share count without dilution; the scenario DCF includes dilution. The report must disclose the different basis"))
        print(say(f"  现价隐含稳态首年 FCF: {r['fcf_required']:,.0f}/年",
                  f"  First steady-state year FCF implied by the price: {r['fcf_required']:,.0f}/year"))
        for row in r["rows"]:
            cagr = say(f"，隐含营收 CAGR {row['implied_cagr']:.0%}", f", implied revenue CAGR {row['implied_cagr']:.0%}") if row["implied_cagr"] is not None else ""
            print(say(f"    @FCF率 {row['margin']:.0%} → 需营收 {row['revenue_required']:,.0f}{cagr}",
                      f"    @FCF margin {row['margin']:.0%} → needs revenue {row['revenue_required']:,.0f}{cagr}"))

    if cfg.get("pvgo"):        run_pvgo(cfg["pvgo"], cfg)
    if cfg.get("epv"):         run_epv(cfg["epv"])
    if cfg.get("eva"):         run_eva(cfg["eva"], cfg)
    if cfg.get("montecarlo"):  run_montecarlo(cfg["montecarlo"], cfg)
    run_position(results, cfg)

    if price and cfg.get("range_low") and cfg.get("range_high"):
        lo, hi = cfg["range_low"], cfg["range_high"]
        print(say(f"\n=== 标定 === 综合区间 [{lo}, {hi}] × 现价 {price:,.6g} → **{calibrate(price, lo, hi)}**",
                  f"\n=== Calibration === Combined range [{lo}, {hi}] × price {price:,.6g} → **{show_label(calibrate(price, lo, hi))}**"))
        if foreign:
            print(say(f"  折合 [{lo/fx:,.1f}, {hi/fx:,.1f}] × {quote_price} {cfg['price_currency']}",
                      f"  Equals [{lo/fx:,.1f}, {hi/fx:,.1f}] × {quote_price} {cfg['price_currency']}"))
        print(say("  （动作映射与否决项见 valuation-methods.md §9（英文报告用 valuation-methods.en.md §9），由分析师结合不确定性与财报可信度执行）",
                  "  (Action mapping and vetoes are in valuation-methods.en.md §9; the analyst applies them with uncertainty and earnings credibility)"))
    return results

DEMO = {
    "cash_flow_type": "FCFF", "cost_of_equity": 0.10,
    "price": 100.0, "currency": "USD", "price_currency": "USD",
    "shares": 1.0, "net_debt": 5.0, "wacc": 0.09, "terminal_g": 0.03,
    "scenarios": [
        {"name": "bear", "prob": 0.3, "revenue": [10, 11, 12, 13, 14],
         "fcf_margin": [0.10, 0.12, 0.14, 0.15, 0.16], "fade_years": 3,
         "fade_g_start": 0.05, "annual_dilution": 0.01},
        {"name": "base", "prob": 0.5, "revenue": [10, 12, 14, 17, 20],
         "fcf_margin": [0.12, 0.15, 0.18, 0.20, 0.22], "fade_years": 5,
         "fade_g_start": 0.10, "annual_dilution": 0.01},
        {"name": "bull", "prob": 0.2, "revenue": [10, 13, 17, 22, 28],
         "fcf_margin": [0.14, 0.18, 0.22, 0.25, 0.28], "fade_years": 5,
         "fade_g_start": 0.14, "annual_dilution": 0.02}],
    "sensitivity": {"scenario": "base", "wacc": [0.08, 0.09, 0.10], "g": [0.02, 0.03, 0.04]},
    "reverse": {"interim_fcf": [1.2, 1.8, 2.5, 3.4, 4.4],
                "steady_margins": [0.20, 0.25], "base_revenue": 10},
    "range_low": 45, "range_high": 75,
    "pvgo": {"earnings_ps": 5.5},
    "epv": {"earnings_basis": "NOPAT", "normalized_earnings": 6.0, "coc": 0.09,
            "net_debt": 5.0, "shares": 1.0, "asset_value": 30.0, "price": 100.0,
            "growth": {"g": 0.04, "roiic": 0.20, "mode": "franchise"},
            "asset_series": [["FY-2", 4.5, 26, 6.0], ["FY-1", 5.2, 28, 5.5], ["FY0", 6.0, 30, 5.0]]},
    "eva": {"invested_capital": 40.0, "nopat": 6.0, "fade_years": 10,
            "reinvestment_rate": 0.4, "roiic": 0.20},
    "montecarlo": {"n": 2000, "base_revenue": 10, "years": 5,
                   "growth_mean": 0.14, "growth_std": 0.06,
                   "margin_low": 0.10, "margin_mode": 0.18, "margin_high": 0.26},
}

if __name__ == "__main__":
    set_language(argv_language(sys.argv[1:]))
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", help=say("JSON 假设文件路径", "path to the JSON assumptions file"))
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--language", choices=["zh", "en"], default="zh", help=say("输出语言", "output language"))
    ap.add_argument("--json", action="store_true", help="Structured scenarios plus readable calculation log")
    a = ap.parse_args()
    try:
        if not a.demo and not a.config:
            ap.print_help(); sys.exit(1)
        cfg = DEMO if a.demo else read_json(a.config)
        if a.json:
            log = io.StringIO()
            with contextlib.redirect_stdout(log):
                result = run(cfg)
            weighted = sum(s.get('prob', 0) * result[s['name']]['per_share'] for s in cfg.get('scenarios', [])) if result else None
            print(json.dumps({'scenarios': result, 'weighted_per_share': weighted, 'calculation_log': log.getvalue()}, ensure_ascii=False, allow_nan=False))
        else:
            run(cfg)
    except (ValueError, KeyError, TypeError, OverflowError, OSError) as e:
        print(str(e), file=sys.stderr); sys.exit(2)
