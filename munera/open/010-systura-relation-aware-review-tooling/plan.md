# Plan — Relation-aware Systura review tooling

Governed by the committed design and task-owned propositions R11–R16 and
D17–D20 under `systura/task-010-relation-aware-reviews/`. This plan selects
how to implement them; it does not alter those governing choices.

## Approach

Extend the existing production tooling (`scripts/systura_review.py`,
`scripts/systura_assessments.py`, `scripts/systura_versions.py`) in place,
per D17's layering:

- **Typed internal model (D17, R11, R12).** Introduce one internal stream
  identity `(source ID, relation, target ID)` and a relation policy table
  (allowed outcomes, status vocabulary). Normalize schema-1 events to
  `depends-on` at interpretation time only; original event bytes and objects
  are never rewritten. All new persisted events are schema 2 with an explicit
  `relation` field. Predecessor/supersession, conflict detection, atomic
  publication, locking, and retention validation are reused unchanged and
  enforced per typed stream: schema-2 dependency reviews may supersede
  schema-1 dependency tips in the same stream; cross-relation and
  cross-stream predecessors are rejected.

- **Assess extension (D18, R11, R15).** Add optional
  `--relation depends-on|addresses` (default `depends-on`) to `assess`.
  Enforce relation-specific outcomes: valid/invalid for dependencies,
  appropriate/not-appropriate for Addresses. Both relations require current
  committed endpoints and a currently declared authored edge of that relation
  (read from authoritative definitions, not the cached edge index, per R13).
  Validation failures occur before publication. `current`, `resolve` remain
  unchanged; `history` returns original immutable event objects.

- **Review-need derivation (R13).** Reuse D12/D16 committed first-parent
  endpoint versions. Either endpoint change stales relation reviews; every
  new requirement version (including Unknown completion and wording
  correction) stales direct Addresses reviews from all addressing decisions,
  including retired sources. Pending staged/worktree endpoint states block
  current review recording. Removed/retargeted relationships retain
  separately discoverable typed history via `history`.

- **Separate report command (D19, R14, R15).** Keep `check` dependency-only
  with existing fields and 0/1/2 exits, adding `scope: "depends-on"`. Add a
  read-only `report` command: exit 0 for any valid report (including
  outstanding needs), exit 2 for malformed state/operational failure; no
  global `clean` field. Output includes `scope: "relation-aware-reviews"`,
  HEAD, pending proposition IDs, assessment counts/pending flags, and
  separate `dependencies` and `reconsiderations` arrays with per-entry
  source, relation, target, both lifecycle statuses, committed endpoint refs
  (null for uncommitted additions), tip and uncommitted tip IDs. Status
  vocabulary and precedence follow D19 exactly (pending endpoint > multiple
  tips > missing tip > changed basis > matching outcome). Dependency
  affected_paths remain unchanged and exclude Addresses. Inactive
  assessed-or-previously-committed relationships are reported as typed
  triples in separate arrays; retired-source governance blocking is stated
  unresolved.

- **Verification (D20, R16).** Extend the existing real temporary-Git
  fixture tests in `tests/test_systura_review.py` (or a sibling suite) with:
  shared-endpoint dual relations, multiple addressing decisions, Unknown and
  wording changes, decision changes, retired sources, restoration, unrelated
  changes, removed edges, adverse outcomes, concurrent tips, mixed-schema
  retention (byte-identical schema-1 events), CLI subprocess JSON/exit
  assertions, interrupted/contended publication, and rewrite/merge-drop
  fail-closed cases. No mocked Git. Build an acceptance matrix mapping each
  R11–R16 criterion to a named test or documented verification; record exact
  commands and results in implementation.md.

- **Documentation (R16).** Update `systura-protocol/revision-tooling.md` and
  `systura/systura/revision-tooling.md` independently (each complete on its
  own) with relations, schema compatibility, invocation, statuses, durability,
  exit scope, and the explicit note that older tools do not support schema-2
  events. Update D16's selected-design implementation status only after
  verification. Keep every Markdown document below 1,000 words; validate
  links, indexes, and relationship output; rerun version, review,
  relationship, structural, and navigation suites.

## Key decisions (planning level)

- Implement production code in-place; a sibling real-Git acceptance suite and task
  artifact validator keep verification separate. No new dependencies (Python 3.10+
  stdlib only). Run `python3 -m unittest discover -s tests -p 'test_systura_*.py'`,
  not pytest.
- Relation policy is a small data table, not parallel code paths, so conflict,
  durability, and retention logic stay single-sourced (D17 consequence).
- `report` shares derivation code with `check` but owns its own serializer so
  legacy `check` output stays byte-stable apart from the added `scope` field.
- Tests may author hypothetical judgments only in isolated fixtures; no live
  assessments are created or approved in this task (D20).

## Risks

- **Schema-1 rewriting by accident**: any code path serializing interpreted
  events back to storage. Mitigation: retention tests compare committed bytes.
- **Cross-relation supersession leaks**: predecessor validation must key on
  typed stream identity. Mitigation: explicit rejection tests both directions.
- **Breaking legacy check consumers**: adding `scope` is the only check
  change; regression tests pin existing fields/exits.
- **Edge-index vs authoritative definitions divergence** for Addresses edge
  discovery: R13 mandates authoritative definitions; retired/archived
  definitions must still be readable for retired-source visibility.
- **Report mistaken for governance verdict**: no `clean` field, no exit-1
  gate; evidence-pending flags qualify reviewed status (R14).
- **Unresolved retired-source blocking policy**: must remain stated as
  unresolved in output and docs, not silently decided either way (design
  non-goal).
- **Word-count pressure** on the two usage documents after additions; may
  require ramora-style splitting while keeping independence.

## Slice order

1. **Typed stream model** — internal relation/stream identity, policy table,
   schema-1 interpretation, schema-2 event shape, typed supersession and
   conflict rules, with real-Git unit coverage.
2. **Assess extension** — `--relation` flag, outcome enforcement, authored
   edge + committed-endpoint validation, fail-before-publish, CLI tests.
3. **Review-need derivation** — relation-specific staleness, retired-source
   visibility, pending-state blocking, removed-edge history retention.
4. **Report command + check scope field** — D19 output shape, statuses,
   precedence, exits; legacy check regression pinning.
5. **Acceptance fixtures and matrix** — remaining D20 scenarios, mixed-schema
   retention, publication-safety cases, R11–R16 acceptance matrix, full suite
   reruns.
6. **Documentation and validation** — both usage representations, D16 status,
   link/index/word-count validation, final evidence record.

Verification passed after runtime changes and after acceptance/docs work; results
are recorded in implementation.md. No commits are made in this user-requested pass.
Report includes never-assessed historical edges from all retained HEAD ancestors;
check preserves its existing inactive-pair projection. Retention compares raw Git
blob hashes to reject newline-only byte mutations. Atomic publication is a shared
helper exercised directly under the real writer lock.
