"""Deterministic equity residual income, DDM, SOTP, NAV and asset rNPV."""
import argparse
import json
from research_common import number, positive, vector, required_text, read_json, bridge_details

METHODS = {'residual_income', 'ddm', 'sotp', 'nav', 'rnpv', 'multiple'}
ROUTES = {
    'banks': {'residual_income', 'ddm', 'multiple'},
    'insurance': {'residual_income', 'ddm', 'multiple', 'sotp'},
    'pharma': {'rnpv', 'sotp', 'dcf', 'multiple'},
    'reits': {'nav', 'ddm', 'multiple', 'sotp'},
    'metals-mining': {'nav', 'sotp', 'dcf', 'multiple'},
    'energy': {'nav', 'dcf', 'multiple', 'sotp'},
    'capital-markets': {'residual_income', 'dcf', 'multiple', 'sotp', 'ddm'},
    'healthcare-services': {'dcf', 'multiple', 'sotp', 'rnpv', 'ddm'},
    'utilities': {'ddm', 'dcf', 'nav', 'multiple'},
    'transport': {'dcf', 'nav', 'multiple', 'sotp'},
}


def allowed_methods(industry):
    return ROUTES.get(industry, {'dcf', 'epv', 'eva', 'multiple', 'sotp', 'ddm'})


def cashflows(values, rate):
    positive(rate, 'discount_rate')
    return sum(v / (1 + rate) ** t for t, v in enumerate(values, 1))


def compare_listings(listings, value_per_underlying_share):
    """FX is reporting-currency units per local-currency unit; no duplicate market caps."""
    number(value_per_underlying_share, 'value_per_underlying_share')
    if not isinstance(listings, list) or len(listings) < 2:
        raise ValueError('At least two listings required')
    rows, seen = [], set()
    for listing in listings:
        symbol = required_text(listing['symbol'], 'listing.symbol')
        if symbol in seen: raise ValueError('duplicate listing')
        seen.add(symbol)
        required_text(listing['currency'], 'listing.currency')
        price = positive(listing['price'], 'listing.price')
        fx = positive(listing['fx_to_reporting'], 'fx_to_reporting')
        ratio = positive(listing['underlying_shares_per_security'], 'underlying_shares_per_security')
        rows.append({'symbol': symbol, 'currency': listing['currency'],
                     'price_per_underlying_reporting': price*fx/ratio,
                     'fair_value_local': value_per_underlying_share*ratio/fx,
                     'upside': value_per_underlying_share*ratio/(price*fx)-1})
    rows[0]['premium_to_second'] = rows[0]['price_per_underlying_reporting']/rows[1]['price_per_underlying_reporting']-1
    return rows


def calculate(c):
    method = c.get('method')
    shares = positive(c.get('shares'), 'shares')
    if method not in METHODS:
        raise ValueError(f'Unsupported method {method}')
    if 'equity_bridge' in c and not (method in {'sotp', 'nav'} or method == 'multiple' and c.get('basis') == 'enterprise'):
        raise ValueError(f'{method}: equity_bridge applies only to enterprise values; equity earnings and dividends already include stakes')
    details = []
    if method == 'residual_income':
        book = positive(c.get('book_equity'), 'book_equity')
        ke = positive(c.get('cost_of_equity'), 'cost_of_equity')
        earnings = vector(c.get('net_income'), 'net_income')
        dividends = vector(c.get('dividends'), 'dividends', 0)
        if len(earnings) != len(dividends):
            raise ValueError('earnings/dividends lengths differ')
        equity, residual = book, []
        for t, (ni, div) in enumerate(zip(earnings, dividends), 1):
            ri = ni - ke * book
            details.append({'year': t, 'begin_book': book, 'net_income': ni, 'dividends': div, 'residual_income': ri})
            residual.append(ri)
            book += ni - div
            if book <= 0:
                raise ValueError('clean-surplus book equity becomes nonpositive; explicit restructuring model required')
        equity += cashflows(residual, ke)
        terminal = c.get('terminal', {'type': 'zero_residual'})
        if terminal['type'] == 'growing_residual':
            g = number(terminal.get('growth'), 'residual growth', -0.999999)
            if ke <= g: raise ValueError('cost_of_equity must exceed residual growth')
            ri_next = number(terminal.get('next_residual_income'), 'next_residual_income')
            equity += ri_next / (ke-g) / (1+ke)**len(residual)
        elif terminal['type'] != 'zero_residual':
            raise ValueError('unknown residual terminal convention')
    elif method == 'ddm':
        div = vector(c.get('dividends'), 'dividends', 0)
        ke = positive(c.get('cost_of_equity'), 'cost_of_equity')
        g = number(c.get('terminal_g'), 'terminal_g', -0.999999)
        if ke <= g: raise ValueError('cost_of_equity must exceed terminal_g')
        equity = cashflows(div, ke) + div[-1]*(1+g)/(ke-g)/(1+ke)**len(div)
    elif method in {'sotp', 'nav'}:
        components = c.get('components')
        if not isinstance(components, list) or not components:
            raise ValueError('nonempty components required')
        ids = set()
        equity = 0
        bridge = bridge_details(c['equity_bridge']) if 'equity_bridge' in c else None
        if bridge and any(c.get(k) for k in ('unallocated_cash', 'unallocated_debt')):
            raise ValueError('equity_bridge replaces unallocated_cash/unallocated_debt')
        stake_ids = {s['id'] for s in bridge['stakes']} if bridge else set()
        low = high = metrics = 0
        metric_names = set()
        for item in components:
            name = required_text(item.get('id'), 'component id')
            if name in ids: raise ValueError('duplicate component id')
            ids.add(name)
            if name in stake_ids: raise ValueError(f'{name} is both a component and a stake')
            if 'multiple' in item:
                if 'value' in item: raise ValueError('component takes either value or metric * multiple')
                metric_names.add(required_text(item.get('metric_name'), 'component metric_name'))
                metric = number(item.get('metric'), 'component metric')
                multiples = item['multiple'] if isinstance(item['multiple'], list) else [item['multiple']] * 2
                if len(multiples) != 2: raise ValueError('component multiple is a number or [low, high]')
                lo, hi = (positive(m, 'component multiple') for m in multiples)
                if lo > hi: raise ValueError('component multiple low > high')
                values = sorted((metric * lo, metric * hi))
                metrics += metric
            else:
                values = [number(item.get('value'), 'component value')] * 2
            stake = number(item.get('ownership', 1), 'ownership', 0, 1)
            fx = positive(item.get('fx_to_reporting', 1), 'fx_to_reporting')
            debt = 0
            if bridge:
                if item.get('basis') != 'enterprise' or 'net_debt' in item or stake != 1:
                    raise ValueError(f'{name}: with equity_bridge every component is a fully consolidated enterprise value '
                                     'without its own net_debt; non-consolidated holdings belong in stakes')
            elif item.get('basis') == 'enterprise':
                debt = number(item.get('net_debt'), 'component net_debt')
            elif item.get('basis') != 'equity':
                raise ValueError('component basis must be enterprise or equity')
            lo, hi = ((v - debt) * stake * fx for v in values)
            low += lo; high += hi
            contribution = (lo + hi) / 2
            equity += contribution
            details.append({'id': name, 'equity_contribution': contribution, 'low': lo, 'high': hi})
        if 'group_metric' in c:
            total = number(c['group_metric'], 'group_metric')
            if len(metric_names) != 1: raise ValueError('group_metric needs every segment on one metric_name')
            if abs(metrics - total) > .01 * abs(total):
                raise ValueError(f'segment metrics sum to {metrics:g}, group_metric is {total:g}; add the missing or unallocated part')
        # Only unallocated parent liabilities/assets belong here, never component debt twice.
        equity += number(c.get('unallocated_cash', 0), 'unallocated_cash')
        equity -= number(c.get('unallocated_debt', 0), 'unallocated_debt')
        equity -= number(c.get('corporate_cost_pv', 0), 'corporate_cost_pv', 0)
        if bridge:
            equity -= bridge['deduction']
            details.append({'id': 'equity_bridge', 'equity_contribution': -bridge['deduction'], 'stakes': bridge['stakes_net']})
        middle = (low + high) / 2
        spread = (equity + low - middle, equity + high - middle)
    elif method == 'rnpv':
        assets = c.get('assets')
        if not isinstance(assets, list) or not assets:
            raise ValueError('nonempty assets required')
        equity = number(c.get('cash', 0), 'cash') - number(c.get('debt', 0), 'debt')
        seen = set()
        for asset in assets:
            name = required_text(asset.get('id'), 'asset id')
            if name in seen: raise ValueError('duplicate asset id')
            seen.add(name)
            rate = positive(asset.get('discount_rate'), 'asset discount_rate')
            inflows = vector(asset.get('success_cashflows'), 'success_cashflows')
            costs = vector(asset.get('development_costs'), 'development_costs', 0)
            reach = vector(asset.get('cost_probabilities'), 'cost_probabilities', 0)
            pos = number(asset.get('success_probability'), 'success_probability', 0, 1)
            if not len(inflows) == len(costs) == len(reach) or any(p > 1 for p in reach):
                raise ValueError('asset arrays must align; probabilities in [0,1]')
            expected = [pos*f - p*cost for f, cost, p in zip(inflows, costs, reach)]
            value = cashflows(expected, rate)
            equity += value
            details.append({'id': name, 'rnpv': value, 'expected_cashflows': expected})
        equity -= number(c.get('corporate_cost_pv', 0), 'corporate_cost_pv', 0)
    else:
        metric = number(c.get('metric'), 'metric')
        multiple = positive(c.get('multiple'), 'multiple')
        required_text(c.get('metric_name'), 'metric_name')
        equity = metric * multiple
        if c.get('basis') == 'enterprise':
            if 'equity_bridge' in c:
                if 'net_debt' in c: raise ValueError('equity_bridge replaces net_debt')
                equity -= bridge_details(c['equity_bridge'])['deduction']
            else:
                equity -= number(c.get('net_debt'), 'net_debt')
        elif c.get('basis') != 'equity':
            raise ValueError('multiple basis must be enterprise or equity')
    number(equity, 'computed equity')
    result = {'method': method, 'equity': equity, 'per_share': equity/shares, 'details': details}
    if method in {'sotp', 'nav'}:
        result.update(per_share_low=spread[0]/shares, per_share_high=spread[1]/shares)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(calculate(read_json(args.config)), ensure_ascii=False, allow_nan=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(2, f'{exc}\n')
