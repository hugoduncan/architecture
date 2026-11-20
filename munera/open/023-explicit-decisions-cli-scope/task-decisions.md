# Task decisions

## T1 — Scope current entry points before executable consolidation

- Subject: delivery boundary for explicit protocol selection.
- Alternatives: add selection to current tools; consolidate all operations and add
  selection in one task.
- Choice: change the three current entry points and their callers. Defer executable
  consolidation, installation, and generic extension routing.
- Rationale: the request targets current CLI scope; a bounded transition preserves
  operation ownership and avoids unrelated command-layout choices.
- Consequences: three transitional entry points remain. Documentation must state
  that CLI-D3's final public boundary is not yet fully implemented.

## T2 — Migrate maintained callers without rewriting historical evidence

- Subject: caller and documentation migration.
- Alternatives: retain aliases; update every textual occurrence; migrate current
  instructions and callers while preserving historical evidence.
- Choice: migrate maintained scripts, viewer reads, tests, and current guidance.
  Preserve closed-task evidence and historical Entities trial descriptions.
- Rationale: the current interface must be coherent without claiming old evidence
  used syntax that did not exist at its recorded baseline.
- Consequences: classify references before editing; annotate current orientation
  where needed rather than rewriting historical model meaning.

## T3 — Use focused public-interface evidence

- Subject: verification scope.
- Alternatives: only parser tests; a new broad test framework; focused real-process
  checks plus existing relevant regression coverage.
- Choice: use real temporary repositories and public process calls for argument
  admission, operation families, and viewer reads; reuse existing safety suites.
- Rationale: parser success alone cannot establish caller migration or unchanged
  lock/publication ownership.
- Consequences: record concrete evidence and remaining limits. No new browser feature
  matrix, semantic-equivalence proof, or production-readiness claim is required.

## Implementation reconciliation

T1–T3 remain unchanged. The existing shared parser module and viewer adapter carry
the transition; no new component or dependency was introduced. Current instructions
use the scoped syntax, while historical evidence retains its original commands.
Real-process and repository checks provide the evidence; slice 6 completed bounded acceptance
verification. No decision changes were needed.
