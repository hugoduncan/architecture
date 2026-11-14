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
