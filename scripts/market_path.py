"""Point-in-time 1-3 month evidence; never manufactures a direction or probability."""
import argparse
import json
import math
import statistics
from datetime import timedelta
from research_common import positive, number, integer, required_text, timestamp, iso_date, source_url, read_json


def analyze(c):
    asof = timestamp(c['as_of'])
    required_text(c['ticker'], 'ticker'); required_text(c['benchmark'], 'benchmark')
    currency = required_text(c['currency'], 'currency')
    # Prices can be quoted in one currency while estimates follow the statements (HKD price, CNY EPS).
    consensus_currency = required_text(c.get('consensus_currency', currency), 'consensus_currency')
    if c['adjustment'] not in {'split_adjusted', 'total_return'}:
        raise ValueError('use a consistent split_adjusted or total_return price basis')
    prices = c.get('prices', [])
    max_age = integer(c.get('max_price_age_days', 7), 'max_price_age_days', 1)
    if max_age > 7: raise ValueError('price freshness cannot exceed 7 days')
    dates, stock, benchmark, volumes = [], [], [], []
    for p in prices:
        dt = timestamp(p['timestamp'])
        if dt > asof: raise ValueError('look-ahead price')
        if dates and dt.date() <= dates[-1].date(): raise ValueError('prices must contain one ascending daily close per UTC date')
        dates.append(dt)
        stock.append(positive(p['close'], 'close'))
        benchmark.append(positive(p['benchmark_close'], 'benchmark_close'))
        volumes.append(number(p['volume'], 'volume', 0))
    if prices: source_url(c['price_source'])
    missing, result = [], {'as_of': c['as_of'], 'horizon_days': [30, 90], 'metrics': {}, 'events': [], 'revisions': []}
    if len(prices) < 21:
        missing.append('at least 21 aligned trading-session prices')
    else:
        if asof - dates[-1] > timedelta(days=max_age):
            missing.append('fresh prices')
        if any(b-a > timedelta(days=10) for a, b in zip(dates, dates[1:])):
            missing.append('continuous daily sessions; explain suspension or missing history')
        def ret(series, window): return series[-1]/series[-window-1]-1
        for window in (20, 60):
            if len(prices) > window:
                sr, br = ret(stock, window), ret(benchmark, window)
                result['metrics'][f'{window}d'] = {'stock_return': sr, 'benchmark_return': br, 'excess_return_pp': sr-br}
        logs = [math.log(b/a) for a, b in zip(stock, stock[1:])]
        result['metrics']['annualized_volatility'] = statistics.stdev(logs)*math.sqrt(252)
        peak, drawdown = stock[0], 0
        for p in stock:
            peak = max(peak, p); drawdown = min(drawdown, p/peak-1)
        result['metrics']['max_drawdown'] = drawdown
        average_volume = statistics.mean(volumes[-21:-1])
        result['metrics']['last_volume_vs_prior20'] = volumes[-1]/average_volume if average_volume else None
    for event in c.get('events', []):
        source_url(event['source_url'])
        if timestamp(event['announced_at']) > asof: raise ValueError('look-ahead event announcement')
        event_date = iso_date(event['date'])
        if event['status'] not in {'confirmed', 'tentative'}: raise ValueError('invalid event status')
        for k in ('id', 'name', 'market_expectation', 'upside_trigger', 'downside_trigger'):
            required_text(event[k], 'event.'+k)
        if asof.date() <= event_date <= (asof + timedelta(days=90)).date():
            result['events'].append(event)
        if len(prices) > 1 and event_date < asof.date():
            before = [i for i, dt in enumerate(dates) if dt.date() < event_date]
            after = [i for i, dt in enumerate(dates) if dt.date() > event_date]
            if before and after:
                a, b = before[-1], after[0]
                result['metrics']['event:'+event['id']] = {
                    'start': dates[a].isoformat(), 'end': dates[b].isoformat(),
                    'stock_return': stock[b]/stock[a]-1,
                    'benchmark_return': benchmark[b]/benchmark[a]-1,
                    'excess_return_pp': stock[b]/stock[a]-benchmark[b]/benchmark[a]}
    if not result['events']: missing.append('sourced next-90-day catalyst')
    groups = {}
    for s in c.get('consensus', []):
        dt = timestamp(s['captured_at'])
        if dt > asof or timestamp(s['published_at']) > dt: raise ValueError('look-ahead consensus snapshot')
        source_url(s['source_url'])
        if s['currency'] != consensus_currency: raise ValueError('consensus currency mismatch')
        for k in ('metric', 'fiscal_period', 'provider', 'basis'):
            required_text(s[k], 'consensus.'+k)
        number(s['value'], 'consensus.value')
        key = (s['metric'], s['fiscal_period'], s['provider'], s['basis'])
        groups.setdefault(key, []).append((dt, s))
    for key, observations in groups.items():
        observations.sort(key=lambda x: x[0])
        if len({dt for dt, _ in observations}) != len(observations): raise ValueError('duplicate consensus vintage')
        if len(observations) >= 2:
            old, new = observations[0][1], observations[-1][1]
            result['revisions'].append({'metric': key[0], 'fiscal_period': key[1],
                                       'before': old, 'after': new, 'delta': new['value']-old['value'],
                                       'change_pct': new['value']/old['value']-1 if old['value'] > 0 else None})
    if not result['revisions']: missing.append('two comparable historical consensus vintages')
    result.update(status='insufficient_data' if missing else 'ready', missing=missing)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', required=True)
    args = p.parse_args()
    try:
        print(json.dumps(analyze(read_json(args.input)), ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        p.exit(2, f'{exc}\n')
