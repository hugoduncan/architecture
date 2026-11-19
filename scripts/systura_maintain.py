#!/usr/bin/env python3
"""Preview-first Systura navigation/index maintenance (Python 3.10+).

  change ID [--title TITLE] [--path PATH] --non-material
  retire ID | restore ID          lifecycle move with allocated revision marker
  reindex --non-material          repair indexes/navigation after working drift
  recover --apply                 roll back an unfinished maintenance journal

Selected state: always the working tree (no --state); inputs are read from the
working tree plus HEAD/index for allocation and pending, and apply writes
working-tree files only (never stages or commits).
Each operation previews by default (no writes); apply with the same arguments plus
`--apply --preview FILE --token TOK` (FILE = saved preview JSON response).
Global options precede COMMAND: --root ROOT, --known-conflict FILE (repeatable).
Output is one JSON object on stdout; success exits 0, every error exits 2.
All repository operations share one nonblocking worktree lock. Contention returns
writer-busy (exit 2); an unfinished journal blocks normal reads and writes until
recovery. Locks do not span invocations or coordinate external editors/Git.

"""

from pathlib import Path, PurePosixPath
import sys

try:
    from . import systura_authoring as authoring
    from . import systura_capture as capture_state
    from . import systura_catalog as catalog
    from . import systura_cli as cli
    from . import systura_conflicts as conflicts
    from . import systura_history as history
    from .systura_navigation import rewrite
    from . import systura_publish as publish
except ImportError:
    import systura_authoring as authoring
    import systura_capture as capture_state
    import systura_catalog as catalog
    import systura_cli as cli
    import systura_conflicts as conflicts
    import systura_history as history
    import systura_publish as publish
    from systura_navigation import rewrite

INDEXES = catalog.INDEXES
KINDS = catalog.KINDS


def preparation(files):
    """Shared reindex preparation view (definitions + prior index rows) over FILES."""
    return catalog.prepare_reindex(catalog.Snapshot('working', files))


def index_files(files, definitions):
    """FILES with every type index regenerated from DEFINITIONS (their canonical records)."""
    rows = {name: [] for name in INDEXES}
    for ident, record in sorted(definitions.items()):
        archive = 'archived/' if record.lifecycle == 'retired' else ''
        index = f'{catalog.DECISIONS_ROOT}/{archive}{record.type}-index.tsv'
        rows[index].append('\t'.join((ident, record.model, record.title, record.path)) + '\n')
    result = dict(files)
    for index, values in rows.items():
        if values or index in files:
            result[index] = ''.join(values).encode()
    return result


def parse(files):
    """Strict numbered working catalog over exact bytes (shared S1 grammar)."""
    return catalog.parse_catalog(catalog.Snapshot('working', files))


def validate_output(files):
    """(FILES with the relationship index projected, their strict catalog).

    The relationship TSV is a projection of the parsed catalog and is not an input
    to it, so the one parse of FILES also describes the returned bytes."""
    proposed = parse(files)
    result = dict(files)
    result[catalog.RELATIONSHIP_INDEX] = proposed.tsv()
    return result, proposed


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


def propose(files, prior, operation, ident=None, title=None, path=None, revision=None):
    """-> (proposed bytes, proposed catalog). FILES are already validated as a strict
    working catalog unless OPERATION is reindex; PRIOR is their preparation view;
    REVISION is the retire/restore lifecycle allocation (None otherwise)."""
    before, old_rows = prior.definitions, prior.rows
    if operation != 'reindex':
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
            if location is None or location[:2] != (record.model, record.type):
                raise ValueError('destination must preserve ID/model/type and canonical path')
            if operation == 'change' and location[2] != (record.lifecycle == 'retired'):
                raise ValueError('use retire/restore for lifecycle transitions')
            if path != record.path and path in files:
                raise ValueError('destination already exists')
        modified = dict(files)
        body = files[record.path].decode()
        if title is not None:
            body = body.replace(f'# {ident} {record.title}', f'# {ident} {title}', 1)
        if revision is not None:
            body = authoring.set_marker(body, revision)
        del modified[record.path]
        modified[path or record.path] = body.encode()
    else:
        modified = dict(files)
    current = catalog.reindex_definitions(catalog.Snapshot('working', modified))
    moves, titles = {}, {}
    for key, (_, _, old_title, old_path, _) in old_rows.items():
        new = current[key]
        if old_path != new.path:
            moves[old_path] = new.path
        if old_title != new.title:
            titles[old_path] = (key, new.title)
    # Paths for reindex have already moved on disk; old index paths supply origin.
    origins = {new: old for old, new in moves.items()}
    for name, content in list(modified.items()):
        if name.endswith('.md'):
            modified[name] = rewrite(content.decode(), origins.get(name, name), name, moves, titles).encode()
    return validate_output(index_files(modified, current))


def recover(root):
    return publish.recover(Path(root).resolve())


OPERATION_SCOPE = {'change': 'change', 'retire': 'retire', 'restore': 'restore',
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
    args = parser.parse_args(argv)
    if args.operation == 'recover':
        if not args.apply:
            raise cli.Usage('recovery requires recover --apply')
        return args
    if args.operation in ('change', 'reindex') and not args.non_material:
        raise cli.Usage(f'{args.operation} requires --non-material')
    if args.operation == 'change' and args.title is None and args.path is None:
        raise cli.Usage('change requires --title and/or --path')
    if not (args.apply and args.preview and args.token) and (args.apply or args.preview or args.token):
        raise cli.Usage(f'{args.operation} --apply requires --preview FILE and --token TOK')
    return args


def operation_arguments(args):
    """Validated arguments in request form (plan/publication.md)."""
    result = {'id': args.id} if args.operation != 'reindex' else {}
    for key in ('title', 'path'):
        if getattr(args, key, None) is not None:
            result[key] = getattr(args, key)
    if args.operation in ('change', 'reindex'):
        result['non-material'] = True
    return result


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
            if prior[:2] != (record.model, record.type):
                raise catalog.CatalogError('invalid-catalog', f'{ident}: model/type changes require '
                                           'explicit semantic migration', **where)
        if row is not None and row[4] != record.lifecycle:
            raise catalog.CatalogError('invalid-catalog', f'{ident}: lifecycle differs from its index row; '
                                       'use retire/restore', **where)
        if committed is None:
            if retained.known(ident):
                raise catalog.CatalogError('invalid-catalog', f'{ident}: retained ID is not a new addition',
                                           **where)
            if record.revision != 1:
                raise catalog.CatalogError('invalid-catalog', f'{ident}: new definition must start at '
                                           'Revision: 1', **where)


def block_conflicts(name, ident, prior, proposed, changed, known):
    """Lifecycle allocation blocks ANY reported revision for ID; change/reindex block
    the current identity of every definition whose file or index row is rewritten."""
    if name in ('retire', 'restore'):
        blocked = known.revisions(ident)
        if blocked:
            raise conflicts.error(ident, blocked[0], input_state='working')
        return
    rewritten = set(changed)
    rows = {key: catalog.row_key(record) for key, record in proposed.records.items()}
    for key, record in sorted(prior.definitions.items()):
        touched = record.path in rewritten or prior.rows.get(key) != rows.get(key)
        if touched and known.blocked(key, record.revision):
            raise conflicts.error(key, record.revision, input_state='working', location=record.path)


def proposal(root, head, operation):
    """Fresh capture -> named publish.Proposal for a maintenance operation.

    Pending is pre-write preview context (results.md): the captured working catalog, or for reindex the pre-repair preparation view. Diagnostics are the proposed
    working catalog's (like authoring previews). Each byte set is parsed once: the
    working catalog by `first_capture` (non-reindex), its preparation view here, and the
    proposed bytes by `propose`."""
    name, arguments, paths = operation['name'], operation['arguments'], operation['conflicts']
    known = conflicts.load(paths)
    navigation = catalog.markdown_paths(root)
    initial, working, catalogs = capture_state.first_capture(root, head, known.entries, navigation=navigation,
                                                    parse_working=name != 'reindex')
    files = working.files
    prepared = preparation(files)
    revision, allocations = None, []
    if name == 'reindex':
        reindex_admission(catalogs['head'], prepared, history.load(root, head, refs=initial["refs"]))
        preview_pending = catalog.reindex_pending(catalogs['head'], catalogs['index'], prepared)
    else:
        preview_pending = capture_state.pending(catalogs)
    if name in ('retire', 'restore'):
        retained = history.load(root, head, refs=initial["refs"])
        ident = arguments['id']
        revision = lifecycle_revision(ident, catalogs, retained.revisions(ident))
        allocations = [authoring.allocation(ident, retained, catalogs)]
    after, proposed_catalog = propose(files, prepared, name, arguments.get('id'), arguments.get('title'),
                                      arguments.get('path'), revision)
    changed = sorted(n for n in files.keys() | after.keys() if files.get(n) != after.get(n))
    block_conflicts(name, arguments.get('id'), prepared, proposed_catalog, changed, known)
    before = {n: files.get(n) for n in changed}
    proposed = {n: after.get(n) for n in changed}
    request = publish.bound_request(root, head, operation, initial, before, proposed, writes=changed,
                                    navigation=navigation, allocations=allocations,
                                    conflicts=known.entries)
    return publish.Proposal(request=request, before=before, after=proposed,
                            pending=preview_pending, diagnostics=proposed_catalog.diagnostics)


def run(args, context):
    """Execute parsed arguments under the shared CLI operation lock."""
    root, head = context["root"], context["head"]
    context.update(root=root, head=head, state='working')
    try:
        if args.operation == 'recover':
            context['state'] = 'recovery'
            conflicts.load(cli.known_conflicts(args) or ())  # validated; recovery only restores bytes
            result = cli.envelope(root, head, 'recovery', 'recovery', 'recovery')
            result.update(recovered=recover(root), journal=publish.journal_location(root))
            return result
        paths = cli.known_conflicts(args)
        operation = {'name': args.operation, 'arguments': operation_arguments(args), 'conflicts': paths}
        scope = OPERATION_SCOPE[args.operation]
        if args.apply:
            def fresh(paths):
                return proposal(root, head, {**operation, 'conflicts': paths}).publication_inputs()

            req, before, after = publish.apply(root, args.preview, args.token, operation, fresh)
            _, selected, pending = capture_state.current_state(root, head)
            result = cli.envelope(root, head, 'working', scope, 'write', pending,
                                  selected['working'].diagnostics)
            result.update(publish.presentation(req, before, after, True))
        else:
            publish.refuse_journal(root)
            operation['conflicts'] = paths or []
            proposed = proposal(root, head, operation)
            result = cli.envelope(root, head, 'working', scope, 'preview',
                                  proposed.pending, proposed.diagnostics)
            result.update(publish.presentation(*proposed.publication_inputs(), False))
        return result
    except catalog.CatalogError:
        raise
    except ValueError as problem:
        raise catalog.CatalogError('invalid-maintenance', str(problem)) from None


def main(argv=None):
    return cli.main(arguments, run, __doc__, argv)


if __name__ == '__main__':
    sys.exit(main())
