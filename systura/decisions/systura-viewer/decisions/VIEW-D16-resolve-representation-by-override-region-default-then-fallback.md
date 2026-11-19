# VIEW-D16 Resolve representation by override, region default, then fallback

Revision: 1

## Subject

Representation selection rules left open by VIEW-D8.
## Alternatives

Direct inputs with documented precedence and fallback; an
inherited context store; per-call cosmetic variants.
## Chosen alternative

Regions declare a default intent and pass it explicitly.
Nested regions can override. Resolved intent = override, else default. An
unsupported entity/intent pair renders the list-item form with visible diagnostic
text. A separate priority function sets only emphasis and in-group order.
For each VIEW-R9 context: available space is handled by CSS only; interaction
mode is handled by native controls; loading state is the only frame
(`loading`, `ready`, `stale`, `failed`); capabilities and review step are not
modeled until the write task needs them.
## Rationale

Meets VIEW-R9 precedence, fallback, and diagnostic obligations
while keeping VIEW-D8's direct-input approach. The omitted capability and
review-step contexts follow the VIEW-R9 clause "Use only context needed by
actual workflows": no read-only workflow sets or reads them.
## Consequences

More contexts can justify a context mechanism later. Tests must
check that priority does not change meaning.

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R9 — Adapt Representation to Semantic Context](../requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- Addresses: [VIEW-R10 — Prioritize Findings Without Hiding Their Meaning](../requirements/VIEW-R10-prioritize-findings-without-hiding-their-meaning.md)
- Depends on: [VIEW-D8 — Use Direct Semantic Inputs Before a Context Framework](VIEW-D8-use-direct-semantic-inputs-before-a-context-framework.md)
