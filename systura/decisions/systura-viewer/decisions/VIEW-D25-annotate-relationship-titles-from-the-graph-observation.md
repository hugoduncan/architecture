# VIEW-D25 Annotate relationship titles from the graph observation

Revision: 1

## Subject

Source of the endpoint title in a relationship row.

## Alternatives

Show the ID only; annotate the row with the title from the graph observation; request a
new CLI field in the node read.

## Chosen alternative

Graph-observation annotation, with an explicit state when the graph read is stale,
failed, or lacks the endpoint.

## Rationale

No CLI change. It follows the list-membership annotation pattern. Each displayed value
comes from one observation (VIEW-R4, VIEW-D13).

## Consequences

A title can disagree with the node read after an external edit. The annotation shows its
own observation state.

## Evidence and review limits

Implemented in task 016. See the [acceptance evidence](../../../../munera/closed/016-systura-viewer-layout-redesign/implementation.md). Expected benefits are not approval or
satisfaction. Reviewable links below are unassessed and unpinned; structural validation
does not reconcile them.

## Relationships

- Addresses: [VIEW-R3 — Inspect Directed Typed Relationships](../requirements/VIEW-R3-inspect-directed-typed-relationships.md)
- Addresses: [VIEW-R4 — Identify Model State and Evidence Scope](../requirements/VIEW-R4-identify-model-state-and-evidence-scope.md)
- Depends on: [VIEW-D13 — Compose link evidence from separate public reads with an agreement check](VIEW-D13-compose-link-evidence-from-separate-public-reads-with-an-agreement-check.md)
