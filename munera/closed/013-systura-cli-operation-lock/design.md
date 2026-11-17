# CLI-owned operation coordination

## Goal and context

Implement the user's selected design: one independent lock file per worktree for
all Systura CLI operations, with atomic replacement of files and recovery for
multi-file writes. The protocol must not mandate concurrency behavior. R28's
single-developer/non-shared-computer context remains; local tools may still overlap.

## Scope

Serialize CLI reads, previews, applies, and recovery under the same short-lived OS
advisory lock. Keep a stable lock file, nonblocking contention diagnostics, existing
publication validation, exact-input checks, preview tokens, and recovery. Do not hold
locks across human review. Move concurrency prescriptions out of the standalone
protocol into CLI documentation/design. Record the new CLI choice and its limits.

No viewer implementation, general session mechanism, auto-commit, public expected-pin
API, distributed/multi-user locking, or redesign of historical task-012 artifacts.
Existing uncommitted R28 model work is preserved.

## Acceptance

- All repository operations use the same exclusive lock before capturing model inputs.
- Concurrent reads/previews/applies/recovery refuse with an explicit busy result;
  help and argument parsing do not require an operation lock.
- CLI reads refuse an unfinished journal instead of exposing an interrupted write as
  a valid model. Recovery remains usable under the operation lock.
- Process exit releases the lock; the stable file is not removed or replaced.
- Files are published through same-directory temporary files and atomic replacement;
  multi-file changes retain recovery, without claiming transaction atomicity.
- Protocol rules retain semantic identity/review/pending obligations but specify no
  locks, snapshot races, serialization, or concurrency coordination behavior.
- Real-Git/process tests cover contention and release; existing suites pass.
