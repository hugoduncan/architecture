# D18 Extend Assess With Explicit Relation Selection

Revision: 1

## Subject

Review authoring interface and compatibility.

## Alternatives

- Add a separate reconsider command.
- Require a relation on every assessment and break old invocation.
- Extend assess with an optional relation defaulting to depends-on.

## Chosen alternative

Retain `assess SOURCE@prefix TARGET@prefix --outcome VALUE --note TEXT` and add
`--relation depends-on|addresses`, defaulting to `depends-on`. Addresses authors must
select it explicitly; never infer relation from endpoints or outcome. Enforce
valid/invalid for dependencies and appropriate/not-appropriate for Addresses.
Both relations require current committed endpoints and a currently declared edge.
Keep --root placement and JSON success/error conventions; failures do not publish.
Current and resolve remain unchanged; history returns original immutable event
objects, including schema-2 relation fields on new events.

## Rationale

Explicit selection prevents an appropriateness judgment from silently entering the dependency stream while preserving old invocation syntax.

## Consequences

Old clients can still author dependency reviews, but consumers must accept schema-2 output for newly written events. Unknown or mismatched outcomes are errors, not conversions.

These are task-010 implementation choices, not claims of implemented behavior.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R11 — Preserve Typed Review Identity](../requirements/R11-preserve-typed-review-identity.md)
- Addresses: [R12 — Preserve Immutable Review History](../requirements/R12-preserve-immutable-review-history.md)
- Addresses: [R15 — Preserve Existing Tooling Contracts](../requirements/R15-preserve-existing-tooling-contracts.md)
- Depends on: [D16 — Provide Relation-aware Review Tooling](../../systura/decisions/archived/D16-provide-relation-aware-review-tooling.md)
