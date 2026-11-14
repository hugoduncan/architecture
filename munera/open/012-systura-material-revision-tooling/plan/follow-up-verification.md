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
| `retained_capture_races` | Coordinated HEAD/symbolic target, retained ref/history configuration, index/backing entries, conflict bytes or working file-set/byte change during lookup fails `capture-race`; no partial occurrences |
