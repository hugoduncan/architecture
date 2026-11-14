#!/usr/bin/env python3
"""Preview-first Systura navigation/index maintenance (Python 3.10+).

  change ID [--title TITLE] [--path PATH] --non-material
  retire ID | restore ID          lifecycle move with allocated revision marker
  reindex --non-material          repair indexes/navigation after working drift
  recover --apply                 roll back an unfinished maintenance journal

Each operation previews by default; apply with the same arguments plus
`--apply --preview FILE --token TOK` (FILE = saved preview JSON response).
Global options precede COMMAND: --root ROOT, --known-conflict FILE (repeatable).
Output is one JSON object on stdout; success exits 0, every error exits 2.
"""

import os
from pathlib import Path, PurePosixPath
import subprocess
import sys

try:
    from . import systura_authoring as authoring
    from . import systura_catalog as catalog
    from . import systura_cli as cli
    from . import systura_conflicts as conflicts
    from . import systura_history as history
    from .systura_navigation import rewrite
    from . import systura_publish as publish
except ImportError:
    import systura_authoring as authoring
    import systura_catalog as catalog
    import systura_cli as cli
    import systura_conflicts as conflicts
    import systura_history as history
    import systura_publish as publish
    from systura_navigation import rewrite

INDEXES = catalog.INDEXES
KINDS = catalog.KINDS


def git(root, *args):
    result = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr.strip())
    return result.stdout


def snapshot(root):
    root = Path(root).resolve()
    names = git(root, 'ls-files', '-z', '--cached', '--others', '--exclude-standard').split('\0')
    # Indexed metadata is always part of the precondition, even if missing/ignored.
    names += list(INDEXES) + ['systura/relationships-index.tsv']
    # Canonical definitions must not disappear from derivation because Git ignores them.
    for kind in KINDS:
        for pattern in (f'*/{kind}/*.md', f'*/{kind}/archived/*.md'):
            names += [str(p.relative_to(root)) for p in (root / 'systura').glob(pattern)]
    result = {}
    for name in sorted(set(names) - {''}):
        if not (name.endswith('.md') or name in INDEXES or name == 'systura/relationships-index.tsv'):
            continue
        path = root / name
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise catalog.CatalogError('invalid-catalog', f'unsafe symlink/path: {name}',
                                       location=name, input_state='working')
        if path.is_file():
            result[name] = path.read_bytes()
    return result


def preparation(files):
    """Shared reindex preparation view (definitions + prior index rows) over FILES."""
    return catalog.prepare_reindex(catalog.Snapshot('working', files))


def index_files(files):
    """FILES with every type index regenerated from the canonical definitions."""
    rows = {name: [] for name in INDEXES}
    for ident, record in sorted(catalog.reindex_definitions(catalog.Snapshot('working', files)).items()):
        archive = 'archived/' if record.lifecycle == 'retired' else ''
        index = f'systura/{archive}{record.type}-index.tsv'
        rows[index].append('\t'.join((ident, record.entity, record.title, record.path)) + '\n')
    result = dict(files)
    for index, values in rows.items():
        if values or index in files:
            result[index] = ''.join(values).encode()
    return result


def parse(files):
    """Strict numbered working catalog over exact bytes (shared S1 grammar)."""
    return catalog.parse_catalog(catalog.Snapshot('working', files))


def validate_output(files):
    result = dict(files)
    result[catalog.RELATIONSHIP_INDEX] = parse(files).tsv()
    return result


def lifecycle_revision(ident, catalogs, retained_numbers):
    """Allocate the lifecycle transition revision (plan/authoring.md).

    HEAD, index and working must agree on lifecycle and revision for IDENT, so
    an uncommitted transition must be committed before the opposite one. The new
    number exceeds every retained and current allocation."""
    records = {state: catalogs[state].records.get(ident) for state in ('head', 'index', 'working')}
    if any(r is None for r in records.values()):
        raise ValueError(f'{ident}: lifecycle transition requires a committed, indexed and working definition')
    if len({(r.lifecycle, r.revision) for r in records.values()}) != 1:
        raise ValueError(f'{ident}: HEAD/index/working lifecycle or revision differ; '
                         'commit the pending transition first')
    return max(set(retained_numbers) | {records['head'].revision}) + 1


def set_marker(body, number):
    lines = body.split('\n')
    index = 1
    while not lines[index].strip():
        index += 1
    lines[index] = f'Revision: {number}'
    return '\n'.join(lines)


def plan(files, operation, ident=None, title=None, path=None, revision=None):
    """Pure proposal. REVISION (retire/restore only) is the allocated marker."""
    prior = preparation(files)
    before, old_rows = prior.definitions, prior.rows
    if operation != 'reindex':
        parse(files)
        if ident not in before:
            raise ValueError(f'unknown proposition {ident}')
        record = before[ident]
        source = PurePosixPath(record.path)
        if operation == 'retire':
            if record.lifecycle != 'active':
                raise ValueError('already retired')
            path = str(source.parent / 'archived' / source.name)
        elif operation == 'restore':
            if record.lifecycle != 'retired':
                raise ValueError('not retired')
            path = str(source.parent.parent / source.name)
        elif operation != 'change':
            raise ValueError('unknown operation')
        if title is not None and (not title.strip() or any(c in title for c in '\t\n\r[]')):
            raise ValueError('title must be nonempty and safe for relationship labels')
        if path is not None:
            location = catalog.canonical_path(path, ident)
            if location is None or location[:2] != (record.entity, record.type):
                raise ValueError('destination must preserve ID/entity/type and canonical path')
            if operation == 'change' and location[2] != (record.lifecycle == 'retired'):
                raise ValueError('use retire/restore for lifecycle transitions')
            if path != record.path and path in files:
                raise ValueError('destination already exists')
        modified = dict(files)
        body = files[record.path].decode()
        if title is not None:
            body = body.replace(f'# {ident} {record.title}', f'# {ident} {title}', 1)
        if revision is not None:
            if operation not in ('retire', 'restore'):
                raise ValueError('only retire/restore allocate a lifecycle revision')
            body = set_marker(body, revision)
        del modified[record.path]
        modified[path or record.path] = body.encode()
    else:
        modified = dict(files)
    current = catalog.reindex_definitions(catalog.Snapshot('working', modified))
    if set(old_rows) - set(current):
        raise ValueError('indexed definitions disappeared; restore or retire them, do not drop IDs')
    moves, titles = {}, {}
    for key, (entity, kind, old_title, old_path, _) in old_rows.items():
        new = current[key]
        if (entity, kind) != (new.entity, new.type):
            raise ValueError('entity/type changes require explicit semantic migration')
        if old_path != new.path:
            moves[old_path] = new.path
        if old_title != new.title:
            titles[old_path] = (key, new.title)
    # Paths for reindex have already moved on disk; old index paths supply origin.
    origins = {new: old for old, new in moves.items()}
    for name, content in list(modified.items()):
        if name.endswith('.md'):
            modified[name] = rewrite(content.decode(), origins.get(name, name), name, moves, titles).encode()
    return validate_output(index_files(modified))


def recover(root):
    return publish.recover(Path(root).resolve())


OPERATION_SCOPE = {'change': 'change', 'retire': 'lifecycle', 'restore': 'lifecycle',
                   'reindex': 'reindex', 'recover': 'recovery'}


def arguments(argv):
    parser = cli.parser('systura_maintain.py', __doc__)
    commands = parser.add_subparsers(dest='operation', required=True, parser_class=cli.Parser)

    def token_options(command):
        command.add_argument('--apply', action='store_true')
        command.add_argument('--preview', type=Path)
        command.add_argument('--token')

    change = commands.add_parser('change')
    change.add_argument('id')
    change.add_argument('--title')
    change.add_argument('--path')
    change.add_argument('--non-material', action='store_true', dest='non_material')
    token_options(change)
    for operation in ('retire', 'restore'):
        token_options(commands.add_parser(operation))
        commands.choices[operation].add_argument('id')
    reindex = commands.add_parser('reindex')
    reindex.add_argument('--non-material', action='store_true', dest='non_material')
    token_options(reindex)
    commands.add_parser('recover').add_argument('--apply', action='store_true')
    return parser.parse_args(argv)


def operation_arguments(args):
    """Explicitly supplied arguments in request form (plan/publication.md)."""
    if args.operation in ('change', 'reindex') and not args.non_material:
        raise cli.Usage(f'{args.operation} requires --non-material')
    if args.operation == 'change' and args.title is None and args.path is None:
        raise cli.Usage('change requires --title and/or --path')
    if not (args.apply and args.preview and args.token) and (args.apply or args.preview or args.token):
        raise cli.Usage(f'{args.operation} --apply requires --preview FILE and --token TOK')
    result = {'id': args.id} if args.operation != 'reindex' else {}
    for key in ('title', 'path'):
        if getattr(args, key, None) is not None:
            result[key] = getattr(args, key)
    if args.operation in ('change', 'reindex'):
        result['non-material'] = True
    return result


def catalogs_for(root, head, working_files=None):
    """Validated HEAD/index (and, given WORKING_FILES, working) catalogs."""
    working = None if working_files is None else catalog.Snapshot('working', working_files)
    return catalog.current_catalogs(root, head, working)[1]


def reindex_admission(head, prepared, retained):
    """Admit only bounded drift (plan/reindex.md step 3); RETAINED is a History."""
    definitions, rows = prepared.definitions, prepared.rows
    for ident in sorted(rows.keys() | head.records.keys()):
        if ident not in definitions:
            raise catalog.CatalogError('invalid-catalog', f'{ident}: indexed or committed definition '
                                       'disappeared; restore or retire it, do not drop IDs',
                                       id=ident, input_state='working')
    for ident, record in sorted(definitions.items()):
        where = dict(id=ident, location=record.path, input_state='working')
        committed, row = head.records.get(ident), rows.get(ident)
        if committed is not None and row is None:
            raise catalog.CatalogError('invalid-catalog', f'{ident}: committed ID lost its prior index row',
                                       **where)
        for prior in filter(None, (committed and catalog.row_key(committed), row)):
            if prior[:2] != (record.entity, record.type):
                raise catalog.CatalogError('invalid-catalog', f'{ident}: entity/type changes require '
                                           'explicit semantic migration', **where)
        if row is not None and row[4] != record.lifecycle:
            raise catalog.CatalogError('invalid-catalog', f'{ident}: lifecycle differs from its index row; '
                                       'use retire/restore', **where)
        if committed is None and row is None:
            if retained.known(ident):
                raise catalog.CatalogError('invalid-catalog', f'{ident}: retained ID is not a new addition',
                                           **where)
            if record.revision != 1:
                raise catalog.CatalogError('invalid-catalog', f'{ident}: new definition must start at '
                                           'Revision: 1', **where)


def block_conflicts(name, ident, files, after, changed, known):
    """Lifecycle allocation blocks ANY reported revision for ID; change/reindex block
    the current identity of every definition whose file or index row is rewritten."""
    if name in ('retire', 'restore'):
        blocked = known.revisions(ident)
        if blocked:
            raise conflicts.error(ident, blocked[0], input_state='working')
        return
    rewritten = set(changed)
    prior = preparation(files)
    rows = catalog.reindex_rows(catalog.Snapshot('working', after))
    for key, record in sorted(prior.definitions.items()):
        touched = record.path in rewritten or prior.rows.get(key) != rows.get(key)
        if touched and known.blocked(key, record.revision):
            raise conflicts.error(key, record.revision, input_state='working', location=record.path)


def proposal(root, head, operation):
    """Fresh capture -> (request, before, after, pending) for a maintenance operation."""
    name, arguments, paths = operation['name'], operation['arguments'], operation['conflicts']
    known = conflicts.load(paths)
    files = snapshot(root)
    revision, allocations, preview_pending = None, [], None
    if name == 'reindex':
        selected = catalogs_for(root, head)
        prepared = preparation(files)
        reindex_admission(selected['head'], prepared, history.load(root, head))
        preview_pending = catalog.reindex_pending(selected['head'], selected['index'], prepared)
    if name in ('retire', 'restore'):
        catalogs = catalogs_for(root, head, files)
        retained = history.load(root, head)
        ident = arguments['id']
        revision = lifecycle_revision(ident, catalogs, retained.revisions(ident))
        allocations = [authoring.allocation(ident, retained, catalogs)]
    after = plan(files, name, arguments.get('id'), arguments.get('title'), arguments.get('path'), revision)
    changed = sorted(n for n in files.keys() | after.keys() if files.get(n) != after.get(n))
    block_conflicts(name, arguments.get('id'), files, after, changed, known)
    manifest, working = publish.capture(root, head, writes=changed, navigation=sorted(files),
                                        allocations=allocations, conflicts=known.entries)
    if any(working.files.get(n) != data for n, data in files.items()):
        raise catalog.CatalogError('capture-race', 'working tree changed during capture; re-run')
    before = {n: files.get(n) for n in changed}
    proposed = {n: after.get(n) for n in changed}
    request = publish.request(root, operation, manifest, before, proposed)
    if preview_pending is None:
        selected = catalogs_for(root, head, after)
        preview_pending = catalog.pending(selected['head'], selected['index'], selected['working'])
    return request, before, proposed, preview_pending


def run(argv, context):
    args = arguments(argv)
    root, head = catalog.repository(args.root)
    context.update(root=root, head=head, state='working')
    try:
        if args.operation == 'recover':
            if not args.apply:
                raise cli.Usage('recovery requires recover --apply')
            context['state'] = 'recovery'
            result = cli.envelope(root, head, 'recovery', 'recovery', 'recovery')
            result['recovered'] = recover(root)
            return result
        paths = cli.known_conflicts(args)
        operation = {'name': args.operation, 'arguments': operation_arguments(args), 'conflicts': paths}
        scope = OPERATION_SCOPE[args.operation]
        if args.apply:
            def fresh(paths):
                req, before, after, _ = proposal(root, head, {**operation, 'conflicts': paths})
                return req, before, after

            req, before, after = publish.apply(root, args.preview, args.token, operation, fresh)
            selected = catalogs_for(root, head, snapshot(root))
            pending = catalog.pending(selected['head'], selected['index'], selected['working'])
            result = cli.envelope(root, head, 'working', scope, 'write', pending)
            result.update(publish.presentation(req, before, after, True))
        else:
            if publish.journal_path(root).exists():
                raise catalog.CatalogError('recovery-required',
                                           'unfinished maintenance journal; inspect and recover first')
            operation['conflicts'] = paths or []
            req, before, after, pending = proposal(root, head, operation)
            result = cli.envelope(root, head, 'working', scope, 'preview', pending)
            result.update(publish.presentation(req, before, after, False))
        return result
    except catalog.CatalogError:
        raise
    except ValueError as problem:
        raise catalog.CatalogError('invalid-maintenance', str(problem)) from None


def main(argv=None):
    return cli.main(run, __doc__, argv)


if __name__ == '__main__':
    sys.exit(main())
