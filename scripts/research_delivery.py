"""Environment probe, content-addressed checkpoints and PDF delivery checks."""
import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path
from research_common import read_json


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def doctor():
    return {'python': sys.version.split()[0],
            'pdf_inspection': 'available' if importlib.util.find_spec('pymupdf') else 'missing: install PyMuPDF or use host PDF tools',
            'pandoc': shutil.which('pandoc'),
            'fallback': 'Markdown with an absolute file link when PDF tools are unavailable',
            'network': 'not probed; use host authorized data connectors'}


def checkpoint(root, stage, files):
    root = Path(root).resolve()
    if not stage.replace('-', '').replace('_', '').isalnum(): raise ValueError('invalid stage name')
    entries = {}
    for file in files:
        path = Path(file).resolve()
        rel = str(path.relative_to(root))
        entries[rel] = sha(path)
    if not entries: raise ValueError('checkpoint needs artifacts')
    folder = root / '.research-checkpoints'
    folder.mkdir(exist_ok=True)
    target = folder / (stage + '.json')
    payload = {'stage': stage, 'artifacts': entries}
    # Atomic replacement records the latest completion; stale artifacts invalidate resume.
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=folder, delete=False) as f:
        json.dump(payload, f, indent=2)
        temporary = f.name
    os.replace(temporary, target)
    return payload


def status(root):
    root = Path(root).resolve()
    result = []
    for file in sorted((root / '.research-checkpoints').glob('*.json')):
        data = read_json(file)
        changed = []
        for rel, expected in data['artifacts'].items():
            p = (root / rel).resolve()
            if not p.is_relative_to(root): raise ValueError('checkpoint path outside root')
            if not p.is_file() or sha(p) != expected: changed.append(rel)
        result.append({'stage': data['stage'], 'reusable': not changed, 'changed': changed})
    return result


def check_pdf(path, packet=None, render_dir=None, visual_review=None):
    try:
        import pymupdf as fitz
    except ImportError:
        return {'status': 'not_checked', 'reason': 'PyMuPDF unavailable; use host PDF inspection, or deliver Markdown'}
    issues, text, pages = [], [], []
    with fitz.open(path) as doc:
        if doc.is_encrypted: raise ValueError('encrypted PDF cannot be verified')
        if len(doc) == 0: raise ValueError('empty PDF')
        for i, page in enumerate(doc):
            content = page.get_text()
            text.append(content)
            if not content.strip(): issues.append(f'page {i+1}: no extractable text')
            if '\ufffd' in content: issues.append(f'page {i+1}: replacement glyph')
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines', []):
                    for span in line['spans']:
                        rect = fitz.Rect(span['bbox'])
                        if not (page.rect + (-2, -2, 2, 2)).contains(rect):
                            issues.append(f'page {i+1}: text outside page')
            if render_dir:
                out = Path(render_dir)
                out.mkdir(parents=True, exist_ok=True)
                image = out / f'page-{i+1:03}.png'
                page.get_pixmap(matrix=fitz.Matrix(1.3, 1.3)).save(str(image))
                pages.append(str(image.resolve()))
        count = len(doc)
    if packet:
        compact = ''.join(''.join(text).split())
        for claim in packet['claims']:
            if ''.join(claim['text'].split()) not in compact: issues.append('PDF missing claim '+claim['id'])
        from report_contract import bind_report
        visible_decision = bind_report('{{decision}}', packet).split('\n')[0]
        if ''.join(visible_decision.split()) not in compact: issues.append('PDF decision missing or differs from packet')
    checked_hash = sha(path)
    visual_ok = bool(visual_review and visual_review.get('pdf_sha256') == checked_hash
                     and visual_review.get('pages_reviewed') == list(range(1, count+1))
                     and visual_review.get('tables_readable') is True
                     and visual_review.get('fonts_readable') is True
                     and visual_review.get('no_overlap') is True)
    return {'status': 'failed' if issues else 'verified' if visual_ok else 'needs_visual_review',
            'issues': issues, 'pdf_sha256': checked_hash, 'page_count': count, 'rendered_pages': pages,
            'delivery_path': str(Path(path).resolve())}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['doctor', 'checkpoint', 'status', 'check-pdf'])
    p.add_argument('--root', default='.')
    p.add_argument('--stage')
    p.add_argument('--files', nargs='+')
    p.add_argument('--pdf')
    p.add_argument('--packet')
    p.add_argument('--render-dir')
    p.add_argument('--visual-review')
    args = p.parse_args()
    try:
        if args.command == 'doctor': result = doctor()
        elif args.command == 'checkpoint': result = checkpoint(args.root, args.stage or '', args.files or [])
        elif args.command == 'status': result = status(args.root)
        else:
            if not args.pdf: raise ValueError('--pdf required')
            result = check_pdf(args.pdf, read_json(args.packet) if args.packet else None, args.render_dir,
                               read_json(args.visual_review) if args.visual_review else None)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if isinstance(result, dict) and result.get('status') in {'failed', 'not_checked', 'needs_visual_review'}:
            sys.exit(1)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        p.exit(2, f'{exc}\n')
