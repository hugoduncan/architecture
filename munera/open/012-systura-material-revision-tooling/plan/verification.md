# Planned contract verification and repository smoke

These are named future tests/assertions, not passing evidence. Use real temporary Git
repositories and subprocess CLI calls; no mocks of Git, locks or publication. Read
capture races are coordinated in-process by mutating real repository state between
`capture.read_capture` and `capture.recheck` (no production test hook). Retain applicable
existing safety regressions while replacing obsolete SHA/event expectations.

## Follow-up coverage

| Test name (slice) | Required observation |
|---|---|
| `preview_cross_process_round_trip` (S4) | Save stdout outside scan; independent apply reconstructs exact proposal from request; preview writes nothing |
| `preview_manifest_stale_inputs` (S4) | Source-only bytes, target, staged blob/index, catalog addition, conflict bytes, retained ref movement with unchanged HEAD/index each refuse |
| `preview_tamper_and_replay` (S4) | Modified request/token, wrong command/root/args, omitted saved conflict input and consumed preview fail; no-op does not allocate |
| `init_marker_bounded_preparation` (S1/S4) | New unindexed or correctly indexed draft becomes a complete valid proposal; ordinary reads, extra unnumbered draft, malformed marker, staged unnumbered draft and retained ID fail |
| `explicit_source_review` (S4) | Missing affirmation/classification fails; pending exact non-material/prepared/new source supported; dirty target fails |
| `prepared_revision_no_double_allocation` (S4/S5) | Other retained/pending allocations considered; repeated preparation requires explicit prepared number; pinning retains it; opposite lifecycle needs commit |
| `known_conflict_identity_scope` (S2–S5) | Non-edge allocation conflict blocks; resolve/exact/history/current/status/pin reject matching identities; malformed JSON/duplicate identities fail; unrelated revision resolution succeeds |
| `adoption_unnumbered_sibling` (S2) | Sibling continuing after adoption stays pre-numbering; mixed merge fails, fully numbered merge succeeds regardless of timestamps |
| `adoption_multiple_roots` (S2) | Independent complete adoptions and numbered merge succeed; no arbitrary earliest root selected |
| `adoption_catalog_corruption` (S2) | Initial malformed attempt, partial adoption, incomplete indexes, later removed marker, model disappearance fail; valid prehistory/empty model remain distinct |
| `adoption_historical_move_archive` (S2) | Historical index paths retrieve old/new locations without resetting lineage |
| `numbered_resolution_multiple_states` (S2) | Two same-number pin states succeed with all provenance; full commit selects each exactly; unknown/absent/mismatch/unavailable remain distinct |
| `replacement_objects_ignored` (S2) | Replace ref leaves original retained content/provenance unchanged; replacement-only synthetic selector and mismatched ID/N fail; shallow/graft refusal remains |
| `snapshot_races_both_states` (S6; `tests/test_systura_capture.py`, state-independent capture) | HEAD movement, raw/staged index changes, canonical additions including ignored/unindexed, deletion/replacement and same-size/restored-mtime byte edits fail for head and working |
| `snapshot_pending_separation` (S3/S6) | Staged-only/working-only/new IDs, HEAD immutable content and null committed reference; empty-valid vs missing/invalid model |
| `json_cli_contracts` (S2–S6) | Documented command examples/root placement, schema keys/kinds, content omission, sorted output, structured usage failures, success 0/error 2 |
| `status_lifecycle_and_precedence` (S3) | Retired source/target with fresh/stale/unassessed/pending; malformed/unavailable/conflict errors outrank pending; separate dependencies/addresses, all endpoint fields |
| `shared_publication_and_recovery` (S4/S5) | Build, revision, pin and maintenance use one lock/journal; contention, failed validation, interrupted writes, unsafe/later-edit recovery refusal |

Also retain the full acceptance-design families: Refines multiple-parent/cross-entity/
archive cycles; local A→B→C propagation; rewrite/squash retention; pin-preserving
navigation; malformed historical event JSON ignored; complete independent JSON consumer.
Tests above supplement rather than replace each R19–R27 satisfaction criterion.
The completed S7 acceptance matrix must map individual criteria to actual test names
and results; if names change, update this mapping, not claim planned names ran.

Additional [reconciled-plan follow-up cases](follow-up-verification.md) freeze retained
pending-context and bounded reindex assertions. These also require real-Git subprocess execution.

## Actual-repository smoke matrix (S7)

After code/test/doc commits, select one clean actual-repository snapshot H. Record full
H, `git status --porcelain=v1` including untracked files, index checksum, platform,
Python and Git versions, exact commands, exits and structured output summaries. Keep
captures outside the repository until checks finish; append evidence afterwards.
All commands use explicit `--root`, no writes, no pin changes or live approvals.

| Command | Recorded evidence |
|---|---|
| `validate --state head` and `relationships check --state head` | Complete indexed entities/counts, incomplete-link diagnostics, TSV equality |
| `find R6 --id`, `node R6 --content` | Correct selected definition and incoming/outgoing kinds |
| `graph --state head` and `graph --state working` | Complete nodes/edges including isolated/retired/Refines, deterministic bytes on repeat, empty pending IDs on clean H |
| `current R6`, `current D4` | Committed revision/reference, active vs archived metadata; D4 is archived, not missing |
| `resolve R6@1`, `history R6`, `history D4` | Recorded revision-1 occurrence counts/commits/paths/pins; no representative guessed |
| `resolve R6@1 --commit BASELINE --content` | BASELINE = verified full commit resolved from recorded adoption `33f57a7`; verify indexed R6 marker/path there before asserting outcome |
| `status --all --state head` and working | Outstanding existing and new-task bases honestly reported; no clean/approval verdict |

`relationships` above means `python3 scripts/systura_relationships.py`; other rows use
`systura_review.py`. Resolve abbreviations to full SHAs for evidence, not CLI exact
selectors. Derive expected totals from H and compare original unresolved edges with
baseline-adoption documents; do not hard-code 63/90/22 as present totals. Hash assessment
JSON and inspect preexisting unresolved/adverse relationship/prose bytes before/after.
Record nonmutation including Git index and full final status. A failed check remains
failure until repaired/re-run; do not relax checks or author pins for acceptance.

Run every `tests/test_systura_*.py` suite to completion and record command, count,
elapsed time, exit and failures/re-runs. No killed suite or old-parser run proves
conformance. Only after successful implementation review run knowledge extraction;
this plan-follow-up pass neither runs that workflow nor closes the task.
