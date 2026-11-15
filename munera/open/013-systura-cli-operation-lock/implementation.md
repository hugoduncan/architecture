# Implementation notes

## 2026-11-14 — Scope and baseline

The CLI already uses systura-maintenance.lock for apply/recovery and same-directory
atomic replacement plus a recoverable multi-file journal. Reads and previews are
not locked. The selected change extends one boundary across repository operations;
no need for another lock, snapshot store, or session mechanism. Keep nonblocking
writer-busy as the existing public code, now covering any active operation.

## 2026-11-14 — Operation boundary and review correction

CLI dispatch now parses arguments before locking, locates the worktree without HEAD
capture, and locks before repository capture through result construction. Publisher
apply/recover require that caller-held lock instead of acquiring a nested lock.
Read operations also refuse unfinished journals. Existing atomic replacement,
preview tokens, exact-input checks, and multi-file recovery remain.

Six focused tests passed using real Git, OS flock, subprocesses, and a pipe barrier:
all operation families contend; held read and abnormal process exit; journal refusal
and recovery; help/argument parsing; distinct worktree/error release; complete atomic
replacement with mode preservation and old open-file contents. No sleeps or mocks.

The independent reviewer found P2 argument-only checks still under the lock for
relationship build and maintenance. Moved those checks into arguments(), expanded
contention tests to cover them and malformed retained-reference selectors. Focused
suite passes again. No repository operation bypass or nested lock was found.

Initial existing suite: 257 tests passed in 277.826 seconds. Final suite including
new tests is running; final evidence follows. These are CLI tests, not viewer evidence.

## 2026-11-14 — Specification boundary

Added CLI-R17/CLI-D1 for CLI-owned operation coordination and D33 for protocol neutrality.
R28 remains an uncommitted revision-1 definition, refined before its first commit.
No existing requirement/decision governing choice was silently replaced. VIEW-D2's
context note was aligned without changing its selected mechanism or revision.
Protocol no longer prescribes locking, serialization, capture races, or journals;
semantic validity and explicit review remain. Historical task-012 evidence is unchanged.
Root development index split below 1,000 words as required. New decision Addresses
links remain unassessed; no basis was manufactured.

## 2026-11-14 — Final verification

- Full suite: `python3 -m unittest discover -s tests -p 'test_systura*.py'`:
  263 tests passed in 282.183 seconds, including six new operation-boundary tests.
- After the final argument-only retained-reference validation change:
  `python3 -m unittest tests.test_systura_history tests.test_systura_operation_lock`:
  30 tests passed in 17.604 seconds. Focused operation suite also passed separately.
- Working catalog validation: 122 nodes, 309 edges, 53 incomplete-pin diagnostics.
  Relationship index check passes. Two new unassessed Addresses edges account for
  the increase from 51; no existing review bases were changed.
- All changed Markdown files are at most 1,000 words; 177 local links resolved
  with code examples excluded. `git diff --check` passes.
- The review's P2 is fixed and covered under contention; no second independent review
  was requested. No measured performance, cross-platform, cross-worktree concurrency,
  power-loss durability, or viewer implementation claim is made.

The full suite was running when the final pure argument validation was moved; the
separate history/lock run verifies that final change. No source changes followed it.
The user has not authorized a commit for this implementation. Prior R28 work remains
included and pending; no unrelated edits were discarded.

## 2026-11-14 — Commit authorization

The user authorized committing the implementation, tests, protocol/model updates,
and prior R28 context work. This authorization does not close the task or claim
requirement satisfaction. Existing unassessed decision links remain unassessed.
