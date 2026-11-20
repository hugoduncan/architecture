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
