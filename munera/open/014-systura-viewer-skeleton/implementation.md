# Implementation notes

## 2026-11-16 — Architecture review

- No architectural review feedback. Reviewed architectural fit within the fixed scope;
  did not review plan.md or steps.md.
- `ramora/META.md` and `doc/architecture.md` are absent. Architecture context is in
  `ramora/system-design/INDEX.md` and its principle catalog. Viewer-specific authority
  is in `systura/systura-viewer/INDEX.md`, its linked definitions, and the public CLI
  contract at `systura/systura/revision-tooling.md`.

## 2026-11-16 — Ambiguity review

- Ambiguity review added 2 new design steps. Scope unchanged; did not review
  plan.md or steps.md.

## 2026-11-16 — Inconsistency review

- No new inconsistency review feedback. Scope unchanged; the two ambiguity
  follow-ups remain open. Did not review plan.md or steps.md.

## 2026-11-16 — Design follow-up handoff

- `scripts/systura_graph.py` confirms that `neighbourhood` returns incoming/outgoing
  edges and `graph` returns all edges. Use this as contract evidence only, not as a
  viewer import. For observation ownership, preserve the provenance rules in
  `systura/systura-viewer/requirements/VIEW-R4-identify-model-state-and-evidence-scope.md`.
- For HTTP policy, distinguish preventing a request from executing from preventing
  another origin from reading its response; disabling CORS alone does not establish
  request rejection. Check the policy against
  `systura/systura-viewer/decisions/VIEW-D3-use-a-request-token-and-localhost-by-default.md`;
  its secret-token obligation applies to writes, not automatically to this read slice.

## 2026-11-16 — Relationship observation follow-up

- Public read envelopes use scope `complete` for graph and `node` for detail.
  Node diagnostics are filtered to the selected source ID, even though incoming
  edges are included (`scripts/systura_review.py`, `PROJECTIONS` and `run`). Do not
  treat detail diagnostics as a complete neighborhood validation report.
- Detailed exploration rules are linked from design.md to keep design sections
  below the Ramora size limit. No application code changed.

## 2026-11-16 — HTTP policy follow-up

- A standard-library header-parser check showed that `headers.get("Host")` returns
  only the first duplicate value. Use all field occurrences when enforcing the
  duplicate-header rules; the same applies to Origin and fetch metadata.
- The request-policy matrix is acceptance work, not browser test evidence from
  this design-only pass. Verify actual Chromium fetch headers during implementation.

## 2026-11-16 — Ambiguity review after follow-ups

- No new ambiguity review feedback. The two prior follow-ups are resolved in the
  linked design sections. Scope unchanged; did not review plan.md or steps.md.

## 2026-11-16 — Inconsistency review after follow-ups

- No new inconsistency review feedback. Checked the revised linked design sections
  against design.md, decision records, viewer requirements, and the CLI contract.
  Scope unchanged; did not review plan.md or steps.md.

## 2026-11-16 — Review evidence handoff

- This review checked document agreement, not executable behavior. No CLI or browser
  tests were run; do not use the review outcomes as implementation acceptance evidence.

## 2026-11-16 — Plan ambiguity review

- No new ambiguity review feedback on plan.md and steps.md. Steps remained read-only;
  no design steps added. No implementation tests ran.

## 2026-11-16 — Plan inconsistency review

- No new inconsistency review feedback across the task files, including plan.md and
  steps.md. Steps remained read-only; no design steps added. No implementation tests ran.

## 2026-11-16 — Plan review handoff

- Existing CLI test references: `tests/test_systura_graph.py` covers node adjacency,
  content, and pending-state projections; `tests/test_systura_decimal_limits.py`
  covers exact 100-digit values; `tests/test_systura_operation_lock.py` covers busy
  and unfinished-journal errors. Use these as contract references, not viewer
  acceptance evidence. Some test helpers import private CLI modules; do not copy
  those imports into the viewer adapter.
