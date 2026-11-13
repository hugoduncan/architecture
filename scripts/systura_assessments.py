"""Immutable assessment events and derived dependency currency."""

from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import tempfile
import uuid

try:
    from .systura_versions import dependencies
except ImportError:
    from systura_versions import dependencies


def committed_evidence(repo):
    """Every event in HEAD ancestry, including merge parents, must survive unchanged."""
    retained = {}
    commits = repo.git('rev-list', repo.head).splitlines()
    head_files = None
    for commit in commits:
        files = {}
        for entry in repo.git('ls-tree', '-rz', commit, '--', 'systura/assessments').split('\0'):
            if entry:
                metadata, path = entry.split('\t', 1)
                if path.endswith('.json'):
                    mode, kind, blob = metadata.split()
                    if mode not in ('100644', '100755') or kind != 'blob':
                        raise ValueError(f'non-regular assessment: {path}')
                    if path in retained and retained[path] != blob:
                        raise ValueError(f'immutable assessment rewritten in history: {path}')
                    retained[path] = blob
                    files[path] = blob
        if commit == repo.head:
            head_files = files
    if retained != head_files:
        raise ValueError('immutable assessment deleted or dropped by merge')
    return head_files or {}


def load(repo):
    directory = repo.root / 'systura' / 'assessments'
    if directory.is_symlink():
        raise ValueError('assessment directory cannot be a symlink')
    events = {}
    for path in sorted(directory.glob('*.json')):
        if path.is_symlink():
            raise ValueError('assessment files cannot be symlinks')
        event = json.loads(path.read_text(encoding='utf-8'))
        required = {'schema', 'id', 'source', 'target', 'outcome', 'note', 'created', 'supersedes'}
        if (not isinstance(event, dict) or set(event) != required or event['schema'] != 1
                or event['id'] != path.stem or event['outcome'] not in ('valid', 'invalid')
                or not isinstance(event['note'], str) or not event['note'].strip()
                or not isinstance(event['created'], str)
                or not isinstance(event['supersedes'], list)
                or not all(isinstance(v, str) for v in event['supersedes'])
                or len(event['supersedes']) != len(set(event['supersedes']))):
            raise ValueError(f'malformed assessment: {path}')
        for endpoint in ('source', 'target'):
            value = event[endpoint]
            if (not isinstance(value, dict) or set(value) != {'ref', 'commit'}
                    or not isinstance(value['ref'], str) or not isinstance(value['commit'], str)):
                raise ValueError(f'malformed assessment endpoint: {path}')
            resolved = repo.resolve(value['ref'])
            if resolved['commit'] != value['commit']:
                raise ValueError(f'assessment canonical identity mismatch: {path}')
        source = event['source']['ref'].rpartition('@')[0]
        target = event['target']['ref'].rpartition('@')[0]
        if (source, target) not in dependencies(repo.catalog(event['source']['commit'])):
            raise ValueError(f'assessment source did not declare dependency: {path}')
        events[event['id']] = event
    for name, blob in committed_evidence(repo).items():
        path = repo.root / name
        if not path.is_file() or path.read_text(encoding='utf-8') != repo.git('cat-file', 'blob', blob):
            raise ValueError(f'immutable committed assessment changed or deleted: {name}')
    for ident, event in events.items():
        for predecessor in event['supersedes']:
            if predecessor not in events or pair(events[predecessor]) != pair(event):
                raise ValueError(f'{ident}: missing or different-edge predecessor')
    for ident, event in events.items():
        visited, stack = set(), list(event['supersedes'])
        while stack:
            predecessor = stack.pop()
            if predecessor == ident:
                raise ValueError('assessment supersession cycle')
            if predecessor not in visited:
                visited.add(predecessor)
                stack.extend(events[predecessor]['supersedes'])
    return events


def pair(event):
    return tuple(event[endpoint]['ref'].rpartition('@')[0] for endpoint in ('source', 'target'))


def tips(events, edge):
    selected = {ident: event for ident, event in events.items() if pair(event) == edge}
    superseded = {ident for event in selected.values() for ident in event['supersedes']}
    return sorted(set(selected) - superseded)


@contextmanager
def locked(directory):
    directory.mkdir(parents=True, exist_ok=True)
    if directory.is_symlink():
        raise ValueError('assessment directory cannot be a symlink')
    lock = directory / '.write-lock'
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise ValueError('assessment writer lock exists; inspect before removing a stale lock') from None
    try:
        os.close(fd)
        yield
    finally:
        lock.unlink()


def record(repo, source_ref, target_ref, outcome, note):
    if outcome not in ('valid', 'invalid') or not note.strip():
        raise ValueError('assessment requires valid/invalid outcome and a nonempty note')
    directory = repo.root / 'systura' / 'assessments'
    with locked(directory):
        events = load(repo)
        committed, working, pending = repo.states()
        dependencies(working)  # fail closed on malformed current relationships
        source, target = repo.resolve(source_ref), repo.resolve(target_ref)
        edge = (source['id'], target['id'])
        for endpoint in (source, target):
            ident = endpoint['id']
            if ident in pending or ident not in committed:
                raise ValueError(f'{ident}: pending definition/index changes cannot be assessed')
            if repo.version(ident) != endpoint['commit']:
                raise ValueError(f'{ident}: assessment requires its current committed version')
        if edge not in dependencies(committed):
            raise ValueError('source does not currently declare this dependency')
        event = {'schema': 1, 'id': uuid.uuid4().hex,
                 'source': {'ref': source['reference'], 'commit': source['commit']},
                 'target': {'ref': target['reference'], 'commit': target['commit']},
                 'outcome': outcome, 'note': note,
                 'created': datetime.now(timezone.utc).isoformat(),
                 'supersedes': tips(events, edge)}
        # Detect concurrent Git commits and endpoint edits before publishing.
        if repo.git('rev-parse', 'HEAD').strip() != repo.head or repo.states() != (committed, working, pending):
            raise ValueError('repository changed during assessment; retry')
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=directory, delete=False) as stream:
                temporary = Path(stream.name)
                json.dump(event, stream, indent=2, sort_keys=True)
                stream.write('\n')
                stream.flush()
                os.fsync(stream.fileno())
            # Hard-link publication is atomic and refuses to overwrite an existing event.
            os.link(temporary, directory / (event['id'] + '.json'))
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    return event


def report(repo):
    events = load(repo)
    committed, working, pending = repo.states()
    edges = dependencies(working)
    committed_edges = dependencies(committed)
    versions = {ident: repo.version(ident) for ident in committed}
    reverse = {ident: [] for ident in working}
    results = []
    for source, target in edges:
        reverse[target].append(source)
        leaves = tips(events, (source, target))
        status = 'unassessed'
        if source in pending or target in pending:
            status = 'pending'
        elif len(leaves) > 1:
            status = 'conflicting-assessments'
        elif leaves:
            event = events[leaves[0]]
            if (event['source']['commit'] != versions.get(source)
                    or event['target']['commit'] != versions.get(target)):
                status = 'needs-review'
            else:
                status = 'reviewed' if event['outcome'] == 'valid' else 'invalid'
        results.append({'source': source, 'target': target, 'status': status,
                        'source_status': working[source]['status'], 'target_status': working[target]['status'],
                        'assessments': leaves, 'affected_paths': []})
    for item in results:
        if item['status'] == 'reviewed':
            continue
        path = [item['source'], item['target']]
        item['affected_paths'].append(path)
        queue = [path]
        while queue:
            path = queue.pop(0)
            for source in sorted(reverse[path[0]]):
                if source not in path:
                    extended = [source] + path
                    item['affected_paths'].append(extended)
                    queue.append(extended)
    historical_edges = {pair(event) for event in events.values()}
    inactive = sorted((historical_edges | set(committed_edges)) - set(edges))
    committed_ids = {Path(name).stem for name in committed_evidence(repo)}
    evidence_pending = set(events) != committed_ids or bool(
        repo.git('status', '--porcelain', '--untracked-files=all', '--', 'systura/assessments').strip())
    return {'head': repo.head, 'pending': pending, 'assessment_changes_pending': evidence_pending,
            'dependencies': results,
            'inactive_assessed_or_committed_edges': [list(edge) for edge in inactive],
            'clean': not pending and not evidence_pending
            and all(item['status'] == 'reviewed' for item in results),
            'assessment_count': len(events)}
