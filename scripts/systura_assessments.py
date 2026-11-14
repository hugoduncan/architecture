"""Immutable typed review events and relation-specific currency."""

from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import tempfile
import uuid

try:
    from .systura_versions import authored_relations
except ImportError:
    from systura_versions import authored_relations


RELATIONS = {
    'depends-on': {'outcomes': ('valid', 'invalid'), 'changed': 'needs-review'},
    'addresses': {'outcomes': ('appropriate', 'not-appropriate'), 'changed': 'needs-reconsideration'},
}


def relation(event):
    """Interpret legacy events without mutating their original objects."""
    return 'depends-on' if event['schema'] == 1 else event['relation']


def stream(event):
    source, target = pair(event)
    return source, relation(event), target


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
        if isinstance(event, dict) and event.get('schema') == 2:
            required.add('relation')
        if (not isinstance(event, dict) or set(event) != required
                or type(event['schema']) is not int or event['schema'] not in (1, 2)
                or not isinstance(relation(event), str) or relation(event) not in RELATIONS
                or event['id'] != path.stem
                or event['outcome'] not in RELATIONS[relation(event)]['outcomes']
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
        if (source, relation(event), target) not in authored_relations(repo.catalog(event['source']['commit'])):
            raise ValueError(f'assessment source did not declare relation: {path}')
        events[event['id']] = event
    for name, blob in committed_evidence(repo).items():
        path = repo.root / name
        if not path.is_file() or repo.git('hash-object', '--no-filters', str(path)).strip() != blob:
            raise ValueError(f'immutable committed assessment changed or deleted: {name}')
    for ident, event in events.items():
        for predecessor in event['supersedes']:
            if predecessor not in events or stream(events[predecessor]) != stream(event):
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
    selected = {ident: event for ident, event in events.items() if stream(event) == edge}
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


def record(repo, source_ref, target_ref, outcome, note, relation='depends-on'):
    if (not isinstance(relation, str) or relation not in RELATIONS
            or outcome not in RELATIONS[relation]['outcomes']
            or not isinstance(note, str) or not note.strip()):
        raise ValueError('assessment requires a supported relation, compatible outcome and a nonempty note')
    directory = repo.root / 'systura' / 'assessments'
    with locked(directory):
        events = load(repo)
        committed, working, pending = repo.states()
        authored_relations(working)  # fail closed on malformed current relationships
        source, target = repo.resolve(source_ref), repo.resolve(target_ref)
        edge = (source['id'], relation, target['id'])
        for endpoint in (source, target):
            ident = endpoint['id']
            if ident in pending or ident not in committed:
                raise ValueError(f'{ident}: pending definition/index changes cannot be assessed')
            if repo.version(ident) != endpoint['commit']:
                raise ValueError(f'{ident}: assessment requires its current committed version')
        if edge not in authored_relations(committed):
            raise ValueError('source does not currently declare this relation')
        event = {'schema': 2, 'relation': relation, 'id': uuid.uuid4().hex,
                 'source': {'ref': source['reference'], 'commit': source['commit']},
                 'target': {'ref': target['reference'], 'commit': target['commit']},
                 'outcome': outcome, 'note': note,
                 'created': datetime.now(timezone.utc).isoformat(),
                 'supersedes': tips(events, edge)}
        # Detect concurrent Git commits and endpoint edits before publishing.
        if repo.git('rev-parse', 'HEAD').strip() != repo.head or repo.states() != (committed, working, pending):
            raise ValueError('repository changed during assessment; retry')
        publish(directory, event)
    return event


def publish(directory, event):
    """Publish complete event bytes atomically; the caller owns the writer lock."""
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


def review_status(events, leaves, source, target, relation, versions, pending):
    if source in pending or target in pending:
        return 'pending'
    if len(leaves) > 1:
        return 'conflicting-assessments'
    if not leaves:
        return 'unassessed'
    event = events[leaves[0]]
    if (event['source']['commit'] != versions.get(source)
            or event['target']['commit'] != versions.get(target)):
        return RELATIONS[relation]['changed']
    affirmative, adverse = RELATIONS[relation]['outcomes']
    return 'reviewed' if event['outcome'] == affirmative else adverse


def affected_paths(results):
    """Attach cycle-safe dependency paths; Addresses never enters this graph."""
    reverse = {}
    for item in results:
        reverse.setdefault(item['target'], []).append(item['source'])
    for item in results:
        item['affected_paths'] = []
        if item['status'] == 'reviewed':
            continue
        path = [item['source'], item['target']]
        item['affected_paths'].append(path)
        queue = [path]
        while queue:
            path = queue.pop(0)
            for source in sorted(reverse.get(path[0], [])):
                if source not in path:
                    extended = [source] + path
                    item['affected_paths'].append(extended)
                    queue.append(extended)


def derive(repo):
    events = load(repo)
    committed, working, pending = repo.states()
    edges = [edge for edge in authored_relations(working) if edge[1] in RELATIONS]
    committed_edges = {edge for edge in authored_relations(committed) if edge[1] in RELATIONS}
    versions = {ident: repo.version(ident) for ident in committed}
    references = {ident: repo.compact(ident, commit) for ident, commit in versions.items()}
    committed_ids = {Path(name).stem for name in committed_evidence(repo)}
    results = {kind: [] for kind in RELATIONS}
    for source, kind, target in edges:
        leaves = tips(events, (source, kind, target))
        results[kind].append({
            'source': source, 'relation': kind, 'target': target,
            'status': review_status(events, leaves, source, target, kind, versions, pending),
            'source_status': working[source]['status'], 'target_status': working[target]['status'],
            'source_ref': references.get(source), 'target_ref': references.get(target),
            'assessments': leaves,
            'uncommitted_assessments': [ident for ident in leaves if ident not in committed_ids],
        })
    affected_paths(results['depends-on'])
    evidence_pending = set(events) != committed_ids or bool(
        repo.git('status', '--porcelain', '--untracked-files=all', '--', 'systura/assessments').strip())
    common = {'head': repo.head, 'pending': pending, 'assessment_changes_pending': evidence_pending,
              'assessment_count': len(events)}
    historical_edges = {stream(event) for event in events.values()}
    return common, results, set(edges), committed_edges | historical_edges


def report(repo):
    """Legacy dependency-only check projection (all-event integrity still applies)."""
    common, results, edges, known = derive(repo)
    dependencies = [{key: value for key, value in item.items()
                     if key not in ('relation', 'source_ref', 'target_ref', 'uncommitted_assessments')}
                    for item in results['depends-on']]
    inactive = sorted((source, target) for source, kind, target in known - edges if kind == 'depends-on')
    return dict(common, scope='depends-on', dependencies=dependencies,
                inactive_assessed_or_committed_edges=[list(edge) for edge in inactive],
                clean=not common['pending'] and not common['assessment_changes_pending']
                and all(item['status'] == 'reviewed' for item in dependencies))


def relation_report(repo):
    """Observe both relations without deciding a combined governance verdict."""
    common, results, edges, known = derive(repo)
    # Include removed, never-assessed assertions from retained HEAD ancestry too.
    for commit in repo.git('rev-list', repo.head).splitlines():
        known.update(edge for edge in authored_relations(repo.catalog(commit)) if edge[1] in RELATIONS)
    inactive = sorted(known - edges)
    return dict(common, scope='relation-aware-reviews', dependencies=results['depends-on'],
                reconsiderations=results['addresses'],
                inactive_dependencies=[list(edge) for edge in inactive if edge[1] == 'depends-on'],
                inactive_reconsiderations=[list(edge) for edge in inactive if edge[1] == 'addresses'],
                retired_source_governance_blocking='unresolved')
