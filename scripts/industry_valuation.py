"""Deterministic equity residual income, DDM, SOTP, NAV and asset rNPV."""
import argparse
import json
from research_common import number, positive, vector, required_text, read_json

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
        for item in components:
            name = required_text(item.get('id'), 'component id')
            if name in ids: raise ValueError('duplicate component id')
            ids.add(name)
            value = number(item.get('value'), 'component value')
            stake = number(item.get('ownership', 1), 'ownership', 0, 1)
            fx = positive(item.get('fx_to_reporting', 1), 'fx_to_reporting')
            if item.get('basis') == 'enterprise':
                value -= number(item.get('net_debt'), 'component net_debt')
            elif item.get('basis') != 'equity':
                raise ValueError('component basis must be enterprise or equity')
            contribution = value * stake * fx
            equity += contribution
            details.append({'id': name, 'equity_contribution': contribution})
        # Only unallocated parent liabilities/assets belong here, never component debt twice.
        equity += number(c.get('unallocated_cash', 0), 'unallocated_cash')
        equity -= number(c.get('unallocated_debt', 0), 'unallocated_debt')
        equity -= number(c.get('corporate_cost_pv', 0), 'corporate_cost_pv', 0)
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
            equity -= number(c.get('net_debt'), 'net_debt')
        elif c.get('basis') != 'equity':
            raise ValueError('multiple basis must be enterprise or equity')
    number(equity, 'computed equity')
    return {'method': method, 'equity': equity, 'per_share': equity/shares, 'details': details}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(calculate(read_json(args.config)), ensure_ascii=False, allow_nan=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(2, f'{exc}\n')
