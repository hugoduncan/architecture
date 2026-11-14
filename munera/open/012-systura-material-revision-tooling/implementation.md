# Implementation record

## 2026-11-13 — Architectural-fit design review

- No architectural review feedback. Reviewed the frozen design, acceptance scenarios,
  product allocation, R19–R27, D25–D30/D32, CLI-R8–CLI-R15, and D21–D24/D31.
  No scope change or new design steps. No plan or steps review, implementation,
  runtime verification, or relationship approval was performed.
- Architecture context: AGENTS.md, systura.md and its relevant protocol documents,
  and ramora/system-design/INDEX.md with its decision, embodiment, and principle
  sources. The suggested ramora/META.md and doc/architecture.md do not exist;
  the Ramora system-design model is descriptive, not a prescribed implementation style.

## 2026-11-13 — Ambiguity design review

- No ambiguity review feedback. Reused the unchanged design and governing context
  from the architectural-fit review. No new design steps or scope changes; no plan
  or steps review. Explicitly delegated contract and algorithm details remain
  pre-coding planning obligations, not unresolved user intent.

## 2026-11-13 — Inconsistency design review

- No inconsistency review feedback. Checked the unchanged design against its loaded
  requirements, decisions, allocation, and acceptance artifacts; read the reporting
  protocol to confirm status precedence. No new design steps or scope changes;
  no plan or steps review, implementation verification, or relationship approval.

## 2026-11-13 — Review handoff

- For later validation reviews, distinguish structural pin checks in
  `systura-protocol/relationships.md` from retained-basis checks and status precedence
  in `systura-protocol/review-reporting.md`. A structurally valid graph need not prove
  pin history is available; do not make graph export silently acquire report semantics.

## 2026-11-13 — Plan and steps created

- Created plan.md (approach, frozen command/JSON contracts, preview token,
  known-conflict input, snapshot capture, adoption-boundary algorithm, risks,
  seven-slice order S1–S7) and steps.md (per-slice checklist) from the stable
  design.md at HEAD fef2292. No code written; no tests run; no pins or
  relationships touched. Ambiguity check: design reviews recorded no feedback;
  all delegated contract details are now frozen in plan.md rather than deferred
  to code behavior. No inconsistencies found between design.md,
  acceptance-design.md, product-allocation.md, and R19–R27/D25–D30/D32.

## 2026-11-13 — Plan ambiguity review

- Ambiguity review added 6 new unchecked design steps. Reviewed plan/steps at
  `3040363` against design, acceptance/allocation, R19–R27, D25–D30/D32,
  CLI-R8–CLI-R15, D21–D24/D31, relevant protocol, existing CLI/publication code
  and safety tests. No plan/steps edits, implementation or runtime verification.
- Publication handoff: `systura_maintain.py` already owns the worktree Git-path
  journal, nonblocking advisory lock and before/after rollback; its CLI currently
  recomputes on `--apply`, rather than consuming an earlier preview token. Preserve
  its recovery safety tests while extending that boundary, not its old CLI semantics.
- For the following inconsistency pass, distinguish incomplete contracts recorded
  here from direct contradictions still to review: error exits, report lifecycle/
  status representation, and retained-occurrence resolution versus exact selection.

## 2026-11-13 — Plan inconsistency review

- Inconsistency review added 5 new unchecked design steps: error exits, freshness
  representation, numbered resolution, replacement-object handling, and actual-repo
  history smoke coverage. Reused the ambiguity pass context with targeted checks;
  its 6 follow-ups remain unchanged. No plan/steps edits or runtime verification.
- Reconciliation handoff: D27 delegates command spelling, not operation semantics;
  `show`/`status` names alone are not defects. R20's rejection of synthetic replacement
  provenance must be read with its explicit requirement to ignore replacement objects,
  not as blanket refusal of repositories containing replace refs. Correct the plan
  to the selected contracts; no new product scope or live relationship review is needed.

## 2026-11-13 — Design-follow-up implementation pointers

- Resolve overlapping ambiguity/inconsistency items together before freezing contracts
  again; a schema completion must not preserve the contradictory semantics identified
  by the later pass. Earlier "all frozen/no inconsistencies" planning notes are
  historical assertions, not evidence that these open findings are resolved.
- Relevant existing safeguards: `scripts/systura_versions.py::Repository.git` already
  passes `--no-replace-objects`; `tests/test_systura_review.py` contains real-Git
  shallow/graft and historical-index checks. Reuse safety intent, not SHA-era expected
  identities. `tests/test_systura_maintain.py` covers stale preconditions, unsafe journal
  paths, rollback refusal after later edits and live-owner recovery exclusion;
  `systura-protocol/navigation-maintenance.md` specifies the journal bytes/path contract.

## 2026-11-13 — Plan-review follow-ups reconciled (P1)

- Starting HEAD was `e891861`, clean, not the earlier `fef2292` planning baseline.
  Resolved all 6 ambiguity and 5 inconsistency findings together; contracts are now
  indexed by plan.md under plan/. Checked only P1/planning findings; S1–S7 remain
  unchecked. Split the over-1,000-word follow-up file without discarding attribution.
- Cross-process apply consumes caller-saved preview JSON plus token; a digest alone
  cannot reconstruct input. `resolve ID@N` retains all occurrences; full commit is
  separate selection. Every tool-produced error exits 2. Lifecycle is not freshness.
- Additional implementation discovery: maintenance snapshot currently includes ignored
  canonical definitions and all scanned Markdown, but its own Git helper lacks the
  version repository's replacement suppression. Apply that policy consistently across
  helpers. Existing relationship build writes independently; route it through the
  maintenance publisher rather than leaving a second write authority.
- Capture must not rely on size/mtime or known files alone. Bind/recheck bytes, complete
  candidate sets, index storage and refs; graph HEAD content uses one immutable H while
  pending context is separately captured. Historical adoption is catalog-DAG ancestry,
  not per-ID/path chronology. Independent JSON readers need committed fields distinct
  from selected revision, especially for new pending IDs.
- Reviewed reconciled contracts against R19–R27, D25–D30/D32, CLI-R8–R15 and governing
  D21–D24/D31 plus protocol. No scope decision, code, protocol/model revision, pin or
  assessment change. Named tests/smoke cases are planned, not executed. Implementation
  review and knowledge extraction have not occurred; task remains open.
- Documentation verification: 13 task Markdown files checked under 1,000 words;
  38 local links resolved; exactly 11 findings/P1 items checked and no S1–S7 items
  checked; design.md, acceptance-design.md and product-allocation.md byte-identical
  to starting HEAD. `git diff --check` passed. No real-Git runtime suite or repository
  CLI smoke was run: this pass changes planning, not the incompatible old tools.

## 2026-11-13 — Reconciled-plan ambiguity review

- Ambiguity review added 2 new unchecked design steps against clean HEAD `4268833`.
  Reviewed plan contracts/steps, prior findings, governing task/product records,
  relevant protocol and existing retrieval/maintenance code/tests. Plan and steps
  unchanged; no implementation or runtime verification.
- Handoff: retained-read pending context and reindex's pre-repair validation boundary
  are unspecified cross-contract behavior, not requests for new product scope.
  Existing maintenance tests explicitly repair manual title/path drift and add
  unindexed definitions; preserve that intent with numbered fixtures. The prior
  11 findings remain resolved; these two are additional boundary cases.

- Inconsistency-review (5e72d67): no feedback.
