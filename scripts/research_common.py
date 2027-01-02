"""Shared strict input primitives. No network or third-party dependencies."""
import re
import json
import math
from contextlib import contextmanager
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlparse


# Messages come in Chinese and English. Chinese is the default; --language en switches them.
_language = 'zh'
LABELS_EN = {'显著低估': 'significantly undervalued', '低估': 'undervalued', '合理': 'fairly valued',
             '高估': 'overvalued', '显著高估': 'significantly overvalued'}


# Traditional characters in the words the scripts look for, plus common ones (last line) that show a text is Traditional.
# This is a lookup for those words, not a general converter.
_TRADITIONAL = (
    '並來倉個偽備傳債僅僞價億償儲內兩則創動務勢勵區單圍圓執報場塊壞壽實寫寬專對導屬帶幣庫廣強後徑從復惡應懸戲戶損'
    '撥據攤數斷於時會條業構樂標樣機檢權歷毀氣決沒淨減測準滅潤濟為無營爲牀獲現環產異當療發監確碼礎礦種稱節範簡籤約'
    '紅級終組結經綜維網線縱總繼續義聯聲腳臺與舊萬蓋藥處號虧術複覈見規視觀訂計討記設註評試認語說説調請論證譜議護讀'
    '變負財貨買費賃資質賬趨車軟輸轉連週遊運過遞適選醫釋銀銷錄錨長開間閱閲閾險隱離雲電項須預頻題顯風餘驗體麼點'
    '穩這們國問關學東頭愛話賣門馬給讓還邊進隨難雙雖雜嗎啟圖夠夾稅貿賺貴贏軍農銳鋼錢陽際陳陸靜響館龍優傑傷僱')
_SIMPLIFIED = (
    '并来仓个伪备传债仅伪价亿偿储内两则创动务势励区单围圆执报场块坏寿实写宽专对导属带币库广强后径从复恶应悬戏户损'
    '拨据摊数断于时会条业构乐标样机检权历毁气决没净减测准灭润济为无营为床获现环产异当疗发监确码础矿种称节范简签约'
    '红级终组结经综维网线纵总继续义联声脚台与旧万盖药处号亏术复核见规视观订计讨记设注评试认语说说调请论证谱议护读'
    '变负财货买费赁资质账趋车软输转连周游运过递适选医释银销录锚长开间阅阅阈险隐离云电项须预频题显风余验体么点'
    '稳这们国问关学东头爱话卖门马给让还边进随难双虽杂吗启图够夹税贸赚贵赢军农锐钢钱阳际陈陆静响馆龙优杰伤雇')
_TO_SIMPLIFIED = str.maketrans(_TRADITIONAL, _SIMPLIFIED)
_TO_TRADITIONAL = {ord(s): t for t, s in zip(_TRADITIONAL, _SIMPLIFIED) if t not in '僞爲牀羣説閲準週遊'}


def simplified(text):
    """Fold Traditional Chinese so that one set of Simplified words covers both scripts."""
    return text.translate(_TO_SIMPLIFIED)


def traditional(text):
    """Traditional form of the fixed words the scripts write into a report."""
    return text.translate(_TO_TRADITIONAL)


def set_language(language):
    """Choose the message language. Anything other than 'en' means Chinese."""
    global _language
    _language = 'en' if language == 'en' else 'zh'


@contextmanager
def using_language(language):
    before = _language
    set_language(language)
    try:
        yield
    finally:
        set_language(before)


def argv_language(argv):
    """The value of --language before the options are parsed, so that --help can use it too."""
    for i, arg in enumerate(argv):
        if arg == '--language': return argv[i + 1] if i + 1 < len(argv) else None
        if arg.startswith('--language='): return arg.split('=', 1)[1]


def say(chinese, english):
    return english if _language == 'en' else chinese


def show_label(label):
    """A valuation label in the message language. Comparisons always use the Chinese one."""
    return LABELS_EN.get(label, label) if _language == 'en' else label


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


def bridge_details(bridge):
    """Operating value to equity value: one schedule for net debt, minorities and investment stakes.

    The same schedule feeds the DCF and the sum of the parts, so a stake enters each method once.
    """
    if not isinstance(bridge, dict): raise ValueError('equity_bridge must be an object')
    unknown = set(bridge) - {'net_debt', 'minority_interest', 'stakes'}
    if unknown: raise ValueError(f'equity_bridge: unknown fields {sorted(unknown)}')
    debt = number(bridge.get('net_debt'), 'equity_bridge.net_debt (excluding stakes)')
    minority = number(bridge.get('minority_interest'), 'equity_bridge.minority_interest (0 if none)', 0)
    if not isinstance(bridge.get('stakes'), list): raise ValueError('equity_bridge.stakes must be an array (empty if none)')
    rows, seen = [], set()
    for stake in bridge['stakes']:
        name = required_text(stake.get('id'), 'stake.id')
        if name in seen: raise ValueError(f'duplicate stake {name}')
        seen.add(name)
        gross = number(stake.get('value'), f'{name}.value', 0) * positive(stake.get('fx_to_reporting', 1), f'{name}.fx_to_reporting')
        haircut = number(stake.get('haircut'), f'{name}.haircut (0 if none)', 0, 1)
        required_text(stake.get('haircut_reason'), f'{name}.haircut_reason')
        if stake.get('income_excluded') is not True:
            raise ValueError(f'{name}: set income_excluded to true only after removing its dividends, associate profit and '
                             'consolidated results from cash flow, NOPAT and segment metrics; otherwise it is counted twice')
        rows.append({'id': name, 'gross': gross, 'net': gross * (1 - haircut)})
    gross, net = sum(r['gross'] for r in rows), sum(r['net'] for r in rows)
    return {'net_debt': debt, 'minority_interest': minority, 'stakes': rows, 'stakes_gross': gross, 'stakes_net': net,
            'deduction': debt + minority - net}
