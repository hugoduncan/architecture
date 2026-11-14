# Steps

## S1 — Shared catalog/link model + parsing (R19, D25)

- [ ] Create `scripts/systura_catalog.py`: numbered-catalog model — definition records
      (id, entity, type, title, revision, lifecycle, location) parsed from committed,
      staged, or worktree state; exactly-one `Revision: N` marker validation
      (reject zero/negative/leading-zero/nondecimal/duplicate/missing in numbered catalogs).
- [ ] Add typed-edge model: Depends on/Addresses with optional final-@ pin split
      (IDs containing @ split at final @), logical ID kept separate from pin;
      unpinned edges explicit as `pin: null`; unpinned requirement-only Refines kind.
- [ ] Rewrite `scripts/systura_relationships.py` on the shared model: reject malformed
      pins, wrong endpoint kinds, invalid targets/titles/paths/types, duplicate logical
      triples (even with differing pins), symlinks, unindexed definitions, fenced
      pseudo-assertions as live edges.
- [ ] Implement Refines validation: requirement→requirement only; reject pins,
      self-links, and cycles in the Refines subgraph including archived/cross-entity
      records; allow multiple parents without inferring transitive edges.
- [ ] Keep sorted three-column relationship TSV as pin-free logical projection;
      structural build/check emits incomplete-link (missing pin) diagnostics and
      never authors pins.
- [ ] Write `tests/test_systura_catalog.py` covering the Catalog/grammar acceptance
      family (marker variants, final-@ split, mixed pinned/unpinned, invalid inputs,
      duplicates, fenced examples, symlinks, old-index drift, Refines cases) with
      real temporary Git repos.
- [ ] Run S1 tests to completion; append S1 record to implementation.md; commit.

## S2 — Retained-occurrence history (R20, D26)

- [ ] Rewrite `scripts/systura_versions.py`: per-invocation retained-occurrence index
      over `git rev-list --all` with per-commit tree lookup, grouping exact states
      per (id, revision); record historical paths.
- [ ] Implement frozen adoption-boundary algorithm: pre-numbering ancestry reported
      and excluded without error; post-boundary missing/malformed marker fails closed
      naming the commit; shallow/grafted/replace objects → `history-unavailable` error.
- [ ] Implement `current <ID> --state`, `history <ID>`, `show <ID> --revision N
      [--commit SHA]` per frozen JSON contracts; multiple exact states at one number
      require `--commit`; no guessed representative, no SHA fallback.
- [ ] Write `tests/test_systura_history.py`: Retained occurrences, History boundary,
      and Rewritten topology families (rebase/cherry-pick/merge unchanged revision,
      squash retaining vs losing refs, stable identity, unavailable history fails).
- [ ] Run S2 tests to completion; append S2 record; commit.

## S3 — Freshness status (R21, D29)

- [ ] Implement `status <ID>` / `status --all`: direct edge statuses
      fresh/stale/unassessed/pending/unavailable/invalid/retired-endpoint with
      precedence per `systura-protocol/review-reporting.md`; no transitive staleness,
      no approval, no inference of source review from matching target numbers.
- [ ] Write `tests/test_systura_status.py`: Current/pending, Local propagation
      (A→B→C basis-only stop, material intermediate change, higher-but-not-current pin,
      cycles without inferred approval) and Report honesty families (precedence,
      retired endpoints, adverse prose with matching pins, no event dependence).
- [ ] Run S3 tests to completion; append S3 record; commit.

## S4 — Guarded authoring/publication + interface break (R22, R24, D27, D28)

- [ ] Implement shared publication helper: stateless preview token
      `sha256(head + "\0" + index-hash + "\0" + canonical_json(op))`; apply recomputes
      all inputs and refuses on any change (`stale-preview` error); atomic write with
      interrupted-write recovery journal.
- [ ] Implement `--known-conflict FILE` input (frozen JSON shape); matching
      (source, kind, target) blocks the operation with `known-conflict` error;
      no automated conflict discovery.
- [ ] Implement `preview-pin`/`apply-pin`: explicit current committed non-pending
      target and caller affirmation required; dirty-target refusal; pending until
      user commits; replacement never inferred.
- [ ] Implement `preview-revision`/`apply-revision` (caller-supplied materiality) and
      `init-marker` for new definitions; pending reviewed-source edits supported.
- [ ] Implement `recover`: guarded recovery of interrupted publication; refuse when
      later edits touched affected files.
- [ ] Remove live event-ledger reads/writes and old `assess`/event-`check`/SHA
      `resolve` command paths; old commands exit 2 with usage error; historical
      assessment JSON untouched byte-for-byte and never parsed as live state.
- [ ] Update `scripts/systura_assessments.py` scope accordingly (historical JSON
      read-only preservation; no live writes).
- [ ] Write `tests/test_systura_authoring.py`: Explicit authoring and Publication
      families (preview nonmutation, token/HEAD/refs/index rechecks, two concurrent
      writers, failed validation, interrupted writes, recovery refusal after later
      edits) plus Breaking interface family (old commands rejected, structured
      errors/exits, history requires ID, old events untouched/ignored).
- [ ] Run S4 tests to completion; append S4 record; commit.

## S5 — Navigation/lifecycle preservation (R23)

- [ ] Update `scripts/systura_navigation.py` and `scripts/systura_maintain.py`:
      pin-preserving title/path repair and reindex; pinned/unpinned incoming labels;
      archives, custom labels, examples, exact citations; unsupported syntax errors;
      separate retire/restore revision allocation; no automatic redirects or pin
      advancement; ledger-free.
- [ ] Update `tests/test_systura_maintain.py`: Navigation/lifecycle family; assert
      source pin bytes unchanged through repair/reindex.
- [ ] Run S5 tests to completion; append S5 record; commit.

## S6 — Discovery + graph export (R26, R27, D32)

- [ ] Create `scripts/systura_graph.py`: snapshot capture per frozen plan (HEAD via
      `git show`/`ls-tree` only; working state with pre/post HEAD+index-listing+file-stat
      recheck; `capture-race` error on change; pending IDs from HEAD/index/worktree
      comparison without mixing staged bytes).
- [ ] Implement `find` (exact `--id` lookup; literal case-insensitive title substring;
      miss = empty success; unknown exact ID / invalid catalog = error; no mutation).
- [ ] Implement `node <ID> [--content]`: metadata, optional content, incoming/outgoing
      typed edges with kind, pin, Refines direction, isolated/retired included.
- [ ] Implement `graph`: complete export per frozen envelope/node/edge contracts,
      deterministic sorting, `reviewable_kinds`, empty-valid vs failure distinction,
      never silent omission.
- [ ] Write `tests/test_systura_graph.py`: Discovery and Graph data families plus the
      Independent consumer scenario — a test consumer parsing documented JSON from a
      subprocess only (no internal imports, no Markdown parsing) renders node labels,
      typed adjacency, definition navigation, identifies pending scope, asserts no
      approval claims.
- [ ] Run S6 tests to completion; append S6 record; commit.

## S7 — Acceptance matrix, real-repo smoke, docs (R25, D30)

- [ ] Build the acceptance matrix in the task dir (`acceptance-matrix.md`): every
      R19–R27 satisfaction criterion mapped to a named test or bounded manual check;
      no killed/interrupted suite cited as passing.
- [ ] Run all `tests/test_systura_*.py` suites to completion; record exact commands,
      complete results, failures and re-run evidence, measured runtime (no
      performance claim) in implementation.md.
- [ ] Read-only smoke checks on the actual repository: assert clean `git status`
      before/after; run `validate`, `status --all`, `find`, `graph`; verify all
      indexed entities handled, unresolved pins reported without bulk approval;
      derive expected counts from the recorded snapshot (63 definitions + 90 pins +
      22 unassessed edges at adoption, plus task-012 additions), not magic totals;
      capture commit, cleanliness, platform/Python/Git versions.
- [ ] Verify the 22 preexisting unresolved/adverse relationships remain uncleared and
      historical assessment JSON is byte-identical.
- [ ] Update command help/usage text, README, and implementation status in selected
      task-owned design records (after verification only); no protocol edits.
- [ ] Final implementation.md record: outcomes, limitations, explicitly unsupported
      cases, remaining nonconformance; commit. Leave task open for human acceptance.
