#!/usr/bin/env python3
"""Check that the Chinese and English versions of every document still say the same thing.

    python scripts/check_docs_sync.py            # check (exit 1 on a problem)
    python scripts/check_docs_sync.py --strength  # also list lines whose must/never wording may differ
    python scripts/check_docs_sync.py --update   # record the current state after changing both versions
    python scripts/check_docs_sync.py --update --one-sided references/x.md --reason "typo in Chinese only"

Chinese is the master. A guide and its translation have the same line numbers, so line 40 of x.en.md is the
translation of line 40 of x.md. On each pair of lines the numbers, comparison signs, code, links, headings and
table shape must match. What the words mean still has to be read by a person.
"""
import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD = '.github/docs-sync.json'
# (Chinese, English) where the names do not follow x.md / x.en.md.
NAMED_PAIRS = [('README.zh-CN.md', 'README.md'), ('evals/README.zh-CN.md', 'evals/README.md'),
               ('track-record/README.zh-CN.md', 'track-record/README.md')]
# Sample reports were written separately, so only "changed in one language" applies to them.
LOOSE = ('Example/',)
CJK = re.compile(r'[\u3400-\u9fff]')
ZH_NUMERALS = '一二三四五六七八九'
MONTHS = re.compile(r'\b(January|February|March|April|May(?=[ ,]\d)|June|July|August|September|October|November|December)\b')
MONTH_NUMBER = {name: str(i) for i, name in enumerate(
    'January February March April May June July August September October November December'.split(), 1)}
# 62 亿 and 6.2 billion are the same number.
SCALE = {'万亿': 10 ** 12, '亿': 10 ** 8, '万': 10 ** 4,
         'trillion': 10 ** 12, 'billion': 10 ** 9, 'million': 10 ** 6, 'thousand': 10 ** 3}
SCALED = re.compile(r'(\d+(?:,\d{3})*(?:\.\d+)?) ?(万亿|亿|万|trillion\b|billion\b|million\b|thousand\b)')
LINK = re.compile(r'\]\(([^)\s]+)\)')


def pairs(root):
    """Every document that needs two versions, as (Chinese path, English path)."""
    found = list(NAMED_PAIRS)
    for folder in ('references', 'industries', 'Example'):
        names = {p.name for p in (root / folder).glob('*.md')}
        stems = {n[:-6] if n.endswith('.en.md') else n[:-3] for n in names}
        found += [(f'{folder}/{s}.md', f'{folder}/{s}.en.md') for s in sorted(stems)]
    return found


def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest()


def same_page(target):
    """One name for both versions of a document, so links can be compared."""
    for chinese, english in NAMED_PAIRS:
        name = chinese.split('/')[-1]
        if target.split('/')[-1] == name: target = target[:-len(name)] + english.split('/')[-1]
    return target.replace('.en.md', '.md')


def shape(line):
    """The parts of a line that do not depend on its language."""
    text = line.strip()
    heading = re.match(r'#+(?= )', text)
    marker = re.match(r'(>|[-*](?= )|\d+\.(?= ))', text)
    prose = LINK.sub(']', re.sub(r'<[^>]+>', '', text))
    prose = re.sub(r'^(#+ )([一二三四五六七八九])、', lambda m: f'{m[1]}{ZH_NUMERALS.index(m[2]) + 1}. ', prose)
    prose = MONTHS.sub(lambda m: MONTH_NUMBER[m[1]], prose)
    prose = SCALED.sub(lambda m: f"{Decimal(m[1].replace(',', '')) * SCALE[m[2]]:f}".split('.')[0], prose)
    # Width variants of the same sign are one sign.
    signs = prose.translate(str.maketrans('＞＜＝％＋', '><=%+'))
    return {
        'heading level': len(heading[0]) if heading else 0,
        'list marker': (marker[0], len(line) - len(line.lstrip())) if marker else None,
        'table cells': len(re.findall(r'(?<!\\)\|', text)) if text.startswith('|') else 0,
        'empty table cells': len(re.findall(r'\|\s*(?=\|)', text)) if text.startswith('|') else 0,
        'numbers': Counter(n.replace(',', '') for n in re.findall(r'\d+(?:,\d{3})*(?:\.\d+)?', prose)),
        'percent signs': signs.count('%'),
        'comparison signs': Counter(re.findall(r'[≥≤≠≫≪≈±]|(?<![-=])>|<(?!-)', signs.lstrip('>'))),
        'links': Counter(same_page(t) for t in LINK.findall(text) if not t.startswith('#')),
        'bold marks': text.count('**'),
        'code': Counter(same_page(c) for c in re.findall(r'`([^`]+)`', text)),
        'placeholders': Counter(re.findall(r'\{\{[^}]+\}\}', text)),
    }


def describe(value):
    return ', '.join(f'{k}' if n == 1 else f'{k} x{n}' for k, n in sorted(value.items())) or 'none' \
        if isinstance(value, Counter) else str(value)


def compare(chinese, english, english_may_show_chinese=False):
    """Line-by-line differences that would change a rule."""
    left, right = chinese.splitlines(), english.splitlines()
    if len(left) != len(right):
        for n, (a, b) in enumerate(zip(left, right), 1):
            if (not a.strip()) != (not b.strip()) or shape(a)['heading level'] != shape(b)['heading level']:
                break
        else:
            n = min(len(left), len(right)) + 1
        return [f'{len(left)} Chinese lines but {len(right)} English lines; they part near line {n}']
    problems, commands = [], False
    for n, (a, b) in enumerate(zip(left, right), 1):
        a, b = (re.sub(r' --language (?:zh|en)\b', '', line) for line in (a, b))  # each version asks for its own
        if a.lstrip().startswith('```') != b.lstrip().startswith('```'):
            problems.append(f'line {n}: code block starts or ends in one version only'); continue
        if a.lstrip().startswith('```'):
            commands = not commands and bool(re.match(r'\s*```(bash|json)', a))
            continue
        if (not a.strip()) != (not b.strip()):
            problems.append(f'line {n}: text in one version only'); continue
        if commands and not a.lstrip().startswith('#') and a != b and not CJK.search(a):
            problems.append(f'line {n}: commands differ')
        if CJK.search(b) and not english_may_show_chinese:
            problems.append(f'line {n}: Chinese text left in the English version')
        one, two = shape(a), shape(b)
        # Code with Chinese words in it is translated, so only its count is compared.
        worded = [c for c in one['code'] if CJK.search(c)]
        if sum(one['code'].values()) == sum(two['code'].values()):
            for c in worded: del one['code'][c]
            two['code'] = two['code'] & one['code'] if worded else two['code']
        for key in one:
            if one[key] != two[key]:
                problems.append(f'line {n}: {key} differ: Chinese [{describe(one[key])}], English [{describe(two[key])}]')
    return problems


def wrong_language_links(path, root, english):
    """Links that open, or tell the agent to load, the other language's version."""
    text, problems = (root / path).read_text(encoding='utf-8'), []
    translated = {en if not english else zh for zh, en in pairs(root) if not zh.startswith(LOOSE)} - set(NAMED_PAIRS[0])
    for n, line in enumerate(text.splitlines(), 1):
        for target in LINK.findall(line) + re.findall(r'`([^`\s]+\.md)`', line):
            if '://' in target or target.startswith('#'): continue
            target = target.split('#')[0]
            options = {(root / path).parent / target, root / target, root / 'references' / target}
            hits = {str(o.resolve().relative_to(root.resolve())) for o in options
                    if o.exists() and root.resolve() in o.resolve().parents}
            if hits & translated and not hits - translated:
                problems.append(f'line {n}: points to the other language: {target}')
            elif LINK.search(line) and not hits and f']({target}' in line:
                problems.append(f'line {n}: broken link: {target}')
    return problems


STRONG_ZH = re.compile(r'必须|不得|禁止|不许|不可|严禁|一律|硬性|必做|必写|必查|必附|必读|务必|绝不|不允许|只能|勿')
STRONG_EN = re.compile(r"\b(must|never|required?|mandatory|prohibit\w*|only|always|may not|cannot|not allowed|do not|don't|"
                       r'not permitted|forbid\w*|no longer than|under any circumstances|every|all|hard rules?|commercial use)\b', re.I)
MUST_EN = re.compile(r'\b(must|never|mandatory|prohibit\w*|forbid\w*)\b', re.I)
SOFT_ZH = re.compile(r'必|不得|禁止|不许|不可|不能|严禁|一律|硬性|绝不|不允许|只能|勿|不要|须|需|不|未|无|要求|应|强制')


def strength(chinese, english):
    """Lines to reread: a strong word on one side with nothing like it on the other. A hint, not a verdict."""
    for n, (a, b) in enumerate(zip(chinese.splitlines(), english.splitlines()), 1):
        if STRONG_ZH.search(a) and not STRONG_EN.search(b): yield f'line {n}: weaker in English? {b.strip()[:140]}'
        if MUST_EN.search(b) and not SOFT_ZH.search(a): yield f'line {n}: stronger in English? {b.strip()[:140]}'


def check(root=ROOT, recorded=None):
    """Return [(document, problem)]."""
    root = Path(root)
    if recorded is None: recorded = json.loads((root / RECORD).read_text(encoding='utf-8'))
    problems = []
    for zh, en in pairs(root):
        missing = [p for p in (zh, en) if not (root / p).exists()]
        if missing:
            problems.append((zh, f'no {"English" if missing == [en] else "Chinese"} version: add {missing[0]}')); continue
        old, new = recorded.get(zh), {'zh': digest(root / zh), 'en': digest(root / en)}
        if old is None:
            problems.append((zh, 'not recorded: run --update'))
        elif old['zh'] != new['zh'] and old['en'] == new['en']:
            problems.append((zh, f'the Chinese version changed but {en} did not'))
        elif old['en'] != new['en'] and old['zh'] == new['zh']:
            problems.append((en, f'the English version changed but {zh} did not'))
        elif old['zh'] != new['zh']:
            problems.append((zh, 'both versions changed: reread them together, then run --update'))
        if zh.startswith(LOOSE): continue
        problems += [(en, p) for p in compare((root / zh).read_text(encoding='utf-8'), (root / en).read_text(encoding='utf-8'),
                                             en == 'README.md')]
        problems += [(zh, p) for p in wrong_language_links(zh, root, False)]
        problems += [(en, p) for p in wrong_language_links(en, root, True)]
    problems += [(name, 'recorded but no longer there: run --update') for name in recorded if name not in dict(pairs(root))]
    return problems


def update(root, one_sided=(), reason=''):
    """Record the current state. Refuses a change made in one language unless a reason is given."""
    path = root / RECORD
    recorded = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
    result = {}
    for zh, en in pairs(root):
        if not (root / zh).exists() or not (root / en).exists(): raise ValueError(f'{zh}: both versions are needed first')
        old, new = recorded.get(zh), {'zh': digest(root / zh), 'en': digest(root / en)}
        if old and (old['zh'] == new['zh']) != (old['en'] == new['en']):
            if zh not in one_sided and en not in one_sided or not reason:
                raise ValueError(f'{zh}: only one language changed. Change the other too, or pass --one-sided {zh} --reason "..."')
            new['one_sided'] = reason
        elif old and old['zh'] == new['zh'] and 'one_sided' in old:
            new['one_sided'] = old['one_sided']
        result[zh] = new
    path.write_text('{\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in result.items())
                    + '\n}\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--update', action='store_true')
    parser.add_argument('--one-sided', action='append', default=[])
    parser.add_argument('--reason', default='')
    parser.add_argument('--strength', action='store_true')
    args = parser.parse_args()
    if args.update:
        try:
            update(ROOT, args.one_sided, args.reason)
        except ValueError as exc:
            sys.exit(str(exc))
    problems = check()
    for name, problem in problems: print(f'{name}: {problem}')
    if args.strength:
        for zh, en in pairs(ROOT):
            if zh.startswith(LOOSE) or not (ROOT / en).exists(): continue
            for hint in strength((ROOT / zh).read_text(encoding='utf-8'), (ROOT / en).read_text(encoding='utf-8')):
                print(f'{en}: {hint}')
    if problems: sys.exit(1)
    print(f'{len(pairs(ROOT))} documents have matching Chinese and English versions.')


if __name__ == '__main__':
    main()
