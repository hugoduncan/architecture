# Typed relationship reviews

Depends on reviews judge whether a source remains valid/applicable under its target.
Addresses reviews judge whether a decision remains appropriate for a requirement.
Use `valid`/`invalid` for Depends on and `appropriate`/`not-appropriate` for Addresses.
Neither establishes requirement satisfaction. An adverse outcome does not automatically
edit, replace, or retire a proposition.

## Versions and review eligibility

Use authoritative Markdown definitions and [Git versions](versioning.md). Resolve
historical paths through indexes at the referenced commit. Reject missing, ambiguous,
non-commit, unreachable, or inconsistent references and incomplete history.

Both reviewed endpoints must be current committed versions without staged or working
changes, and the source must currently declare the selected relationship. Retired
endpoints are permitted; expose their status. No Depends on assertion is needed to
review an Addresses relationship.

## Identity and persistence

Use one review stream per `(source ID, relation, target ID)`. Record both endpoint
versions, an explicit outcome and explanation, and predecessor event IDs in the
[event format](review-events.md). New events use schema 2; read schema 1 as dependency
reviews without altering bytes or returned objects. Reject unsupported formats.

Predecessor links order events. Multiple tips conflict until a new explicit review
supersedes all observed tips in that stream. Retain predecessors. Neither timestamp
order nor a review of a different relation resolves the conflict.

Follow the [assess operation](revision-tooling.md) for validation, exclusive writer
ownership, atomic non-overwriting publication, and concurrent-change rejection.
Commit new events separately for durability. Never infer outcomes, automatically
approve reviews, or modify/delete committed evidence. Validate byte retention across
all HEAD ancestors, including merge parents.

## Currency

Read authored relationships and calculate the [report statuses](review-reporting.md).
No review is unassessed; pending endpoint edits remain pending; changed endpoint
versions require a new review. Matching adverse judgments remain adverse, not current
support. Keep uncommitted evidence visibly non-durable.

Every requirement version change triggers direct Addresses reconsideration, including
wording corrections and Unknown resolution. Review may confirm an unchanged decision
without editing its definition. Retain old bases/outcomes and do not clear other
streams. See the [reconsideration cases](evolution-requirements/decision-reconsideration.md).

Expose indirect affected paths for Depends on only. Do not convert Addresses into a
validity dependency or infer transitive reconsideration. Report removed/retargeted
relationships separately, preserving their typed identity and earlier evidence.

## Scope

Keep dependency checks explicitly scoped. Do not publish a combined governance-clean
verdict while retired-source blocking is unspecified. Unknown: whether outstanding
reviews of retired decisions block such a verdict. Their reviews remain visible.

Stable-worktree and cooperating-writer limits apply. Discarded ancestry, reviewer
authentication, undeclared relationships, normative-support tracking, and automatic
evidence monitoring are outside these review operations. [Navigation maintenance](navigation-maintenance.md)
is separate and must not perform semantic judgments.
