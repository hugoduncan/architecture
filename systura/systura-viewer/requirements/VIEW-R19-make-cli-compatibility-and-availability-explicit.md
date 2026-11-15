# VIEW-R19 Make CLI Compatibility and Availability Explicit

Revision: 1

## Subject

The viewer dependency on an available, compatible local Systura CLI.

## Required outcome or constraint

Document the supported CLI version or interface contract and the local prerequisites
needed to use it. A single documented compatible CLI version is sufficient for the
prototype; broad backward compatibility is not required.

Report a missing or unavailable CLI, unsupported output format, and failed operation
with the affected operation and a useful next step. Do not present these failures as
a successful empty model or silently fall back to parsing repository files. Disable
operations whose required CLI capability is unavailable. A retained usable view may
remain visible only with the stale or snapshot labeling required by VIEW-R12.

Unknown: the supported CLI version or interface contract and prerequisites must be
selected and documented before implementation acceptance.

## Rationale/source

The user accepted an explicit dependency and compatibility boundary. This refines
VIEW-R1 without imposing a stable public compatibility guarantee on either prototype.

## Satisfaction criterion

- Run the documented viewer/CLI combination and verify the required public operations.
- Remove access to the CLI, supply an unsupported format, and cause an operation to
  fail: each produces a clear diagnostic rather than a fabricated empty result.
- Required capabilities that are unavailable cannot perform writes; the viewer does
  not reconstruct model data directly from files as a hidden fallback.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
