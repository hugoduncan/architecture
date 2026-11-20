# Implementation notes

## 2026-11-19 — Task creation

- The user requested explicit Decisions protocol selection in the current CLI after
  committing CLI-D3 at `4027c1c`.
- Inspection found three public argument parsers using the shared invocation boundary
  in `scripts/systura_cli.py`. That boundary parses arguments before worktree lookup
  and locking; it handles help before argument parsing.
- `scripts/systura_viewer_process.py` constructs public review-tool invocations for
  six read operations. Its protocol argument must change with the public interface.
- The task design selects required positional `decisions` on the current entry points.
  Executable consolidation and Entities support remain out of scope.
- Design, plan, steps, and decision artifacts were created. No runtime changes or
  implementation verification have been performed.

## 2026-11-19 — Architecture design review

- No architectural review feedback. Scope remains unchanged; no new design steps.
- `ramora/META.md` and `doc/architecture.md` are absent. Architecture context came
  from `AGENTS.md`, `ramora/system-design/INDEX.md`, its principles and decisions
  overviews, and the governing CLI and viewer records. CLI-D3 permits an explicit
  migration; retaining three entry points in this bounded transition does not
  select a competing architecture. No task plan or execution steps were reviewed.

## 2026-11-19 — Ambiguity design review

- No ambiguity review feedback. No decision changes or new design steps.

## 2026-11-19 — Inconsistency design review

- No inconsistency review feedback. No decision changes or new design steps.

## 2026-11-19 — Review handoff

- The ambiguity review checked help precedence by inspecting `main` in
  `scripts/systura_cli.py`, not by executing commands. This source check is not
  runtime evidence for the new scoped interface.

## 2026-11-19 — Plan update and review

- Updated the plan and unchecked implementation checklist into six ordered slices.
  No implementation work or runtime verification was performed.
- Plan ambiguity review treated `steps.md` as read-only after drafting. No actionable
  ambiguity was found. Local links and named test modules exist; `git diff --check`
  passed.
- Design inconsistency review found no internal conflict or conflict with CLI-D2/D3,
  CLI-R1/R6/R14/R16/R17, EM-D1, VIEW-R15/R16, or the current result contract.
  The design explicitly distinguishes the target syntax from current implementation.
- Non-blocking interpretation: the existing help scan takes precedence over invalid
  arguments before `--`; the plan preserves it. The three entry points remain an
  explicit transition, not full delivery of CLI-D3. No design change is needed.

## 2026-11-19 — Shared plan-review, turn 1

- No new actionable ambiguity feedback after checking the plan and read-only steps
  against the parser, dispatcher, viewer adapter, relevant tests, and result contract.
  Prior findings remain unchanged; no design steps added. Source review only.

## 2026-11-19 — Shared plan-review, turn 2

- No new actionable inconsistency feedback across the plan, read-only steps, design,
  decision records, and prior review notes. No design steps added.

## 2026-11-19 — Review handoff paths

- For caller migration, preserve
  `tests/test_systura_direct_publication.py::test_direct_publication_keeps_operation_lock_through_recheck_and_result`:
  its embedded child program pauses the dispatcher at publication recheck and write
  result construction. `tests/test_systura_operation_lock.py` alone does not cover
  both phases. The ownership rationale is in
  `mementum/memories/cli-lock-tests-must-exercise-dispatcher-ownership.md`.
