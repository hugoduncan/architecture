# VIEW-D26 Derive link attention from separate freshness observations

Revision: 1

## Subject

Source and presentation of "needs attention" for links.

## Alternatives

No marking; merge structural and freshness findings into one row for each link; derive
attention from the freshness stream only and keep structural findings in their own tab.

## Chosen alternative

Freshness-only derivation: stale or no reviewed pin, shown with the freshness
observation, in list rows, graph edges, link rows, and the drawer. Line style and text
mark the status, not color alone.

Match source, kind, target, and pin exactly. Missing, ambiguous, or disagreeing entries
are unknown. A pending null pin needs attention; a pending non-null mismatch needs
attention; a pending match does not, but remains pending, not fresh. A pending entry
without a committed target is unknown. Count unknown edges separately. Stale or failed
freshness supplies no current count; retained counts are explicitly stale. List/map
marks and attention filtering use outgoing links and retain unknown sources. Preserve
original CLI statuses and separate Structural and Freshness counts. A matching pin is
not approval.

## Rationale

A merged row conflicts with VIEW-D17 (two streams, own observations, no combined
verdict). The freshness stream has the per-link status.

## Consequences

The drawer shows two counts that can describe the same links (the pre-redesign
measurement was 95 and 95). Attention marks need a stale or failed state.

## Evidence and review limits

Implemented in task 016. See the [acceptance evidence](../../../../munera/closed/016-systura-viewer-layout-redesign/implementation.md). Expected benefits are not approval or
satisfaction. Reviewable links below are unassessed and unpinned; structural validation
does not reconcile them.

## Relationships

- Addresses: [VIEW-R5 — Distinguish Consistency Findings from Review Judgments](../requirements/VIEW-R5-distinguish-consistency-findings-from-review-judgments.md)
- Addresses: [VIEW-R10 — Prioritize Findings Without Hiding Their Meaning](../requirements/VIEW-R10-prioritize-findings-without-hiding-their-meaning.md)
- Depends on: [VIEW-D17 — Keep structural and freshness findings as separate streams](VIEW-D17-keep-structural-and-freshness-findings-as-separate-streams.md)
