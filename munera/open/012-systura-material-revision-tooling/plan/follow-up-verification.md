# Reconciled-plan follow-up verification

Planned real-Git subprocess cases, not executed evidence. Assert JSON envelopes,
exit 0/2 and nonmutation of definitions/index/Git index in each case. Apply failures
also leave all proposal destinations unchanged. Use current command spellings in
[CLI](cli.md); preserve the broader [verification matrix](verification.md).

## Retained-read context (S2)

Run each applicable case for `resolve ID@N`, exact `--commit FULL_SHA` selection,
and `history ID`, with and without `--content`.

| Test name | Required observation |
|---|---|
| `retained_pending_clean` | Valid retained occurrence plus valid equal current catalogs returns pending `[]`; historical paths/pins/content are unchanged |
| `retained_pending_staged_only` | Stage a valid unrelated same-revision edit, restore working bytes to HEAD without staging: success includes that unrelated ID; selected occurrence remains historical |
| `retained_pending_union` | Valid working-only edits, indexed new IDs and coherent deletions contribute IDs from all current states, including IDs absent from selected history |
| `retained_pending_invalid_context` | Valid selected occurrence with unrelated malformed working marker fails `invalid-catalog`, input_state working; staged-only malformed marker fails with index attribution; absent current model fails `missing-model`; no occurrences or verified pending claim |
| `retained_history_error_separation` | With valid current context, missing retained object fails `history-unavailable`; corrupt numbered retained catalog fails `invalid-catalog`, retained attribution/commit; absent revision and exact mismatch keep their distinct codes |
| `retained_capture_races` (`tests/test_systura_capture.py`) | Coordinated HEAD/symbolic target, retained ref/history configuration, index/backing entries, conflict bytes or working file-set/byte change during lookup fails `capture-race`; no partial occurrences |

## Reindex preparation (S1/S5)

| Test name | Required observation |
|---|---|
| `reindex_manual_title_preparation` | Change only working heading; prior index/canonical incoming labels retain old title. Preview repairs metadata/labels with original pins/markers and reports target pending; apply reports target plus repaired definition sources pending |
| `reindex_manual_move_preparation` | Move within entity/type/lifecycle without updating index/links; absent old path plus unique ID is admitted; prior origin correctly rebases outgoing and repairs active/archived incoming links |
| `reindex_numbered_unindexed_addition` | Unique new ID at 1 is admitted and pending with no committed reference; derive row/edges. Reject missing/malformed marker, new ID at another number and retained-ID reuse |
| `reindex_staged_drift_rejected` | Stage only title or move or new definition, leaving stale indexes/links: preview/apply fails with index input attribution despite repairable working state; a fully coherent staged edit succeeds and contributes pending |
| `reindex_malformed_marker_rejected` | Working missing/duplicate/malformed marker fails before preview/publication; it is not repaired by reindex |
| `reindex_prior_ownership_rejected` | Malformed/duplicate rows, conflicting old-path owner, missing old row/index for HEAD ID, missing formerly indexed ID, entity/type reassignment, lifecycle/index mismatch and symlink fail without mutation |
| `reindex_pending_projection` | Stale working row alone marks its ID pending before repair, not after apply when bytes/metadata equal HEAD; staged-only valid edit remains pending; TSV-only drift adds no IDs |
| `reindex_complete_proposal_required` | Bad target/pin, duplicate triple, unsupported affected navigation or Refines cycle prevents preview/write even with otherwise admitted drift |
| `reindex_capture_and_idempotence` | Raw prior-row, old-path absence, definition, staged or ref change invalidates saved preview; successful apply preserves unrelated bytes and Git index; repeated preview is no-op without allocation, including after a coherent prepared lifecycle transition |

For admitted definition/type-index/navigation drift, ordinary current/graph/validate
and retained reads still reject the same pre-repair input. Derived TSV drift alone
is not a structural-read failure (relationship `check` still detects it). Commit a drifted numbered catalog in a separate
fixture: historical validation rejects it, never invokes the preparation adapter.
