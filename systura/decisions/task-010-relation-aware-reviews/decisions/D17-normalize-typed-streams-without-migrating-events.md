# D17 Normalize Typed Streams Without Migrating Events

Revision: 1

## Subject

Internal review model and persistence integration.

## Alternatives

- Separate dependency and reconsideration engines/ledgers.
- Migrate all retained events to schema 2.
- One typed internal model over immutable schema-1/schema-2 storage.

## Chosen alternative

Use one typed internal stream identity and relation policy table over the existing
Git-backed repository and event-store boundaries. Normalize schema-1 relation to
`depends-on` only in interpretation; retain original event objects for history and
retention checks. All new persisted events use schema 2. Select outcomes by relation
before publication and validate historical typed assertions on load.

Catalog/version lookup owns endpoint identity and historical states; relationship
extraction owns validated authored triples; review logic owns stream tips and currency;
the event store owns immutable bytes and publication. Keep the dependency-pair
projection for existing callers rather than duplicating parsers or changing Git
provenance. Do not introduce a generic graph engine or another ledger.

## Rationale

A shared typed model preserves D16 isolation while reusing the established retention and publication safeguards. Storage migration would violate evidence immutability.

## Consequences

Schema interpretation must never leak into rewritten historical JSON. Internal adapters add some branching, but avoid parallel conflict and durability logic. No redesign of version provenance or locking is authorized.

These are task-010 implementation choices, not claims of implemented behavior.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Addresses: [R11@1 — Preserve Typed Review Identity](../requirements/R11-preserve-typed-review-identity.md)
- Addresses: [R12@1 — Preserve Immutable Review History](../requirements/R12-preserve-immutable-review-history.md)
- Addresses: [R13@1 — Detect Relation-specific Review Needs](../requirements/R13-detect-relation-specific-review-needs.md)
- Addresses: [R15@1 — Preserve Existing Tooling Contracts](../requirements/R15-preserve-existing-tooling-contracts.md)
- Depends on: [D16@1 — Provide Relation-aware Review Tooling](../../systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
