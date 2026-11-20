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
- All ordinary write operations (`pin`, `revision`, `init-marker`, `build`,
  `change`, `retire`, `restore`, `reindex`) return `operation`, `changed`, `diffs`,
  and `applied`. State is `working`; scope and `operation.name` use the canonical
  operation name. The operation descriptor contains the explicit arguments and
  normalized conflict paths. No public `request` or `token` is returned.
- Without `--apply`: `effect: preview`, `applied: false`. `changed` is sorted
  root-relative paths; `diffs` maps each to a unified UTF-8 diff (an absent side
  uses `/dev/null`). The preview does not change model or index files.
- With `--apply`: `effect: write`, `applied: true`. The CLI computes and validates
  from this invocation's inputs, then publishes. No prior preview is required.
  Operation, changed paths, and diffs need not match an earlier preview; pending
  describes post-write state, not preview's pre-write state (see the
  [maintenance guide](../../systura-decisions-protocol/navigation-maintenance.md)).
  No-op proposals return empty changes and still recheck inputs. Explicit write
  mode does not imply that any bytes changed or that review is complete.
- Recovery: `recovered` (sorted restored paths), `journal` (Git-path location);
  state recovery. Missing journal is an explicit error, not invented success.

All successful read/preview results expose pending context; write results describe
post-write pending context. Every preview (build, authoring, maintenance) emits the
proposed working catalog's diagnostics; every apply emits the post-write working
catalog's. JSON object keys are sorted; diagnostic arrays sort by
location/line/code/edge, treating null as empty for ordering.
