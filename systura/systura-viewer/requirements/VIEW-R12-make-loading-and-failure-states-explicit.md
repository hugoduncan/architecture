# VIEW-R12 Make Loading and Failure States Explicit

Revision: 2

## Subject

The viewer’s behavior when data or operations are incomplete or unavailable.

## Required outcome or constraint

Distinguish loading, valid empty model, no filter matches, invalid input, unavailable
evidence, lost connection, stale display, and failed publication. Show the affected
operation and a safe next step. Keep the last usable view only with explicit stale
or snapshot labeling. Block confirmation when review identities, revisions, or the
selected pin disagree, endpoints are pending, or required evidence is unavailable.
Do not use exact capture equality as the review eligibility test.

Do not clear selections or findings in a way that presents a failed read as success.
Retrying a read may refresh data; retrying a write must not replay an old judgment
without revalidation and renewed developer confirmation.

## Rationale/source

Explicit frame and fallback behavior from the semantic-UI skill refines VIEW-R1. The UI must expose operational uncertainty instead of presenting it as model consistency.

## Satisfaction criterion

- A failed refresh retains a labelled prior view or an explicit error, never an
  apparently current empty graph.
- Valid empty input and zero search matches have distinct explanations and actions.
- Disconnect after review; no success is shown. A retry requires renewed confirmation
  and revision/pin and endpoint-pending checks, with normal CLI publication safeguards.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
