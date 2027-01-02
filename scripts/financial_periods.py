"""Fiscal-period matching and explicit cumulative-to-quarter conversion."""
import argparse
import csv
import json
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path


def period_key(text):
    text = str(text).strip().upper().replace(' ', '')
    m = re.fullmatch(r'(?:FY)?(\d{4})(?:[-/]?(Q[1-4]|H[12]|YTD[1-4]|TTM[1-4]))?', text)
    if not m:
        raise ValueError(f'Unknown fiscal period {text!r}; use FY2025, 2025Q1, 2025H1, 2025YTD2 or 2025TTM4')
    year, part = int(m[1]), m[2]
    if part is None:
        return ('FY', year, 1)
    return (part[:-1], year, int(part[-1]))


def previous(key, comparison):
    freq, year, slot = key
    if comparison == 'yoy':
        return freq, year - 1, slot
    if freq != 'Q':
        return None
    return ('Q', year, slot - 1) if slot > 1 else ('Q', year - 1, 4)


def validate_periods(rows, column):
    keys = [period_key(row[column]) for row in rows]
    if len(set(keys)) != len(keys):
        raise ValueError('Duplicate fiscal periods; select one disclosure/restatement vintage explicitly')
    for freq in {k[0] for k in keys}:
        sequence = [(y, s) for f, y, s in keys if f == freq]
        if sequence != sorted(sequence):
            raise ValueError(f'{freq} periods are not ascending')
    return keys


def gaps(keys):
    result = []
    for freq in {k[0] for k in keys}:
        count = 1 if freq == 'FY' else 2 if freq == 'H' else 4
        group = [y * count + s - 1 for f, y, s in keys if f == freq]
        for a, b in zip(group, group[1:]):
            if b - a > 1:
                result.append(f'{freq}: {b-a-1} missing period(s)')
    return result


def normalize_ytd(rows, flow_columns):
    """Only explicitly named flow columns are differenced; snapshots are copied."""
    if not rows: raise ValueError('input has no data rows')
    if not flow_columns or len(set(flow_columns)) != len(flow_columns): raise ValueError('unique flow columns required')
    if any(re.search(r'margin|ratio|eps|share|asset|receivable|debt|equity|率|股|资产|负债', col, re.I) for col in flow_columns):
        raise ValueError('flow conversion does not support ratios, EPS, shares or balance-sheet snapshots')
    keys = validate_periods(rows, 'period')
    if any(k[0] != 'YTD' for k in keys):
        raise ValueError('Normalization accepts only YYYY YTD1..4 rows; do not mix FY/quarterly data')
    index = dict(zip(keys, rows))
    output, bridge = [], []
    for key, row in zip(keys, rows):
        _, year, quarter = key
        prior = index.get(('YTD', year, quarter-1))
        if quarter > 1 and prior is None:
            raise ValueError(f'{row["period"]}: missing prior cumulative period')
        new = dict(row, period=f'{year}Q{quarter}')
        for col in flow_columns:
            # Decimal keeps 391.035 - 296.105 at 94.930; binary floats would print 94.93000000000001.
            try:
                a = Decimal(str(row[col]).strip())
                b = Decimal(str(prior[col]).strip()) if prior else Decimal(0)
            except InvalidOperation:
                raise ValueError(f'{row["period"]}: {col} needs plain numbers in this period and the one before')
            if not a.is_finite() or not b.is_finite():
                raise ValueError(f'{col}: non-finite input')
            a, b, difference = float(a), float(b), float(a-b)
            new[col] = difference
            bridge.append({'period': new['period'], 'field': col, 'current_ytd': a, 'previous_ytd': b,
                           'value': difference, 'source_periods': [row['period']] + ([prior['period']] if prior else [])})
        output.append(new)
    return output, bridge


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True)
    parser.add_argument('--flows', required=True, help='Comma-separated additive flow columns only; no ratios/EPS/shares')
    parser.add_argument('--output', required=True)
    parser.add_argument('--bridge', required=True)
    args = parser.parse_args()
    with open(args.input, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    normalized, bridge = normalize_ytd(rows, args.flows.split(','))
    if Path(args.output).resolve() == Path(args.bridge).resolve():
        raise SystemExit('output and bridge must be different paths')
    for path in (args.output, args.bridge):
        if Path(path).exists():
            raise SystemExit(f'Refusing to overwrite {path}')
    with open(args.output, 'x', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(normalized[0]))
        writer.writeheader()
        writer.writerows(normalized)
    Path(args.bridge).write_text(json.dumps(bridge, indent=2), encoding='utf-8')
