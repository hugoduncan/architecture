# Preservation and pending-state evidence

Keep projection-only evidence separate from source-edit evidence. Run comparisons
against identical fixture states with the old and new tool versions, not against
different repository commits whose definitions also changed. Normalize only the
expected result marker and grouping-key name in the comparison oracle; do not
normalize source bytes, metadata values, revisions, paths, or pending flags.

## A. Unchanged catalog, changed projection

Use a real Git fixture with active/retired records, more than one model, cross-model
links, pins, and retained exact states. Establish clean HEAD/index/working baseline
results. Compare current, find, node, graph, history, and resolve before/after:

- IDs, model values, types, titles, definition locations, lifecycle, material
  revisions, committed references, and outgoing edges/targets/pins are equal.
- Literal current and historical content, occurrence partitions and commit lists,
  and selected-state/provenance fields are equal. Only result marker and grouping
  key names differ. No historical source is rewritten.
- Pending IDs and per-node pending states stay empty in the clean fixture.
  Repeat with an existing pending edit: its pending ID/state remains present;
  the projection rename must neither create nor clear pending state.
- Read operations preserve definition/index bytes and Git staging entries. Any
  implementation lock artifacts retain their existing location/behavior and do
  not become catalog data.

This evidence tests a code/projection rename. It does not permit actual definition
edits to be hidden by a “terminology-only” comparison.

## B. Reviewed definition edits, unchanged material revision

In a separate fixture, change an optional matching `Entity` declaration to the
matching `Model` form, after explicit non-material review. Retain `Revision: N`.
Test these exact states with valid catalogs:

| HEAD / index / working | Required pending evidence |
|---|---|
| Original / original / edited | ID pending; `pending_states: ["working"]` |
| Original / edited / edited | ID pending; `pending_states: ["index", "working"]` |
| Original / edited / original | ID pending; `pending_states: ["index"]`, even for working-selected reads |
| Edited / edited / edited after commit | No pending difference for that ID |

Before commit, committed reference remains `ID@N`; selected marker also remains N.
Pending metadata in retained reads must reflect the current states without changing
historical content. Where the edited record is a reviewable endpoint, status remains
pending under existing precedence, not fresh merely because its marker is unchanged.
After commit, both exact source states at revision N remain retrievable where retained;
there is no new material revision or inferred review approval.

Also check a reviewed title change with its matching index row: exact indexed
metadata differences remain pending. An inconsistent definition/index edit fails
validation rather than reporting cleanliness. Preserve existing new/deleted-ID and
pin-change behavior through regression coverage. No special terminology exemption,
byte normalization, or revision bump may suppress ordinary pending detection.

## Evidence budget

Use focused table-driven parser/projection checks, contract/HTTP-policy tests for
changed boundaries, and real Git preservation/pending/history fixtures. Viewer
filter/group behavior belongs in pure tests plus one or two real-browser smoke
checks for the affected exploration flow. Reuse existing tests; do not create one
browser test per acceptance clause. Follow VIEW-D21's prototype budget while
retaining direct preservation and revision-identity evidence. Record which checks
ran and which claims have only manual or pure-test evidence.

## C. Stored-index and path boundary

The migration inventory changes field names, not storage identity:

| Surface | Change allowed | Must remain unchanged |
|---|---|---|
| Active/archived `systura/*-index.tsv` and `systura/archived/*-index.tsv` type indexes | Documentation calls column 2 model | Four headerless columns: ID, model value, title, root-relative path; existing grouping values and paths |
| Definition/attachment directories and maintenance path arguments | `<model>` notation and diagnostics | Actual directory names, paths, safe-path constraints, and same-model maintenance restriction |
| `Record`, node results, occurrence metadata, viewer groups/filters | Attribute/key/label `model` | Group membership and ordering by the same values |
| Result envelope | `systura/2` | No new on-disk version or compatibility-driven index rewrite |

For the projection-only fixture in A, compare all active/archived type-index bytes
before/after, not just parsed row counts. Verify four columns with no header and
exact preservation of each ID's second and fourth fields. Compare definition paths
and the file inventory as well. The result marker must never appear as a new index
header, version column, directory, or model value.

Exercise relationship build and type reindex preview/apply on an already coherent
fixture: retain type-index bytes, grouping values, and definition locations. Use a
canonical fixture ordering so this check is not confused with existing reindex
sorting. A separate controlled stale-index fixture must repair its derived rows
from unchanged definition paths without relocating records or changing models.
Confirm that a maintenance path request into another model still fails.

For reviewed documentation edits in B and the real repository, retain an explicit
edit manifest. A reviewed title edit may change the definition heading and matching
index title under normal rules; it does not authorize changes to ID, model value,
path, or index layout. Compare those preserved fields independently of allowed
content/title diffs. Retained indexes and archived historical definitions stay
unchanged. No result-compatibility exception overrides these checks.
