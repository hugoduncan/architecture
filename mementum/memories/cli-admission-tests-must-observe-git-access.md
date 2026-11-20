🔁 Observe Git access directly when testing Systura CLI rejection before repository access.

Task 023's initial tests could not distinguish argument rejection from failed worktree lookup. Outside Git, both returned `usage`, exit 2, and a null repository. Unchanged files and rejection beside a lock or journal also permitted an early read-only Git lookup.

Give each real CLI process a separate `GIT_TRACE` file. Invalid arguments and informational help must leave it empty, outside Git and beside repository barriers. Valid calls for each capability group must record `rev-parse`, even if they later fail. These positive controls prove that observation can detect Git access. Empty traces do not prove absence of every filesystem read.

Keep the full spelling/depth matrix outside Git. At repository barriers, use representative malformed-help, semantic-error, and exact-help cases across all groups. Retain missing/malformed conflict inputs, lock/journal precedence, positive controls, and preservation checks. Task 024 reduced barrier calls from 452 to 108 without removing the full grammar matrix. Label cases with arguments and conflict input.

Evidence: task 023 `implementation.md`, Git-observation follow-up, commit `91566cb`; task 024 `steps.md` and `implementation.md`, test-shaper follow-up, commit `4bf014d`.
