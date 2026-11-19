❌ Do not run Systura Python regression with shell `&`.

A non-interactive shell starts background jobs with SIGINT ignored. Child processes inherit that setting. Launcher and shutdown tests that send SIGINT to the viewer service then time out. These are test-run errors, not product defects.

This occurred in tasks 014, 015, and 016. In task 016, the 145-test viewer suite took 22–24 minutes. This was longer than a 20-minute foreground tool limit, so the run went to the background, and the 4 launcher tests failed. Another session hit a 900-second limit, and its run did not count as a pass. Run the suite in the foreground and set the tool timeout to at least 1,800 seconds. Do not background it. `viewer/README.md` also records this rule.

If SIGINT tests time out only in a backgrounded run, rerun them in the foreground before you investigate production signal handling.

Evidence: task 015 `implementation.md`, “Slice 9 — full regression reconciliation”; task 014 `implementation.md`, final re-review foreground verification; task 016 `implementation.md`, review follow-ups 8, 30, 31, and 48.
