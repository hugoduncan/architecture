# Operation payloads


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
  metadata contains historical `model,type,title,lifecycle,location` (no current/pending
  substitution); outgoing is the historical edge array. Add `content` only if asked.
  Group only identical definition bytes AND indexed metadata/outgoing edges, keeping
  every commit. Sort by revision, location, then first sorted commit. Missing required
  history is an error, not an `exact_available: false` placeholder or guessed content.
- `status`: `id` (null for `--all`), and separate `dependencies` and `addresses` arrays. Entry: edge fields plus
  `source_revision`, `target_revision`, `source_committed_revision`,
  `target_committed_revision`, `source_lifecycle`, `target_lifecycle`, `source_pending`,
  `target_pending`, `status`, `comparison`, `reason`. Selected revisions and committed
  revisions remain distinct; new committed revisions are null. Status only
  `pending|unassessed|stale|fresh`. Comparison = `missing|match|mismatch|no-committed-target`;
  compares pin to committed target. Errors precede pending, then unassessed, mismatch,
  match. Retired is lifecycle metadata, never a freshness status.
- All previews: `operation`, `request`, `token`, `changed`, `diffs`, `applied: false`.
  `changed` is sorted root-relative paths; `diffs` maps each to unified UTF-8 diff
  (absent side uses `/dev/null`). Request schema is in [input boundaries](compatibility.md).
- Apply: `operation`, `token`, `changed`, `diffs`, `applied: true`; state working.
  Operation/token/changed/diffs must match preview; pending describes post-write state,
  not preview's pre-write state (see [maintenance guide](../../systura-decisions-protocol/navigation-maintenance.md) for repair-only differences).
  No-op proposals return empty changes, still
  recheck inputs; never allocate again implicitly.
- Recovery: `recovered` (sorted restored paths), `journal` (Git-path location);
  state recovery. Missing journal is an explicit error, not invented success.

All successful read/preview results expose pending context; write results describe
post-write pending context. Every preview (build, authoring, maintenance) emits the
proposed working catalog's diagnostics; every apply emits the post-write working
catalog's. JSON object keys are sorted; diagnostic arrays sort by
location/line/code/edge, treating null as empty for ordering.
