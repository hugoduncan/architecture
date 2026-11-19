# R28 Scope the Protocol to Single-developer Use

Revision: 1

## Subject

The operating context of the Systura protocol.

## Required outcome or constraint

Define the protocol for use by one developer on a non-shared computer. No multi-user
writes to the working repository are expected. Shared-computer operation and
coordination of writes from multiple users are outside the required operating scope.
Do not require multi-user collaboration, user accounts, roles, or access-grant
management as part of normal protocol use.

The developer may use editors, Git, CLI commands, and local automation on the same
repository. Single-developer use does not mean that only one process can access the
repository or that local inputs cannot change during an operation. Do not mandate
concurrency behavior in the protocol. Implementations select and document their
coordination, input-change detection, publication, and recovery mechanisms. Keep
record identity, explicit review judgments, pending-state meaning, and valid-result
rules in the protocol; they do not select a concurrency mechanism.

## Rationale/source

The user explicitly requested a context requirement that the protocol is for a
developer on a non-shared computer and that no multi-user writes are expected.
The user subsequently required concurrency behavior to belong to implementations,
not the protocol. This records the intended environment and specification boundary,
not a new concurrency mechanism or a claim that all local operations are serialized.

## Satisfaction criterion

- The protocol's stated operating context identifies one developer, a non-shared
  computer, and no expected multi-user writes.
- Normal protocol use does not depend on a multi-user service, protocol-managed
  accounts, roles, or access grants.
- Review local-write rules without assuming that single-developer use excludes
  editor, Git, or automation activity. The protocol mandates no lock, serialization,
  race-check, or recovery mechanism; implementation policy is explicitly separate.

These are acceptance checks, not evidence of implementation or satisfaction.
