# Implementation record

## Source aaf3a60 — retrospective evidence import

The user requested removal of duplicated Systura task history from working memory.
The notes below are transcribed from `mementum/state.md` at `aaf3a60`, with additional
commit references verified from Git. They describe earlier work, not execution under
this cleanup task. Test counts and review outcomes are reported historical results;
raw logs were not imported and tests were not rerun to recreate them.

### Documentation boundary and context reduction

Relevant changes: `a3a753a` (R17/D9), `5ceebb3` (standalone protocol), `aaf3a60`
(README separation and compact protocol).

The state recorded the standalone rewrite passing 103 tests and 131 relationship
checks. Independent review identified recovery-preview/current-content contract drift
and an omitted maintenance-evaluation obligation; the corrections passed focused
re-review. These are review-history observations, not new requirements.

For the subsequent README/context pass, the state recorded:

- Protocol words: 7,726 → 5,381; entry point: 808 → 295. These are word counts,
  not LLM token measurements or demonstrated retrieval savings.
- Isolated-copy validation: 12 Markdown files, 45 resolving internal links, every
  file below 1,000 words, no README or local-script dependencies.
- 131 relationships and 14 structural tests passed.
- A fresh adopting-repository smoke test passed build/check/current/report/reindex
  using the copied protocol and six implementation modules only.
- Independent review found an attachment/evidence ambiguity. The correction limited
  immutability to committed review events, preserving attachment editing. No other
  concrete operational omission or isolation gap was reported.
- The pre-commit review report had D9/R17 pending, 11 unchanged events, and no pending
  assessment changes. This is not a current report. No runtime or assessment changes
  accompanied that pass; user authorization to commit did not approve review streams.

Current meaning remains in [R17](../../../systura/decisions/systura-decisions-protocol/requirements/R17-make-protocol-standalone-and-mechanistic.md),
[D9](../../../systura/decisions/systura-decisions-protocol/decisions/D9-keep-protocol-and-development-description-independent.md),
and the [README](../../../systure-README.md), not in these historical observations.

### Earlier inter-task documentation observations

These entries preserve useful state-only snapshots without extending the scopes of
existing tasks:

- `d814008`: D12's dependency on D2's one-file boundary was recorded. State reported
  affected assessments needing review at that time. The rationale is already in
  D12; current review needs must be regenerated, not inferred from this snapshot.
- `adf1bcc`: evidence-attachment work reported two real-Git regressions, 89 tests,
  86 relationships, 45 Markdown files under 1,000 words, and 168 resolving relative
  links. No runtime change or automatic assessment was reported. Statements about
  pending commits in the source described that earlier working state, not HEAD.
- `0b346ce` / `d493bf3`: reconsideration requirement and relation-aware design work
  reported 98 relationships and 14 structural tests, without creating or migrating
  assessments. This precedes task 010 runtime verification.

### Existing history retained at its source

Do not duplicate these records:

- [006 implementation](../../closed/006-systura-relationship-discovery/implementation.md):
  relationship discovery work.
- [007 implementation](../../closed/007-systura-revision-prototype/implementation.md): prototype
  evidence and limitations.
- [008 implementation](../../closed/008-systura-revision-assessment-tooling/implementation.md):
  version/review implementation, review fixes, 62-test final baseline.
- [009 implementation](../../closed/009-systura-navigation-maintenance/implementation.md):
  assessment/navigation work, review fixes and 87-test baseline. Its uncommitted
  statements are historical; Git records subsequent commits.
- [010 implementation](../../closed/010-systura-relation-aware-review-tooling/implementation.md)
  and [acceptance matrix](../../closed/010-systura-relation-aware-review-tooling/acceptance-matrix.md):
  runtime/schema changes, 103-test evidence, live-event preservation, and closure.

Protocol semantics, unresolved policy, and judgments remain in the protocol,
Systura development description, and assessment events. Generate a fresh report for
current currency. The removed source is recoverable with
`git show aaf3a60:mementum/state.md`.

## Cleanup verification — after evidence import

Reduced the Systura state section from 1,474 to 41 whitespace-delimited words and
linked task 011 from the Munera plan. Verified non-Systura state text is byte-identical
to HEAD, all 22 scoped Markdown links resolve, and each new task document is below
1,000 words. `git diff --check` passes. No runtime tests were needed or rerun for
this documentation-only cleanup. Existing task records, protocol, propositions,
and assessment events were not changed. Cleanup remains open for human review;
no task closure was performed.

## Commit authorization

The user authorized committing the cleanup and its records. This authorization does
not close task 011 or approve any Systura assessment stream.

## Closure — cleanup commit 5d80da1

The user explicitly accepted closure of task 011 and authorized the closure commit.
Moved the task to `munera/closed/` and removed it from `munera/plan.md`. Rebased links
to open task records; historical evidence and earlier authorization notes remain
unchanged in meaning. Closure does not approve Systura assessment streams or change
other tasks. No task-history narrative was added to mementum.
