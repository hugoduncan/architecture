# Frozen snapshot capture and state selection

## Scope and inventory

Use the shared byte-snapshot adapter for every state-sensitive read and preview.
Selected graph/discovery state is HEAD (default) or working; staged data is only
validation/pending context, never substituted into the selected graph. Current and
status validate all three catalogs as required by the protocol. Discovery/export also
validate pending context before making pending claims, even when selecting HEAD.
Historical retrieval validates retained catalogs separately AND validates current pending
context as specified below; it never substitutes a working graph for retained content.

Model input universe: six possible active/archive type-index paths, relationship TSV,
all definition paths named by those indexes, and ALL canonical definition locations
`systura/<entity>/<type>/*.md` and `.../<type>/archived/*.md`. Scan physical directories
without honoring ignore rules for canonical definitions; tracked and untracked additions
count. Capture absence of fixed indexes, missing indexed paths and candidate destination
paths. Reject symlinks in files or traversed ancestors, invalid types and path escapes.
No assessment JSON read. For maintenance extend to tracked/non-ignored repository
Markdown plus indexed old locations/destinations; ignored non-definition docs remain
out of navigation scope.

Selected current catalogs with no indexes and no definitions are `missing-model`, not
successful empty exports. A valid empty model has at least one empty type index and no
canonical definitions; an absent relationship TSV is allowed for structural projection,
but `check` requires it. Nonempty types require their appropriate index. Pre-model
historical commits are handled separately in [history](history.md).

## Capture algorithm

1. Resolve ROOT/HEAD once to full immutable H and symbolic HEAD target. Enumerate its
   tree by H and read all committed blobs by H/OID, NEVER repeated `HEAD:path` lookups.
   Preserve tree entries during enumeration. Validate model scan-ancestor modes
   before filtering definition/index blobs, including in retained trees before
   adoption classification. Stage entries at those ancestor paths must also be
   rejected when they are not directories.
   Capture relevant refs when history or allocation is needed.
2. Read raw index bytes and split-index backing files, staged entries with mode/OID/
   stage, and immutable staged blobs. No `write-tree`, refresh, temporary index or
   mutation. Reject unmerged stages and unsafe modes. Keep index-derived paths separate
   from working paths. Stage listing and raw index must agree on the final recheck.
3. Enumerate the full working candidate path set and ancestor directories. For every
   file capture lstat kind/mode/device/inode/size/mtime_ns/ctime_ns before and after
   reading exact bytes; reject changes. Retain those bytes in memory and parse ONLY
   them. Capture directory identities and sorted discovered path lists, not just stats
   for files already known. Indexed missing files carry an absence sentinel.
4. Build and validate committed, staged and working catalogs independently; compute
   pending metadata from exact definitions AND indexed metadata (including path,
   lifecycle, marker and pins). Union differing IDs from index↔H and working↔H.
   Derived relationship TSV drift does not itself create proposition pending status.
   Preparation-only exceptions: [init-marker](authoring.md#bounded-new-definition-preparation)
   and [reindex](reindex.md) validate HEAD/staged normally and validate the complete
   working proposal before success. Reindex computes pre-repair pending through its
   explicitly bounded definition/prior-row view, not a purported valid input catalog.
5. After projection, repeat path discovery, absence/type/ancestor checks and read/hash
   EVERY captured working file again. Compare exact bytes, inventories and lstat data;
   size/mtime equality is not sufficient. Additions, deletions, ignored/unindexed new
   definitions, same-length edits with restored mtime, and inode replacements fail.
   Recapture raw index/backing bytes and entries, HEAD/symbolic target and applicable
   refs. Conflict inputs use the same exact-byte before/after validation.
6. Any observed difference returns `capture-race`, exit 2, with no partial result.
   Do not retry silently and move the user's selected state. Freeze successful output
   from captured bytes; deterministic sorting, no wall-clock fields in read results.

HEAD-state graph content remains exclusively from H. Its pending IDs are coherent
metadata from the simultaneously checked index/worktree capture; if those inputs or
HEAD move, even with unchanged H-tree content, fail rather than mix captures. A new
working node never leaks into HEAD nodes. Staged-only edits still set pending; a new
working ID has selected revision 1 and no committed revision/reference. Record-only
pending changes are not durable review. Node/result field details live in results.md.

## Retained reads: required current context

`resolve` (with or without exact selection/content) and `history` run steps 1–6 over
HEAD/index/working plus captured retained refs and history configuration. Pending is
repository-wide: the sorted union of IDs differing in index↔HEAD or working↔HEAD,
including unrelated/new/deleted IDs, not only the requested ID or returned occurrences.
A staged-only edit therefore appears even when working bytes equal HEAD. Empty pending
on success means all three catalogs were validated and no definition/metadata differs.

Validate current context before retained lookup; malformed unrelated working/staged
input fails the whole command, even with a valid selected historical occurrence.
Use `invalid-catalog` (or `missing-model` for absent current model), with
`error.detail.input_state: head|index|working` and offending ID/path diagnostics.
No occurrence payload is returned. These are not `history-unavailable`: unavailable
objects/provenance use that code; invalid retained catalogs use `invalid-catalog` with
`input_state: retained` and commit diagnostics. Error `pending: []` makes no absence
claim. Recheck HEAD/symbolic target, index storage/entries, working inventory/bytes,
refs, history configuration and conflict inputs before success; observed movement is
`capture-race`, never successful history with uninspected pending context.

## Publication and limits

Apply recomputes this same inventory/bytes under the common writer lock and compares
the preview manifest before publication. Snapshot collection itself is non-writing;
previews must not create a lock/journal. Recover needs only its journal/path safeguards,
not a valid current catalog, so an interrupted partial write stays recoverable.

This is capture-and-recheck, not an OS-wide atomic snapshot. Arbitrary external writes
that change and restore identical bytes/metadata entirely between observations cannot
be universally detected. Do not claim such coordination; reject observed races and
uncertain reads. Deterministic test coordination at capture boundaries must demonstrate
HEAD/ref/index movement, file-set addition/deletion/replacement, and byte changes with
unchanged size/mtime, for BOTH HEAD and working selection where pending context applies.
