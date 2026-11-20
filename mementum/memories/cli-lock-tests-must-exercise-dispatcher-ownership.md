🔁 Test CLI lock lifetime through the production dispatcher, not a lock acquired by the test.

Task 022's first contention test held `operation_lock` itself while calling the publisher. Competing processes were refused, but the test would still pass if the CLI released its own lock before publication or result construction.

The corrected test runs the real dispatcher in a child process. Trace-based synchronization pauses it during publication recheck and post-write result-envelope construction, without replacing collaborators or acquiring the lock in the test. Real competing read and maintenance processes must return `writer-busy` at both pauses. After the child completes, both operations must succeed.

For future shared-dispatch changes, preserve this ownership boundary. Publisher-only tests can verify publication behavior, but cannot establish that callers retain the lock through response construction. Use deterministic process synchronization rather than timing sleeps, and check release as well as exclusion.

Evidence: task 022 `steps.md`, “Test review follow-up”; `implementation.md`, “Dispatcher lock review follow-up”; commit `0ed0b1d`.
