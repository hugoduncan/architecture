# Implementation notes

## 2026-11-12 — Task preparation

Created task 004 after inspecting open task IDs 001–003; no closed-task directory
was present. The user requested an implementation task, not implementation execution.
No viewer code changed and no runtime tests were run during task creation.

The task applies the system-design relationship Purpose + Context → Architecture
→ Embodiment → Observed qualities. Design acceptance links requirements and UX
choices to responsible state boundaries and scoped verification evidence. The plan
keeps software guarantees separate from human review policy and browser behavior.

Confirmed constraints: inspection without board editing; authoritative approval
without authentication or identity verification. Whole-board-first approval and a
versioned review envelope remain proposals. G1–G4 gate approval implementation;
inspection improvements can proceed independently. G5 covers usability targets and
the operating envelope. Task creation does not settle these decisions.

Existing tasks 001–003 remain unchanged and open for review. This task is a new
implementation scope, not a merger of those tasks. Update steps.md throughout
execution and append dated discoveries, accepted decisions, evidence references,
and trade-offs here without rewriting earlier entries.

## 2026-11-12 — Architectural-fit review

- No architectural review feedback; frozen scope unchanged.
- `ramora/META.md` and `doc/architecture.md` are absent. Architecture context came
  from `AGENTS.md`, `ramora/system-design/INDEX.md` and its decisions/principles/
  qualities sources, `ramora/event-storming-viewer.md`, and the linked redesign
  documents. The linked approval/state proposal supplies ownership and dependency
  boundaries; unresolved G1–G5 remain decision gates, not architectural misfits.

## 2026-11-12 — Ambiguity review

- Ambiguity review added 1 new design step: clarify G5's blocking milestone.

## 2026-11-12 — Inconsistency review

- Inconsistency review added 1 new design step: reconcile the referenced board
  model's “semantic validation” responsibility with the frozen exclusion.

## 2026-11-12 — Design follow-up handoff

- For G5, consult `ramora/event-storming-viewer/design/validation.md`, especially
  “Evidence and next checks”: it calls for concrete failed-task examples and
  baseline/prototype comparison. Distinguish permission to gather exploratory
  evidence from agreement that makes it acceptance evidence; this review selected
  neither a blocking milestone nor stakeholder targets.
- For validation terminology, use `ramora/event-storming-viewer/requirements.md`
  (R4), `ramora/event-storming-viewer/domain-vocabulary.md` (“Accepted board”), and
  `ramora/event-storming-viewer/requirements/kaos/domain-and-agents.md` (DP1).
  The finding concerns a proposed responsibility label, not evidence of an
  implementation defect; do not infer that existing import checks need removal.

## 2026-11-12 — Design follow-ups completed

- Validation currently spans two boundaries: `viewer.js` checks the 2 MiB file
  limit and parses JSON; `model.js` exposes `validate`, which returns the same
  input object rather than freezing or copying it. Preserve admission checks
  without mistaking validation for enforcement of snapshot immutability.
  `tests/model.test.cjs` covers rejection cases and unchanged-value round trips.
- Both follow-ups completed; no scope-question items were present. Documentation
  checks only; no runtime tests or viewer implementation changes.

## 2026-11-12 — Ambiguity re-review

- No new ambiguity review feedback after the completed design follow-ups; frozen
  scope unchanged.

## 2026-11-12 — Inconsistency re-review

- No new inconsistency review feedback after the completed design follow-ups;
  frozen scope unchanged.

## 2026-11-12 — Re-review handoff

- Cross-artifact checks included `ramora/event-storming-viewer/requirements/approval.md`
  (R9–R13, full-value snapshot binding) and
  `ramora/event-storming-viewer/requirements/kaos.md` (KG4–KG12 and environmental
  dependencies). Preserve those traces in any subsequent design follow-up;
  this review established document agreement, not implementation compliance.

## 2026-11-12 — Plan-review: ambiguity turn

- No new plan ambiguity review feedback; reviewed plan/steps at `431688c`.

## 2026-11-12 — Plan-review: inconsistency turn

- No new plan inconsistency review feedback; plan/steps unchanged since the
  ambiguity turn (`993da75`).

## 2026-11-12 — Plan-review handoff

- `skills/event-storming/viewer/tests/browser-smoke.cjs` assumes automatic example
  loading and a combined `#reset` control. When adapting regressions to deliberate
  startup and separate resets, preserve the underlying import, text-safety, export,
  and offline assertions; those legacy UI assumptions are not redesign constraints.
  This was source inspection, not a new test run.
