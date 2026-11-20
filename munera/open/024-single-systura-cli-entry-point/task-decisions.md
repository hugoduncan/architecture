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
