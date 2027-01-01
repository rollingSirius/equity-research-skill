"""Append-only forecast/review ledger with cutoff-aware scoring and hash verification."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from datetime import datetime, timezone
from research_common import number, positive, required_text, timestamp, iso_date, source_url, read_json


def validate_forecast(f):
    for key in ('id', 'report_id', 'ticker', 'metric', 'unit', 'invalidation'):
        required_text(f[key], key)
    created = timestamp(f['created_at'])
    if iso_date(f['review_date']) <= created.date(): raise ValueError('review_date must be after prediction')
    number(f['baseline'], 'baseline')
    source_url(f['source_url'])
    if f['kind'] in {'kpi', 'valuation'}:
        lo, hi = number(f['low'], 'low'), number(f['high'], 'high')
        if lo > hi: raise ValueError('forecast interval inverted')
        if 'point' in f: number(f['point'], 'point')
    elif f['kind'] == 'event':
        number(f['probability'], 'probability', 0, 1)
        required_text(f['event_definition'], 'event_definition')
    elif f['kind'] == 'relative_return':
        if f['direction'] not in {'up', 'neutral', 'down'}: raise ValueError('invalid direction')
        number(f['neutral_band'], 'neutral_band', 0)
        required_text(f['benchmark'], 'benchmark')
        if f['adjustment'] != 'total_return': raise ValueError('review requires total-return series')
        number(f['cost_bps'], 'cost_bps', 0)
        positive(f['start_price'], 'start_price'); positive(f['start_benchmark'], 'start_benchmark')
    else:
        raise ValueError('unknown forecast kind')


def score(f, observation):
    validate_forecast(f)
    if observation['forecast_id'] != f['id']: raise ValueError('forecast ID mismatch')
    if timestamp(observation['observed_at']).date() < iso_date(f['review_date']):
        raise ValueError('review before due date')
    required_text(observation['attribution'], 'attribution')
    if observation.get('status') == 'unverifiable':
        required_text(observation['reason'], 'unverifiable reason')
        return {'status': 'unverifiable', 'reason': observation['reason']}
    source_url(observation['source_url'])
    if observation['target_date'] != f['review_date']: raise ValueError('actual covers the wrong target date')
    if f['kind'] == 'event':
        if not isinstance(observation['occurred'], bool): raise ValueError('occurred must be boolean')
        return {'status': 'scored', 'brier_score': (f['probability']-int(observation['occurred']))**2}
    if f['kind'] in {'kpi', 'valuation'}:
        if observation['unit'] != f['unit']: raise ValueError('unit mismatch')
        actual = number(observation['actual'], 'actual')
        if f['kind'] == 'valuation':
            return {'status': 'market_observation_only', 'price_in_valuation_range': f['low'] <= actual <= f['high']}
        point = f.get('point', (f['low']+f['high'])/2)
        return {'status': 'scored', 'interval_hit': f['low'] <= actual <= f['high'],
                'absolute_error': abs(actual-point), 'relative_error': (point-actual)/abs(actual) if actual else None}
    prices = observation['prices']
    if len(prices) < 2: raise ValueError('full evaluation price series required')
    if observation['benchmark'] != f['benchmark'] or observation['adjustment'] != f['adjustment']:
        raise ValueError('benchmark/adjustment mismatch')
    times = [iso_date(row['date']) for row in prices]
    if times != sorted(set(times)): raise ValueError('evaluation prices must be unique and ascending')
    if times[0] != timestamp(f['created_at']).date(): raise ValueError('price path must start on prediction date')
    if times[-1] != iso_date(f['review_date']): raise ValueError('price path must end on registered review date')
    ps = [positive(row['close'], 'close') for row in prices]
    bs = [positive(row['benchmark_close'], 'benchmark_close') for row in prices]
    if ps[0] != f['start_price'] or bs[0] != f['start_benchmark']: raise ValueError('frozen entry prices differ')
    sr, br = ps[-1]/ps[0]-1, bs[-1]/bs[0]-1
    excess = sr-br-f['cost_bps']/10000
    direction = 'neutral' if abs(excess) <= f['neutral_band'] else 'up' if excess > 0 else 'down'
    return {'status': 'scored', 'total_return': sr, 'benchmark_return': br, 'net_excess_return': excess,
            'direction_hit': direction == f['direction'], 'long_max_adverse_excursion': min(p/ps[0]-1 for p in ps)}


def digest(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def read_ledger(path):
    entries, previous = [], '0'*64
    if not Path(path).exists(): return entries
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        record = json.loads(line)
        stored = record.pop('hash')
        if record['previous_hash'] != previous or digest(record) != stored:
            raise ValueError('ledger hash chain broken')
        record['hash'] = stored
        entries.append(record); previous = stored
    return entries


def append(path, kind, payload):
    import fcntl  # POSIX only; validation and scoring stay usable on Windows
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(str(path)+'.lock', 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        entries = read_ledger(path)
        now = datetime.now(timezone.utc)
        if kind == 'forecast':
            validate_forecast(payload)
            if any(e['kind'] == 'forecast' and e['payload']['id'] == payload['id'] for e in entries):
                raise ValueError('forecast ID already frozen')
            if timestamp(payload['created_at']) > now: raise ValueError('future forecast creation')
            age_seconds = (now - timestamp(payload['created_at'])).total_seconds()
            prospective = iso_date(payload['review_date']) > now.date() and 0 <= age_seconds <= 86400
            evaluation = {'registration': 'prospective' if prospective else 'retrospective_import'}
        else:
            matches = [e for e in entries if e['kind'] == 'forecast' and e['payload']['id'] == payload['forecast_id']]
            if not matches: raise ValueError('forecast not registered')
            if timestamp(payload['observed_at']) > now: raise ValueError('future observation')
            if any(e['kind'] == 'review' and e['payload']['forecast_id'] == payload['forecast_id'] for e in entries):
                raise ValueError('review already recorded; preserve original and use a new forecast for updates')
            evaluation = score(matches[0]['payload'], payload)
        record = {'kind': kind, 'payload': payload, 'evaluation': evaluation, 'recorded_at': now.isoformat(),
                  'previous_hash': entries[-1]['hash'] if entries else '0'*64}
        record['hash'] = digest(record)
        with open(path, 'a', encoding='utf-8') as stream:
            stream.write(json.dumps(record, ensure_ascii=False, allow_nan=False)+'\n')
            stream.flush(); os.fsync(stream.fileno())
        return record


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['freeze', 'review', 'due', 'verify'])
    p.add_argument('--ledger', required=True)
    p.add_argument('--input')
    p.add_argument('--as-of', default=datetime.now(timezone.utc).date().isoformat())
    args = p.parse_args()
    try:
        if args.command in {'freeze', 'review'}:
            if not args.input: raise ValueError('--input required')
            result = append(args.ledger, 'forecast' if args.command == 'freeze' else 'review', read_json(args.input))
        else:
            entries = read_ledger(args.ledger)
            done = {e['payload']['forecast_id'] for e in entries if e['kind'] == 'review'}
            result = {'verified_entries': len(entries)} if args.command == 'verify' else [e['payload'] for e in entries if e['kind']=='forecast' and e['payload']['id'] not in done and iso_date(e['payload']['review_date']) <= iso_date(args.as_of)]
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        p.exit(2, f'{exc}\n')
