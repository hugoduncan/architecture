"""Isolated revision/assessment model. No production Systura format changes."""

from copy import deepcopy


def validate(records):
    for ident, record in records.items():
        if not ident or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_' for c in ident):
            raise ValueError(f'invalid ID: {ident}')
        if record['status'] not in ('active', 'retired'):
            raise ValueError(f'invalid status: {ident}')
        for field in ('depends', 'replaces'):
            targets = record[field]
            if len(targets) != len(set(targets)) or any(t not in records for t in targets):
                raise ValueError(f'invalid {field}: {ident}')


def observe(records, ledger=None):
    """Append snapshots of changed records; never mutate the supplied ledger."""
    validate(records)
    result = deepcopy(ledger or {'history': {}, 'assessments': []})
    if set(result['history']) - set(records):
        raise ValueError('records must be retired, not deleted')
    for ident, record in sorted(records.items()):
        history = result['history'].setdefault(ident, [])
        if not history or history[-1]['record'] != record:
            history.append({'revision': len(history) + 1, 'record': deepcopy(record)})
    return result


def current(ledger, ident):
    return ledger['history'][ident][-1]


def assess(ledger, source, target, outcome, note):
    if outcome not in ('valid', 'invalid') or not note.strip():
        raise ValueError('assessment requires valid/invalid outcome and explanation')
    if target not in current(ledger, source)['record']['depends']:
        raise ValueError('assessment must identify a declared dependency')
    result = deepcopy(ledger)
    result['assessments'].append({
        'source': source, 'source_revision': current(ledger, source)['revision'],
        'target': target, 'target_revision': current(ledger, target)['revision'],
        'outcome': outcome, 'note': note,
    })
    return result


def dependency_status(ledger, source, target):
    relevant = [a for a in ledger['assessments']
                if a['source'] == source and a['target'] == target]
    if not relevant:
        return 'unassessed'
    latest = relevant[-1]
    if (latest['source_revision'] != current(ledger, source)['revision']
            or latest['target_revision'] != current(ledger, target)['revision']):
        return 'needs-review'
    return 'reviewed' if latest['outcome'] == 'valid' else 'invalid'


def report(ledger):
    """Report direct issues and reverse dependency paths, without inferring truth."""
    reverse = {ident: [] for ident in ledger['history']}
    issues = []
    for source in sorted(ledger['history']):
        for target in current(ledger, source)['record']['depends']:
            reverse[target].append(source)
            status = dependency_status(ledger, source, target)
            if status != 'reviewed':
                issues.append({'source': source, 'target': target, 'status': status})
    for issue in issues:
        paths = [[issue['source'], issue['target']]]
        queue = [paths[0]]
        while queue:
            path = queue.pop(0)
            for dependent in sorted(reverse[path[0]]):
                if dependent not in path:
                    extended = [dependent] + path
                    paths.append(extended)
                    queue.append(extended)
        issue['affected_paths'] = paths
    return issues
