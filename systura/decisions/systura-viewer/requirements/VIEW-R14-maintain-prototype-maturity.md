# VIEW-R14 Maintain Prototype Maturity

Revision: 1

## Subject

The maturity classification and intended use of the Systura viewer product.

## Required outcome or constraint

The Systura viewer shall have **prototype** maturity. Its purpose at this maturity
is to explore and evaluate the viewer's behavior through controlled use, not to
provide a production-ready application or stable public interface guarantee.

State the prototype classification in the viewer product description and user-facing
usage documentation. Describe known limitations without claiming production readiness
from passing tests, implementation completion, or acceptance of an implementation task.
A later change of maturity requires an explicit product requirement revision;
it must not follow automatically from task closure.

Prototype maturity does not waive existing data-preservation, explicit link-confirmation,
revision-identity, untrusted-content, or honest-reporting requirements. It does not
require general-purpose hardening beyond the agreed product scope.

## Rationale/source

The user explicitly requested prototype maturity for the Systura viewer. This sets
a product maturity constraint, not an implementation or deployment choice, and does
not claim that a viewer implementation exists or that its requirements are satisfied.
The connection to VIEW-R1 identifies the product whose intended use is bounded;
it does not assert refinement coverage or satisfaction.

## Satisfaction criterion

- The viewer product description and user-facing usage documentation explicitly
  identify maturity as prototype and distinguish it from production readiness.
- Test and task-acceptance summaries do not imply a higher maturity level.
- Any higher maturity claim is supported by an explicitly revised product requirement,
  not only by implementation completion or successful tests.

These checks define the obligation; recording it does not establish satisfaction.

## Relationships

- Related to: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
