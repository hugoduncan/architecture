# Current CLI result contract

The three public entry points, `systura_review.py`, `systura_relationships.py`,
and `systura_maintain.py`, use `systura/2`. Each non-help invocation emits one JSON
object on stdout. Success exits 0; tool-produced errors exit 2. Outstanding freshness
findings do not change a successful exit. Help prints usage, not this envelope.

- [Envelope and diagnostics](result-contract/envelope.md)
- [Records, relationships, and pending state](result-contract/records.md)
- [All operation payloads](result-contract/operations.md)
- [Compatibility, retained reads, inputs, and locking](result-contract/compatibility.md)

This is the maintained reference for the prototype implementation, not a stable
interface guarantee or evidence of approval. Model means the Decisions grouping
scope, not an entity in Systura Entities. Equal names establish no cross-protocol link.

The [task-012 result plan](../../../munera/closed/012-systura-material-revision-tooling/plan/results.md)
is historical implementation evidence. It is not the current schema. Current source
producers and the public-interface tests must agree with this reference.
