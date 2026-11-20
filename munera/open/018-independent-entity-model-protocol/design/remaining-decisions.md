# Remaining decisions

The [publication approach](publication.md) is adopted (EM-D22), but the standalone
specification and its requirement review remain to be done. Surface any governing
gaps or conflicts found during consolidation for separate decisions. Concrete
cross-protocol integration remains outside this pass.

## Storage boundary

[EM-D11](storage.md) selects `systura/entities/` and its internal layout. Task 020
implemented only Decisions storage. Development records remain in the Decisions
branch; no Entities store or tooling is implemented by this design choice.

EM-D17 leaves external-citation packaging to consumers; a mandatory repository
identifier encoding is not pending protocol work. Concrete cross-protocol embedding
remains separate.
