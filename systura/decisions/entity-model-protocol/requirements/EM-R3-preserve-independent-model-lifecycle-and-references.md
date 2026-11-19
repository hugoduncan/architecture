# EM-R3 Preserve Independent Model Lifecycle and References

Revision: 1

## Subject

Entity-model evolution and references from independent consumers.

## Required outcome or constraint

Specify model lifecycle independently of decision-model lifecycle. One decision
structure may refer to several entity models. Revising, retiring, or retaining a
model must not force a corresponding decision transition, require Systura Decisions to operate,
or silently change what a retained reference designates.

Distinguish logical model identity from exact historical content. Preserve the
meaning of retained citations through rename, move, replacement, and retirement.
Report unavailable content or ambiguity explicitly; never substitute another model
or latest state for an unavailable historical target. Define version and retention
rules in the entity-model protocol rather than inherit Systura Decisions pins/revisions.

## Rationale/source

The user stated that entity models and decision models have different lifecycles and approved a separate protocol. Exact citation mechanisms remain design work, not an implemented integration.

## Satisfaction criterion

- Change and retire one of two models referred to by a decision structure without
  changing the other's identity or retiring the decision.
- Retrieve retained referenced content after a rename or report unavailability;
  do not redirect to an alternative model or silently use current content.
- The protocol specifies its own version/lifecycle rules without requiring a
  Systura runtime, review ledger, or matching decision-state transitions.
