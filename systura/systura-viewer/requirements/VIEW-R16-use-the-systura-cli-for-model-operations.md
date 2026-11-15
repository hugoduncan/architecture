# VIEW-R16 Use the Systura CLI for Model Operations

Revision: 1

## Subject

The external provider of model reads, checks, and pin updates.

## Required outcome or constraint

Use the Systura CLI's public interfaces for definition and history retrieval,
structural validation, direct target-pin freshness, and supported pin updates.
Together with graph provision in VIEW-R15, these operations define the model-service
boundary. Do not implement a second Systura rules engine or import private CLI modules.
The viewer may transform results for presentation without changing their meaning.

Preserve the CLI's operation results, errors, and pending-state meaning. Separate
command results do not establish one coherent snapshot; apply VIEW-R4 before combining
them for review. Internal CLI preview/apply operations do not add a viewer diff display
or a second approval step. This requirement does not expand the supported pin-update
workflow into general source editing or select a transport mechanism.

## Rationale/source

The user accepted the context proposal that the CLI provides model operations,
not only the graph. This refines VIEW-R1 by assigning model-service responsibility
to the existing external tool while leaving presentation and interaction to the viewer.

## Satisfaction criterion

- Retrieve review evidence and apply one eligible pin update through public CLI
  interfaces, without private imports or independent model-rule implementation.
- Preserve unavailable evidence, failed operations, and pending updates as distinct
  outcomes rather than interpreting them as success or approval.
- Results from incompatible captures cannot enable confirmation.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
