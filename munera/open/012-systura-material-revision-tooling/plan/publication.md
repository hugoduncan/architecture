# Frozen preview, capture and publication

## Caller-carried, stateless round trip

A preview returns `request` and `token` inside its JSON response; it stores nothing.
The caller saves that response and passes `--preview FILE --token TOK` to apply.
FILE carries the operation AND prior capture; a digest alone is not executable.
Apply validates the saved response/request schema, command family and explicit token,
then reconstructs the proposal from fresh inputs. It must not trust caller-supplied
diff/after bytes for publication. Supplying different operation arguments cannot
reuse a token. The request is an integrity binding, not authentication, approval,
long-term storage or an alternative journal.

Request has exactly `{version: 1, repository, operation, capture, proposal}`.
`operation` has exactly `{name, arguments, conflicts}`: name is preview-pin,
preview-revision, preview-init-marker, build, change, retire, restore or reindex;
arguments contains that command's explicitly supplied IDs/values/classifications
using long-option names without `--` (hyphens retained), plus positional keys
`id` or `source,kind,target`. Boolean affirmative/classification flags are true;
absent optional arguments are omitted. No CLI spelling aliases. ID positional keys are `id` for revision/init/change/lifecycle
and `source,kind,target` for pin; build/reindex have none. `conflicts` is the
sorted list of absolute input paths (duplicates rejected).

`proposal` is a sorted array `{path, before, after}` of changed paths, with before/
after equal to SHA-256 of exact bytes or null for absence. Apply compares the saved
request object with the independently recomputed one, not just the presentation fields. Diff is presentation only.
`capture` is the manifest below. TOK is lowercase hexadecimal SHA-256 of C(request).
C is UTF-8 of Python `json.dumps(value, sort_keys=True, separators=(",", ":"),
ensure_ascii=False, allow_nan=False)`, no trailing newline. Values are only objects,
arrays, strings, integers, booleans and null; reject duplicate JSON keys, floats,
non-finite numbers and unknown fields. Sort manifest arrays by their identity keys;
no Unicode normalization or newline conversion of source bytes. Paths are absolute
for repository/external inputs and POSIX repository-relative for model files.

## Complete captured-input manifest

Capture and recapture with [snapshot rules](snapshots.md):

- `head`: SHA plus symbolic HEAD target (or null detached).
- `refs`: sorted `{name,oid}` for every retained ref except `refs/replace/*`, including
  lightweight/annotated tag object IDs; reachability also includes HEAD. Capture
  shallow state and exact graft-file digest/absence as `history_configuration`.
- `index`: digest/absence of raw Git index and split-index backing files (Git-path
  resolution), plus sorted staged `{path,mode,oid,stage}` entries; unmerged entries fail.
  Bind exact staged catalog blobs through their OIDs/bytes, not a working substitute.
- `files`: complete scan inventory of type indexes, relationship TSV, canonical
  definitions (including ignored/untracked), indexed old paths and write destinations;
  additionally all tracked/non-ignored Markdown used for navigation maintenance.
  Every entry has path, presence/kind, mode, SHA-256 exact bytes (null if absent), and
  captured lstat identity/timestamps. Include ancestor directory identities and sorted
  candidate path sets. New paths/deletions/replacements must be detected, not just
  changes to previously enumerated files. Bind every read and every intended write.
- `allocations`: sorted `{id,retained,index,working}` number sets used by the proposal,
  from captured refs/catalogs; no timestamp or maximum-as-current inference.
- `conflicts`: sorted `{path,sha256,document}` with exact file digest AND validated
  parsed input. Read bytes once, parse those bytes, then recheck; absence is error.

Only operation-relevant navigation inputs extend the model scan; unrelated non-model
files outside that scan do not invalidate preview. Binding the whole model is deliberate:
source-only edits, staged-only edits and ref movement with unchanged HEAD all invalidate.
Manifest object keys are exactly `head, refs, history_configuration, index, files,
directories, path_sets, allocations, conflicts`. `head` = `{oid, symbolic}`;
`history_configuration` = `{shallow, grafts_sha256}`. `index` = `{storage, entries}`;
storage entries = `{path, sha256}` (absolute Git-path; null if absent).
`files` entries = `{path, kind, mode, sha256, stat}`; kind is `file|absent`, mode is
integer permissions or null; stat is `{device,inode,size,mtime_ns,ctime_ns}` or null.
`directories` entries = `{path,device,inode,mode}` for existing ancestors, sorted by
path; identity/mode, not directory timestamps, prevents unrelated file creation from
invalidating captures. Missing ancestors are represented by `path_sets.absent`.
`path_sets` = `{model, navigation, absent}` sorted path arrays; navigation is empty
outside maintenance. Index entries use keys `path,mode,oid,stage` (Git octal mode
string, integer stage). Ref entries use `name,oid`. Allocation number arrays are
sorted unique integers; only allocated/prepared IDs appear. All other arrays sort
by path/name/id as appropriate. No optional capture fields; use empty arrays where
inapplicable. Symbolic HEAD and absent hashes are null. Grafts digest binds exact
bytes even for an empty file. Ref/history configuration are captured for every
preview, including nonallocating operations, to avoid different token dialects.

Do not read assessment JSON. Git object IDs bind immutable historical bytes; missing
objects still fail. Preview JSON stored outside scan scope is not an input until apply.

## Apply and recovery sequence

1. Parse saved response/token; verify hash, root, command, arguments and conflict paths.
   Global conflict flags at apply may be omitted (saved paths are mandatory inputs);
   if supplied they must exactly equal the saved set, never replace or remove it.
2. Acquire the existing nonblocking worktree maintenance lock. Refuse a remaining
   journal. Recapture all inputs, recompute operation/allocation/proposal and token;
   any difference is `stale-preview` (malformed current input is an explicit error).
3. Validate complete proposed catalog/indexes/relationships before definition writes.
   Reindex uses its [bounded working preparation](reindex.md) again, with strictly valid
   HEAD/staged catalogs; its capture retains raw pre-repair indexes/bytes.
   Recheck inputs immediately before publication; preserve unrelated bytes.
4. Publish via the existing Git-path `systura-maintenance.json` before/after journal:
   exclusive creation, flush/fsync, base64 bytes/null, atomic per-file replacement.
   Keep journal on interruption. One lock/helper serves ALL writers including build.
5. Verify resulting proposed state; remove journal only after successful publication.
   No automatic Git staging/commit. A consumed preview cannot allocate/publish again
   after changed bytes; a true no-op can be repeated without allocation.

`recover --apply` uses the same lock and existing journal rules, not retained history
or caller requests. Validate paths and all touched bytes against journal before/after;
refuse later edits, unsafe paths, malformed journal or live writer. Before reading
journaled files or making rollback writes, require every existing path ancestor to
be a real directory and every existing leaf to be a regular file. Reject symlinks,
including links within the repository; permit absent leaves and ancestors for
rollback. Unsafe paths return attributed `unsafe-recovery` and retain the journal.
Roll back only journaled paths. Conflicts do not forbid safe rollback because it allocates/reconciles
nothing. Multi-file recovery is recoverable, not globally atomic.
