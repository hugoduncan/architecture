"""Caller-asserted material conflicts: `--known-conflict FILE` (Python 3.10+, task 012 S4).

Each file is exactly
  {"format": "systura-conflicts/1", "conflicts": [{"id", "revision", "note"}, ...]}
(plan/authoring.md#material-conflict-input). Entries are caller assertions about an
exact ID@N, never inferred from prose or bytes and never proof of history.
"""

from dataclasses import dataclass
import os
from pathlib import Path

try:
    from . import systura_catalog as catalog
    from . import systura_publish as publish
except ImportError:
    import systura_catalog as catalog
    import systura_publish as publish

FORMAT = "systura-conflicts/1"
ENTRY_KEYS = {"id", "revision", "note"}


def invalid(path, message):
    return catalog.CatalogError("invalid-conflict", f"{path}: {message}", location=path)


def validate(document, path):
    """Return the entry list of one parsed document or raise `invalid-conflict`."""
    if not isinstance(document, dict) or set(document) != {"format", "conflicts"}:
        raise invalid(path, "expected exactly the keys format and conflicts")
    if document["format"] != FORMAT:
        raise invalid(path, f"format must be {FORMAT!r}")
    entries = document["conflicts"]
    if not isinstance(entries, list):
        raise invalid(path, "conflicts must be an array")
    for number, entry in enumerate(entries):
        where = f"conflicts[{number}]"
        if not isinstance(entry, dict) or set(entry) != ENTRY_KEYS:
            raise invalid(path, f"{where}: expected exactly the keys id, revision and note")
        ident, revision, note = entry["id"], entry["revision"], entry["note"]
        if not isinstance(ident, str) or catalog.ID.fullmatch(ident) is None:
            raise invalid(path, f"{where}: invalid logical ID {ident!r}")
        if type(revision) is not int or not 0 < revision <= catalog.MAX_REVISION:
            raise invalid(path, f"{where}: revision must be a positive integer of at most {catalog.MAX_REVISION_DIGITS} digits")
        if not isinstance(note, str) or not note.strip():
            raise invalid(path, f"{where}: note must be a nonempty string")
    return entries


def read(path):
    """Read one file once; return its manifest entry `{path, sha256, document}`."""
    try:
        content = Path(path).read_bytes()
    except OSError as problem:
        raise invalid(path, f"unreadable: {problem.strerror or problem}") from None
    try:
        document = publish.strict_load(content)
    except (ValueError, UnicodeDecodeError) as problem:
        raise invalid(path, f"malformed JSON: {problem}") from None
    validate(document, path)
    return {"path": path, "sha256": publish.sha256(content), "document": document}


def absolute(paths, cwd=None):
    """Caller paths resolved against cwd (not ROOT), sorted; duplicates rejected."""
    cwd = cwd or os.getcwd()
    resolved = [os.path.normpath(os.path.join(cwd, os.fspath(p))) for p in paths or ()]
    if len(set(resolved)) != len(resolved):
        duplicate = sorted(p for p in resolved if resolved.count(p) > 1)[0]
        raise catalog.CatalogError("usage", f"{duplicate}: --known-conflict given more than once")
    return sorted(resolved)


@dataclass(frozen=True)
class Conflicts:
    entries: tuple
    pairs: frozenset

    def blocked(self, ident, revision):
        return revision is not None and (ident, revision) in self.pairs

    def revisions(self, ident):
        """Every caller-reported conflicting revision for ID (allocation scope)."""
        return sorted(n for i, n in self.pairs if i == ident)


def load(paths):
    """Validate every file; reject duplicate ID/revision pairs across all files."""
    entries, seen = [], {}
    for path in paths:
        entry = read(path)
        for item in entry["document"]["conflicts"]:
            pair = (item["id"], item["revision"])
            if pair in seen:
                raise invalid(path, f"duplicate conflict {pair[0]}@{pair[1]} (also in {seen[pair]})")
            seen[pair] = path
        entries.append(entry)
    return Conflicts(tuple(entries), frozenset(seen))


def error(ident, revision, **detail):
    return catalog.CatalogError("known-conflict", f"{ident}@{revision}: caller-asserted known conflict",
                                id=ident, revision=revision, **detail)
