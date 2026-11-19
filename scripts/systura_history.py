"""Retained numbered-revision history over the captured commit DAG (Python 3.10+, D26).

Roots are every ref except `refs/replace/*` plus HEAD; every parent reachable from
those object IDs is retained. Replacement objects are never interpreted. Each
commit's catalog is classified (absent, empty, unnumbered, numbered) and catalog
lineage carries adoption parents-before-child (plan/history.md). Only numbered
commits contribute occurrences. Nothing here writes.
"""

from dataclasses import dataclass
from functools import cached_property
import re

try:
    from . import systura_catalog as catalog
except ImportError:
    import systura_catalog as catalog

CatalogError = catalog.CatalogError
FULL_SHA = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")


def unavailable(message, **detail):
    return CatalogError("history-unavailable", message, input_state="retained", **detail)


def git(root, *args, data=None):
    try:
        return catalog.git(root, "--no-replace-objects", *args, data=data)
    except CatalogError as error:
        raise unavailable(str(error)) from None


# ---------------------------------------------------------------- capture

def history_configuration(root):
    """Shallow/graft state; either makes original provenance unavailable."""
    try:
        observed = catalog.observe_history(root)
    except CatalogError as error:
        raise unavailable(str(error)) from None
    if observed["shallow"]:
        raise unavailable("shallow repository cannot establish retained provenance", reason="shallow")
    if observed["grafts"] is not None and observed["grafts"].strip():
        raise unavailable("Git grafts cannot establish original provenance", reason="grafts")


def retained_roots(root, head):
    """Capture raw refs and resolve their immutable object IDs to commit roots."""
    return captured_roots(root, head, catalog.observe_refs(root))


def captured_roots(root, head, refs):
    """Peel immutable captured object IDs, not mutable ref names."""
    roots = {("HEAD", head)}
    for ref in refs:
        # Peel tags to their actual object before testing its type. A failed
        # commit-only peel cannot distinguish a valid blob/tree from lost history.
        oid = git(root, "rev-parse", "--verify", ref["oid"] + "^{}").decode().strip()
        kind = git(root, "cat-file", "-t", oid).decode().strip()
        if kind == "commit":
            roots.add((ref["name"], oid))
        elif kind not in {"blob", "tree"}:
            raise unavailable(f"{ref['name']}: unsupported retained object type {kind}")
    return tuple(sorted(roots))


def topological(root, roots):
    """[(commit, parents)] parents-before-child over everything reachable from roots."""
    commits = sorted({oid for _, oid in roots})
    output = git(root, "rev-list", "--topo-order", "--reverse", "--parents", "--stdin",
                 data="".join(c + "\n" for c in commits).encode()).decode()
    return [(words[0], tuple(words[1:])) for words in (line.split() for line in output.splitlines())]


def systura_trees(root, commits):
    """commit -> OID of its `systura` subtree, or None when absent."""
    if not commits:
        return {}
    output = git(root, "cat-file", "--batch-check=%(objectname) %(objecttype)",
                 data="".join(f"{c}:systura\n" for c in commits).encode()).decode()
    trees = {}
    for commit, line in zip(commits, output.splitlines()):
        words = line.split()
        if len(words) == 2 and words[1] == "tree":
            trees[commit] = words[0]
        else:
            # Batch lookup conflates an absent path with an unavailable object.
            # Read the parent tree to establish absence, never infer it from a
            # failed object lookup (including independent adoption roots).
            entry = git(root, "ls-tree", "-z", commit, "--", "systura")
            if entry:
                mode = entry.split(b" ", 1)[0].decode()
                try:
                    catalog.validate_directory_entry("systura", mode, "retained")
                except CatalogError as error:
                    raise retained_error(error, commit) from None
                raise unavailable(f"{commit}: unreadable retained systura tree", commit=commit)
            trees[commit] = None
    return trees


def tree_snapshot(root, tree, commit):
    entries = []
    for item in git(root, "ls-tree", "-r", "-t", "-z", "--full-tree", tree).split(b"\0"):
        if item:
            meta, path = item.decode("utf-8").split("\t", 1)
            mode, _, oid = meta.split()
            entries.append(("systura/" + path, mode, oid))
    try:
        files, symlinks = catalog.read_blobs(root, entries)
    except CatalogError as error:
        if error.code == "invalid-catalog":
            raise
        raise unavailable(f"{commit}: unreadable retained objects: {error}", commit=commit) from None
    except (ValueError, IndexError) as error:
        raise unavailable(f"{commit}: unreadable retained objects: {error}", commit=commit) from None
    return catalog.Snapshot("retained", files, symlinks, commit)


# ---------------------------------------------------------------- classification

@dataclass(frozen=True)
class Classified:
    kind: str            # absent | empty | unnumbered | numbered
    records: dict
    edges: tuple = ()


def classify(snapshot):
    """Classify one retained catalog; malformed or partial numbering raises."""
    catalog.reject_model_symlinks(snapshot)
    catalog.layout_root(snapshot)
    present = any(index in snapshot.files for index in catalog.ALL_INDEXES)
    if not present and not any(catalog.definition_location(p) for p in snapshot.files):
        return Classified("absent", {})
    records = catalog.load_records(snapshot, require_markers=False)
    numbered = [r for r in records.values() if r.revision is not None]
    if not records:
        return Classified("empty", records)
    if not numbered:
        return Classified("unnumbered", records)
    if len(numbered) != len(records):
        missing = min((r for r in records.values() if r.revision is None), key=lambda r: r.id)
        raise CatalogError("invalid-catalog", f"{missing.path}: partial revision adoption; "
                           f"{missing.id} has no marker", id=missing.id, location=missing.path)
    return Classified("numbered", records, catalog.load_edges(records))


@dataclass
class History:
    """Classified retained DAG: per-commit catalogs plus lineage state."""

    order: list                # [(commit, parents)]
    catalogs: dict             # commit -> Classified

    def occurrences(self, ident, content=False):
        groups = {}
        for commit, _ in self.order:
            classified = self.catalogs[commit]
            record = classified.records.get(ident) if classified.kind == "numbered" else None
            if record is None:
                continue
            outgoing = tuple(e.as_json() for e in classified.edges if e.source == ident)
            key = (record.key(), tuple(tuple(sorted(e.items())) for e in outgoing))
            group = groups.setdefault(key, {"record": record, "outgoing": outgoing, "commits": []})
            group["commits"].append(commit)
        result = []
        for group in groups.values():
            record = group["record"]
            item = {"id": ident, "revision": record.revision, "commits": sorted(group["commits"]),
                    "metadata": {"model": record.model, "type": record.type, "title": record.title,
                                 "lifecycle": record.lifecycle, "location": record.path},
                    "outgoing": list(group["outgoing"]), "exact_available": True}
            if content:
                item["content"] = record.body.decode("utf-8")
            result.append(item)
        return sorted(result, key=lambda o: (o["revision"], o["metadata"]["location"], o["commits"][0]))

    def pre_numbering_commits(self, ident):
        return sorted(c for c, _ in self.order
                      if self.catalogs[c].kind == "unnumbered" and ident in self.catalogs[c].records)

    @cached_property
    def _revisions(self):
        """ID -> frozenset of every retained numbered revision (one pass per distinct tree)."""
        result = {}
        for classified in {id(c): c for c in self.catalogs.values()}.values():
            if classified.kind == "numbered":
                for ident, record in classified.records.items():
                    result.setdefault(ident, set()).add(record.revision)
        return {ident: frozenset(numbers) for ident, numbers in result.items()}

    @cached_property
    def _known(self):
        return frozenset().union(*(c.records for c in {id(c): c for c in self.catalogs.values()}.values()))

    def revisions(self, ident):
        """Retained numbered revisions of IDENT (allocation/pin validity); memoized."""
        return self._revisions.get(ident, frozenset())

    def known(self, ident):
        return ident in self._known


def load(root, head, refs=None):
    """Capture roots, validate history configuration, classify every retained commit."""
    history_configuration(root)
    roots = retained_roots(root, head) if refs is None else captured_roots(root, head, refs)
    order = topological(root, roots)
    trees = systura_trees(root, [c for c, _ in order])
    by_tree, catalogs, numbered_ancestor = {}, {}, {}
    for commit, parents in order:
        tree = trees[commit]
        if tree not in by_tree:
            try:
                by_tree[tree] = classify(tree_snapshot(root, tree, commit)) if tree else Classified("absent", {})
            except CatalogError as error:
                if error.code == "history-unavailable":
                    raise
                raise retained_error(error, commit) from None
        classified = by_tree[tree]
        inherited = any(numbered_ancestor.get(p, False) for p in parents)
        if inherited and classified.kind == "absent":
            raise CatalogError("invalid-catalog", f"{commit}: Systura model disappeared after numbering adoption",
                               input_state="retained", commit=commit)
        if inherited and classified.kind == "unnumbered":
            ident = min(classified.records)
            raise CatalogError("invalid-catalog",
                               f"{commit}: unnumbered catalog after numbering adoption ({ident})",
                               input_state="retained", commit=commit, id=ident,
                               location=classified.records[ident].path)
        numbered_ancestor[commit] = inherited or classified.kind == "numbered"
        catalogs[commit] = classified
    return History(order, catalogs)


def retained_error(error, commit):
    detail = {**error.detail, "input_state": "retained", "commit": commit}
    return CatalogError(error.code, f"{commit}: {error}", **detail)


# ---------------------------------------------------------------- operations

def parse_reference(reference):
    """`ID@N` split at the final @; N positive decimal without leading zeroes."""
    ident, separator, number = reference.rpartition("@")
    if not separator or not ident or catalog.POSITIVE.fullmatch(number) is None:
        raise CatalogError("usage", f"{reference!r}: expected ID@N with positive decimal N")
    try:
        return ident, catalog.parse_revision(number)
    except ValueError as error:
        raise CatalogError("usage", str(error), id=ident) from None


def resolve(history, ident, revision, commit=None, content=False, current_ids=()):
    if commit is not None:
        if FULL_SHA.fullmatch(commit) is None:
            raise CatalogError("usage", f"{commit!r}: --commit requires a full lowercase object ID")
        if commit not in history.catalogs:
            raise unavailable(f"{commit}: not a retained commit", reason="not-retained", commit=commit)
    if not history.known(ident) and ident not in current_ids:
        raise CatalogError("unknown-id", f"{ident}: unknown ID", id=ident)
    found = [o for o in history.occurrences(ident, content) if o["revision"] == revision]
    if commit is not None:
        found = [o | {"commits": [commit]} for o in found if commit in o["commits"]]
        if not found:
            raise CatalogError("exact-mismatch", f"{commit}: does not contain {ident}@{revision}",
                               id=ident, commit=commit, input_state="retained")
    if not found:
        raise CatalogError("revision-unavailable", f"{ident}@{revision}: no retained numbered state",
                           id=ident, input_state="retained")
    return found


def history_of(history, ident, content=False, current_ids=()):
    if not history.known(ident) and ident not in current_ids:
        raise CatalogError("unknown-id", f"{ident}: unknown ID", id=ident)
    return history.occurrences(ident, content), history.pre_numbering_commits(ident)
