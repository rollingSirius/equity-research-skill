"""Six offline synthetic workflows. These test contracts, not investment performance."""
import argparse
import copy
import csv
import hashlib
import json
import sys
import contextlib
import io
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from check_research_output import run as check
from report_contract import bind_report


def packet(industry='saas'):
    source = {'id': 's1', 'url': 'https://www.sec.gov/edgar/search/', 'locator': 'Synthetic fixture, not issuer data',
              'published_at': '2026-01-15T00:00:00Z', 'retrieved_at': '2026-07-21T00:00:00Z'}
    common = {'shares': 10, 'currency': 'USD', 'unit': 'million'}
    multiple = dict(common, method='multiple', metric=10, metric_name='net income', multiple=10, basis='equity')
    dcf = dict(common, cash_flow_type='FCFF', wacc=.1, terminal_g=0, price=10, price_currency='USD', net_debt=0,
               scenarios=[{'name': n, 'prob': p, 'fcf': [10]*5, 'evidence_strength': '中'} for n, p in [('bear', .3), ('base', .5), ('bull', .2)]])
    first, second, value = ('dcf', dcf), ('multiple', multiple), 10
    if industry == 'banks':
        first = ('residual_income', dict(common, book_equity=100, cost_of_equity=.1, net_income=[10]*5, dividends=[10]*5))
    elif industry == 'pharma':
        first = ('rnpv', dict(common, assets=[{'id': 'asset1', 'discount_rate': .1, 'success_probability': .5,
                     'success_cashflows': [220], 'development_costs': [0], 'cost_probabilities': [1]}]))
        second = ('sotp', dict(common, components=[{'id': 'asset1', 'basis': 'equity', 'value': 100}]))
    elif industry == 'reits':
        first = ('nav', dict(common, components=[{'id': 'properties', 'basis': 'enterprise', 'value': 150, 'net_debt': 50}]))
        second = ('ddm', dict(common, dividends=[10]*5, cost_of_equity=.1, terminal_g=0))
    valuations = [{'method': method, 'inputs': inputs, 'per_share': value, 'fact_ids': ['f1'],
                   'independence_rationale': 'Synthetic alternate assumption set; real reports must justify independent inputs.'}
                  for method, inputs in (first, second)]
    return {
        'schema_version': 1,
        'manifest': {'report_id': 'SYNTH-20260721', 'ticker': 'SYNTH', 'listing': 'TEST', 'currency': 'USD', 'price_currency': 'USD', 'unit': 'million',
                     'fiscal_year_end': '12-31', 'accounting_basis': 'GAAP', 'shares_basis': 'current diluted',
                     'data_cutoff': '2026-07-21T20:00:00Z', 'published_at': '2026-07-21T21:00:00Z',
                     'price_timestamp': '2026-07-21T20:00:00Z', 'price': 10, 'shares': 10, 'market_cap': 100,
                     'mode': 'full', 'coverage': 'initiation', 'industry': industry, 'language': 'zh'},
        'sources': [source],
        'facts': [{'id': 'f1', 'metric': 'revenue', 'financial_column': 'revenue', 'period': '2025', 'unit': 'million USD', 'basis': 'GAAP', 'value': 100, 'source_id': 's1'}],
        'claims': [{'id': 'c1', 'text': '合成公司的收入保持稳定。', 'invalidation': '下一财年收入下降超过10%。',
                    'rationale': '用于测试来源关联和报告绑定。', 'fact_ids': ['f1']}],
        'decision': {'credibility': 'B', 'action': 'wait', 'intrinsic_value': 'fairly valued', 'market_direction': 'unavailable',
                     'claim_ids': ['c1'], 'upside_invalidation': '盈利增长超过10%', 'downside_invalidation': '收入下降超过10%'},
        'valuations': valuations,
        'market_implied': {'variable': 'earnings multiple', 'value': 10, 'rationale': 'price * shares / earnings', 'source_id': 's1'},
        'checks': [{'id': k, 'status': 'not_applicable' if industry == 'banks' and k in {'accruals', 'm_score'} else 'verified',
                    'reason': 'Synthetic bank credit/capital alternatives; no industrial thresholds' if industry == 'banks' else 'Synthetic inputs inspected for the fixed fixture',
                    'source_ids': ['s1']}
                   for k in ('accruals', 'cash_conversion', 'm_score', 'receivables', 'governance', 'coverage', 'industry_risks')],
        'forecasts': [{'id': 'forecast-1', 'report_id': 'SYNTH-20260721', 'ticker': 'SYNTH', 'metric': 'revenue', 'unit': 'million USD',
                       'kind': 'kpi', 'baseline': 100, 'low': 90, 'high': 110, 'created_at': '2026-07-21T20:00:00Z',
                       'review_date': '2026-10-31', 'invalidation': 'Sales decline', 'source_url': source['url']}],
        'market_path': {'as_of': '2026-07-21T20:00:00Z', 'ticker': 'SYNTH', 'benchmark': 'TEST-INDEX', 'currency': 'USD',
                        'adjustment': 'total_return', 'prices': [], 'events': [], 'consensus': []},
    }


def report_template(p):
    industry = p['manifest']['industry']
    kpis = {'saas': ('NRR', 'Rule of 40'), 'banks': ('NIM', 'CET1'), 'pharma': ('PoS', 'cash runway'),
            'reits': ('FFO', 'cap rate')}[industry]
    content = f'''# Synthetic（SYNTH）个股投资研究报告

合成测试数据，不是公开公司研报。数据截止：2026-07-21。
行业附录: {industry}

## 1. 一页速览
{{{{decision}}}}
内在价值判断：合理｜未来 1–3 个月市场交易方向：无法判断。
我的判断：合成公司的收入保持稳定。
上行证伪：盈利增长超过10%。下行证伪：收入下降超过10%。
市场最可能先交易的变量尚缺数据，不能形成方向判断。

| {kpis[0]} | {kpis[1]} |
|---|---|
| 10% | 12 |

## 2. 业务详情
收入：{{{{fact:f1}}}}。
## 3. 竞争分析
本案例只验证结构和计算契约，不验证商业竞争优势。
## 4. 治理
治理证据为合成测试输入，不应解释为对真实公司的背书。
## 5. 财务质量
财务数据包含五个完整财年和八个季度，使用同一测试口径。
## 6. 估值
估值由 scripts/dcf.py 或 scripts/industry_valuation.py 运行。
市场隐含倍数为10；情景输入和行业方法在 packet 中可复算。
## 7. 分析师评价
未获取到：真实分析师覆盖。本例不伪造一致预期。
## 8. 催化剂
预测登记：收入区间90至110，验证日期2026-10-31。
## 9. 投资结论
由于缺少市场路径数据，等待观察，不输出精确交易概率。
## 附录
数据来源与时间戳：[合成来源定位](https://www.sec.gov/edgar/search/) 2026-01-15。
'''
    content += '\n' + '\n'.join('{{valuation:'+v['method']+'}}' for v in p['valuations']) + '\n'
    if p.get('listings'): content += '\n{{listings}}\n'
    return content


def write_case(folder, p):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    text = bind_report(report_template(p), p)
    (folder/'report.md').write_text(text, encoding='utf-8')
    p['report_sha256'] = hashlib.sha256(text.encode()).hexdigest()
    (folder/'packet.json').write_text(json.dumps(p, ensure_ascii=False, indent=2), encoding='utf-8')
    first = p['valuations'][0]
    (folder/'assumptions.json').write_text(json.dumps(dict(first['inputs'], method=first['method'])), encoding='utf-8')
    fields = ['period', 'currency', 'unit', 'accounting_basis', 'revenue', 'gross_profit', 'net_income', 'cfo', 'capex', 'fcf',
              'total_assets', 'receivables', 'ppe', 'current_assets', 'depreciation', 'sga', 'total_liabilities', 'period_end', 'available_at', 'source_url']
    periods = [f'FY{y}' for y in range(2021, 2026)] + [f'{y}Q{q}' for y in (2024, 2025) for q in range(1, 5)]
    with open(folder/'financials.csv', 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f); writer.writerow(fields)
        for period in periods:
            from calendar import monthrange
            year = int(period[2:]) if period.startswith('FY') else int(period[:4])
            month = 12 if period.startswith('FY') else int(period[-1])*3
            end = f'{year}-{month:02}-{monthrange(year, month)[1]}'
            writer.writerow([period, 'USD', 'million', 'GAAP', 100, 60, 10, 12, 2, 10, 200, 10, 50, 80, 5, 10, 50,
                             end, '2026-01-15T00:00:00Z', 'https://www.sec.gov/edgar/search/'])
    return SimpleNamespace(report=str(folder/'report.md'), packet=str(folder/'packet.json'),
                           assumptions=str(folder/'assumptions.json'), financials=str(folder/'financials.csv'),
                           industry=[p['manifest']['industry']], language='zh', strict=True, delivery=True, json=True)


def run_suite(output):
    output = Path(output)
    results = []
    for case, industry in [('us-tech', 'saas'), ('bank', 'banks'), ('biotech', 'pharma'), ('reit', 'reits'), ('ah-comparison', 'banks')]:
        p = packet(industry)
        if case == 'ah-comparison':
            p['manifest']['cross_listing_comparison'] = True
            p['listings'] = [dict(symbol=symbol, currency=currency, price=price, fx_to_reporting=fx,
                                  underlying_shares_per_security=1, source_id='s1', action='wait', action_reason='Synthetic parity comparison',
                                  price_timestamp=p['manifest']['price_timestamp'], fx_timestamp=p['manifest']['price_timestamp'])
                             for symbol,currency,price,fx in [('SYNTH.A','CNY',72,.14),('SYNTH.H','HKD',78,.13)]]
        log = io.StringIO()
        with contextlib.redirect_stdout(log): result = check(write_case(output/case, p))
        (output/case/'checker.json').write_text(log.getvalue(), encoding='utf-8')
        results.append((case, result))
    previous = packet()
    old = output/'earnings-update'/'previous.json'
    old.parent.mkdir(parents=True, exist_ok=True)
    previous['manifest']['report_id'] = 'SYNTH-20260121'
    previous['manifest']['published_at'] = '2026-01-21T21:00:00Z'
    previous['forecasts'][0].update(report_id='SYNTH-20260121', created_at='2026-01-21T20:00:00Z', review_date='2026-07-20')
    old.write_text(json.dumps(previous), encoding='utf-8')
    p = packet()
    p['manifest'].update(mode='earnings', coverage='update', previous_packet='previous.json')
    p['previous_packet_sha256'] = hashlib.sha256(old.read_bytes()).hexdigest()
    p['changes'] = [{'field': 'revenue', 'before': 100, 'after': 100, 'reason': 'Synthetic revenue unchanged'}]
    p['reviews'] = [{'forecast_id': 'forecast-1', 'observed_at': '2026-07-21T00:00:00Z', 'target_date': '2026-07-20',
                     'source_url': previous['sources'][0]['url'], 'actual': 100, 'unit': 'million USD', 'attribution': 'Within expected interval'}]
    log = io.StringIO()
    with contextlib.redirect_stdout(log): result = check(write_case(output/'earnings-update', p))
    (output/'earnings-update'/'checker.json').write_text(log.getvalue(), encoding='utf-8')
    results.append(('earnings-update', result))
    print(json.dumps({'synthetic_contract_cases': results, 'investment_performance_evaluated': False}))
    return any(code for _, code in results)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', required=True, help='New output directory outside source tree')
    args = p.parse_args()
    if Path(args.output).exists(): p.exit(2, 'Output directory must not already exist\n')
    sys.exit(run_suite(args.output))
