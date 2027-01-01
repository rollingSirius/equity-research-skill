"""Shared strict input primitives. No network or third-party dependencies."""
import re
import json
import math
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlparse


def number(value, field, minimum=None, maximum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f'{field}: expected a finite JSON number')
    if minimum is not None and value < minimum:
        raise ValueError(f'{field}: must be >= {minimum}')
    if maximum is not None and value > maximum:
        raise ValueError(f'{field}: must be <= {maximum}')
    return value


def positive(value, field):
    number(value, field)
    if value <= 0:
        raise ValueError(f'{field}: must be positive')
    return value


def vector(value, field, minimum=None):
    if not isinstance(value, list) or not value:
        raise ValueError(f'{field}: expected a nonempty array')
    return [number(v, f'{field}[{i}]', minimum) for i, v in enumerate(value)]


def integer(value, field, minimum=0):
    number(value, field, minimum)
    if not isinstance(value, int):
        raise ValueError(f'{field}: expected integer')
    return value


def required_text(value, field):
    if not isinstance(value, str) or not value.strip() or value.strip().lower() in {'todo', 'tbd', 'demo', 'n/a', 'unknown'}:
        raise ValueError(f'{field}: substantive text required')
    return value.strip()


def iso_date(value):
    return date.fromisoformat(required_text(value, 'date'))


def timestamp(value):
    dt = datetime.fromisoformat(required_text(value, 'timestamp').replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('timestamp must include UTC offset')
    return dt.astimezone(timezone.utc)


def source_url(value):
    parsed = urlparse(required_text(value, 'source URL'))
    if parsed.scheme not in {'https', 'http'} or not parsed.hostname:
        raise ValueError('source URL must be absolute HTTP(S)')
    return value


def read_json(path):
    def invalid(value):
        raise ValueError(f'Non-finite JSON constant: {value}')
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f'Duplicate JSON key: {key}')
            result[key] = value
        return result
    return json.loads(Path(path).read_text(encoding='utf-8'), parse_constant=invalid, object_pairs_hook=unique)


def currency_code(value, name):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Z]{3}', value):
        raise ValueError(f'{name} must be a three-letter upper-case currency code such as CNY or HKD')
    return value


def reporting_fx(config, currency_field='currency'):
    """Units of the statement currency per one unit of the quote currency (1.0 when they match)."""
    hint = ('a price needs both `currency` (statements, cash flows, value range) and `price_currency` (quote); '
            'an undeclared HKD price against CNY accounts is silently wrong')
    for field in (currency_field, 'price_currency'):
        if field not in config: raise ValueError(f'missing `{field}`: {hint}')
    same = currency_code(config[currency_field], currency_field) == currency_code(config['price_currency'], 'price_currency')
    if same:
        if config.get('fx_to_reporting', 1) != 1:
            raise ValueError('fx_to_reporting must be omitted or 1 when price_currency equals currency')
        return 1.0
    if 'fx_to_reporting' not in config:
        raise ValueError('price_currency differs from currency: fx_to_reporting is required '
                         '(statement-currency units per one quote-currency unit, e.g. CNY per HKD)')
    return positive(config['fx_to_reporting'], 'fx_to_reporting')


def reporting_price(config):
    """Market price converted into the statement currency."""
    return positive(config.get('price'), 'price') * reporting_fx(config)
