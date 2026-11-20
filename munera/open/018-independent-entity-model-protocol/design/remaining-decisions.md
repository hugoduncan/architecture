# Remaining decisions

Vocabulary-entry format and authored relationship-entry syntax; remaining local-ID/path grammar
and repository identifier encoding; relationship extensions; discovery, maintenance,
and validation operations; standalone publication; and future cross-protocol reference
integration. The selected boundary and prefixed identity scheme remain unchanged.

## Storage boundary

[EM-D11](storage.md) selects `systura/entities/` and its internal layout. Task 020
implemented only Decisions storage. Development records remain in the Decisions
branch; no Entities store or tooling is implemented by this design choice.
