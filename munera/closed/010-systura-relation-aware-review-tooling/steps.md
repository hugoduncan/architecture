# Steps — Relation-aware Systura review tooling

Verified 2026-11-13; see [matrix](acceptance-matrix.md). Open, uncommitted.

## Slice 1 — Typed stream model (D17, R11, R12)

- [x] Read current stream/event handling in `scripts/systura_assessments.py`
      and `scripts/systura_review.py`; note where stream identity, schema,
      predecessor, and conflict logic live (record in implementation.md).
- [x] Add a relation policy table: `depends-on` → valid/invalid,
      `addresses` → appropriate/not-appropriate; reject unsupported relations.
- [x] Extend internal stream identity to `(source ID, relation, target ID)`;
      interpret schema-1 events as `depends-on` without touching stored bytes
      or returned original objects.
- [x] Define schema-2 event shape with explicit `relation` plus D16 fields;
      all new writes are schema 2.
- [x] Enforce typed supersession: schema-2 dependency events may supersede
      schema-1 tips in the same stream; reject missing, cyclic,
      cross-stream, and cross-relation predecessors.
- [x] Keep conflict detection (multiple tips) per typed stream; concurrent
      tips remain conflicting until superseded in their own stream.
- [x] Verify retention/rewrite/merge-drop validation still covers schema-2
      events across all HEAD ancestors and merge parents.
- [x] Add real-Git tests: dual-relation shared endpoint yields two
      independent streams; schema-1 byte retention; cross-relation
      supersession rejection both directions.
- [x] Run `python3 -m unittest discover -s tests -p 'test_systura_*.py'` — all suites pass.

## Slice 2 — Assess extension (D18, R11, R15)

- [x] Add `--relation depends-on|addresses` to `assess`, defaulting to
      `depends-on`; keep `--root` placement and JSON conventions.
- [x] Enforce relation-specific outcomes; unknown or mismatched outcomes are
      errors, not conversions; failures publish nothing.
- [x] Require current committed endpoints and a currently declared authored
      edge of the selected relation, read from authoritative definitions
      (not the cached edge index), for both relations.
- [x] Block recording when endpoints are new, dirty, staged, deleted, or
      structurally malformed.
- [x] Confirm `current`/`resolve` unchanged; `history` returns original
      immutable event objects including schema-2 relation fields.
- [x] Add CLI subprocess tests: legacy dependency invocation (no --relation)
      still works and writes schema 2; Addresses assess with each outcome;
      rejection cases (bad relation, bad outcome, no declared edge, pending
      endpoint) with exit/JSON assertions.
- [x] Run full test suites — pass.

## Slice 3 — Review-need derivation (R13)

- [x] Stale relation reviews when either committed first-parent endpoint
      version changes; include title/path change, retirement, and identical
      restoration in separate commits as basis changes.
- [x] Trigger direct Addresses reconsideration for every new requirement
      version, including Unknown completion and wording corrections, across
      all addressing decisions including retired sources.
- [x] Ensure unrelated commits/reviews do not revise endpoints or stale
      unrelated streams; confirming an unchanged decision against a changed
      requirement rewrites nothing and clears no other reviews.
- [x] Retain separately discoverable typed history for removed or retargeted
      relationships (via history, not report fabrication).
- [x] Add real-Git tests for each staleness trigger, retired-source
      visibility, unrelated-change isolation, and removed-edge history.
- [x] Run full test suites — pass.

## Slice 4 — Report command and check scope (D19, R14, R15)

- [x] Add `scope: "depends-on"` to `check` output; pin all other existing
      fields and 0/1/2 exit semantics with regression tests.
- [x] Implement read-only `report`: exit 0 for valid report (even with
      outstanding needs), exit 2 for malformed state/operational failure;
      no global `clean` field, no exit-1 gate.
- [x] Emit `scope: "relation-aware-reviews"`, HEAD, pending proposition IDs,
      assessment count, `assessment_changes_pending`, and separate
      `dependencies` and `reconsiderations` arrays.
- [x] Per entry: source, relation, target, both lifecycle statuses, current
      committed endpoint refs (null for uncommitted additions), tip event
      IDs, uncommitted tip IDs.
- [x] Implement status vocabulary (unassessed, pending,
      conflicting-assessments, reviewed; needs-review / needs-reconsideration
      for changed bases; invalid / not-appropriate for adverse matches) with
      D19 precedence: pending endpoint > multiple tips > missing tip >
      changed basis > matching outcome.
- [x] Flag evidence-pending reviewed status as non-durable; never present a
      working-tree review as committed evidence.
- [x] Keep dependency `affected_paths` unchanged and cycle-safe; exclude
      Addresses from traversal; reconsiderations carry no transitive paths.
- [x] Report inactive assessed-or-previously-committed relationships as typed
      triples in separate arrays; include retired sources/targets; state
      retired-source governance blocking as unresolved.
- [x] Add real-Git CLI tests for report shape, statuses, precedence, exits,
      shared-endpoint independence, and non-durable working-tree evidence.
- [x] Run full test suites — pass.

## Slice 5 — Acceptance fixtures and matrix (D20, R16)

- [x] Add remaining acceptance scenarios not yet covered: multiple
      addressing decisions, decision content changes, adverse outcomes,
      concurrent tips with explicit per-stream supersession, interrupted
      publication non-overwrite, lock contention fail-safe, rewrite/deletion
      and merge-dropped evidence fail-closed, branches/merges.
- [x] Verify mixed-schema histories validate with schema-1 bytes retained
      exactly (byte comparison of committed events).
- [x] Exercise the full command surface via subprocesses with explicit
      JSON/exit assertions; no mocked Git.
- [x] Write the acceptance matrix mapping every R11–R16 satisfaction
      criterion to a named test or documented verification; store it as a
      task artifact (e.g. `acceptance-matrix.md` in this task directory).
- [x] Rerun existing version, review, relationship, structural, and
      navigation suites; record exact commands and results in
      implementation.md.
- [x] Confirm no live assessments were created or approved; all existing
      assessment JSON under `systura/assessments/` is byte-identical.

## Slice 6 — Documentation and validation (R16)

- [x] Update `systura-protocol/revision-tooling.md`: relations, schema-1/2
      compatibility, assess/report invocation, status vocabulary, durability,
      exit scope, explicit older-tool schema-2 non-support; independent of
      the development copy.
- [x] Update `systura/systura/revision-tooling.md` with the same coverage,
      independently complete.
- [x] Update D16's implementation status (and any index entries) only after
      verification; retain old events and exact citations.
- [x] Document remaining unresolved items: retired-source governance
      blocking, normative-support tracking, abbreviation repair; no universal
      R6/R7/R8/R10 or measured-benefit claims.
- [x] Validate: all Systura Markdown files below 1,000 words; relative links
      resolve; indexes and relationship output validate
      (`python3 scripts/systura_relationships.py build && ... check`).
- [x] Final implementation.md entry: evidence summary, commands, results,
      limitations, deviations.
- [x] Update `mementum/state.md` with the task-010 outcome.
