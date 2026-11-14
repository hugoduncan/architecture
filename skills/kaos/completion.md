# Local execution and reporting policy

These are local conventions for applying KAOS through this skill, not additions
to KAOS model semantics or procedures attributed to the cited papers. They use
broader requirements-engineering practices to separate useful delivery from
supported conclusions. Use the compact [review records](review-records.md).

Apply the [output boundary](output-boundary.md): analysis produces an independent
description and findings, not automatic changes to an authoritative model.

## Set the completion target

Before detailed analysis, record:

- **Intended use:** the decision or action that the model must support.
- **Scope:** required goals, scenarios, boundaries, and exclusions.
- **Critical concerns:** errors that would make the model misleading or unsafe
  for that use.
- **Required evidence:** checks needed to support that use and their acceptance
  conditions, if known.
- **Decision owner:** who can accept the scope and remaining uncertainty.

Use the request and available evidence. If information is absent, propose a
completion target and mark it unconfirmed. Ask focused questions when the missing
information changes boundaries, top-level goals, or responsibility assignments.
Otherwise proceed with visible assumptions. Do not require a separate approval
exchange for every exploratory model.

## Challenge important reasoning

Apply the [reasoning challenges](reasoning-checks.md) to top-level refinements,
goals with high-impact failures, uncertain capability assignments, timing or
progress claims, and disputed stakeholder goals. Record why these paths matter.
For other obligations, record the check result or mark them unchecked/deferred
with a reason. A smaller review scope does not discharge deferred obligations.

A link-complete model is not necessarily a sound model. Each important path needs
a concrete success or failure walkthrough, an argument tied to assumptions, and
any counterexample found. Seek independent review where consequence or uncertainty
warrants it; disclose when the author also performed the review.

## Give material gaps a disposition

A gap is material when it affects a boundary, goal, assignment, important argument,
or the model's fitness for its intended use. For each material gap, state:

1. The conclusion or use it prevents.
2. The work that can still proceed.
3. The owner, evidence, or action needed to resolve it.

Example: an unconfirmed software boundary permits exploratory goals but prevents
accepted agent allocation. Ask the requester to confirm the boundary. An absent
reviewer prevents confirmed intent validation, not delivery of an honest draft.
An unchecked important refinement prevents calling that refinement established;
it need not prevent delivering a draft that exposes the limitation.

## Report four independent statuses

| Dimension | Report |
|---|---|
| Delivery | Which agreed artifacts are delivered, partial, or absent; whether the completion target is confirmed |
| Requirements verification | Checks performed, actual results, evidence, and unchecked obligations |
| Intent validation | Goals and boundaries confirmed by stakeholders, disputed, or awaiting confirmation |
| External agreement | Expectations agreed, rejected, or awaiting owner review; owner and scope of each response |

These are independent dimensions, not a single maturity score. Do not infer
validation from delivery, agreement from assignment, or proof from passing tests.
Use “not applicable” only with a reason. Name supported uses and uses that the
available evidence does not support. Preserve draft status while material issues
remain unresolved.

## Stop at a useful, bounded result

Stop when the scoped leaves are actionable or have explicit allocation gaps,
important success and failure scenarios have been examined, and each material
unresolved issue has a consequence and resolution path. If scope is unconfirmed,
say that this stop applies to the proposed scope only. Do not enumerate every
conceivable failure or expand scope merely to remove all uncertainty.

If access, time, or runtime interruption prevents these checks, report partial
work and missing checks when possible. Do not label it adequate for the intended
use without evidence. Reporting instructions do not guarantee eventual execution,
recovery, or delivery. End with the most important remaining decision and its effect.
