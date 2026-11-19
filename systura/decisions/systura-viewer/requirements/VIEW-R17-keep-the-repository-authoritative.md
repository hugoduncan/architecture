# VIEW-R17 Keep the Repository Authoritative

Revision: 1

## Subject

The authority and ownership of model data, history, and viewer state.

## Required outcome or constraint

Systura definitions in the selected repository are the authoritative model. Git
provides retained history. Viewer caches and display state are derived and disposable;
do not require a separate authoritative model database or review ledger.

Record supported model changes in the repository through the CLI. A cached result,
local mark, or imported snapshot does not override repository state. Discarding viewer
state must not delete model data or recorded reviews. Saved display preferences are
permitted but must not supply missing model meaning or review judgments.

## Rationale/source

The user accepted an explicit authority boundary. This refines VIEW-R1 by keeping
the viewer a consumer of the Git-backed model rather than a competing system of record.

## Satisfaction criterion

- Remove viewer caches and preferences, then reopen the repository: model data and
  recorded reviews remain available from the repository and retained Git history.
- A stale cache or imported snapshot cannot replace the selected repository's current
  model or silently publish a review judgment.
- A successful supported pin update is present in repository files, not only viewer state.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
