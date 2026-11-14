"""Shared read capture boundary and current-state projection (Python 3.10+).

Non-CLI module used by every entry point: review reads and `relationships check`
capture through `read_capture` and finish with `recheck` (plan/snapshots.md
step 5); writers (authoring, maintenance, relationship build) start from
`first_capture`; post-write results project `current_state`.
"""

import os
import subprocess

try:
    from . import systura_catalog as catalog
    from . import systura_history as history
    from . import systura_publish as publish
except ImportError:
    import systura_catalog as catalog
    import systura_history as history
    import systura_publish as publish


def current_state(root, head, working=None):
    """Validated HEAD/index/working catalogs over one working capture.

    WORKING defaults to a fresh `catalog.working_snapshot(root)`.
    Returns (snapshots, catalogs, pending_ids).
    """
    working = catalog.working_snapshot(root) if working is None else working
    snapshots, catalogs = catalog.current_catalogs(root, head, working)
    return snapshots, catalogs, pending(catalogs)


def pending(catalogs):
    """Pending IDs over validated HEAD/index/working CATALOGS."""
    return catalog.pending(catalogs["head"], catalogs["index"], catalogs["working"])


def first_capture(root, head, conflicts=(), navigation=(), writes=(), parse_working=True):
    """Writer first capture: manifest-bound working bytes (`publish.capture`, binding
    NAVIGATION and WRITES) plus validated HEAD/index and, unless PARSE_WORKING is
    false, working catalogs over exactly those bytes.

    Returns (working Snapshot, catalogs). CONFLICTS are validated
    `systura_conflicts` entries. Writers parse only their proposed bytes afterwards.
    """
    _, working = publish.capture(root, head, writes=writes, navigation=navigation, conflicts=conflicts)
    _, catalogs = catalog.current_catalogs(root, head, working if parse_working else None)
    return working, catalogs


def fingerprint(root, working, conflicts):
    """Inputs rechecked before success; any movement is a capture race.

    Covers the shared repository observation (`catalog.observe_repository`:
    HEAD commit and symbolic target, raw index and split-index backing files,
    staged entries, shallow/graft configuration), retained roots, known-conflict
    digests (CONFLICTS: (path, sha256) pairs) and the working capture (exact
    bytes, symlinks, and the lstat/listing inventory recorded by
    `catalog.working_snapshot`).
    """
    observed = catalog.observe_repository(root)
    return {**observed, "roots": history.retained_roots(root, observed["head"]["oid"]),
            "conflicts": tuple(conflicts),
            "working": (working.files, working.symlinks, working.inventory)}


def conflict_digests(entries):
    """(path, sha256) of the validated `systura_conflicts` ENTRIES, as loaded."""
    return tuple((entry["path"], entry["sha256"]) for entry in entries)


def reread_digests(digests):
    """Fresh (path, sha256) for each path of DIGESTS (exact-byte after-validation)."""
    return tuple((path, publish.sha256(catalog.read_optional(path))) for path, _ in digests)


CAPTURE_HOOK = "SYSTURA_CAPTURE_HOOK"


def capture_boundary(root):
    """Deterministic test coordination point between projection and recheck.

    When SYSTURA_CAPTURE_HOOK names an executable it runs (cwd ROOT) and may
    mutate the repository; read commands must then fail `capture-race`.
    """
    hook = os.environ.get(CAPTURE_HOOK)
    if hook:
        subprocess.run([hook], cwd=root, check=True)


def recheck(root, before):
    """Re-observe every fingerprinted input, re-reading the bound conflict files."""
    capture_boundary(root)
    after = fingerprint(root, catalog.working_snapshot(root), reread_digests(before["conflicts"]))
    if after != before:
        raise catalog.CatalogError("capture-race", "repository inputs changed during capture; re-run")


def read_capture(root, head, known=()):
    """One working capture, fingerprinted and validated with HEAD/index catalogs.

    KNOWN are the validated `systura_conflicts` entries the command applies; their
    loaded digests (not a second read) are fingerprinted, so a conflict file edited
    after validation fails `recheck` (snapshots.md step 5). Returns (before, snapshots, catalogs, pending_ids); callers project, then `recheck`
    (snapshots.md step 5) before returning success.
    """
    working = catalog.working_snapshot(root)
    before = fingerprint(root, working, conflict_digests(known))
    if before["head"]["oid"] != head:
        raise catalog.CatalogError("capture-race", "HEAD moved during capture; re-run")
    return (before, *current_state(root, head, working))
