# Implementation plan

## Approach

Implement the stable [design](design.md) as a breaking argument-boundary change.
Retain the three entry points and their operation responsibilities. Do not implement
Entities commands, executable consolidation, or a new routing component.

### Argument boundary

Use the existing shared parser support in `scripts/systura_cli.py` to expose one
required protocol subparser, `decisions`. Attach each entry point's existing
operation subparsers below it. Keep `--root` and repeated `--known-conflict` options
on the outer parser only. This enforces the selected order without scanning or
removing arbitrary occurrences of `decisions` from operands. Preserve the existing
`command` and `operation` destinations used by dispatch and recovery.

Complete protocol and operation argument validation before worktree lookup in
`cli.main`. Keep `cli.Usage`, the structured error envelope, and exit 2. Do not move
conflict loading, journal checks, or lock acquisition into parsing. Keep the current
help scan before parsing: `-h` or `--help` before the first `--` is informational,
even beside otherwise invalid arguments. A help-like operand after `--` is data.
Top-level, scoped, and operation help must show the new grammar and state that only
Decisions operations are supported. Do not change result fields or `systura/2`.

All six slices are complete. The bounded CLI regression passed 337 tests and the
four viewer-boundary suites passed 43 tests. Acceptance evidence and execution
limits are recorded in `implementation.md`. Both test-review follow-ups are complete: real Git tracing checks admission order,
and negative cases use valid operation arguments. The focused suite passes 6 tests.
Both documentation-review follow-ups are complete: the main README and viewer
summary describe the scoped invocation and its limits. No further implementation
is identified; task closure remains a separate action.

### Callers and evidence

Inventory tracked and relevant hidden guidance before editing. Search for all three
script names, imported entry points, argument builders, and embedded child-process
programs. Classify each match as maintained caller, maintained guidance, or retained
evidence. Record the disposition in `implementation.md`; do not apply a repository-wide
text replacement. Include `scripts/`, `tests/`, `skills/`, `.psi/`, `viewer/`,
`ramora/`, and current Systura guidance. Preserve closed-task evidence and historical
DCLI/SCLI trial descriptions.

Migrate shared fixtures and local test builders, including embedded dispatcher
programs, but leave deliberate invalid-invocation tests explicit. Keep raw process
tests that do not inject `decisions`. Update `ReadAdapter.read` in
`scripts/systura_viewer_process.py` after all global options and before its fixed
operation. Keep its six reads, literal-ID delimiter, decoder, and error handling.

Use real temporary Git repositories and processes. Extend existing suites rather
than add a test framework. Preserve dispatcher-owned lock tests through publication
and result construction; a test-owned lock alone cannot verify that lifetime.
Reuse existing publication, recovery, history, conflict, and preservation checks.
Do not add a browser feature matrix for this argument-only change.

### Decisions and documentation

Use [project-decisions.md](project-decisions.md) P1 and
[task-decisions.md](task-decisions.md) T1–T3. Record P1 as an enduring transition
choice in the CLI model under the Systura Decisions rules, after duplicate/conflict
checks. Do not rewrite CLI-D3's established meaning, infer approval, or refresh
unassessed pins as an editorial change. No new component is planned; if one becomes
necessary, record and model it before acceptance.

Update maintained invocation guidance and orientation to describe the breaking
syntax and the incomplete delivery of CLI-D3. Keep prototype maturity and existing
result/operation semantics explicit. Update `mementum/state.md` only when the runtime
transition is implemented, not as a task progress log.

## Risks and controls

- A flat positional argument could accept global options in unintended positions.
  Use the nested parser boundary and test misplaced globals and protocol selectors.
- Help scanning and parser nesting can consume option-like IDs or change recovery
  dispatch. Test the delimiter and preserve the existing dispatch destinations.
- Migrated helpers can hide legacy calls or make old safety tests stop at `usage`.
  Keep raw rejection tests and assert each safety test's intended result code.
- Repository errors can hide admission-order defects. Test invalid calls outside Git,
  with a held lock, with an unfinished journal, and with an unreadable/malformed
  conflict input. Check unchanged repository/index/journal/lock state as applicable.
- Broad edits can change retained evidence or model meaning. Classify references and
  review the final diff; distinguish historical text from current instructions.
- Full browser discovery is costly and not required by this scope. Run bounded CLI
  and viewer-boundary suites, plus existing viewer smoke checks only if affected.

No known blocker requires a user decision. Parser helper names and test placement
are implementation details within the existing modules, not unresolved design choices.

## Slice order

| Slice | Deliverable and exit check | Design acceptance |
|---|---|---|
| 1. Inventory and baseline | Classified caller/guidance inventory and recorded baseline for boundary suites | 5, 6, 8 |
| 2. Required protocol boundary | All parsers and help use the selected grammar; raw process tests prove early rejection and delimiter behavior; existing CLI test callers migrate | 1, 2, 3 |
| 3. Viewer migration | All six reads run through the scoped public CLI; contract, errors, and preservation checks pass | 4 |
| 4. Safety and protocol isolation | Scoped reads/previews/applies/recovery and existing safety regressions pass; absent or invalid Entities content is irrelevant | 1, 4, 5, 7 |
| 5. Guidance and decision record | Maintained instructions migrate; transition decision and orientation are accurate; retained evidence is unchanged | 6, 8 |
| 6. Acceptance review | Bounded regression results, acceptance mapping, preservation review, and explicit limitations are recorded | 1–8 |

Execute the [checklist](steps.md) in order. Record commands, exit codes, results,
limitations, and slice commit references in `implementation.md` and `steps.md`.
Commit each completed implementation slice. Planning does not claim runtime evidence.
