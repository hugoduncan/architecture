"""Repeatable scripted comparison, not an operator-time or complete Q2 benchmark."""

from copy import deepcopy
import json
from pathlib import Path
import tempfile

from experiments.systura_revisions.model import assess, current, observe, report
from experiments.systura_revisions.storage import dump, load, save_outputs


def fixture():
    return [
        {'id': ident, 'title': ident, 'body': body, 'status': status,
         'depends': depends, 'replaces': [], 'support': support}
        for ident, body, status, depends, support in [
            ('A', 'Unknown: select storage.\n', 'active', [], ['support.txt']),
            ('B', 'Read storage.\n', 'active', ['A'], []),
            ('C', 'Use reader.\n', 'active', ['B'], []),
            ('H', 'Historical reader.\n', 'retired', ['A'], []),
            ('U', 'Unrelated.\n', 'active', [], []),
        ]
    ]


def write_inputs(root, mode, records):
    if mode == 'graph':
        dump(root / 'graph.json', records)
    else:
        for record in records:
            metadata = {k: v for k, v in record.items() if k != 'body'}
            path = root / 'documents' / f"{record['id']}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('```json\n' + json.dumps(metadata, indent=2, sort_keys=True)
                            + '\n```\n' + record['body'], encoding='utf-8')


def baseline(root, mode):
    raw = fixture()
    (root / 'support.txt').write_text('Storage semantics v1.\n')
    write_inputs(root, mode, raw)
    ledger = observe(load(root, mode))
    for source, target in [('B', 'A'), ('C', 'B'), ('H', 'A')]:
        ledger = assess(ledger, source, target, 'valid', 'Hypothetical baseline review.')
    save_outputs(root, ledger)
    return raw, ledger


def snapshot(root):
    return {str(p.relative_to(root)): p.read_bytes() for p in root.rglob('*') if p.is_file()}


def changed(before, after):
    return sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))


def scenario(root, mode, name):
    raw, ledger = baseline(root, mode)
    if name == 'obligation':
        raw[0]['body'] = 'Use TSV.\n'
        write_inputs(root, mode, raw)
        ledger = observe(load(root, mode), ledger)
        for source in ('B', 'H'):
            ledger = assess(ledger, source, 'A', 'valid', 'Baseline established choice.')
    if name == 'restore':
        raw[0]['status'] = 'retired'
        write_inputs(root, mode, raw)
        ledger = observe(load(root, mode), ledger)
    if name == 'reassess':
        raw[0]['body'] = 'Use TSV.\n'
        write_inputs(root, mode, raw)
        ledger = observe(load(root, mode), ledger)
    save_outputs(root, ledger)
    before = snapshot(root)
    old_revisions = {i: current(ledger, i)['revision'] for i in ledger['history']}

    if name == 'rename':
        raw[0]['title'] = 'Storage choice'
    elif name == 'unknown':
        raw[0]['body'] = 'Use TSV.\n'
    elif name == 'obligation':
        raw[0]['body'] = 'Use JSON.\n'
    elif name == 'retire':
        raw[0]['status'] = 'retired'
    elif name == 'restore':
        raw[0]['status'] = 'active'
    elif name == 'replace':
        raw[0]['status'] = 'retired'
        replacement = deepcopy(raw[0])
        replacement.update(id='N', title='New choice', status='active', replaces=['A'])
        raw.append(replacement)
    elif name == 'unrelated':
        raw[4]['body'] = 'Changed unrelated information.\n'
    elif name == 'support':
        (root / 'support.txt').write_text('Storage semantics v2.\n')
    elif name == 'move' and mode == 'documents':
        destination = root / 'documents' / 'moved'
        destination.mkdir()
        (root / 'documents' / 'A.md').rename(destination / 'A.md')
    if name not in ('move', 'reassess', 'support'):
        write_inputs(root, mode, raw)
    ledger = observe(load(root, mode), ledger)
    if name == 'reassess':
        ledger = assess(ledger, 'B', 'A', 'valid', 'Still valid after choice completion.')
    save_outputs(root, ledger)
    files = changed(before, snapshot(root))
    return {
        'scenario': name, 'mode': mode,
        'authored_paths_changed': [p for p in files if p.startswith('documents/')
                                   or p in ('graph.json', 'support.txt')],
        'ledger_changed': 'ledger.json' in files,
        'generated_files_changed': len([p for p in files if p.startswith('views/')]),
        'new_revisions': {i: current(ledger, i)['revision'] for i in ledger['history']
                          if current(ledger, i)['revision'] != old_revisions.get(i)},
        'issues': report(ledger),
        'replacement_redirected_B': current(ledger, 'B')['record']['depends'] != ['A'],
    }, ledger


SCENARIOS = ('rename', 'move', 'unknown', 'obligation', 'retire', 'replace',
             'restore', 'reassess', 'unrelated', 'support')


def compare():
    results = []
    for name in SCENARIOS:
        pair = []
        for mode in ('documents', 'graph'):
            with tempfile.TemporaryDirectory() as directory:
                result, ledger = scenario(Path(directory), mode, name)
                results.append(result)
                pair.append(ledger)
        if pair[0] != pair[1]:
            raise AssertionError(f'authority variants diverged: {name}')
    return {'scope': 'scripted file-diff counts; no operator time measurements',
            'equivalent_ledgers': True, 'results': results}


if __name__ == '__main__':
    print(json.dumps(compare(), indent=2, sort_keys=True))
