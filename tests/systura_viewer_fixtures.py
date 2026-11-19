"""Reusable real-repository scenarios for read-only viewer acceptance."""

import json
from pathlib import Path

RENDERED_VISIBILITY = '/* rendered visibility */'


def with_rendered_visibility(page):
    """Put the one rendered-visibility rule in a test page in place of its marker."""
    source = (Path(__file__).parent.parent / 'viewer/tests/rendered-visibility.mjs').read_text()
    script = source.replace('export function', 'function')
    if isinstance(page, bytes):
        return page.replace(RENDERED_VISIBILITY.encode(), script.encode())
    return page.replace(RENDERED_VISIBILITY, script)


def exploration_model():
    """Overlapping facets, isolation, parallel kinds, and a dependency cycle."""
    return {
        "R1": {"title": "Parent need"},
        "R2": {"title": "Child need", "entity": "other",
               "links": [("Refines", "R1", "R1")]},
        "R8": {"title": "Retired need", "archived": True, "entity": "other"},
        "R9": {"title": "Isolated beacon"},
        "Q1": {"title": "Latency", "kind": "qualities", "entity": "other"},
        "D0": {"kind": "decisions", "links": [("Depends on", "D1@1", "D1")]},
        "D1": {"kind": "decisions", "links": [
            ("Depends on", "D0@1", "D0"), ("Related to", "D0", "D0"),
            ("Addresses", "R1@1", "R1")]},
    }


def stage_exploration_changes(repo, records):
    """Leave R1 index-only, D1 dual-pending, and NEW without a committed basis."""
    records["R1"]["body"] = "Staged parent text."
    records["D1"]["body"] = "Staged decision text."
    repo.write(records)
    repo.git("add", "--all")
    del records["R1"]["body"]
    records["D1"]["body"] = "Working decision text."
    records["NEW"] = {"title": "New uncommitted need", "entity": "other"}
    repo.write(records)


def freshness_model(target_revision=1, stale_pin="A@1"):
    """Independent edges plus A ← B ← C for direct-only freshness checks."""
    return {
        "A": {"revision": target_revision},
        "B": {"links": [("Depends on", stale_pin, "A")]},
        "C": {"links": [("Depends on", "B@1", "B")]},
        "U": {"kind": "decisions", "links": [("Addresses", "A", "A")]},
        "P": {},
        "S": {"links": [("Depends on", "P@1", "P")]},
        "CHILD": {"links": [("Refines", "A", "A")]},
    }


def stage_freshness_changes(repo):
    """Create fresh, stale, unassessed, and pending edges in one observation."""
    repo.commit("initial freshness model", freshness_model())
    repo.commit("advance only A", freshness_model(target_revision=2))
    records = freshness_model(target_revision=2)
    records["P"]["body"] = "Pending endpoint text."
    repo.write(records)
    return records


LARGE_REVISION = 9007199254740993


def retained_model(revision=LARGE_REVISION, body="First literal basis."):
    """An exactly representable Python integer beyond JavaScript's safe range."""
    return {
        "A": {"revision": revision, "body": body},
        "B": {"links": [("Depends on", f"A@{revision}", "A")]},
    }


def commit_retained_occurrences(repo, revision=LARGE_REVISION):
    """Two exact states at one revision, with repeated commit provenance."""
    pre = repo.commit("before numbering", {"A": {"revision": None},
                                          "B": {"revision": None}})
    first = repo.commit("first basis", retained_model(revision))
    second = repo.commit("second basis", retained_model(revision, "Second literal basis."))
    repeated = repo.commit("unchanged basis")
    return pre, first, second, repeated


def write_known_conflict(path, ident="A", revision=LARGE_REVISION):
    """Write external conflict input usable by service and browser fixtures."""
    path.write_text(json.dumps({
        "format": "systura-conflicts/1",
        "conflicts": [{"id": ident, "revision": revision,
                       "note": "Unresolved meanings"}],
    }), encoding="utf-8")
    return path
