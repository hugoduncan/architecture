# Local completion and challenge records

Use with [templates](templates.md), [completion policy](completion.md), and
[reasoning checks](reasoning-checks.md). These are local reporting conventions,
not official KAOS notation. Compact prose is sufficient if it retains the fields.

## Completion target

| Intended use | Scope and exclusions | Critical concerns | Required evidence / acceptance conditions | Decision owner | Confirmed or proposed |
|---|---|---|---|---|---|
| Decision or action supported | Boundaries and scenarios | Consequential errors | Checks needed; unknown conditions stay open | Role/person or unknown | Evidence of agreement, or unconfirmed |

## Reasoning challenge

| Model ID / obligation | Selection reason | Scenario and assumptions | Argument or counterexample | Result / evidence | Change or remaining obligation |
|---|---|---|---|---|---|
| Refinement, operation, or expectation | Consequence, uncertainty, timing, or dispute | Concrete witness or trace; analysis limits | Explain how conditions lead to the conclusion | Proved / argued / counterexample found / unchecked | Follow-up and its effect |

For minimality, record each removed child and its witness separately. A witness
that the parent fails without a child supports that child's necessity. When a
challenge was not performed, record why; do not populate a result as if it ran.

## Material gaps

| Gap / model IDs | Conclusion or use prevented | Work still permitted | Resolution owner, evidence, or action |
|---|---|---|---|
| Unconfirmed boundary | Accepted allocation | Exploratory goal modeling | Requester confirmation |

## Delivery and maturity

| Dimension | Status and scope | Evidence | Remaining gap |
|---|---|---|---|
| Delivery | Delivered / partial / absent; target confirmed or proposed | Artifact references | Missing output |
| Requirements verification | Per-check results, not a single pass label | Arguments, scenarios, tests, review findings | Unchecked or failed obligations |
| Intent validation | Confirmed / disputed / unconfirmed by goal and boundary | Owner responses | Missing decisions |
| External agreement | Agreed / rejected / unconfirmed by expectation | Owner and scoped response | Missing agreement |

State supported uses and unsupported uses. Mark the overall model draft if material
issues remain. End with the most important remaining decision and its effect.

## Illustration: unavailable intent reviewer

**Target:** deliver an exploratory model for planning a review; whether it can
support implementation approval is a separate question.

**Challenge:** the reviewer never responds. The assistant can still produce
explicit goals and questions, but cannot claim that intent is validated. Reporting
this gap preserves honesty; it does not satisfy the missing-review expectation.

**Gap:** intent confirmation is absent. Review preparation can proceed; accepted
requirements cannot be claimed. The named decision owner must review the goals.

**Status:** a draft can be delivered; any performed verification has its own
results; intent validation remains unconfirmed; relevant external expectations
remain unagreed. This is an illustration, not evidence that a skill execution passed.
