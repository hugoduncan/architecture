# CLI-R16 Maintain Prototype Maturity

Revision: 1

## Subject

The maturity classification and intended use of the Systura CLI product.

## Required outcome or constraint

The Systura CLI shall have **prototype** maturity. Its purpose at this maturity
is to explore and evaluate the CLI's behavior through controlled use, not to
provide a production-ready service or stable public interface guarantee.

State the prototype classification in the CLI product description and user-facing
usage documentation. Describe known limitations without claiming production readiness
from passing tests, implementation completion, or acceptance of an implementation task.
A later change of maturity requires an explicit product requirement revision;
it must not follow automatically from task closure.

Prototype maturity does not waive existing data-preservation, explicit-authorization,
revision-identity, or honest-reporting requirements. It does not require general-purpose
hardening beyond the agreed product scope.

## Rationale/source

The user explicitly requested prototype maturity for the Systura CLI after task 012's
implementation and bounded reviews. This sets a product maturity constraint, not a
new implementation scope for task 012 or a claim that every product requirement is
satisfied. The connection to CLI-R1 identifies the product whose intended use is bounded;
it does not assert refinement coverage or satisfaction.

## Satisfaction criterion

- The CLI product description and user-facing usage documentation explicitly identify
  maturity as prototype and distinguish it from production readiness.
- Test and task-acceptance summaries do not imply a higher maturity level.
- Any higher maturity claim is supported by an explicitly revised product requirement,
  not only by implementation completion or successful tests.

These checks define the obligation; recording it does not establish satisfaction.

## Relationships

- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
