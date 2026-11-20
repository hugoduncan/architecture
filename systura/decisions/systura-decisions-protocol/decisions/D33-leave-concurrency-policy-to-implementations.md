# D33 Leave Concurrency Policy to Implementations

Revision: 1

## Subject

The boundary between Systura protocol semantics and implementation coordination.

## Alternatives

- Mandate worktree locks, capture/recheck behavior, atomic publication, and journal
  recovery in the protocol.
- Mandate only a single-process concurrency model for all protocol users.
- Leave concurrency behavior to implementations while retaining model semantics.

## Chosen alternative

The protocol specifies valid records, identity and revisions, relationship meaning,
explicit judgments, pending state, and operation results. It mandates no concurrency
behavior: no locks, serialization, shared sessions, exact-input race detection,
atomic replacement, or transaction-journal mechanism.

Use the stated context of one developer on a non-shared computer with no expected
multi-user writes. This does not promise single-process access. Implementations
state their supported operating assumptions, coordination, interrupted-operation
behavior, and safety limits separately.

A completed pin update records an explicit judgment for a selected source/relation/
target and reviewed target revision. Matching numbers do not supply that judgment.
Pending changes are not durable reconciliation. Incomplete or invalid catalogs must
not be reported as valid completed results. These semantic constraints remain even
though the protocol no longer selects concurrency mechanisms.

The CLI chooses an operation lock, atomic replacement, input checks, and journal
recovery in CLI-D1. The viewer's revision-and-pin review checks remain its product
choice. Neither policy is silently imposed on other protocol implementations.

## Rationale

The user explicitly said the protocol should not mandate concurrency behavior.
The single-developer context does not justify prescribing one coordination mechanism
for all implementations. Separating the layers preserves simple protocol semantics
without removing useful safeguards from the existing CLI.

## Consequences

- Remove operational serialization, capture-race, lock, and journal prescriptions
  from the standalone protocol; retain CLI documentation for actual tool behavior.
- Protocol conformance does not establish concurrent-use safety or exact-text
  agreement throughout a human review. Implementations must not imply those guarantees
  merely from valid model data or a successful report.
- Independent revision allocations on branches can still conflict. Identity uniqueness,
  retained history, explicit conflict handling, and materiality rules remain semantic
  obligations, not a distributed allocation mechanism.
- D21/D22/D24 retain their identity, pin, and local-review choices. D14 and task-owned
  D28 remain tooling choices; this decision does not retire them or erase their history.
- R5's independent completeness remains: the protocol states its own boundary and
  valid-state rules without requiring readers to consult CLI decisions or code.

This records the selected boundary, not a claim of implementation safety or satisfaction.

## Relationships

- Addresses: [R28 — Scope the Protocol to Single-developer Use](../requirements/R28-scope-the-protocol-to-single-developer-use.md)
- Related to: [R5 — Preserve Independent Completeness](../requirements/R5-preserve-independent-completeness.md)
- Related to: [CLI-D1 — Use One Operation Lock and Atomic File Replacement](../../systura-cli/decisions/archived/CLI-D1-use-one-operation-lock-and-atomic-file-replacement.md)
