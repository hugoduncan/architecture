#!/usr/bin/env python3
"""Preview-first Systura navigation/index maintenance with recoverable apply."""

import argparse
import base64
from contextlib import contextmanager
import fcntl
import difflib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile

try:
    from . import systura_relationships as relationships
    from .systura_versions import parse_catalog, dependencies, INDEXES, KINDS
    from .systura_navigation import rewrite
except ImportError:
    import systura_relationships as relationships
    from systura_versions import parse_catalog, dependencies, INDEXES, KINDS
    from systura_navigation import rewrite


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
    parse_catalog(result, lambda path: result[path].decode())
    return result


def validate_output(files):
    records = parse_catalog(files, lambda path: files[path].decode())
    dependencies(records)
    edges = []
    for ident, record in records.items():
        for _, relation, target, _, _ in relationships.assertions(record['body'], record['path']):
            edges.append((ident, relation, target))
    result = dict(files)
    result['systura/relationships-index.tsv'] = ''.join('\t'.join(edge) + '\n' for edge in sorted(edges)).encode()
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


def plan(files, operation, ident=None, title=None, path=None):
    before = definitions(files)
    old_rows = old_index_records(files)
    if operation != 'reindex':
        parse_catalog(files, lambda name: files[name].decode())
        dependencies(parse_catalog(files, lambda name: files[name].decode()))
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


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = path.stat().st_mode & 0o777 if path.exists() else 0o644
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        if temporary:
            temporary.unlink(missing_ok=True)


def journal_path(root):
    value = Path(git(root, 'rev-parse', '--git-path', 'systura-maintenance.json').strip())
    return value if value.is_absolute() else root / value


def encode(data):
    return None if data is None else base64.b64encode(data).decode()


def decode(data):
    return None if data is None else base64.b64decode(data, validate=True)


def _apply(root, before, after):
    root = Path(root).resolve()
    journal = journal_path(root)
    changed = sorted(name for name in before.keys() | after.keys() if before.get(name) != after.get(name))
    payload = {name: {'before': encode(before.get(name)), 'after': encode(after.get(name))} for name in changed}
    # Exclusive journal creation is the cooperating-writer lock and recovery record.
    with journal.open('x', encoding='utf-8') as stream:
        json.dump(payload, stream, sort_keys=True)
        stream.flush()
        os.fsync(stream.fileno())
    if snapshot(root) != before or any((root / name).exists() for name in changed if name not in before):
        journal.unlink()
        raise ValueError('worktree changed since preview computation; retry')
    for name in changed:
        destination = root / name
        if destination.is_symlink() or not destination.resolve().is_relative_to(root):
            raise ValueError('unsafe path appeared during apply; journal retained')
        data = after.get(name)
        if data is None:
            destination.unlink(missing_ok=True)
        else:
            atomic_write(destination, data)
    journal.unlink()
    return changed


def _recover(root):
    root = Path(root).resolve()
    journal = journal_path(root)
    payload = json.loads(journal.read_text())
    for name, states in payload.items():
        path = root / name
        if (PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts
                or '.git' in PurePosixPath(name).parts
                or not (name.endswith('.md') or name in INDEXES or name == 'systura/relationships-index.tsv')
                or path.is_symlink() or not path.resolve().is_relative_to(root)):
            raise ValueError('unsafe journal path')
        actual = path.read_bytes() if path.exists() else None
        if actual not in (decode(states['before']), decode(states['after'])):
            raise ValueError(f'{name}: later edits prevent automatic rollback')
    for name, states in payload.items():
        data = decode(states['before'])
        if data is None:
            (root / name).unlink(missing_ok=True)
        else:
            atomic_write(root / name, data)
    journal.unlink()
    return sorted(payload)


@contextmanager
def transaction_lock(root):
    """OS lock serializes apply/recover; released on process exit, unlike journal."""
    lock = journal_path(root).with_suffix('.lock')
    with lock.open('a') as stream:
        try:
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('maintenance writer/recovery is still active') from None
        try:
            yield
        finally:
            fcntl.flock(stream.fileno(), fcntl.LOCK_UN)


def apply(root, before, after):
    with transaction_lock(root):
        return _apply(root, before, after)


def recover(root):
    with transaction_lock(root):
        return _recover(root)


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
            after = plan(before, args.operation, getattr(args, 'id', None),
                         getattr(args, 'title', None), getattr(args, 'path', None))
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
