# Approach

1. Put lock acquisition at the shared CLI dispatch boundary after argument parsing
   and worktree location, before HEAD/model capture. Retain the existing lock path
   and busy error code; describe it as an operation lock. Avoid nested acquisition.
2. Make publisher apply/recover require the caller-held operation lock. Keep journal
   and atomic replacement mechanisms, and document their external-writer limits.
3. Add deterministic real-process tests, including a reader holding the lock, process
   exit, read-after-interruption refusal, and stable lock-file identity. Run all CLI tests.
4. Separate standalone protocol semantics from CLI policy; record CLI decision and
   align current documentation and viewer boundary notes without rewriting history.
5. Validate model/indexes, inspect diffs, record evidence, leave pending for user review.

# Risks

Git and editors do not obey the advisory lock. Existing exact-input checks are
retained as defensive detection, not a universal transaction. One exclusive lock
reduces read concurrency intentionally. Linked worktrees have independent operation
locks but share Git history; no cross-worktree concurrency guarantee is introduced.
Removing publisher-owned locking must not leave any CLI path unprotected.
