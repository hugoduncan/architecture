# Implementation notes

## 2026-11-18 — Terminology recorded; migration not started

Created task 019 and D35 at the user's request. Inspected representative catalog,
graph, and viewer uses of entity as grouping metadata. The full interface/history
inventory remains open. Added orientation notes that distinguish selected terminology
from current grammar/tool behavior. No code, public schema, path value, revision
pin, or viewer behavior was changed. D35 adds no relationship assertions.

## 2026-11-19 — Architecture review

- No architectural review feedback. Scope unchanged; task plan and steps not reviewed.
- `ramora/META.md` and `doc/architecture.md` are absent. Used
  `ramora/system-design/INDEX.md`, its metamodel and principles, `AGENTS.md`,
  `systura.md`, D35, and the Systura development, CLI, and viewer descriptions.
- For later compatibility decisions: `systura/systura-cli/INDEX.md` states prototype
  maturity, not a stable public interface guarantee. A breaking rename is not
  excluded on that basis; retained-history and safety obligations still apply.

## 2026-11-19 — Ambiguity review

- Ambiguity review added 4 new design steps and recorded project decisions 2–4
  and task decision 3. Scope unchanged; task plan and steps not reviewed.
- Targeted checks: `scripts/systura_cli.py` owns the shared `systura/1` envelope;
  `scripts/systura_viewer_contract.py` and `viewer/reads.mjs` check that marker.
  The service validator permits extra fields, so changing its required field
  alone would not reject dual grouping keys.
- `systura-protocol/definition-fields.md` already requires repeated grouping
  declarations to match the path. The inspected catalog loader derives grouping
  from paths/indexes; do not assume that it enforces authored declarations. The
  source-field design follow-up must address this distinction, not add a required
  field or use a global prose search as a parser.

## 2026-11-19 — Inconsistency review

- Inconsistency review added 1 new design step and project decision 5. Removed
  the index-preservation acceptance exception that contradicted D35 and the frozen
  invariants. Scope and invariants unchanged; task plan and steps not reviewed.

## 2026-11-19 — Design-follow-up handoff

- Check `Record.key()` in `scripts/systura_catalog.py` when defining preservation
  evidence: it includes exact source bytes and indexed metadata, and also drives
  occurrence grouping in `History.occurrences()` in `scripts/systura_history.py`.
  Preserve that distinction between exact states, not just revision numbers.
  Historical metadata and literal content are emitted separately there;
  `scripts/systura_graph.py` has the current node projection. Check both projection
  paths rather than assuming one field change covers current and retained reads.

## 2026-11-19 — Design follow-ups completed

- All five actionable follow-ups are specified; no `SCOPE_QUESTION:` items were
  present. No runtime or protocol migration was performed.
- Before implementation, reconcile `plan.md` and `steps.md`: they still describe
  compatibility selection as open and task creation as the current phase. The
  selected policies and completed design evidence now supersede those assumptions.
- Read frozen task-012 plans with current code, not as unchanged implementation
  truth: `plan/snapshots.md` says previews create no lock, but CLI-D1 and the current
  shared entry boundary lock reads and previews. Do not copy that old assertion
  into the maintained result reference.

## 2026-11-19 — Architecture review after design follow-ups

- No new architectural review feedback on the completed interface, document,
  retained-read, and preservation sections. The versioned result change preserves
  storage authority and the public CLI/viewer boundary. No new design steps;
  frozen scope unchanged. Task plan and steps not reviewed.

## 2026-11-19 — Ambiguity review after design follow-ups

- No new ambiguity review feedback. The completed design sections resolve the
  earlier compatibility, source-declaration, documentation, and preservation
  questions. Existing project and task decisions remain sufficient; no new
  design steps. Frozen scope unchanged; task plan and steps not reviewed.

## 2026-11-19 — Inconsistency review after design follow-ups

- No new inconsistency review feedback within the design or against its referenced
  design sections and decisions. Existing decisions remain sufficient; no new
  design steps. Frozen scope unchanged; task plan and steps not reviewed.

## 2026-11-19 — Plan ambiguity review

- No new actionable ambiguity review feedback on `plan.md` and `steps.md`, checked
  against the design sections, decisions, and referenced code/tests/docs. No new
  design steps; `steps.md` unchanged. Plan inconsistency review remains separate.

## 2026-11-19 — Plan inconsistency review

- No new actionable inconsistency review feedback across the plan, steps, design
  sections, and decisions. The current plan resolves the earlier plan-reconciliation
  note. No new design steps; `steps.md` unchanged.
