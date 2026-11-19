# VIEW-D19 Use one global state selector for model reads

Revision: 1

## Subject

Committed or working state selection.
## Alternatives

One global selector; per-region selectors; working state only.
## Chosen alternative

One selector (working default, HEAD) for graph, validate,
status, and node reads. History and evidence reads have fixed states and say so.
## Rationale

VIEW-R4 requires the choice. One selector keeps observations
consistent in state and simple to explain.
## Consequences

Working and committed views cannot be shown side by side.
A working-tree catalog error also fails `head` reads
([decision 5](VIEW-D17-keep-structural-and-freshness-findings-as-separate-streams.md)).

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R4 — Identify Model State and Evidence Scope](../requirements/VIEW-R4-identify-model-state-and-evidence-scope.md)
