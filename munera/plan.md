# Plan

1. [018-independent-entity-model-protocol](open/018-independent-entity-model-protocol/design.md)
   — define Systura Entities for multiple purpose-bounded entity models with
   lifecycle independent of Systura Decisions. Selected: short semantic model IDs,
   full prefixed entity IDs, local links/vocabulary, and explicit membership rules.
   Next: model version identity, retained references, retirement, and replica
   conflicts; then storage and record syntax. Task 017 closed as superseded,
   not as implemented. Family naming is selected; tool implementation remains
   outside the completed design work.

2. [020-decisions-family-storage-layout](open/020-decisions-family-storage-layout/design.md)
   — migrate Decisions storage to `systura/decisions/`, rename protocol documents
   and the protocol model, and preserve retained reads. Entities storage remains
   undecided. Migration implemented; full regression passes (438 Python, 124 Node,
   five repository migration checks). Task remains open; closure is separate from implementation publication.

Closed tasks are in [closed/](closed/).
