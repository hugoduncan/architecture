"""Shared Systura numbered catalog and typed-edge model (Python 3.10+, D25).

Parsing is pure: it consumes an explicit byte snapshot and never reads the
filesystem, writes, or makes semantic judgments. Adapters below capture
working, staged (index) and commit snapshots as exact bytes.
"""

from dataclasses import dataclass, field
import os
from pathlib import Path
import posixpath
import re
import stat
import subprocess


KINDS = ("requirements", "qualities", "decisions")
DECISIONS_ROOT = "systura/decisions"
LEGACY_ROOT = "systura"


def indexes_at(root):
    return tuple(f"{root}/{archive}{kind}-index.tsv"
                 for archive in ("", "archived/") for kind in KINDS)


INDEXES = indexes_at(DECISIONS_ROOT)
ALL_INDEXES = INDEXES + indexes_at(LEGACY_ROOT)
RELATIONSHIP_INDEX = f"{DECISIONS_ROOT}/relationships-index.tsv"
RELATIONSHIP_INDEXES = (RELATIONSHIP_INDEX, f"{LEGACY_ROOT}/relationships-index.tsv")
LABELS = {
    "Addresses": "addresses",
    "Affects": "affects",
    "Depends on": "depends-on",
    "Refines": "refines",
    "Related to": "related-to",
    "Replaces": "replaces",
}
REVIEWABLE = frozenset({"addresses", "depends-on"})
ASSERTION = re.compile(r"- ([A-Za-z ]+): \[([^\s\[\]]+) — ([^\[\]\t]+)\]\(([^\s()?#]+)\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
MARKER = re.compile(r"Revision: ([1-9][0-9]*)")
MARKER_LIKE = re.compile(r"^\s*revision\s*:", re.IGNORECASE)
POSITIVE = re.compile(r"[1-9][0-9]*")
# Keep decimal parsing and JSON output below Python's minimum configurable limit.
MAX_REVISION_DIGITS = 100
MAX_REVISION = 10 ** MAX_REVISION_DIGITS - 1
ID = re.compile(r"[^\s\[\]]+")
UNSAFE_PATH = set(" ()?#\t\n\\")


class CatalogError(ValueError):
    """Structural failure; carries diagnostic fields from the result schema."""

    def __init__(self, code, message, **detail):
        super().__init__(message)
        self.code = code
        self.detail = detail

    def diagnostic(self):
        return diagnostic(self.code, "error", str(self), **self.detail)


def parse_revision(value):
    """Parse the supported canonical decimal range without interpreter-dependent limits."""
    if len(value) > MAX_REVISION_DIGITS or POSITIVE.fullmatch(value) is None:
        raise ValueError(f"expected a positive decimal revision of at most {MAX_REVISION_DIGITS} digits without leading zeroes")
    return int(value)


def diagnostic(code, severity, message, **fields):
    keys = ("id", "source", "kind", "target", "location", "line", "commit")
    return {"code": code, "severity": severity, "message": message,
            **{key: fields.get(key) for key in keys}}


@dataclass(frozen=True)
class Snapshot:
    """Root-relative POSIX path -> exact bytes, plus paths observed as symlinks."""

    state: str
    files: dict
    symlinks: frozenset = frozenset()
    commit: str | None = None
    # Working only: lstat/listing observations for capture rechecks (not identity).
    inventory: tuple = field(default=(), compare=False)


@dataclass(frozen=True)
class Record:
    id: str
    model: str
    type: str
    title: str
    revision: int | None
    lifecycle: str
    path: str
    body: bytes = field(repr=False)

    def key(self):
        """Exact definition and indexed metadata used for pending comparison."""
        return (self.model, self.type, self.title, self.revision,
                self.lifecycle, self.path, self.body)


@dataclass(frozen=True)
class Edge:
    source: str
    kind: str
    target: str
    pin: int | None
    path: str
    line: int
    title: str
    link: str

    @property
    def reviewable(self):
        return self.kind in REVIEWABLE

    def as_json(self):
        """Typed-edge result object (systura/decisions/systura-cli/result-contract.md)."""
        return {"source": self.source, "target": self.target, "kind": self.kind,
                "pin": self.pin, "reviewable": self.reviewable}


@dataclass(frozen=True)
class Catalog:
    state: str
    records: dict
    edges: tuple
    diagnostics: tuple

    def tsv(self):
        """Sorted logical three-column projection; pins are never stored."""
        rows = sorted({(e.source, e.kind, e.target) for e in self.edges})
        return "".join("\t".join(row) + "\n" for row in rows).encode("utf-8")


# ---------------------------------------------------------------- parsing

def definition_location(path, root=None):
    """Return (model, type, archived) for a Decisions definition in either layout.

    ROOT restricts admission to one captured layout. Legacy entities paths need
    explicit legacy index ownership; general discovery excludes that branch.
    """
    roots = (root,) if root else (DECISIONS_ROOT, LEGACY_ROOT)
    for base in roots:
        if not path.startswith(base + "/"):
            continue
        parts = path[len(base) + 1:].split("/")
        if base == LEGACY_ROOT and parts[0] == "entities" and root != LEGACY_ROOT:
            continue
        if (len(parts) in (3, 4) and parts[1] in KINDS
                and parts[-1].endswith(".md")
                and (len(parts) == 3 or parts[2] == "archived")):
            return parts[0], parts[1], len(parts) == 4
    return None


def canonical_path(path, ident, root=DECISIONS_ROOT):
    """Safe owned definition location; destinations default to the new layout."""
    location = definition_location(path, root)
    if (location is None or location[0] in (".", "..") or UNSAFE_PATH & set(path)
            or not path.rsplit("/", 1)[-1].startswith(ident + "-")
            or posixpath.normpath(path) != path):
        return None
    return location


def layout_root(snapshot):
    """Select one catalog root; indexed roots disambiguate overlapping model guides."""
    paths = snapshot.files.keys() | snapshot.symlinks
    indexed = {root for root in (DECISIONS_ROOT, LEGACY_ROOT)
               if any(p in indexes_at(root) or p == f"{root}/relationships-index.tsv" for p in paths)}
    roots = set(indexed)
    for path in paths:
        if definition_location(path, DECISIONS_ROOT):
            roots.add(DECISIONS_ROOT)
        if (definition_location(path, LEGACY_ROOT)
                and not path.startswith("systura/entities/")
                and not (DECISIONS_ROOT in indexed and path.startswith(DECISIONS_ROOT + "/"))):
            roots.add(LEGACY_ROOT)
    if len(roots) > 1:
        raise CatalogError("invalid-catalog", "mixed old/new Decisions catalog roots",
                           location=DECISIONS_ROOT, input_state=snapshot.state)
    return next(iter(roots), DECISIONS_ROOT)


def definition_paths(snapshot, root):
    """Definitions in the selected layout, including an owned legacy entities model."""
    entities_owned = bool(indexed_legacy_entities(snapshot.files))
    return sorted(p for p in snapshot.files
                  if definition_location(p, root)
                  and (not p.startswith("systura/entities/") or entities_owned))


def indexed_legacy_entities(files):
    """Safe paths explicitly owned by legacy Decisions indexes, not Entities data."""
    owned = set()
    for index in indexes_at(LEGACY_ROOT):
        if index not in files:
            continue
        kind = index.rsplit("/", 1)[1].removesuffix("-index.tsv")
        archived = index.startswith(f"{LEGACY_ROOT}/archived/")
        for line in files[index].decode("utf-8", "replace").splitlines():
            fields = line.split("\t")
            if (len(fields) == 4 and fields[1] == "entities"
                    and canonical_path(fields[3], fields[0], LEGACY_ROOT) == ("entities", kind, archived)):
                owned.add(fields[3])
    return owned


def require_write_layout(snapshot):
    """Historical inputs are readable, but all current writes use Decisions storage."""
    if layout_root(snapshot) != DECISIONS_ROOT:
        raise CatalogError("invalid-catalog", "writes require systura/decisions storage",
                           location=LEGACY_ROOT, input_state=snapshot.state)


def text(snapshot, path):
    try:
        return snapshot.files[path].decode("utf-8")
    except UnicodeDecodeError:
        raise CatalogError("invalid-catalog", f"{path}: not UTF-8", location=path) from None


def line_parts(line):
    """Content and exact terminator of one str.splitlines(keepends=True) line."""
    content = line.splitlines()[0] if line else ""
    return content, line[len(content):]


def replace_line(lines, index, content):
    """Replace only line content; preserve the parser's accepted line boundary."""
    _, ending = line_parts(lines[index])
    lines[index] = content + ending


def revision_marker(lines, path, ident, required=True):
    """Exactly one canonical positive marker directly below the heading."""
    canonical = None
    index = 1
    while index < len(lines) and not lines[index].strip():
        index += 1
    if index > 1 and index < len(lines) and MARKER_LIKE.match(lines[index]):
        match = MARKER.fullmatch(lines[index])
        if not match:
            raise CatalogError("invalid-catalog", f"{path}:{index + 1}: malformed revision marker",
                               id=ident, location=path, line=index + 1)
        canonical = index
    fence = None
    for number, line in enumerate(lines):
        fence, inert = fence_state(fence, line)
        if inert or number == canonical:
            continue
        if MARKER_LIKE.match(line):
            problem = "duplicate" if canonical is not None else "misplaced"
            raise CatalogError("invalid-catalog", f"{path}:{number + 1}: {problem} revision marker",
                               id=ident, location=path, line=number + 1)
    if canonical is None:
        if not required:
            return None
        raise CatalogError("invalid-catalog", f"{path}: missing revision marker below heading",
                           id=ident, location=path, line=2)
    try:
        return parse_revision(lines[canonical].split(":", 1)[1].strip())
    except ValueError as error:
        raise CatalogError("invalid-catalog", f"{path}:{canonical + 1}: {error}",
                           id=ident, location=path, line=canonical + 1) from None


def fence_state(fence, line):
    """Advance fenced-block state; return (new_fence, line_is_inert)."""
    if fence:
        closing = r" {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*"
        return (None if re.fullmatch(closing, line) else fence), True
    match = FENCE.match(line)
    return (match[1], True) if match else (None, False)


def validate_grouping_declarations(lines, path, ident, model):
    """Check optional legacy/preferred fields without changing source bytes."""
    heading = re.compile(r"#{2,6} (Entity|Model)[ \t]*")
    boundary = re.compile(r" {0,3}#{1,6}(?:[ \t]|$)")
    labelled = re.compile(
        r"(?:- )?(?:Entity:|Model:|\*\*(?:Entity|Model):\*\*|"
        r"\*\*(?:Entity|Model)\*\*:)[ \t]*(.*)")

    def check(values, number):
        value = values[0].strip(" \t") if len(values) == 1 else ""
        if value.startswith("`") and value.endswith("`"):
            value = value[1:-1]
        if not value or value == "Unknown" or value != model:
            raise CatalogError(
                "invalid-catalog", f"{path}:{number}: grouping declaration must match {model!r}",
                id=ident, location=path, line=number)

    fence = None
    section = None
    values = []
    for number, line in enumerate(lines, 1):
        fence, inert = fence_state(fence, line)
        is_heading = not inert and boundary.match(line)
        if section is not None:
            if is_heading:
                check(values, section)
                section, values = None, []
            elif line.strip():
                values.append(line)
        if inert or line.startswith((" ", "\t", ">")):
            continue
        if heading.fullmatch(line):
            section, values = number, []
        else:
            match = labelled.fullmatch(line)
            if match:
                check([match[1]], number)
    if section is not None:
        check(values, section)


def section_assertions(lines, path):
    """Yield (line, label, token, title, link) from the single Relationships section."""
    active = seen = False
    fence = None
    for number, line in enumerate(lines, 1):
        opening = fence is None and FENCE.match(line)
        fence, inert = fence_state(fence, line)
        if opening and active:
            raise CatalogError("invalid-catalog",
                               f"{path}:{number}: Relationships permits only assertions and blank lines",
                               location=path, line=number)
        if inert:
            continue
        if line == "## Relationships":
            if seen:
                raise CatalogError("invalid-catalog", f"{path}:{number}: duplicate Relationships section",
                                   location=path, line=number)
            seen = active = True
            continue
        if re.match(r"^#{1,2} ", line):
            active = False
        if not active or not line.strip():
            continue
        match = ASSERTION.fullmatch(line)
        if not match:
            raise CatalogError("invalid-catalog",
                               f"{path}:{number}: malformed relationship; expected "
                               "'- Label: [ID — Title](relative-path)'", location=path, line=number)
        yield (number, *match.groups())


def reject_model_symlinks(snapshot):
    """Reject unsafe model paths before absence or adoption classification."""
    owned_entities = bool(indexed_legacy_entities(snapshot.files))
    for path in sorted(snapshot.symlinks):
        if relevant(path) or (owned_entities and definition_location(path, LEGACY_ROOT)):
            raise CatalogError("invalid-catalog", f"{path}: symlink model path", location=path)


def load_records(snapshot, draft=None, require_markers=True):
    """Validate indexes, locations and headings; `draft` admits one unnumbered ID.

    `require_markers=False` (retained-history classification) admits absent
    markers on every definition; malformed/duplicate/misplaced ones still fail.
    """
    reject_model_symlinks(snapshot)
    root = layout_root(snapshot)
    records, paths = {}, set()
    present = [index for index in indexes_at(root) if index in snapshot.files]
    discovered = definition_paths(snapshot, root)
    if not present and not discovered:
        raise CatalogError("missing-model", "no Systura indexes or definitions")
    for index in present:
        kind = index.rsplit("/", 1)[1].removesuffix("-index.tsv")
        archived = index.startswith(f"{root}/archived/")
        lines = text(snapshot, index).split("\n")
        for number, line in enumerate(lines, 1):
            if line == "" and number == len(lines):
                continue
            where = dict(location=index, line=number)
            fields = line.split("\t")
            if len(fields) != 4 or not all(fields):
                raise CatalogError("invalid-catalog",
                                   f"{index}:{number}: expected four nonempty tab-separated fields", **where)
            ident, model, title, path = fields
            if ID.fullmatch(ident) is None:
                raise CatalogError("invalid-catalog", f"{index}:{number}: invalid ID", **where)
            if ident in records:
                raise CatalogError("invalid-catalog", f"{index}:{number}: duplicate ID {ident}",
                                   id=ident, **where)
            if canonical_path(path, ident, root) != (model, kind, archived):
                raise CatalogError("invalid-catalog",
                                   f"{index}:{number}: definition path does not match model/type/archive",
                                   id=ident, **where)
            if path in snapshot.symlinks:
                raise CatalogError("invalid-catalog", f"{path}: symlink definition", id=ident, location=path)
            if path not in snapshot.files:
                raise CatalogError("invalid-catalog", f"{index}:{number}: missing definition {path}",
                                   id=ident, **where)
            if path in paths:
                raise CatalogError("invalid-catalog", f"{index}:{number}: duplicate definition path",
                                   id=ident, **where)
            paths.add(path)
            body = text(snapshot, path).splitlines()
            if not body or body[0] != f"# {ident} {title}":
                raise CatalogError("invalid-catalog", f"{path}:1: heading does not match ID/title",
                                   id=ident, location=path, line=1)
            numbered = require_markers and not (draft and draft == (ident, path))
            validate_grouping_declarations(body, path, ident, model)
            revision = revision_marker(body, path, ident, required=numbered)
            records[ident] = Record(ident, model, kind, title, revision,
                                    "retired" if archived else "active", path, snapshot.files[path])
    for path in sorted(snapshot.symlinks):
        if definition_location(path):
            raise CatalogError("invalid-catalog", f"{path}: symlink definition", location=path)
    unindexed = [p for p in discovered if p not in paths]
    if unindexed:
        raise CatalogError("invalid-catalog", "unindexed definitions: " + ", ".join(unindexed),
                           location=unindexed[0])
    return records


def resolve_target(token, kind, records):
    """Split a reference at its final @; return (target_id, pin) or raise."""
    if "@" in token:
        logical, suffix = token.rsplit("@", 1)
        if kind in REVIEWABLE and not (token in records and logical not in records):
            try:
                return logical, parse_revision(suffix)
            except ValueError:
                return logical, "malformed"
        if token not in records and logical in records:
            return logical, "unreviewable"
    return token, None


def load_edges(records):
    edges = []
    triples = set()
    for source in sorted(records.values(), key=lambda r: r.id):
        lines = source.body.decode("utf-8").splitlines()
        for number, label, token, title, link in section_assertions(lines, source.path):
            where = dict(id=source.id, source=source.id, location=source.path, line=number)
            here = f"{source.path}:{number}"
            if label not in LABELS:
                raise CatalogError("invalid-catalog", f"{here}: unsupported relationship label {label!r}", **where)
            kind = LABELS[label]
            target_id, pin = resolve_target(token, kind, records)
            where.update(kind=kind, target=target_id)
            if pin == "malformed":
                raise CatalogError("invalid-catalog", f"{here}: malformed pin {token!r}; revision must be positive canonical decimal of at most {MAX_REVISION_DIGITS} digits", **where)
            if pin == "unreviewable":
                raise CatalogError("invalid-catalog", f"{here}: {kind} does not permit a pin", **where)
            target = records.get(target_id)
            if target is None:
                raise CatalogError("invalid-catalog", f"{here}: unknown target ID {target_id}", **where)
            if title != target.title:
                raise CatalogError("invalid-catalog", f"{here}: target title does not match {target_id}", **where)
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source.path), link))
            if link.startswith("/") or resolved != target.path:
                raise CatalogError("invalid-catalog", f"{here}: target path does not match {target_id}", **where)
            if kind == "addresses" and (source.type != "decisions" or target.type != "requirements"):
                raise CatalogError("invalid-catalog", f"{here}: Addresses must link a decision to a requirement", **where)
            if kind == "affects" and target.type != "qualities":
                raise CatalogError("invalid-catalog", f"{here}: Affects must target a quality", **where)
            if kind == "refines":
                if source.type != "requirements" or target.type != "requirements":
                    raise CatalogError("invalid-catalog", f"{here}: Refines must link requirements", **where)
                if source.id == target_id:
                    raise CatalogError("invalid-catalog", f"{here}: Refines self-link", **where)
            triple = (source.id, kind, target_id)
            if triple in triples:
                raise CatalogError("invalid-catalog", f"{here}: duplicate relationship {triple}", **where)
            triples.add(triple)
            edges.append(Edge(source.id, kind, target_id, pin, source.path, number, title, link))
    check_refines_acyclic(edges)
    return tuple(sorted(edges, key=lambda e: (e.source, e.kind, e.target)))


def check_refines_acyclic(edges):
    parents = {}
    for edge in edges:
        if edge.kind == "refines":
            parents.setdefault(edge.source, []).append(edge)
    done = set()
    for root in sorted(parents):
        if root in done:
            continue
        path = [root]
        active = {root: 0}
        stack = [iter(parents[root])]
        while stack:
            edge = next(stack[-1], None)
            if edge is None:
                stack.pop()
                node = path.pop()
                del active[node]
                done.add(node)
                continue
            node = edge.target
            if node in active:
                cycle = path[active[node]:] + [node]
                raise CatalogError("invalid-catalog", "Refines cycle: " + " -> ".join(cycle),
                                   id=edge.source, source=edge.source, kind="refines", target=edge.target,
                                   location=edge.path, line=edge.line)
            if node not in done:
                active[node] = len(path)
                path.append(node)
                stack.append(iter(parents.get(node, ())))


def parse_catalog(snapshot, draft=None):
    """Validate a complete catalog; failures raise CatalogError with input_state."""
    try:
        records = load_records(snapshot, draft)
        edges = load_edges(records)
    except CatalogError as error:
        error.detail.setdefault("input_state", snapshot.state)
        if snapshot.commit:
            error.detail.setdefault("commit", snapshot.commit)
        raise
    diagnostics = tuple(
        diagnostic("incomplete-pin", "incomplete",
                   f"{e.path}:{e.line}: {e.kind} {e.target} has no reviewed pin",
                   id=e.source, source=e.source, kind=e.kind, target=e.target,
                   location=e.path, line=e.line)
        for e in edges if e.reviewable and e.pin is None)
    return Catalog(snapshot.state, records, edges, diagnostics)


def prepare_init(snapshot, ident, path):
    """Bounded new-definition preparation: insert `Revision: 1`, index, validate.

    Returns the complete proposed working snapshot; the caller publishes it.
    """
    require_write_layout(snapshot)
    location = canonical_path(path, ident)
    if location is None or location[2] or path not in snapshot.files:
        raise CatalogError("invalid-catalog", f"{path}: not an active canonical draft", id=ident, location=path)
    lines = text(snapshot, path).splitlines(keepends=True)
    model, kind, _ = location
    if not lines or not lines[0].startswith(f"# {ident} "):
        raise CatalogError("invalid-catalog", f"{path}:1: heading does not match {ident}", id=ident, location=path, line=1)
    heading, ending = line_parts(lines[0])
    title = heading[len(f"# {ident} "):]
    if revision_marker([line_parts(line)[0] for line in lines], path, ident, required=False) is not None:
        raise CatalogError("invalid-catalog", f"{path}: draft already has a revision marker", id=ident, location=path)
    index = f"{DECISIONS_ROOT}/{kind}-index.tsv"
    row = f"{ident}\t{model}\t{title}\t{path}\n"
    rows = text(snapshot, index).splitlines(keepends=True) if index in snapshot.files else []
    if row not in rows:
        if any(r.split("\t", 1)[0] == ident for r in rows):
            raise CatalogError("invalid-catalog", f"{index}: {ident} row does not match draft", id=ident, location=index)
        rows = sorted(rows + [row])
    # Validate the bounded preparation view first, then the complete proposal.
    files = dict(snapshot.files)
    files[index] = "".join(rows).encode("utf-8")
    load_records(Snapshot(snapshot.state, files, snapshot.symlinks), draft=(ident, path))
    ending = ending or "\n"
    body = (heading + ending + ending + "Revision: 1" + ending
            + ("" if len(lines) > 1 and not lines[1].strip() else ending)
            + "".join(lines[1:]))
    files[path] = body.encode("utf-8")
    proposal = Snapshot(snapshot.state, files, snapshot.symlinks)
    parse_catalog(proposal)
    return proposal


@dataclass(frozen=True)
class Preparation:
    """Reindex-only working view (plan/reindex.md); NOT a validated indexed catalog.

    `definitions`: ID -> Record parsed from canonical definitions alone.
    `rows`: ID -> prior working index row as (model, type, title, path, lifecycle).
    """

    definitions: dict
    rows: dict


def row_key(record):
    return (record.model, record.type, record.title, record.path, record.lifecycle)


def prepare_reindex(snapshot):
    """Parse working definitions and prior index rows independently of equality."""
    try:
        require_write_layout(snapshot)
        return Preparation(reindex_definitions(snapshot), reindex_rows(snapshot))
    except CatalogError as error:
        error.detail.setdefault("input_state", snapshot.state)
        raise


def reindex_definitions(snapshot):
    require_write_layout(snapshot)
    for path in sorted(snapshot.symlinks):
        if definition_location(path):
            raise CatalogError("invalid-catalog", f"{path}: symlink definition", location=path)
    records = {}
    for path in definition_paths(snapshot, DECISIONS_ROOT):
        model, kind, archived = definition_location(path)
        lines = text(snapshot, path).splitlines()
        match = re.fullmatch(r"# ([^\s\[\]]+) (.+)", lines[0]) if lines else None
        if match is None or canonical_path(path, match.group(1)) is None:
            raise CatalogError("invalid-catalog", f"{path}:1: expected canonical ID/title heading and location",
                               location=path, line=1)
        ident, title = match.groups()
        if ident in records:
            raise CatalogError("invalid-catalog", f"duplicate definition ID {ident}", id=ident, location=path)
        validate_grouping_declarations(lines, path, ident, model)
        revision = revision_marker(lines, path, ident)
        records[ident] = Record(ident, model, kind, title, revision,
                                "retired" if archived else "active", path, snapshot.files[path])
    return records


def reindex_rows(snapshot):
    root = layout_root(snapshot)
    rows, paths = {}, set()
    for index in INDEXES:
        if index not in snapshot.files:
            continue
        kind = index.rsplit("/", 1)[1].removesuffix("-index.tsv")
        archived = index.startswith(f"{root}/archived/")
        for number, line in enumerate(text(snapshot, index).splitlines(), 1):
            where = dict(location=index, line=number)
            fields = line.split("\t")
            if len(fields) != 4 or not all(fields) or ID.fullmatch(fields[0]) is None:
                raise CatalogError("invalid-catalog", f"{index}:{number}: malformed index row", **where)
            ident, model, title, path = fields
            if ident in rows or path in paths:
                raise CatalogError("invalid-catalog", f"{index}:{number}: duplicate index ID or path",
                                   id=ident, **where)
            if canonical_path(path, ident, root) != (model, kind, archived):
                raise CatalogError("invalid-catalog", f"{index}:{number}: invalid old path ownership",
                                   id=ident, **where)
            if path in snapshot.symlinks:
                raise CatalogError("invalid-catalog", f"{path}: symlink definition", id=ident, location=path)
            if path in snapshot.files and not text(snapshot, path).startswith(f"# {ident} "):
                raise CatalogError("invalid-catalog", f"{index}:{number}: old path belongs to another definition",
                                   id=ident, **where)
            paths.add(path)
            rows[ident] = (model, kind, title, path, "retired" if archived else "active")
    return rows


def reindex_pending(head, staged, preparation):
    """Preview pending: staged differences plus PRE-repair working differences."""
    ids = set(pending(head, staged))
    working = preparation.definitions
    for ident in head.records.keys() | working.keys() | preparation.rows.keys():
        a, b = head.records.get(ident), working.get(ident)
        if (a is None or b is None or a.key() != b.key()
                or row_key(a) != preparation.rows.get(ident)):
            ids.add(ident)
    return sorted(ids)


def pending(head, *others):
    """Sorted IDs whose exact definition or indexed metadata differs from HEAD."""
    ids = set()
    for other in others:
        for ident in head.records.keys() | other.records.keys():
            a, b = head.records.get(ident), other.records.get(ident)
            if a is None or b is None or a.key() != b.key():
                ids.add(ident)
    return sorted(ids)


# ---------------------------------------------------------------- adapters

def git(root, *args, data=None):
    result = subprocess.run(
        ["git", "-c", "core.useReplaceRefs=false", *args], cwd=root, input=data,
        capture_output=True, env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1",
                                  "GIT_OPTIONAL_LOCKS": "0"})
    if result.returncode:
        raise CatalogError("invalid-catalog", f"git {args[0]} failed: "
                           + result.stderr.decode("utf-8", "replace").strip())
    return result.stdout


def relevant(path):
    return path in ALL_INDEXES or path in RELATIONSHIP_INDEXES or definition_location(path) is not None


def validate_directory_entry(path, mode, input_state, legacy_entities=False, legacy_decisions=False):
    """Validate scan ancestors before leaf filtering; root documents stay allowed."""
    if path == LEGACY_ROOT:
        directory, unsafe_child = True, False
    elif not legacy_entities and (path.startswith("systura/entities/") or path == "systura/entities"):
        return
    else:
        root = DECISIONS_ROOT if path.startswith(DECISIONS_ROOT + "/") else LEGACY_ROOT
        if not path.startswith(root + "/"):
            return
        parts = path[len(root) + 1:].split("/")
        directory = (path == DECISIONS_ROOT or parts == ["archived"]
                     or (len(parts) in (2, 3) and parts[1] in KINDS
                         and (len(parts) == 2 or parts[2] == "archived")))
        # A legacy model could itself be named decisions. Its type directories
        # still need mode checks when they overlap the new catalog root.
        legacy = path.split("/")
        directory = directory or (legacy_decisions and len(legacy) in (3, 4) and legacy[2] in KINDS
                                  and (len(legacy) == 3 or legacy[3] == "archived"))
        # Root documents are allowed; model symlinks/gitlinks are not.
        unsafe_child = len(parts) == 1 and mode not in ("040000", "100644", "100755")
    if (directory and mode != "040000") or unsafe_child:
        raise CatalogError("invalid-catalog", f"{path}: unsafe directory mode {mode}",
                           location=path, input_state=input_state)


def read_blobs(root, entries, input_state="retained"):
    """Capture Decisions blobs, then explicitly indexed legacy Entities-name paths."""
    files, symlinks = _read_blobs(root, entries, input_state)
    owned = indexed_legacy_entities(files)
    if owned:
        selected = [(path, mode, oid) for path, mode, oid in entries
                    if path.startswith("systura/entities/") or path == "systura/entities"]
        legacy_files, legacy_links = _read_blobs(root, selected, input_state, owned)
        files.update(legacy_files)
        symlinks |= legacy_links
    return files, symlinks


def _read_blobs(root, entries, input_state, owned=()):
    """Read one batch; explicit legacy ownership also validates its ancestors."""
    files, symlinks = {}, set()
    wanted = []
    legacy_decisions = any(p in indexes_at(LEGACY_ROOT) for p, _, _ in entries)
    for path, mode, oid in entries:
        validate_directory_entry(path, mode, input_state, legacy_entities=bool(owned),
                                 legacy_decisions=legacy_decisions)
        legacy_definition = owned and definition_location(path, LEGACY_ROOT)
        if not relevant(path) and not legacy_definition:
            continue
        if mode == "120000":
            symlinks.add(path)
        elif mode in ("100644", "100755"):
            wanted.append((path, oid))
        else:
            raise CatalogError("invalid-catalog", f"{path}: unsafe mode {mode}", location=path)
    if wanted:
        def unavailable(path):
            return CatalogError("history-unavailable", f"{path}: Git blob unavailable",
                                location=path, input_state=input_state)

        try:
            output = git(root, "cat-file", "--batch",
                         data="".join(o + "\n" for _, o in wanted).encode())
        except CatalogError:
            raise unavailable(wanted[0][0]) from None
        offset = 0
        for path, oid in wanted:
            header_end = output.find(b"\n", offset)
            fields = output[offset:header_end].split() if header_end >= 0 else []
            if (len(fields) != 3 or fields[0] != oid.encode() or fields[1] != b"blob"
                    or not fields[2].isdigit()):
                raise unavailable(path)
            size = int(fields[2])
            start = header_end + 1
            end = start + size
            if end >= len(output) or output[end:end + 1] != b"\n":
                raise unavailable(path)
            files[path] = output[start:end]
            offset = end + 1
        if offset != len(output):
            raise unavailable(wanted[-1][0])
    return files, frozenset(symlinks)


def commit_snapshot(root, commit):
    entries = []
    for item in git(root, "ls-tree", "-r", "-t", "-z", "--full-tree", commit).split(b"\0"):
        if item:
            meta, path = item.decode("utf-8").split("\t", 1)
            mode, _, oid = meta.split()
            entries.append((path, mode, oid))
    files, symlinks = read_blobs(root, entries, "head")
    return Snapshot("head", files, symlinks, commit)


def index_entries(root):
    """Sorted stage-0 (path, mode, oid) index entries; unmerged entries are invalid."""
    entries = []
    for item in git(root, "ls-files", "-s", "-z").split(b"\0"):
        if item:
            meta, path = item.decode("utf-8").split("\t", 1)
            mode, oid, stage = meta.split()
            if stage != "0":
                raise CatalogError("invalid-catalog", f"{path}: unmerged index entry",
                                   location=path, input_state="index")
            entries.append((path, mode, oid))
    return sorted(entries)


def index_snapshot(root):
    files, symlinks = read_blobs(root, index_entries(root), "index")
    return Snapshot("index", files, symlinks)


# ---------------------------------------------------------------- repository observer
# The single observer of non-tree repository state, shared by publication
# manifests (systura_publish), read rechecks (systura_review) and retained
# provenance admission (systura_history).

def git_path(root, name):
    value = Path(git(root, "rev-parse", "--git-path", name).decode().strip())
    return value if value.is_absolute() else Path(root) / value


def read_optional(path):
    try:
        return Path(path).read_bytes()
    except (FileNotFoundError, NotADirectoryError):
        return None


def observe_head(root):
    """{"oid": HEAD commit, "symbolic": full ref name, or None when detached}."""
    oid = git(root, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()
    name = git(root, "rev-parse", "--symbolic-full-name", "HEAD").decode().strip()
    return {"oid": oid, "symbolic": None if name in ("", "HEAD") else name}


def observe_history(root):
    """{"shallow": bool, "grafts": raw info/grafts bytes or None}."""
    shallow = git(root, "rev-parse", "--is-shallow-repository").decode().strip() == "true"
    return {"shallow": shallow, "grafts": read_optional(git_path(root, "info/grafts"))}


def observe_index(root):
    """{"storage": [(path, raw bytes or None)] for the index and split-index
    backing files, "entries": stage-0 (path, mode, oid) entries}."""
    raw = git_path(root, "index")
    storage = [raw] + sorted(raw.parent.glob("sharedindex.*"))
    return {"storage": [(str(p), read_optional(p)) for p in storage], "entries": index_entries(root)}


def observe_repository(root):
    return {"head": observe_head(root), "history": observe_history(root), "index": observe_index(root)}


def _observed(info):
    return (stat.S_IFMT(info.st_mode), stat.S_IMODE(info.st_mode), info.st_dev, info.st_ino,
            info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def working_snapshot(root):
    """Capture fixed indexes, indexed paths and all canonical definition locations.

    Every file is read between two identical lstat observations; the returned
    `inventory` records file/absence/directory observations and sorted
    directory listings so a later capture can detect file-set, inode, metadata
    and (with exact bytes) content movement.
    """
    root = Path(root)
    files, symlinks, inventory = {}, set(), []

    def race(path):
        return CatalogError("capture-race", f"{path}: changed while being read; re-run",
                            location=path, input_state="working")

    def invalid_type(path, expected):
        return CatalogError("invalid-catalog", f"{path}: expected {expected}",
                            location=str(path), input_state="working")

    def check_parents(path):
        for parent in reversed(Path(path).parents):
            if parent == Path("."):
                continue
            try:
                info = os.lstat(root / parent)
            except FileNotFoundError:
                return
            if not stat.S_ISDIR(info.st_mode):
                raise invalid_type(parent.as_posix(), "regular directory")

    def capture(path):
        full = root / path
        check_parents(path)
        try:
            info = os.lstat(full)
        except (FileNotFoundError, NotADirectoryError):
            inventory.append(("absent", path))
            return
        if stat.S_ISLNK(info.st_mode):
            symlinks.add(path)
        elif stat.S_ISREG(info.st_mode):
            try:
                files[path] = full.read_bytes()
                after = os.lstat(full)
            except OSError:
                raise race(path) from None
            if _observed(after) != _observed(info):
                raise race(path)
        else:
            raise invalid_type(path, "regular file")
        inventory.append(("file", path, _observed(info)))

    def listing(directory, keep=lambda name: True):
        full = root / directory
        check_parents(directory)
        try:
            info = os.lstat(full)
        except (FileNotFoundError, NotADirectoryError):
            inventory.append(("absent", directory))
            return None
        if stat.S_ISLNK(info.st_mode):
            raise CatalogError("invalid-catalog", f"{directory}: symlinked directory",
                               location=directory, input_state="working")
        if not stat.S_ISDIR(info.st_mode):
            raise invalid_type(directory, "regular directory")
        names = sorted(n for n in os.listdir(full) if keep(n))
        inventory.append(("dir", directory, info.st_dev, info.st_ino, tuple(names)))
        return names

    for path in (*ALL_INDEXES, *RELATIONSHIP_INDEXES):
        capture(path)
    new_indexed = any(p in files for p in INDEXES)
    entities_owned = bool(indexed_legacy_entities(files))
    for base in (LEGACY_ROOT, DECISIONS_ROOT):
        for model in listing(base) or ():
            if base == LEGACY_ROOT and ((model == "entities" and not entities_owned)
                                        or (model == "decisions" and new_indexed)):
                continue
            model_path = f"{base}/{model}"
            if os.path.islink(root / model_path):
                raise CatalogError("invalid-catalog", f"{model_path}: symlinked directory",
                                   location=model_path, input_state="working")
            if not (root / model_path).is_dir():
                continue
            for kind in KINDS:
                for suffix in ("", "/archived"):
                    directory = f"{model_path}/{kind}{suffix}"
                    for name in listing(directory, lambda n: n.endswith(".md")) or ():
                        capture(f"{directory}/{name}")
    for index in ALL_INDEXES:
        if index in files:
            for line in files[index].decode("utf-8", "replace").splitlines():
                fields = line.split("\t")
                # Read only owned locations in either layout, never arbitrary rows.
                if (len(fields) == 4 and fields[3] not in files
                        and canonical_path(fields[3], fields[0],
                                           DECISIONS_ROOT if index in INDEXES else LEGACY_ROOT)):
                    capture(fields[3])
    return Snapshot("working", files, frozenset(symlinks), inventory=tuple(inventory))


def markdown_paths(root):
    """Sorted tracked and untracked-unignored `.md` paths (maintenance navigation set)."""
    output = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    return sorted({p for p in output.decode("utf-8").split("\0")
                   if p.endswith(".md") and not p.startswith("systura/entities/")})


def current_catalogs(root, head, working=None):
    """Capture HEAD and index snapshots, add WORKING (a captured Snapshot) when
    given, and validate each catalog in HEAD, index, working order.

    Returns (snapshots, catalogs) keyed by state. The single construction point
    for read commands, authoring proposals, maintenance and relationship build.
    """
    snapshots = {"head": commit_snapshot(root, head), "index": index_snapshot(root)}
    if working is not None:
        snapshots["working"] = working
    return snapshots, {state: parse_catalog(snapshot) for state, snapshot in snapshots.items()}


def worktree_root(root):
    """Locate the worktree without capturing HEAD or model inputs."""
    root = Path(root).resolve()
    try:
        top = Path(git(root, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    except (CatalogError, OSError):
        raise CatalogError("usage", f"{root}: not a Git worktree root") from None
    if top != root:
        raise CatalogError("usage", f"{root}: not the worktree top level ({top})")
    return root


def repository(root):
    """Validate ROOT as a worktree top level; return (root, full HEAD SHA)."""
    root = worktree_root(root)
    try:
        head = git(root, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()
    except CatalogError:
        raise CatalogError("invalid-catalog", "HEAD does not name a commit", input_state="head") from None
    return root, head


def observe_refs(root):
    """Raw retained ref identities, excluding replacement interpretation roots."""
    output = git(root, "--no-replace-objects", "for-each-ref",
                 "--format=%(refname)%00%(objectname)").decode("utf-8")
    refs = (line.split("\0") for line in output.splitlines())
    return [{"name": name, "oid": oid} for name, oid in sorted(refs)
            if not name.startswith("refs/replace/")]
