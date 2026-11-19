# EM-D1 Separate Entity Model and Decision Protocols

Revision: 1

## Subject

Authority and lifecycle boundary of the entity-model protocol.

## Alternatives

Extend Systura Decisions; subordinate model lifecycle to decisions; define a standalone protocol.

## Chosen alternative

Use Systura Entities as a standalone entity-model protocol with independent
definitions and lifecycle.
Allow several models to be referenced by one decision structure without merging
or selecting them implicitly. Systura Decisions may describe the protocol's development,
but protocol use must not depend on Systura Decisions. Defer cross-protocol link integration.

## Rationale

The user identified different lifecycles and multiple method-derived alternatives. A separate authority avoids forcing competing models into one decision-owned entity graph.

## Consequences

Expected benefits are independent model evolution and explicit scope. Costs include
separate version/reference design and compatibility work. No generator, tool,
protocol implementation, or approval of individual models follows from this choice.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
