❌ Do not run Systura Python regression with shell `&`.

A non-interactive shell starts background jobs with SIGINT ignored. Child processes inherit that setting. Launcher and shutdown tests that send SIGINT to the viewer service then time out. These are test-run errors, not product defects.

This occurred in task 014 (two launcher timeouts) and again in task 015 (four shutdown timeouts during full regression). The full run takes more than 12 minutes. Run it in the foreground with a long tool timeout. Do not background it. `viewer/README.md` also records this rule.

If SIGINT tests time out only in a backgrounded run, rerun them in the foreground before you investigate production signal handling.

Evidence: task 015 `implementation.md`, “Slice 9 — full regression reconciliation”; task 014 `implementation.md`, final re-review foreground verification.
