# Task decisions

## T1 — Preserve operation groups and contracts

- Subject: consolidation scope.
- Alternatives: rename and regroup operations while combining tools; preserve the
  existing groups under a new public entry.
- Choice: retain review, maintain, and relationships capability boundaries, existing
  operation names, argument meanings, defaults, and `systura/2` payloads.
- Rationale: the user requested existing entry points as subcommands, not an operation
  redesign. Preserve a narrow basis for regression comparison.
- Consequences: review still includes authoring. Packaging, Entities, analysis, and
  broader result-contract design remain separate tasks.

## T2 — Migrate current callers; preserve historical evidence

- Subject: migration and documentation boundary.
- Alternatives: universal text replacement; compatibility aliases; classified migration.
- Choice: migrate maintained process callers, helpers, skills/workflows, and guidance.
  Preserve closed-task evidence and historical Entities models. Record current scope
  in orientation rather than modifying old claims to match new code.
- Rationale: historical references must retain their meaning and source basis.
- Consequences: inventory both script invocations and imported entry functions. Old
  filenames in internal imports are not by themselves evidence of a public alias.

## T3 — Verify through the unified public boundary

- Subject: evidence for routing, admission, and safety.
- Alternatives: parser-only tests; broad new framework; focused real-process evidence
  plus existing regressions.
- Choice: use public process tests for every group, all six viewer reads, rejection,
  help, literal operands, lock ownership, recovery, and Entities isolation. Reuse
  existing operation suites after checking that helpers enter the unified boundary.
- Rationale: task 023 showed that usage errors alone do not prove absence of Git
  access. Task 022 showed that test-owned locks do not prove dispatcher ownership.
- Consequences: retain direct observation and positive controls. Bound claims to
  recorded tests; do not claim semantic approval or full protocol conformance.

## T4 — Select help from a leading command path without repository access

- Subject: help selection when help flags occur beside invalid or incomplete input.
- Alternatives: help at the first help flag; scan all tokens for known command names;
  recognize only a leading command path with global-option values excluded.
- Choice: any exact `-h` or `--help` before the first `--` selects informational
  help, stdout text, and exit 0. For help depth, ignore those help flags between
  command words. Before `decisions`, consume recognized global options and their
  values, including `--root=VALUE` and `--known-conflict=VALUE`. Values are not
  command words. A missing value, unknown option, misplaced global, or unknown
  command stops path recognition at the last recognized level. A help flag does
  not supply a missing option value. Never search later tokens to resume a broken
  path. After recognizing an operation, its arguments cannot change help depth.
  The first `--` ends help-path recognition as well as help-flag detection.
- Examples (arguments to `scripts/systura.py`):
  - `--help decisions review graph`: graph operation help.
  - `decisions --help review`: review group help.
  - `--root review decisions maintain --help`: maintain group help; `review` is a path value.
  - `decisions unknown review --help`: Decisions help.
  - `decisions --root /tmp review --help`: Decisions help; the global is misplaced.
  - `--root --help`: top-level help; the global value is missing.
  - `decisions review graph --bad --help`: graph operation help.
  - `decisions review current -- --help`: no informational help; the final token is an operand.
- Rationale: informational help must remain available beside invalid input, without
  treating option values or later operands as command selections.
- Consequences: add help-depth cases alongside the existing no-repository-access
  observations. This rule selects help only; it does not admit invalid execution
  arguments, change operation semantics, or interpret tokens after `--` as options.
