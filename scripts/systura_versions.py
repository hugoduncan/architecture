"""Git-backed proposition versions; paths are resolved from committed indexes."""

from pathlib import Path, PurePosixPath
import re
import posixpath
import subprocess

try:
    from . import systura_relationships as relationships
except ImportError:
    import systura_relationships as relationships

KINDS = relationships.KINDS
INDEXES = tuple(f'systura/{archive}{kind}-index.tsv'
                for archive in ('', 'archived/') for kind in KINDS)


def parse_catalog(paths, read):
    """Validate index rows and indexed definitions in one immutable or working state."""
    records = {}
    for index in INDEXES:
        if index not in paths:
            continue
        kind = index.rsplit('/', 1)[1].removesuffix('-index.tsv')
        retired = '/archived/' in index
        for line in read(index).splitlines():
            fields = line.split('\t')
            if len(fields) != 4 or not all(fields):
                raise ValueError(f'{index}: expected four nonempty fields')
            ident, entity, title, path = fields
            if re.fullmatch(r'[^\s\[\]]+', ident) is None or ident in records:
                raise ValueError(f'{index}: invalid or duplicate ID {ident}')
            location = PurePosixPath(path)
            expected = ('systura', entity, kind) + (('archived',) if retired else ())
            if (location.parts[:-1] != expected or str(location) != path
                    or not location.name.startswith(ident + '-') or location.suffix != '.md'
                    or entity in ('.', '..') or any(c in path for c in ' ()?#\t\n')):
                raise ValueError(f'{index}: invalid location for {ident}')
            if path not in paths:
                raise ValueError(f'{ident}: missing historical definition {path}')
            body = read(path)
            if not body.splitlines() or body.splitlines()[0] != f'# {ident} {title}':
                raise ValueError(f'{ident}: definition heading does not match index')
            records[ident] = dict(id=ident, entity=entity, title=title, kind=kind,
                                  path=path, status='retired' if retired else 'active', body=body)
    for path in paths:
        parts = PurePosixPath(path).parts
        definition = (len(parts) == 4 and parts[0] == 'systura' and parts[2] in KINDS
                      or len(parts) == 5 and parts[0] == 'systura' and parts[2] in KINDS
                      and parts[3] == 'archived')
        if definition and path.endswith('.md') and path not in {r['path'] for r in records.values()}:
            raise ValueError(f'unindexed definition: {path}')
    return records


def authored_relations(records):
    """Read validated authored edges, not a possibly stale derived index."""
    edges = set()
    for source, record in records.items():
        for where, relation, target, title, link in relationships.assertions(record['body'], record['path']):
            other = records.get(target)
            # Normalize relative paths without touching the working filesystem.
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(record['path']), link))
            if other is None or title != other['title'] or link.startswith('/') or resolved != other['path']:
                raise ValueError(f'{where}: invalid relationship target {target}')
            if relation == 'addresses' and (record['kind'] != 'decisions' or other['kind'] != 'requirements'):
                raise ValueError(f'{where}: invalid Addresses endpoints')
            if relation == 'affects' and other['kind'] != 'qualities':
                raise ValueError(f'{where}: invalid Affects endpoint')
            edge = (source, relation, target)
            if edge in edges:
                raise ValueError(f'{where}: duplicate relationship')
            edges.add(edge)
    return sorted(edges)


def dependencies(records):
    """Compatibility projection of validated authored dependency pairs."""
    return [(s, t) for s, relation, t in authored_relations(records) if relation == 'depends-on']


class Repository:
    def __init__(self, root):
        self.root = Path(root).resolve()
        if Path(self.git('rev-parse', '--show-toplevel').strip()).resolve() != self.root:
            raise ValueError('--root must be the Git worktree root')
        if self.git('rev-parse', '--is-shallow-repository').strip() == 'true':
            raise ValueError('shallow history cannot establish version provenance')
        self.head = self.git('rev-parse', '--verify', 'HEAD').strip()
        self._catalogs = {}
        self._versions = {}
        self._parents = {}
        self._reachable = None
        grafts = Path(self.git('rev-parse', '--git-path', 'info/grafts').strip())
        if not grafts.is_absolute():
            grafts = self.root / grafts
        if grafts.exists() and grafts.read_text().strip():
            raise ValueError('Git grafts cannot establish original version provenance')

    def git(self, *args):
        result = subprocess.run(['git', '--no-replace-objects', '-C', str(self.root), *args],
                                capture_output=True, text=True, encoding='utf-8')
        if result.returncode:
            raise ValueError(result.stderr.strip() or f'Git command failed: {args[0]}')
        return result.stdout

    def catalog(self, commit):
        if commit not in self._catalogs:
            entries = {}
            for entry in self.git('ls-tree', '-rz', commit, '--', 'systura').split('\0'):
                if entry:
                    metadata, path = entry.split('\t', 1)
                    entries[path] = metadata.split()[0]
            def read(path):
                if entries[path] not in ('100644', '100755'):
                    raise ValueError(f'non-regular indexed file: {path}')
                return self.git('show', f'{commit}:{path}')
            self._catalogs[commit] = parse_catalog(entries, read)
        return self._catalogs[commit]

    def parent(self, commit):
        if commit not in self._parents:
            words = self.git('rev-list', '--parents', '-n', '1', commit).split()
            self._parents[commit] = words[1] if len(words) > 1 else None
        return self._parents[commit]

    def version(self, ident, commit=None):
        """Latest state transition along first-parent history, including moves/status."""
        commit = commit or self.head
        key = (ident, commit)
        if key not in self._versions:
            record = self.catalog(commit).get(ident)
            if record is None:
                raise ValueError(f'{ident}: not indexed at {commit}')
            cursor = commit
            while (parent := self.parent(cursor)) is not None:
                if self.catalog(parent).get(ident) != record:
                    break
                cursor = parent
            self._versions[key] = cursor
        return self._versions[key]

    def resolve(self, reference):
        ident, separator, prefix = reference.rpartition('@')
        if not separator or not ident or re.fullmatch(r'[0-9a-fA-F]+', prefix) is None:
            raise ValueError('expected ID@hexadecimal-commit-prefix')
        prefix = prefix.lower()
        if len(prefix) < 4:
            objects = self.git('cat-file', '--batch-all-objects', '--batch-check=%(objectname)').splitlines()
            matches = [obj for obj in objects if obj.startswith(prefix)]
        else:
            matches = self.git('rev-parse', '--disambiguate=' + prefix).splitlines()
        if len(matches) != 1:
            raise ValueError('missing or ambiguous commit prefix')
        commit = matches[0]
        if self.git('cat-file', '-t', commit).strip() != 'commit':
            raise ValueError('version object must itself be a commit')
        if self._reachable is None:
            self._reachable = set(self.git('rev-list', '--all').splitlines())
            self._reachable.update(self.git('rev-list', self.head).splitlines())
        if commit not in self._reachable:
            raise ValueError('version commit is not reachable from retained refs or HEAD')
        records = self.catalog(commit)
        dependencies(records)
        record = records.get(ident)
        if record is None:
            raise ValueError(f'{ident}: missing historical index entry')
        if self.version(ident, commit) != commit:
            raise ValueError('commit does not change this proposition; use its version commit')
        return dict(record, commit=commit, reference=self.compact(ident, commit))

    def compact(self, ident, commit):
        return ident + '@' + self.git('rev-parse', '--short', commit).strip()

    def working(self):
        paths = [str(p.relative_to(self.root)) for p in (self.root / 'systura').rglob('*') if p.is_file()]
        def read(path):
            target = self.root / path
            if target.is_symlink() or not target.resolve().is_relative_to(self.root):
                raise ValueError(f'non-regular working file: {path}')
            return target.read_text(encoding='utf-8')
        return parse_catalog(paths, read)

    def staged(self):
        entries = {}
        for entry in self.git('ls-files', '--stage', '-z', '--', 'systura').split('\0'):
            if entry:
                metadata, path = entry.split('\t', 1)
                mode, blob, stage = metadata.split()
                if stage != '0':
                    raise ValueError('unmerged Systura index entries')
                entries[path] = (mode, blob)
        def read(path):
            mode, blob = entries[path]
            if mode not in ('100644', '100755'):
                raise ValueError(f'non-regular staged file: {path}')
            return self.git('cat-file', 'blob', blob)
        return parse_catalog(entries, read)

    def states(self):
        committed, working, staged = self.catalog(self.head), self.working(), self.staged()
        pending = sorted(ident for ident in committed.keys() | working.keys() | staged.keys()
                         if working.get(ident) != committed.get(ident)
                         or staged.get(ident) != committed.get(ident))
        return committed, working, pending

    def current(self, ident):
        committed, working, pending = self.states()
        staged = self.staged()
        if ident not in committed and ident not in working and ident not in staged:
            raise ValueError(f'unknown proposition {ident}')
        record = working.get(ident) or committed.get(ident) or staged[ident]
        commit = self.version(ident) if ident in committed else None
        return dict(record, commit=commit, reference=self.compact(ident, commit) if commit else None,
                    pending=ident in pending)
