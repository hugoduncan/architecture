"""Shared Systura preview/apply publisher (Python 3.10+, task 012 S4, D28).

One caller-carried, stateless round trip (plan/publication.md):

  preview -> {request, token, changed, diffs}; stores nothing, writes nothing
  apply   -> under the caller's operation lock: validate token, refuse journal, recapture,
             recompute request, compare, journal, write, verify, drop journal

Every CLI operation holds the same nonblocking `systura-maintenance.lock`.
Writers retain the `systura-maintenance.json` recovery journal. The stable lock
file is independent of model and journal replacements; never delete or replace it.
"""

from contextlib import contextmanager
from dataclasses import dataclass
import base64
import difflib
import fcntl
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import tempfile

try:
    from . import systura_catalog as catalog
    from . import systura_request as request_schema
except ImportError:
    import systura_catalog as catalog
    import systura_request as request_schema

CatalogError = catalog.CatalogError


@dataclass(frozen=True, kw_only=True)
class Proposal:
    """Validated writer proposal and its preview context; not a wire schema."""

    request: dict
    before: dict[str, bytes | None]
    after: dict[str, bytes | None]
    pending: list[str]
    diagnostics: tuple

    def publication_inputs(self):
        """The publisher's unchanged request/before/after callback contract."""
        return self.request, self.before, self.after


def error(code, message, **detail):
    return CatalogError(code, message, **detail)


# ---------------------------------------------------------------- canonical JSON

def _reject_float(value):
    raise ValueError(f"non-integer number {value!r}")


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def strict_load(data):
    """Parse JSON allowing only objects/arrays/strings/integers/booleans/null."""
    return json.loads(data, object_pairs_hook=_unique, parse_float=_reject_float,
                      parse_constant=_reject_float)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def token(request):
    return hashlib.sha256(canonical(request)).hexdigest()


def sha256(data):
    return None if data is None else hashlib.sha256(data).hexdigest()


# ---------------------------------------------------------------- capture

def _git(root, *args):
    return catalog.git(root, "--no-replace-objects", *args)


git_path = catalog.git_path


def _head(root, head):
    """Re-read HEAD (commit and symbolic target); movement from the caller's HEAD races."""
    observed = catalog.observe_head(root)
    if observed["oid"] != head:
        raise error("capture-race", f"HEAD moved during capture ({head} -> {observed['oid']}); re-run",
                    input_state="head")
    return observed


def _history_configuration(root):
    observed = catalog.observe_history(root)
    return {"shallow": observed["shallow"], "grafts_sha256": sha256(observed["grafts"])}


def _index(root):
    observed = catalog.observe_index(root)
    return {"storage": [{"path": path, "sha256": sha256(data)} for path, data in observed["storage"]],
            "entries": [{"path": path, "mode": mode, "oid": oid, "stage": 0}
                        for path, mode, oid in observed["entries"]]}


def _stat(info):
    return {"device": info.st_dev, "inode": info.st_ino, "size": info.st_size,
            "mtime_ns": info.st_mtime_ns, "ctime_ns": info.st_ctime_ns}


def _file(root, path):
    """Exact bytes between two identical lstat observations, or absence."""
    full = Path(root) / path
    try:
        before = os.lstat(full)
    except FileNotFoundError:
        return {"path": path, "kind": "absent", "mode": None, "sha256": None, "stat": None}, None
    if not stat.S_ISREG(before.st_mode):
        raise error("invalid-catalog", f"{path}: not a regular file", location=path, input_state="working")
    data = full.read_bytes()
    if _stat(os.lstat(full)) != _stat(before):
        raise error("capture-race", f"{path}: changed while being read", location=path)
    entry = {"path": path, "kind": "file", "mode": stat.S_IMODE(before.st_mode),
             "sha256": sha256(data), "stat": _stat(before)}
    return entry, data


def capture(root, head, writes=(), navigation=(), allocations=(), conflicts=()):
    """Return (manifest, working Snapshot) binding every read and intended write.

    `conflicts` are already-validated `systura_conflicts.read` entries, read by
    the caller in this capture (read once, parse those bytes).

    The returned snapshot holds exactly the bytes hashed into the manifest.
    """
    root = Path(root)
    discovered = catalog.working_snapshot(root)
    if discovered.symlinks:
        path = sorted(discovered.symlinks)[0]
        raise error("invalid-catalog", f"{path}: symlinked definition or index",
                    location=path, input_state="working")
    model = set(discovered.files) | set(catalog.INDEXES) | {catalog.RELATIONSHIP_INDEX} | set(writes)
    files, data = [], {}
    for path in sorted(model | set(navigation)):
        entry, content = _file(root, path)
        files.append(entry)
        if content is not None:
            data[path] = content
    for path, content in discovered.files.items():
        if data.get(path) != content:
            raise error("capture-race", f"{path}: changed during capture", location=path)
    directories = {}
    absent = sorted(e["path"] for e in files if e["kind"] == "absent")
    for entry in files:
        for parent in PurePosixPath(entry["path"]).parents:
            full = root / parent
            if str(parent) == "." or str(parent) in directories or not full.exists():
                continue
            info = os.lstat(full)
            if stat.S_ISLNK(info.st_mode):
                raise error("invalid-catalog", f"{parent}: symlinked directory", location=str(parent),
                            input_state="working")
            directories[str(parent)] = {"path": str(parent), "device": info.st_dev,
                                        "inode": info.st_ino, "mode": stat.S_IMODE(info.st_mode)}
    manifest = {
        "head": _head(root, head),
        "refs": catalog.observe_refs(root),
        "history_configuration": _history_configuration(root),
        "index": _index(root),
        "files": files,
        "directories": [directories[k] for k in sorted(directories)],
        "path_sets": {"model": sorted(model - set(absent)), "navigation": sorted(navigation),
                      "absent": absent},
        "allocations": sorted(allocations, key=lambda a: a["id"]),
        "conflicts": sorted(conflicts, key=lambda c: c["path"]),
    }
    return manifest, catalog.Snapshot("working", data)


# ---------------------------------------------------------------- request/preview

def proposal(before, after):
    """Sorted changed-path digests between two path->bytes maps."""
    changed = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
    return [{"path": p, "before": sha256(before.get(p)), "after": sha256(after.get(p))} for p in changed]


def request(root, operation, manifest, before, after):
    return {"version": 1, "repository": str(root), "operation": operation,
            "capture": manifest, "proposal": proposal(before, after)}


def bound_request(root, head, operation, expected, before, after, writes=(), navigation=(),
                  allocations=(), conflicts=()):
    """Check the first capture before binding explicitly added output paths.

    Allocations are computed from the captured catalogs/refs. New destinations
    may extend the manifest only as absent paths, never as new input bytes.
    """
    original_paths = {entry["path"] for entry in expected["files"]}
    if navigation and sorted(catalog.markdown_paths(root)) != expected["path_sets"]["navigation"]:
        raise error("capture-race", "navigation inventory changed during capture; re-run")
    manifest, _ = capture(root, head, writes=(set(expected["path_sets"]["model"]) |
                                  set(expected["path_sets"]["absent"]) | (set(writes) - set(navigation))),
                          navigation=navigation, conflicts=conflicts)
    compared = dict(manifest)
    compared["files"] = [e for e in manifest["files"] if e["path"] in original_paths]
    directory_paths = {e["path"] for e in expected["directories"]}
    compared["directories"] = [e for e in manifest["directories"] if e["path"] in directory_paths]
    compared["path_sets"] = dict(manifest["path_sets"])
    extra = set(writes) - original_paths
    compared["path_sets"]["absent"] = [p for p in manifest["path_sets"]["absent"] if p not in extra]
    changed_conflicts = any(sha256(catalog.read_optional(e["path"])) != e["sha256"]
                            for e in expected["conflicts"])
    if (compared != expected or changed_conflicts
            or any(e["kind"] != "absent" for e in manifest["files"] if e["path"] in extra)):
        raise error("capture-race", "repository inputs changed during capture; re-run")
    manifest["allocations"] = sorted(allocations, key=lambda a: a["id"])
    return request(root, operation, manifest, before, after)


def diffs(before, after):
    def lines(path, data):
        return [] if data is None else data.decode("utf-8").splitlines(keepends=True)
    result = {}
    for item in proposal(before, after):
        path = item["path"]
        result[path] = "".join(difflib.unified_diff(
            lines(path, before.get(path)), lines(path, after.get(path)),
            fromfile="/dev/null" if item["before"] is None else path,
            tofile="/dev/null" if item["after"] is None else path))
    return result


def presentation(req, before, after, applied):
    return {"operation": req["operation"], "request": req, "token": token(req),
            "changed": [item["path"] for item in req["proposal"]],
            "diffs": diffs(before, after), "applied": applied}


def load_preview(path, supplied):
    """Validate a saved preview response; return its request."""
    try:
        saved = strict_load(Path(path).read_bytes())
    except (OSError, ValueError, UnicodeDecodeError) as problem:
        raise error("usage", f"{path}: unreadable preview response: {problem}") from None
    req = saved.get("request") if isinstance(saved, dict) else None
    try:
        request_schema.validate(req)
    except ValueError:
        raise error("usage", f"{path}: malformed preview request") from None
    if saved.get("token") != supplied or token(req) != supplied:
        raise error("stale-preview", "token does not match the saved preview request", reason="token")
    return req


# ---------------------------------------------------------------- lock/journal/publication

def journal_path(root):
    return git_path(root, "systura-maintenance.json")


@contextmanager
def operation_lock(root):
    """Exclusive nonblocking advisory lock for every CLI repository operation.

    The persistent file is never unlinked. Process exit releases the OS lock.
    Editors/Git need not cooperate; callers must avoid conflicting external writes.
    """
    lock = journal_path(root).with_suffix(".lock")
    with lock.open("a") as stream:
        try:
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise error("writer-busy", "another Systura operation is active; retry after it completes") from None
        try:
            yield
        finally:
            fcntl.flock(stream.fileno(), fcntl.LOCK_UN)


def journal_location(root):
    """Journal Git path as reported to callers: root-relative inside ROOT, else absolute."""
    path = journal_path(root)
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def refuse_journal(root):
    """Every operation except recovery refuses an unfinished journal."""
    if journal_path(root).exists():
        raise error("recovery-required", "unfinished maintenance journal; inspect and recover first",
                    location=journal_location(root))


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


def encode(data):
    return None if data is None else base64.b64encode(data).decode()


def decode(data):
    return None if data is None else base64.b64decode(data, validate=True)


def safe_path(root, name):
    pure = PurePosixPath(name)
    path = Path(root) / name
    if (pure.is_absolute() or ".." in pure.parts or ".git" in pure.parts
            or not catalog_writable(name)):
        raise error("unsafe-recovery", f"{name}: unsafe publication path", location=name)
    current = Path(root)
    for index, part in enumerate(pure.parts):
        current = current / part
        try:
            mode = current.lstat().st_mode
        except FileNotFoundError:
            break  # Missing leaves and ancestors are valid rollback destinations.
        valid = stat.S_ISREG(mode) if index == len(pure.parts) - 1 else stat.S_ISDIR(mode)
        if not valid:
            raise error("unsafe-recovery", f"{name}: unsafe publication path type", location=name)
    return path


def catalog_writable(name):
    return name.endswith(".md") or name in catalog.INDEXES or name == catalog.RELATIONSHIP_INDEX


def publish(root, before, after, recheck=lambda: None):
    """Journal and write changed paths; caller holds `operation_lock`.

    `recheck` runs after exclusive journal creation, immediately before writes;
    if it raises, the journal is removed and nothing is written.
    """
    root = Path(root)
    journal = journal_path(root)
    changed = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
    payload = {p: {"before": encode(before.get(p)), "after": encode(after.get(p))} for p in changed}
    if not changed:
        recheck()
        return changed
    with journal.open("x", encoding="utf-8") as stream:
        json.dump(payload, stream, sort_keys=True)
        stream.flush()
        os.fsync(stream.fileno())
    try:
        recheck()
        paths = {p: safe_path(root, p) for p in changed}
    except BaseException:
        journal.unlink()
        raise
    for name in changed:
        data = after.get(name)
        if data is None:
            paths[name].unlink(missing_ok=True)
        else:
            atomic_write(paths[name], data)
    for name in changed:
        actual = paths[name].read_bytes() if paths[name].exists() else None
        if actual != after.get(name):
            raise error("capture-race", f"{name}: published bytes differ; journal retained", location=name)
    journal.unlink()
    return changed


def recover(root):
    """Under the caller's operation lock, roll back only before/after journal states."""
    root = Path(root)
    journal = journal_path(root)
    if not journal.exists():
        raise error("unsafe-recovery", "no maintenance journal to recover", reason="no-journal")
    try:
        payload = strict_load(journal.read_bytes())
        states = {name: (decode(s["before"]), decode(s["after"])) for name, s in payload.items()}
    except (ValueError, KeyError, TypeError, AttributeError) as problem:
        raise error("unsafe-recovery", f"malformed maintenance journal: {problem}") from None
    paths = {name: safe_path(root, name) for name in states}
    for name, (old, new) in states.items():
        actual = paths[name].read_bytes() if paths[name].exists() else None
        if actual not in (old, new):
            raise error("unsafe-recovery", f"{name}: later edits prevent automatic rollback",
                        location=name, reason="later-edit")
    for name, (old, _) in states.items():
        if old is None:
            paths[name].unlink(missing_ok=True)
        else:
            atomic_write(paths[name], old)
    journal.unlink()
    return sorted(states)


# ---------------------------------------------------------------- round trip

def apply(root, preview_path, supplied, operation, compute):
    """Apply under the caller's operation lock.

    `compute(paths)` -> (request, before, after) from fresh inputs.

    `operation` is the {name, arguments, conflicts} object recomputed from this
    invocation's arguments; it must equal the saved one. `conflicts` None means
    the caller omitted --known-conflict at apply: the saved paths stay mandatory.
    `compute(conflict_paths)` recaptures those paths.
    """
    saved = load_preview(preview_path, supplied)
    if operation["conflicts"] is None:
        operation = {**operation, "conflicts": saved["operation"]["conflicts"]}
    paths = operation["conflicts"]
    if saved["repository"] != str(root):
        raise error("stale-preview", "preview belongs to a different repository", reason="repository")
    if saved["operation"] != operation:
        raise error("stale-preview", "operation arguments differ from the saved preview", reason="operation")
    refuse_journal(root)
    fresh, before, after = compute(paths)
    if fresh != saved:
        raise error("stale-preview", "captured inputs or proposal changed since preview", reason="inputs")

    # Temporary transport adapter: execution safety has one publication boundary.
    # Preview context is unused here; legacy callers build their result after apply.
    def current_proposal():
        request, current_before, current_after = compute(paths)
        return Proposal(request=request, before=current_before, after=current_after,
                        pending=[], diagnostics=())

    proposed = Proposal(request=fresh, before=before, after=after, pending=[], diagnostics=())
    apply_proposal(root, proposed, current_proposal)
    return fresh, before, after


def apply_proposal(root, proposed, compute):
    """Publish an invocation-local proposal under the caller's operation lock.

    `proposed` is the validated Proposal built in this invocation. `compute()`
    rebuilds it from the same explicit arguments and conflict paths. No earlier
    preview is an input. Recompute after journal creation to retain the last
    input check before atomic publication, including for a no-op proposal.
    """
    refuse_journal(root)

    def recheck():
        if compute().request != proposed.request:
            raise error("capture-race", "inputs changed immediately before publication; re-run")

    publish(root, proposed.before, proposed.after, recheck)
    return proposed
