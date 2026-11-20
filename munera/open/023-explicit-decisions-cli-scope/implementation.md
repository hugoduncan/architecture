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
