# Remaining decisions

Relationship extensions; discovery, maintenance,
and validation operations; standalone publication; and future cross-protocol reference
integration. The selected boundary and prefixed identity scheme remain unchanged.

## Storage boundary

[EM-D11](storage.md) selects `systura/entities/` and its internal layout. Task 020
implemented only Decisions storage. Development records remain in the Decisions
branch; no Entities store or tooling is implemented by this design choice.

EM-D17 leaves external-citation packaging to consumers; a mandatory repository
identifier encoding is not pending protocol work. Concrete cross-protocol embedding
remains separate.
