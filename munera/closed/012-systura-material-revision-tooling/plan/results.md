# Frozen result schemas

## Common envelope and diagnostics

Every non-help response has `format: "systura/1"`, `repository` (absolute root),
`head` (captured full SHA), `state` (`head|working|retained|recovery`), `scope`,
`effect` (`read|preview|write|recovery`), `pending` (sorted ID array), and `diagnostics`.
Before root/HEAD/state are established their values may be null on errors only.
Error: add `error: {code, message, detail}`; `detail` is an object, possibly empty.
No success payload on error. On successful apply, scope is the base operation (pin, revision, init-marker, build,
change, retire, restore or reindex); previews use the same base scope. Scope otherwise
is command name except `graph: complete`,
`status: relationship-freshness`, and `check: relationship-index`.

Diagnostic: `{code, severity, message, id, source, kind, target, location, line,
commit}`; non-applicable values null; severity = `incomplete|error`. Locations are
root-relative paths and line numbers are 1-based. Malformed/unavailable basis errors
identify the affected edge here and in `error.detail`; invalid edges are not ordinary
status entries. Stable error codes include `usage`, `invalid-catalog`, `index-drift`,
`unknown-id`, `revision-unavailable`, `history-unavailable`, `exact-mismatch`,
`known-conflict`, `invalid-conflict`, `capture-race`, `stale-preview`,
`writer-busy`, `recovery-required`, `unsafe-recovery`, `missing-model`,
`prepared-revision-required`, `invalid-pin`, `invalid-revision`, `invalid-init`, `invalid-maintenance` (authoring/maintenance precondition
failures; `detail.reason` names the rule). Details carry specific reasons.
Missing review pins yield `incomplete-pin`, not errors. No `clean`/approval field.

## Records and relationships

Node: `{id, entity, type, title, revision, lifecycle, location, committed_revision,
committed_reference, pending, pending_states}`. Type is `requirements|decisions|qualities`;
lifecycle `active|retired`. `revision` is the selected catalog marker; committed fields
come only from captured HEAD (`ID@N` reference). The committed fields are null for uncommitted new IDs; selected revision is not null.
`pending` is boolean; `pending_states` contains `index` and/or `working` when that
catalog's exact definition or indexed metadata differs from HEAD. A staged-only change
therefore remains pending even when the selected working record equals HEAD.

Edge: `{source, target, kind, pin, reviewable}`. All six kinds are exactly `addresses`,
`affects`, `depends-on`, `refines`, `related-to`, `replaces`. Pin is integer or null;
only addresses/depends-on are reviewable. Refines points child→parent. Arrays sort
nodes by ID and edges by `(source, kind, target)`; no inferred inverse/transitive edges.

Pending IDs include new/deleted IDs from the union of validated states. This is
repository-wide even for resolve/history; occurrences remain purely historical.
[Retained-read capture](snapshots.md#retained-reads-required-current-context) defines
required current validation, error attribution and rechecks. On errors `pending: []`
is an unverified placeholder, never a cleanliness claim; no partial result is returned. A selected
state does not acquire nodes from another state. If `current ID --state head` names
an ID existing only in index/working, return `node: null`, `committed_revision: null`,
`committed_reference: null`, `pending: [ID,…]`, and `pending_record` from working
(or index if absent there). `pending_record` adds `record_state: working|index`.
This is the only current-only null-node case; find/node on a missing selected ID fail.
Unknown IDs absent from all three states fail.

## Operation payloads

- `current`: `node`, `pending_record` (normally null), `committed_revision`,
  `committed_reference` as above. Working selection requires a working record.
- `find`: `query`, `match: id|title-substring`, `results` (node array). Empty title
  matches succeed; exact unknown IDs fail. `node`: `node`, `incoming`, `outgoing`;
  add `content` (exact UTF-8 definition string) only with `--content`.
- `graph`: `nodes`, `edges`, `reviewable_kinds: ["addresses","depends-on"]`.
  Scope complete; empty valid catalogs have empty arrays. No content/freshness fields.
- `validate` / relationship `check`: `node_count`, `edge_count`, `reviewable_count`,
  `incomplete_count`; check adds `index_matches: true` or returns `index-drift`.
  Validate does not require derived relationship TSV equality or resolve retained pins.
- `resolve`: `id`, `revision`, `selector_commit` (null absent), `occurrences`.
  `history`: `id`, `occurrences`, `pre_numbering_commits` (sorted full SHAs).
  Occurrence: `{id, revision, commits, metadata, outgoing, exact_available: true}`;
  metadata contains historical `entity,type,title,lifecycle,location` (no current/pending
  substitution); outgoing is the historical edge array. Add `content` only if asked.
  Group only identical definition bytes AND indexed metadata/outgoing edges, keeping
  every commit. Sort by revision, location, then first sorted commit. Missing required
  history is an error, not an `exact_available: false` placeholder or guessed content.
- `status`: separate `dependencies` and `addresses` arrays. Entry: edge fields plus
  `source_revision`, `target_revision`, `source_committed_revision`,
  `target_committed_revision`, `source_lifecycle`, `target_lifecycle`, `source_pending`,
  `target_pending`, `status`, `comparison`, `reason`. Selected revisions and committed
  revisions remain distinct; new committed revisions are null. Status only
  `pending|unassessed|stale|fresh`. Comparison = `missing|match|mismatch|no-committed-target`;
  compares pin to committed target. Errors precede pending, then unassessed, mismatch,
  match. Retired is lifecycle metadata, never a freshness status.
- All previews: `operation`, `request`, `token`, `changed`, `diffs`, `applied: false`.
  `changed` is sorted root-relative paths; `diffs` maps each to unified UTF-8 diff
  (absent side uses `/dev/null`). Request schema is in [publication](publication.md).
- Apply: `operation`, `token`, `changed`, `diffs`, `applied: true`; state working.
  Operation/token/changed/diffs must match preview; pending describes post-write state,
  not preview's pre-write state (see [reindex](reindex.md) for repair-only differences).
  No-op proposals return empty changes, still
  recheck inputs; never allocate again implicitly.
- Recovery: `recovered` (sorted restored paths), `journal` (Git-path location);
  state recovery. Missing journal is an explicit error, not invented success.

All successful read/preview results expose pending context; write results describe
post-write pending context. Every preview (build, authoring, maintenance) emits the
proposed working catalog's diagnostics; every apply emits the post-write working
catalog's. JSON object keys are sorted; diagnostic arrays sort by
location/line/code/edge, treating null as empty for ordering.
