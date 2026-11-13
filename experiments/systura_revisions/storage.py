"""Two experimental authorities, sharing one normalized revision model."""

import json
from pathlib import Path

from experiments.systura_revisions.model import current, validate


def normalized(root, record):
    result = {field: record[field] for field in ('title', 'body', 'status')}
    for field in ('depends', 'replaces'):
        result[field] = sorted(record.get(field, []))
    support = {}
    for name in record.get('support', []):
        path = (root / name).resolve()
        if not path.is_relative_to(root.resolve()):
            raise ValueError('support must be inside prototype root')
        support[name] = path.read_text(encoding='utf-8')
    result['support'] = support
    return result


def load(root, mode):
    root = Path(root)
    if mode == 'graph':
        raw = json.loads((root / 'graph.json').read_text(encoding='utf-8'))
    elif mode == 'documents':
        raw = []
        for path in sorted((root / 'documents').rglob('*.md')):
            text = path.read_text(encoding='utf-8')
            if not text.startswith('```json\n'):
                raise ValueError(f'missing metadata fence: {path}')
            metadata, body = text[8:].split('\n```\n', 1)
            record = json.loads(metadata)
            record['body'] = body
            raw.append(record)
    else:
        raise ValueError(f'unknown authority: {mode}')
    records = {}
    for record in raw:
        ident = record['id']
        if ident in records:
            raise ValueError(f'duplicate ID: {ident}')
        records[ident] = normalized(root, record)
    validate(records)
    return records


def dump(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n', encoding='utf-8')


def render_record(ident, snapshot, ledger, historical=False):
    record = snapshot['record']
    lines = [f"# {ident} {record['title']}", '',
             f"Revision {snapshot['revision']}; {record['status']}", '', record['body'], '']
    if record['depends']:
        lines += ['## Declared dependencies', '']
        for target in record['depends']:
            if historical:
                # A historical declaration did not necessarily review any target state.
                lines.append(f'- {target} (logical target; assessment basis recorded separately)')
            else:
                title = current(ledger, target)['record']['title']
                lines.append(f'- [{target} — {title}]({target}.md) (current navigation)')
    if record['replaces']:
        lines += ['', 'Replaces logical IDs: ' + ', '.join(record['replaces'])]
    if record['support']:
        lines += ['', '## Captured supporting content', '']
        for name, content in sorted(record['support'].items()):
            lines += [f'### {name}', '', content]
    return '\n'.join(lines) + '\n'


def render(ledger):
    """Return generated files. No authored Markdown links carry revision bookkeeping."""
    files = {}
    for ident, history in sorted(ledger['history'].items()):
        files[f'current/{ident}.md'] = render_record(ident, history[-1], ledger)
        for snapshot in history:
            name = f"history/{ident}-r{snapshot['revision']}.md"
            files[name] = render_record(ident, snapshot, ledger, historical=True)
    lines = ['# Dependency assessments', '',
             'Pinned evidence of review, not a claim about current dependency state.', '']
    for assessment in ledger['assessments']:
        source = assessment['source']; target = assessment['target']
        sr = assessment['source_revision']; tr = assessment['target_revision']
        lines.append(f'- [{source}@{sr}](history/{source}-r{sr}.md) → '
                     f'[{target}@{tr}](history/{target}-r{tr}.md): '
                     f"{assessment['outcome']} — {assessment['note']}")
    files['assessments.md'] = '\n'.join(lines) + '\n'
    return files


def save_outputs(root, ledger):
    root = Path(root)
    dump(root / 'ledger.json', ledger)
    for name, text in render(ledger).items():
        path = root / 'views' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
