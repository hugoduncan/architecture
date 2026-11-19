# VIEW-D13 Compose link evidence from separate public reads with an agreement check

Revision: 1

## Subject

Source of review evidence for one reviewable edge.
## Alternatives

Separate public reads with a value comparison; a new combined
CLI evidence command; one read and trust in its values; a shared snapshot session.
## Chosen alternative

Read status (working), both endpoints (head), and the
pinned basis (resolve) separately. Compare source and target committed revisions,
pin, and edge key between the status entry and head reads. On any disagreement
or missing value, show each value with its read and block no exploration. Never
select one value.
## Rationale

Uses existing public reads (VIEW-R16) and the revision-and-pin
agreement level selected in VIEW-D2, without a session mechanism (VIEW-R4).
## Consequences

Up to four reads per evidence view. The basis read runs only
for exactly one status entry with a pin. Agreement does not prove identical text
or approval. The later write task still needs publication binding (VIEW-D2).

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Unresolved relationship review

VIEW-D7 is retired and replaced by VIEW-D30 for the result-version change. The
Depends on link below retains its original target and missing basis. Applicability
under the replacement is not reconciled by task 019’s contract tests.

## Relationships

- Addresses: [VIEW-R4 — Identify Model State and Evidence Scope](../requirements/VIEW-R4-identify-model-state-and-evidence-scope.md)
- Addresses: [VIEW-R6 — Inspect the Evidence for a Local Link Review](../requirements/VIEW-R6-inspect-the-evidence-for-a-local-link-review.md)
- Addresses: [VIEW-R16 — Use the Systura CLI for Model Operations](../requirements/VIEW-R16-use-the-systura-cli-for-model-operations.md)
- Depends on: [VIEW-D2 — Check Material Revisions and Pins Before Confirmation](VIEW-D2-check-material-revisions-and-pins-before-confirmation.md)
- Depends on: [VIEW-D7 — Invoke a Same-checkout CLI Through Bounded Subprocesses](archived/VIEW-D7-invoke-a-same-checkout-cli-through-bounded-subprocesses.md)
