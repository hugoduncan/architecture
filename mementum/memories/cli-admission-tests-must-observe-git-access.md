🔁 Observe Git access directly when testing Systura CLI rejection before repository access.

Task 023's initial tests could not distinguish argument rejection from failed worktree lookup. Outside Git, both paths returned `usage`, exit 2, and a null repository. Unchanged files, no new lock, and rejection beside a busy lock or unfinished journal also permitted an early read-only Git lookup.

The corrected tests give each real CLI process a separate `GIT_TRACE` file. Invalid arguments and informational help must leave the trace empty, both outside Git and with repository barriers present. A valid scoped call on each entry point must record `rev-parse`, even when that call later fails outside Git. This positive control proves that the observation can detect Git access.

For future argument-boundary changes, retain this direct observation alongside error-contract and preservation checks. An empty Git trace supports the no-Git-access claim; it does not prove absence of every filesystem read.

Evidence: task 023 `steps.md`, “Test-review follow-up”; `implementation.md`, “Review follow-up: Git observation”; commit `91566cb`.
