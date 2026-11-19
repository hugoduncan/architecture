❌ Do not write implementation progress into a Munera task's `design.md` or `plan.md`.

In task 016, implement passes followed the instruction "keep `design.md`, `plan.md`, and `steps.md` synchronized". They added one status sentence for each slice to the `design.md` Intent and to the `plan.md` Approach. Each section grew to about 1,000 words. Reviews then added a step to remove this log. The `review-follow-up-steps` and `review-follow-up-plan` workflows read `design.md` as read-only context. Because of this, the design-status step stayed blocked for more than 60 follow-up passes. Each pass recorded "blocked" again. A follow-up pass that could edit the plan removed the `plan.md` log.

Rules:
- Edit `design.md` only when the intent, scope, constraints, or acceptance change. Record progress in `steps.md` and `implementation.md`.
- If a review step needs a `design.md` edit, use `review-follow-up-design` (it reads `design-steps.md`) or ask the user to edit the file directly. Do not retry the step in steps or plan follow-up passes.
- When a step stays blocked for a second pass, escalate it. Do not record the block again.

Evidence: task 016 `implementation.md`, review follow-ups 2–65; `steps.md` design-status item; commits `340bf4b`, `229a0bd`.
