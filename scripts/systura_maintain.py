#!/usr/bin/env python3
"""Preview-first Systura navigation/index maintenance with recoverable apply."""

import argparse
import difflib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

try:
    from . import systura_catalog as catalog
    from . import systura_history as history
    from .systura_navigation import rewrite
    from . import systura_publish as publish
except ImportError:
    import systura_catalog as catalog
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
            raise ValueError(f'unsafe symlink/path: {name}')
        if path.is_file():
            result[name] = path.read_bytes()
    return result


def definitions(files):
    records = {}
    for path, content in sorted(files.items()):
        parts = PurePosixPath(path).parts
        valid = (len(parts) == 4 and parts[0] == 'systura' and parts[2] in KINDS
                 or len(parts) == 5 and parts[0] == 'systura' and parts[2] in KINDS and parts[3] == 'archived')
        if not valid or not path.endswith('.md'):
            continue
        text = content.decode('utf-8')
        first = text.splitlines()[0] if text.splitlines() else ''
        match = re.fullmatch(r'# ([^\s\[\]]+) (.+)', first)
        if not match:
            raise ValueError(f'{path}: expected canonical ID/title heading')
        ident, title = match.groups()
        if ident in records:
            raise ValueError(f'duplicate definition ID {ident}')
        records[ident] = dict(id=ident, entity=parts[1], kind=parts[2], title=title,
                              path=path, status='retired' if len(parts) == 5 else 'active')
    return records


def index_files(files):
    records = definitions(files)
    rows = {name: [] for name in INDEXES}
    for ident, record in sorted(records.items()):
        archive = 'archived/' if record['status'] == 'retired' else ''
        index = f"systura/{archive}{record['kind']}-index.tsv"
        rows[index].append('\t'.join((ident, record['entity'], record['title'], record['path'])) + '\n')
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


def old_index_records(files):
    """Read discovery metadata for repair; never silently invent/reassign IDs."""
    rows = {}
    paths = set()
    for name in INDEXES:
        for line in files.get(name, b'').decode().splitlines():
            fields = line.split('\t')
            if len(fields) != 4 or not all(fields) or fields[0] in rows:
                raise ValueError(f'{name}: malformed or duplicate index row')
            ident, entity, title, path = fields
            parts = PurePosixPath(path).parts
            kind = name.rsplit('/', 1)[1].removesuffix('-index.tsv')
            retired = '/archived/' in name
            expected = ('systura', entity, kind) + (('archived',) if retired else ())
            if (parts[:-1] != expected or str(PurePosixPath(path)) != path
                    or not parts[-1].startswith(ident + '-') or not path.endswith('.md')
                    or '..' in parts or path in paths):
                raise ValueError(f'{name}: invalid or conflicting old path ownership')
            if path in files and not files[path].decode().startswith(f'# {ident} '):
                raise ValueError(f'{name}: old path belongs to a different definition')
            paths.add(path)
            rows[ident] = dict(zip(('id', 'entity', 'title', 'path'), fields))
    return rows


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


def allocate(root, ident):
    """Fresh-capture lifecycle allocation for ROOT's working tree."""
    root, head = catalog.repository(root)
    catalogs = {'head': catalog.parse_catalog(catalog.commit_snapshot(root, head)),
                'index': catalog.parse_catalog(catalog.index_snapshot(root)),
                'working': catalog.parse_catalog(catalog.working_snapshot(root))}
    retained = history.load(root, head)
    return lifecycle_revision(ident, catalogs, {o['revision'] for o in retained.occurrences(ident)})


def set_marker(body, number):
    lines = body.split('\n')
    index = 1
    while not lines[index].strip():
        index += 1
    lines[index] = f'Revision: {number}'
    return '\n'.join(lines)


def plan(files, operation, ident=None, title=None, path=None, revision=None):
    """Pure proposal. REVISION (retire/restore only) is the allocated marker."""
    before = definitions(files)
    old_rows = old_index_records(files)
    if operation != 'reindex':
        parse(files)
        if ident not in before:
            raise ValueError(f'unknown proposition {ident}')
        record = before[ident]
        if operation == 'retire':
            if record['status'] != 'active':
                raise ValueError('already retired')
            path = str(PurePosixPath(record['path']).parent / 'archived' / PurePosixPath(record['path']).name)
        elif operation == 'restore':
            if record['status'] != 'retired':
                raise ValueError('not retired')
            path = str(PurePosixPath(record['path']).parent.parent / PurePosixPath(record['path']).name)
        elif operation != 'change':
            raise ValueError('unknown operation')
        if title is not None and (not title.strip() or any(c in title for c in '\t\n\r[]')):
            raise ValueError('title must be nonempty and safe for relationship labels')
        if path is not None:
            parts = PurePosixPath(path).parts
            if (str(PurePosixPath(path)) != path or '..' in parts or any(c in path for c in ' ()?#\\\t\n')
                    or len(parts) not in (4, 5) or parts[:3] != ('systura', record['entity'], record['kind'])
                    or (len(parts) == 5 and parts[3] != 'archived')
                    or not parts[-1].startswith(ident + '-') or not path.endswith('.md')):
                raise ValueError('destination must preserve ID/entity/type and canonical path')
            if operation == 'change' and ('archived' in parts[3:-1]) != (record['status'] == 'retired'):
                raise ValueError('use retire/restore for lifecycle transitions')
            if path != record['path'] and path in files:
                raise ValueError('destination already exists')
        modified = dict(files)
        body = files[record['path']].decode()
        if title is not None:
            body = body.replace(f"# {ident} {record['title']}", f'# {ident} {title}', 1)
        if revision is not None:
            if operation not in ('retire', 'restore'):
                raise ValueError('only retire/restore allocate a lifecycle revision')
            body = set_marker(body, revision)
        del modified[record['path']]
        modified[path or record['path']] = body.encode()
    else:
        modified = dict(files)
    current = definitions(modified)
    if set(old_rows) - set(current):
        raise ValueError('indexed definitions disappeared; restore or retire them, do not drop IDs')
    moves, titles = {}, {}
    for key, old in old_rows.items():
        new = current[key]
        old_kind = PurePosixPath(old['path']).parts[2] if len(PurePosixPath(old['path']).parts) > 2 else None
        if old['entity'] != new['entity'] or old_kind != new['kind']:
            raise ValueError('entity/type changes require explicit semantic migration')
        if old['path'] != new['path']:
            moves[old['path']] = new['path']
        if old['title'] != new['title']:
            titles[old['path']] = (key, new['title'])
    # Paths for reindex have already moved on disk; old index paths supply origin.
    origins = {new: old for old, new in moves.items()}
    for name, content in list(modified.items()):
        if name.endswith('.md'):
            modified[name] = rewrite(content.decode(), origins.get(name, name), name, moves, titles).encode()
    return validate_output(index_files(modified))


journal_path = publish.journal_path
atomic_write = publish.atomic_write
encode = publish.encode
decode = publish.decode


def apply(root, before, after):
    """Legacy maintenance apply over the shared lock/journal (S5 adopts tokens)."""
    root = Path(root).resolve()

    def recheck():
        changed = [n for n in before.keys() | after.keys() if before.get(n) != after.get(n)]
        if snapshot(root) != before or any((root / n).exists() for n in changed if n not in before):
            raise ValueError('worktree changed since preview computation; retry')

    with publish.writer_lock(root):
        publish.refuse_journal(root)
        return publish.publish(root, before, after, recheck)


def recover(root):
    return publish.recover(Path(root).resolve())


transaction_lock = publish.writer_lock


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--apply', action='store_true')
    commands = parser.add_subparsers(dest='operation', required=True)
    change = commands.add_parser('change')
    change.add_argument('id')
    change.add_argument('--title')
    change.add_argument('--path')
    for operation in ('retire', 'restore'):
        commands.add_parser(operation).add_argument('id')
    commands.add_parser('reindex')
    commands.add_parser('recover')
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        if Path(git(root, 'rev-parse', '--show-toplevel').strip()).resolve() != root:
            raise ValueError('--root must be the repository root')
        if args.operation == 'recover':
            if not args.apply:
                raise ValueError('recovery requires --apply')
            result = {'recovered': recover(root)}
        else:
            if journal_path(root).exists():
                raise ValueError('unfinished maintenance journal; inspect and recover first')
            before = snapshot(root)
            revision = None
            if args.operation in ('retire', 'restore'):
                revision = allocate(root, args.id)
            after = plan(before, args.operation, getattr(args, 'id', None),
                         getattr(args, 'title', None), getattr(args, 'path', None), revision)
            changed = sorted(name for name in before.keys() | after.keys() if before.get(name) != after.get(name))
            if args.apply:
                apply(root, before, after)
            diffs = {name: ''.join(difflib.unified_diff(
                before.get(name, b'').decode().splitlines(keepends=True),
                after.get(name, b'').decode().splitlines(keepends=True),
                fromfile=name, tofile=name)) for name in changed}
            result = {'applied': args.apply, 'changed': changed, 'diffs': diffs}
        print(json.dumps(result, indent=2))
        return 0
    except (ValueError, OSError, KeyError, UnicodeError) as error:
        print(json.dumps({'error': str(error)}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
