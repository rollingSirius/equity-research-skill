"""Validate a research packet and render bound facts into Markdown."""
import argparse
import hashlib
import json
import re
from decimal import Decimal
from pathlib import Path
from research_common import simplified, traditional, number, positive, required_text, timestamp, iso_date, source_url, read_json, reporting_fx, currency_code, say, show_label, set_language
from industry_valuation import allowed_methods, calculate, compare_listings


def tables(text):
    """Return GFM pipe tables, excluding fenced examples."""
    lines = re.sub(r'```[\s\S]*?```', '', text).splitlines()
    output = []
    def cells(line):
        return [c.strip() for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
    for i in range(len(lines)-1):
        header = cells(lines[i])
        sep = cells(lines[i+1])
        if '|' not in lines[i] or len(header) != len(sep) or not all(re.fullmatch(r':?-{3,}:?', s) for s in sep):
            continue
        rows = []
        for line in lines[i+2:]:
            if not line.strip() or '|' not in line: break
            rows.append(cells(line))
        output.append((header, rows))
    return output


def populated(cell):
    plain = re.sub(r'[*_`]', '', cell).strip().lower()
    return bool(plain) and plain not in {'-', '--', '—', 'n/a', 'na', 'tbd', 'todo', '?', '未获取到', 'not obtained'}


def incomplete_row(header, row):
    """Blank cells are allowed only in a bold summary row that still states a result."""
    if len(row) != len(header): return True
    if all(cell.strip() for cell in row): return False
    return not (re.fullmatch(r'\*\*.+\*\*', row[0].strip()) and any(populated(cell) for cell in row[1:]))


NEGATED_BUY = re.compile(
    r'(?:不|勿|禁止|避免)(?:再|宜|要|应|建议|新增|继续|主动){0,3}(?:买入|加仓|建仓)'
    r"|\b(?:no|not|never|without|avoid|don't)\s+(?:(?:new|to|any|further)\s+){0,2}(?:buy|add|accumulat)\w*", re.I)


LABEL_PATTERNS = [
    ('显著低估', r'显著低估|(?:significantly|deeply) undervalued'),
    ('显著高估', r'显著高估|(?:significantly|deeply) overvalued'),
    ('低估', r'低估|undervalued'),
    ('高估', r'高估|overvalued'),
    ('合理', r'合理|fairly valued|fairly priced|^\W*(?:at )?fair value'),
]
# "Fair value range" and "合理价值区间" name a number, not a verdict.
VALUE_NOUNS = re.compile(r'合理(?:的)?(?:内在)?(?:价值|估值|价格|股价|区间|范围|水平)'
                         r'|fair[- ]value (?:range|band|estimate|interval|per share|of)', re.I)
VERDICT_MARKER = re.compile(r'(?:内在价值判断|intrinsic value(?: view| judge?ment)?)[\s*_]*[:：]', re.I)
PRIOR = re.compile(r'(?:上次|前次|上期|此前|原|previous|prior|before|old|last)\W*$', re.I)


def clause_labels(clause):
    masked = VALUE_NOUNS.sub(lambda m: '■' * len(m[0]), clause)
    found = []
    for label, pattern in LABEL_PATTERNS:
        masked, hits = re.subn(pattern, lambda m: '■' * len(m[0]), masked, flags=re.I)
        if hits: found.append(label)
    return found


# A denied label or the starting point of a change is not the verdict.
NOT_CURRENT = re.compile(
    r'(?:并?未|并?非|并?不(?:是|算|属于)?|没有)(?:被)?(?:显著)?(?:低估|高估|合理)'
    r'|(?:由|从)(?:显著)?(?:低估|高估|合理)(?=.{0,4}(?:上调|下调|调整|转|变|改|升|降|至|到|为))'
    r"|\b(?:not|no longer|neither|nor)\s+(?:significantly |deeply )?(?:under|over|fairly )valued"
    r'|\bfrom\s+(?:significantly |deeply )?(?:under|over|fairly )valued(?=\s+to\b)', re.I)


def segment_verdict(segment):
    """Labels in the first clause that states one; later clauses only qualify it."""
    segment = NOT_CURRENT.sub(lambda m: '■' * len(m[0]), segment)
    for clause in re.split(r'[,，;；(（]|\s[-–—]\s|——', segment):
        found = clause_labels(clause)
        if found: return found
    return []


def verdict_labels(text, qualified=False):
    """Every stated intrinsic-value verdict, each a list of canonical labels.

    Reads only what follows the marker, so wording elsewhere on the line cannot satisfy or break the
    check. qualified=True skips verdicts named for one listing ("H股内在价值判断"), which may differ.
    """
    listing = re.compile(r'(?:股|ADR|ADS|shares?|listing)[\s*_的]*$', re.I)
    verdicts = []
    for line in re.sub(r'```[\s\S]*?```', '', text).splitlines():
        if line.lstrip().startswith('|'): continue
        for m in VERDICT_MARKER.finditer(line):
            before = line[:m.start()]
            if PRIOR.search(before) or (qualified and listing.search(before)): continue
            segment = re.split(r'[|｜。]|\.(?:\s|$)', line[m.end():])[0]
            verdicts.append(segment_verdict(segment))
    marker = re.compile(r'[\s*_]*(?:内在价值判断|intrinsic value(?: view| judge?ment)?)[\s*_:：]*', re.I)
    for header, rows in tables(text):
        cells = [(h, c) for row in rows if row and marker.fullmatch(row[0]) for h, c in list(zip(header, row))[1:]]
        if len(rows) == 1:
            cells += [(h, c) for h, c in zip(header, rows[0]) if marker.fullmatch(h)]
        stated = [segment_verdict(c) for h, c in cells if not PRIOR.search(h)]
        # The first labelled cell is the verdict; the others explain it.
        verdicts += [v for v in stated if v][:1]
    return [v for v in verdicts if v]


def report_problems(text):
    problems = []
    chapters = re.findall(r'^##\s+(?:([一二三四五六七八九])[、.\s]|([1-9])[.、\s])', text, re.M)
    numbers = [int(b) if b else '一二三四五六七八九'.index(a)+1 for a, b in chapters]
    if numbers != list(range(1, 10)):
        problems.append(('REPORT_CHAPTERS', say('Require nine numbered chapters in order (1..9 or 一..九)', 'Require nine numbered chapters in order (1..9)')))
    if not re.search(r'https?://[^\s)>]+', text):
        problems.append(('REPORT_SOURCE_URL_MISSING', 'No traceable source URL'))
    for header, rows in tables(text):
        if not rows or any(incomplete_row(header, row) for row in rows):
            problems.append(('REPORT_EMPTY_TABLE', ', '.join(header)))
    grades = re.findall(r'(?:财报可信度(?:等级)?|earnings.credibility(?: grade)?|credibility(?: grade)?)\s*[:：|]\s*([ABCD])\b', text, re.I)
    actions = re.findall(r'(?:投资动作|investment action|action)\s*[:：]\s*([^\n|｜]+)', text, re.I)
    for grade in grades:
        for action in actions:
            if grade.upper() == 'D' and not re.fullmatch(r'\s*(?:规避|avoid)[。.!\s]*', action, re.I):
                problems.append(('REPORT_CREDIBILITY_VETO', 'D requires avoid'))
            if grade.upper() == 'C' and re.search(r'买入|加仓|建仓|\b(?:buy|add|accumulate)(?:ing)?\b', NEGATED_BUY.sub('', action), re.I):
                problems.append(('REPORT_CREDIBILITY_VETO', 'C prohibits buy/add'))
    return problems


def validate_packet(packet, root, report=None):
    """Each critical assertion is explicit and source-bound; semantic truth still needs review."""
    if packet.get('schema_version') != 1: raise ValueError('schema_version must be 1')
    m = packet['manifest']
    for k in ('report_id', 'ticker', 'listing', 'currency', 'unit', 'fiscal_year_end', 'accounting_basis', 'shares_basis'):
        required_text(m.get(k), 'manifest.'+k)
    if m['language'] not in {'zh', 'en'}: raise ValueError('validated report languages are zh/en')
    asof = timestamp(m['data_cutoff'])
    if timestamp(m['published_at']) < asof: raise ValueError('publication before data cutoff')
    if timestamp(m['price_timestamp']) > asof: raise ValueError('future price timestamp')
    if (asof-timestamp(m['price_timestamp'])).days > 7: raise ValueError('price more than 7 days stale')
    if m['mode'] not in {'full', 'earnings'} or m['coverage'] not in {'initiation', 'update'}:
        raise ValueError('invalid mode/coverage')
    currency_code(m['currency'], 'manifest.currency')
    fx = reporting_fx(m)
    if fx != 1 or m['price_currency'] != m['currency']:
        if timestamp(m['fx_timestamp']) > asof: raise ValueError('look-ahead manifest FX')
        if (asof-timestamp(m['fx_timestamp'])).days > 7: raise ValueError('manifest FX more than 7 days stale')
    price = positive(m['price'], 'price'); shares = positive(m['shares'], 'shares')
    if 'market_cap' in m and abs(number(m['market_cap'], 'market_cap') - price*shares) > .001*price*shares:
        raise ValueError('market cap != price * shares (units must match)')
    sources = {}
    for s in packet['sources']:
        sid = required_text(s['id'], 'source.id')
        if sid in sources: raise ValueError('duplicate source id')
        source_url(s['url']); required_text(s['locator'], 'source locator/page')
        if timestamp(s['published_at']) > asof: raise ValueError('source published after cutoff')
        timestamp(s['retrieved_at'])
        sources[sid] = s
    if not sources: raise ValueError('sources cannot be empty')
    if m['price_currency'] != m['currency'] and m.get('fx_source_id') not in sources:
        raise ValueError('manifest fx_source_id missing')
    facts = {}
    for f in packet['facts']:
        fid = required_text(f['id'], 'fact.id')
        if fid in facts: raise ValueError('duplicate fact id')
        required_text(f['metric'], 'fact.metric'); required_text(f['period'], 'fact.period')
        required_text(f['unit'], 'fact.unit'); required_text(f['basis'], 'fact.basis')
        if f['source_id'] not in sources: raise ValueError('unknown fact source')
        number(f['value'], 'fact.value')
        facts[fid] = f
    if not facts: raise ValueError('facts cannot be empty')
    claims = {}
    for c in packet['claims']:
        cid = required_text(c['id'], 'claim.id')
        if cid in claims: raise ValueError('duplicate claim id')
        for k in ('text', 'invalidation', 'rationale'):
            required_text(c.get(k), 'claim.'+k)
        if not c.get('fact_ids') or any(fid not in facts for fid in c['fact_ids']):
            raise ValueError('claim must reference existing facts')
        claims[cid] = c
    d = packet['decision']
    if d['credibility'] not in {'A', 'B', 'C', 'D'}: raise ValueError('invalid credibility')
    if d['action'] not in {'buy', 'hold', 'wait', 'reduce', 'avoid'}: raise ValueError('invalid action')
    if d['credibility'] == 'D' and d['action'] != 'avoid': raise ValueError('D credibility requires avoid')
    if d['credibility'] == 'C' and d['action'] == 'buy': raise ValueError('C credibility prohibits buy')
    if not d.get('claim_ids') or any(cid not in claims for cid in d['claim_ids']):
        raise ValueError('decision requires existing claim IDs')
    required_text(d['intrinsic_value'], 'intrinsic_value')
    for k in ('upside_invalidation', 'downside_invalidation'):
        required_text(d[k], k)
    methods = packet['valuations']
    registry = read_json(Path(__file__).resolve().parents[1] / 'references' / 'industry-rules.json')
    if m['industry'] not in registry['industries']: raise ValueError('unknown manifest industry')
    secondary = m.get('secondary_industries', [])
    if not isinstance(secondary, list) or len(secondary) > 3 or len({m['industry'], *secondary}) != len(secondary) + 1:
        raise ValueError('secondary_industries: up to three different slugs besides the primary industry')
    if any(s not in registry['industries'] for s in secondary): raise ValueError('unknown secondary industry')
    allowed = allowed_methods(m['industry'])
    used = set()
    for v in methods:
        method = v['method']
        if method not in allowed: raise ValueError(f'{method} not supported for {m["industry"]}')
        if method in used: raise ValueError('duplicate valuation method')
        used.add(method)
        config = v['inputs']
        if not v.get('fact_ids') or any(fid not in facts for fid in v['fact_ids']):
            raise ValueError('valuation requires input evidence fact IDs')
        if config.get('currency') != m['currency'] or config.get('unit') != m['unit']:
            raise ValueError('valuation currency/unit mismatch')
        if config.get('shares') != shares: raise ValueError('valuation share basis mismatch')
        if 'price' in config and (config['price'] != price or config.get('price_currency') != m['price_currency']
                                  or reporting_fx(config) != fx):
            raise ValueError('valuation price, price_currency or FX differs from manifest')
        if method == 'dcf':
            import dcf
            config = dcf.validate_config(config)
            rate = config['wacc' if config['cash_flow_type'] == 'FCFF' else 'cost_of_equity']
            actual = sum(s['prob'] * dcf.dcf_value(s, rate, config['terminal_g'], shares,
                          config.get('net_debt', 0), config['cash_flow_type'])['per_share'] for s in config['scenarios'])
        elif method in {'epv', 'eva'}:
            raise ValueError('packet: use DCF plus an implemented industry method; EPV/EVA remain supplementary')
        else:
            actual = calculate(dict(config, method=method))['per_share']
        number(v['per_share'], 'valuation.per_share')
        if abs(actual-v['per_share']) > max(.01, abs(actual)*.001):
            raise ValueError(f'valuation result does not recompute: {method} per_share is {v["per_share"]}, recomputed {actual:.4f}')
        required_text(v['independence_rationale'], 'independence_rationale')
    # FCFE has no bridge: it already is an equity flow, so it is not compared.
    operating = [v for v in methods if v['method'] in {'sotp', 'nav'}
                 or (v['method'] == 'dcf' and v['inputs']['cash_flow_type'] == 'FCFF')]
    if any('equity_bridge' in v['inputs'] for v in methods):
        operating += [v for v in methods if v['method'] == 'multiple' and v['inputs']['basis'] == 'enterprise']
    bridges = [v['inputs'].get('equity_bridge') for v in operating]
    required = any(bridges) or any(v['method'] == 'dcf' for v in operating) and any(v['method'] in {'sotp', 'nav'} for v in operating)
    if len(bridges) > 1 and required and (None in bridges or any(b != bridges[0] for b in bridges)):
        raise ValueError('FCFF DCF, sum-of-parts/NAV and enterprise multiples need the same equity_bridge, '
                         'so stakes and debt are counted once in each')
    if len(used) < 2: raise ValueError('two applicable methods required')
    from dcf import calibrate
    chosen = packet.get('value_range', {})
    low = number(chosen.get('low', min(v['per_share'] for v in methods)), 'value_range.low')
    high = number(chosen.get('high', max(v['per_share'] for v in methods)), 'value_range.high')
    if chosen: required_text(chosen.get('rationale'), 'value_range.rationale')
    if low > high: raise ValueError('value_range.low exceeds value_range.high')
    results = [v['per_share'] for v in methods]
    if low > max(results) or high < min(results):
        raise ValueError(f'value_range {low:g}-{high:g} contains none of the span of the method results {min(results):g}-{max(results):g}')
    expected_label = calibrate(price * fx, low, high)
    if INTRINSIC_ZH.get(d['intrinsic_value']) != expected_label:
        raise ValueError('intrinsic label differs from calibrated valuation range')
    cheap = {'低估', '显著低估'}
    if d['action'] == 'buy' and not packet.get('listings') and expected_label not in cheap:
        raise ValueError(f'action buy needs an undervalued label; the calibrated label is {show_label(expected_label)}')
    listing_results = []
    if packet.get('listings'):
        listing_results = compare_listings(packet['listings'], methods[0]['per_share'])
        for listing in packet['listings']:
            if timestamp(listing['price_timestamp']) > asof or timestamp(listing['fx_timestamp']) > asof:
                raise ValueError('look-ahead listing price/FX')
            if (asof-timestamp(listing['price_timestamp'])).days > 7 or (asof-timestamp(listing['fx_timestamp'])).days > 7:
                raise ValueError('stale listing price/FX')
            if listing['source_id'] not in sources: raise ValueError('listing source missing')
            if listing['action'] not in {'buy', 'hold', 'wait', 'reduce', 'avoid'}:
                raise ValueError('invalid listing action')
            if d['credibility']=='D' and listing['action']!='avoid': raise ValueError('D veto applies to every listing')
            if d['credibility']=='C' and listing['action']=='buy': raise ValueError('C veto applies to every listing')
            required_text(listing['action_reason'], 'listing.action_reason')
        for listing, row in zip(packet['listings'], listing_results):
            label = calibrate(row['price_per_underlying_reporting'], low, high)
            if listing['action'] == 'buy' and label not in cheap:
                raise ValueError(f'{listing["symbol"]}: action buy needs an undervalued label; at this price it is {show_label(label)}')
        if d['action'] == 'buy' and all(listing['action'] != 'buy' for listing in packet['listings']):
            raise ValueError('action buy needs at least one listing whose own action is buy')
    elif m.get('cross_listing_comparison'):
        raise ValueError('cross-listing comparison requires listing prices, FX, ratios and separate actions')
    implied = packet['market_implied']
    for k in ('variable', 'rationale'):
        required_text(implied[k], 'market_implied.'+k)
    number(implied['value'], 'market_implied.value')
    if implied['source_id'] not in sources: raise ValueError('market implied source missing')
    statuses = {}
    required_checks = {'accruals', 'cash_conversion', 'm_score', 'receivables', 'governance', 'coverage'}
    for check in packet['checks']:
        cid = check['id']
        if cid in statuses: raise ValueError('duplicate check id')
        status = check['status']
        if status not in {'verified', 'not_checked', 'not_applicable'}: raise ValueError('invalid check status')
        required_text(check['reason'], 'check.reason')
        if status == 'verified' and (not check.get('source_ids') or any(s not in sources for s in check['source_ids'])):
            raise ValueError('verified checks require source IDs')
        if status == 'not_checked' and not check.get('impact'):
            raise ValueError('not_checked requires impact on decision/confidence')
        statuses[cid] = status
    if not required_checks <= statuses.keys(): raise ValueError('missing check coverage statuses')
    if m['industry'] in {'banks', 'insurance'}:
        if statuses['m_score'] != 'not_applicable' or statuses['accruals'] != 'not_applicable':
            raise ValueError('industrial M-Score/accrual thresholds do not apply to banks/insurance')
        if statuses.get('industry_risks') != 'verified':
            raise ValueError('banks/insurance require sourced industry_risks alternative checks')
    if any(s == 'not_checked' for s in statuses.values()) and d['action'] == 'buy':
        raise ValueError('incomplete required checks prohibit buy in delivery mode')
    forecast_ids = set()
    for forecast in packet['forecasts']:
        from forecast_ledger import validate_forecast
        validate_forecast(forecast)
        if forecast['id'] in forecast_ids: raise ValueError('duplicate forecast id')
        forecast_ids.add(forecast['id'])
        if forecast['ticker'] != m['ticker']: raise ValueError('forecast ticker mismatch')
        if forecast['report_id'] != m['report_id'] or timestamp(forecast['created_at']) > timestamp(m['published_at']):
            raise ValueError('forecast/report identity or timestamp mismatch')
    if not packet['forecasts']: raise ValueError('forecast register empty')
    from market_path import analyze
    market = analyze(packet['market_path'])
    if timestamp(packet['market_path']['as_of']) != asof: raise ValueError('market cutoff differs from report')
    if packet['market_path']['ticker'] != m['ticker'] or packet['market_path']['currency'] != m['price_currency']:
        raise ValueError('market ticker/price currency differs from report')
    if packet['market_path'].get('consensus_currency', m['price_currency']) not in {m['currency'], m['price_currency']}:
        raise ValueError('consensus currency is neither the statement nor the quote currency')
    if market['status'] != 'ready' and d.get('market_direction') != 'unavailable':
        raise ValueError('missing market data requires unavailable direction')
    if d.get('market_direction') not in {'up', 'neutral', 'down', 'unavailable'}:
        raise ValueError('invalid market direction')
    if m['coverage'] == 'update':
        prior_path = (Path(root) / m['previous_packet']).resolve()
        prior = read_json(prior_path)
        if prior['manifest']['report_id'] == m['report_id']: raise ValueError('update needs a new report ID')
        if prior['manifest']['ticker'] != m['ticker'] or timestamp(prior['manifest']['published_at']) >= timestamp(m['published_at']):
            raise ValueError('previous packet is not an earlier report for this ticker')
        for change in packet['changes']:
            required_text(change['reason'], 'change.reason')
        if not packet['changes']: raise ValueError('update requires a change bridge (including unchanged conclusion)')
        if packet.get('previous_packet_sha256') != hashlib.sha256(prior_path.read_bytes()).hexdigest():
            raise ValueError('previous packet hash missing or changed')
        for change in packet['changes']:
            if 'before' not in change or 'after' not in change: raise ValueError('change bridge needs before/after values')
        reviews = {r['forecast_id'] for r in packet['reviews']}
        if len(reviews) != len(packet['reviews']): raise ValueError('duplicate prior forecast review')
        from forecast_ledger import score
        previous_forecasts = {f['id']: f for f in prior['forecasts']}
        for review in packet['reviews']:
            if review['forecast_id'] not in previous_forecasts: raise ValueError('review refers to unknown prior forecast')
            if timestamp(review['observed_at']) > asof: raise ValueError('review observation after report cutoff')
            score(previous_forecasts[review['forecast_id']], review)
        due = {f['id'] for f in prior['forecasts'] if iso_date(f['review_date']) <= asof.date()}
        if not due <= reviews: raise ValueError('due prior forecasts lack review')
    if report is not None:
        text = simplified(Path(report).read_text(encoding='utf-8'))
        for c in claims.values():
            if simplified(c['text']) not in text: raise ValueError(f'claim {c["id"]} not reflected in report')
        unbound = [f['id'] for f in facts.values() if simplified(fact_display(f, sources, m['language'])) not in text]
        if unbound: raise ValueError('fact not bound to report: ' + ', '.join(unbound))
        for v in methods:
            if simplified(valuation_display(v, m)) not in text: raise ValueError('valuation result not bound to report')
        if decision_display(d) not in text: raise ValueError('report decision differs from packet')
        if simplified(bind_report('{{decision}}', packet)).split('\n')[0] not in text:
            raise ValueError('visible credibility/action differs from packet')
        if listing_results and simplified(listing_display(packet)) not in text:
            raise ValueError('listing comparison not bound to report')
        if any(v != [expected_label] for v in verdict_labels(text, qualified=bool(packet.get('listings')))):
            raise ValueError(f'a stated intrinsic value verdict differs from the calibrated label {show_label(expected_label)}')
        visible_actions = re.findall(r'(?:投资动作|investment action)[*_]*\s*[:：]\s*([^\n|｜。]+)', text, re.I)
        if not visible_actions or any(stated_action(a) != d['action'] for a in visible_actions):
            raise ValueError('visible report action differs from packet; use bound decision')
        if packet.get('report_sha256') != hashlib.sha256(Path(report).read_bytes()).hexdigest():
            raise ValueError('report hash missing or stale; rebind after editing')
    return {'status': 'partial' if 'not_checked' in statuses.values() else 'verified', 'checks': statuses,
            'market': market, 'listings': listing_results}


CURRENCY_ZH = {'USD': '美元', 'CNY': '元人民币', 'HKD': '港元'}
SCALE = {'thousand': 3, 'million': 6, 'billion': 9}


def chinese_amount(value, unit):
    """9.226 "billion USD" reads 92.26 亿美元 in Chinese. Only the decimal point moves, so no digit is lost."""
    scale, _, currency = unit.partition(' ')
    if scale not in SCALE or not re.fullmatch(r'[A-Z]{3}', currency): return None
    amount = Decimal(str(value)).scaleb(SCALE[scale])
    power, word = (8, '亿') if abs(amount) >= 10**8 else (4, '万') if abs(amount) >= 10**4 else (0, '')
    digits = f'{amount.scaleb(-power):,f}'
    if '.' in digits: digits = digits.rstrip('0').rstrip('.')
    return f'{digits} {word}{CURRENCY_ZH.get(currency, " " + currency if word else currency)}'


def fact_display(f, sources, language='en'):
    # Full precision: a rounded or scientific-notation figure would misquote the filing.
    source = sources[f['source_id']]
    shown = chinese_amount(f['value'], f['unit']) if language == 'zh' else None
    return f'{shown or format(f["value"], ",") + " " + f["unit"]} ([{source.get("name") or f["source_id"]}]({source["url"]}))'


ACTIONS = {'买入': 'buy', '分批买入': 'buy', '持有': 'hold', '观望': 'wait', '减持': 'reduce', '规避': 'avoid',
           'buy': 'buy', 'buy in tranches': 'buy', 'hold': 'hold', 'wait': 'wait', 'wait and see': 'wait',
           'reduce': 'reduce', 'avoid': 'avoid'}


def stated_action(words):
    """The packet action that a report's wording stands for, or None. A condition after the action is allowed."""
    return ACTIONS.get(re.split(r'[,，;；(（]', words)[0].strip(' *_').lower())


def decision_display(d):
    return f'<!-- decision: {d["credibility"]}|{d["action"]}|{d["market_direction"]} -->'


METHOD_NAMES = {'dcf': ('DCF', 'DCF'), 'residual_income': ('剩余收益', 'Residual income'), 'ddm': ('DDM', 'DDM'),
                'sotp': ('分部估值', 'Sum of the parts'), 'nav': ('NAV', 'NAV'), 'rnpv': ('rNPV', 'rNPV'),
                'multiple': ('倍数法', 'Multiple')}


def per_share_text(value):
    """One decimal, and more only where a low per-share value would lose its meaning."""
    return f'{value:,.{1 if abs(value) >= 10 else 2 if abs(value) >= 1 else 4}f}'


def valuation_display(v, manifest):
    chinese = manifest['language'] == 'zh'
    def amount(value, currency):
        return f'每股 {per_share_text(value)} {currency}' if chinese else f'{per_share_text(value)} {currency} per share'
    name = METHOD_NAMES.get(v['method'], (v['method'], v['method']))[0 if chinese else 1]
    text = name + ('：' if chinese else ': ') + amount(v['per_share'], manifest['currency'])
    if manifest['price_currency'] != manifest['currency']:
        converted = amount(v['per_share'] / reporting_fx(manifest), manifest['price_currency'])
        text += f'（{converted}）' if chinese else f' ({converted})'
    return text


INTRINSIC_ZH = {'significantly undervalued': '显著低估', 'undervalued': '低估', 'fairly valued': '合理',
                'overvalued': '高估', 'significantly overvalued': '显著高估'}


ACTIONS_ZH = {'buy': '买入', 'hold': '持有', 'wait': '观望', 'reduce': '减持', 'avoid': '规避'}


def listing_display(packet):
    rows = compare_listings(packet['listings'], packet['valuations'][0]['per_share'])
    if packet['manifest']['language'] == 'zh':
        lines = [f'| 上市地代码 | 币种 | 每股普通股现价（{packet["manifest"]["currency"]}） | 公允价值（当地币种） | 上行空间 | 动作 | 理由 |',
                 '|---|---|---|---|---|---|---|']
        for row, listing in zip(rows, packet['listings']):
            reason = listing['action_reason'].replace('|', '\\|').replace('\n', ' ')
            lines.append(f'| {row["symbol"]} | {row["currency"]} | {row["price_per_underlying_reporting"]:.4f} | '
                         f'{row["fair_value_local"]:.4f} | {row["upside"]:.2%} | {ACTIONS_ZH[listing["action"]]} | {reason} |')
        anchor = METHOD_NAMES.get(packet['valuations'][0]['method'], (packet['valuations'][0]['method'],))[0]
        lines.append(f'第一个上市地相对第二个的溢价：{rows[0]["premium_to_second"]:.2%}。估值锚：{anchor}。')
        return '\n'.join(lines)
    lines = ['| Listing | Currency | Price / underlying (' + packet['manifest']['currency'] + ') | Fair value (local) | Upside | Action | Reason |',
             '|---|---|---|---|---|---|---|']
    for row, listing in zip(rows, packet['listings']):
        reason = listing['action_reason'].replace('|', '\\|').replace('\n', ' ')
        lines.append(f'| {row["symbol"]} | {row["currency"]} | {row["price_per_underlying_reporting"]:.4f} | '
                     f'{row["fair_value_local"]:.4f} | {row["upside"]:.2%} | {listing["action"]} | {reason} |')
    lines.append(f'First listing premium to second: {rows[0]["premium_to_second"]:.2%}. '
                 f'Valuation anchor: {packet["valuations"][0]["method"]}.')
    return '\n'.join(lines)


def bind_report(template, packet):
    # A report written in Traditional Chinese gets its bound words in Traditional Chinese too.
    written = [template] + [c.get('text', '') for c in packet.get('claims', [])]
    fixed = traditional if packet['manifest']['language'] == 'zh' and any(simplified(w) != w for w in written) else str
    sources = {s['id']: s for s in packet['sources']}
    facts = {f['id']: f for f in packet['facts']}
    def bound_fact(f):
        amount, link = fact_display(f, sources, packet['manifest']['language']).split(' ([', 1)
        return fixed(amount) + ' ([' + link  # the source's own name stays as written
    text = re.sub(r'\{\{fact:([\w.-]+)\}\}', lambda m: bound_fact(facts[m[1]]), template)
    valuations = {v['method']: v for v in packet['valuations']}
    text = re.sub(r'\{\{valuation:([\w.-]+)\}\}', lambda m: fixed(valuation_display(valuations[m[1]], packet['manifest'])), text)
    if '{{fact:' in text: raise ValueError('unresolved fact placeholder')
    d = packet['decision']
    if packet['manifest']['language'] == 'zh':
        directions = {'up': '偏上', 'neutral': '中性', 'down': '偏下', 'unavailable': '无法判断'}
        summary = (f'财报可信度：{d["credibility"]}｜投资动作：{ACTIONS_ZH[d["action"]]}｜'
                   f'内在价值判断：{INTRINSIC_ZH[d["intrinsic_value"]]}｜未来 1–3 个月市场交易方向：{directions[d["market_direction"]]}')
    else:
        actions = {'wait': 'wait and see'}
        directions = {'up': 'upward bias', 'neutral': 'neutral', 'down': 'downward bias', 'unavailable': 'cannot be determined'}
        summary = (f'Credibility: {d["credibility"]} | Investment action: {actions.get(d["action"], d["action"])} | '
                   f'Intrinsic value view: {d["intrinsic_value"]} | 1–3 month market trading direction: {directions[d["market_direction"]]}')
    text = text.replace('{{decision}}', fixed(summary) + '\n' + decision_display(d))
    if '{{listings}}' in text: text = text.replace('{{listings}}', fixed(listing_display(packet)))
    if re.search(r'\{\{(?:fact:|valuation:|decision|listings)', text): raise ValueError('unresolved binding placeholder')
    return text


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet', required=True)
    parser.add_argument('--template')
    parser.add_argument('--output')
    args = parser.parse_args()
    try:
        p = read_json(args.packet)
        set_language(p.get('manifest', {}).get('language') if isinstance(p, dict) else None)
        if args.template:
            if not args.output: raise ValueError('--output required')
            output = Path(args.output)
            if output.exists(): raise ValueError(f'{output} already exists; delete it first to bind the template again')
            rendered = bind_report(Path(args.template).read_text(encoding='utf-8'), p)
            output.write_text(rendered, encoding='utf-8')
            print(json.dumps({'report_sha256': hashlib.sha256(output.read_bytes()).hexdigest()}))
        else:
            print(json.dumps(validate_packet(p, Path(args.packet).parent, args.output), ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(2, f'{exc}\n')
