# Current CLI result contract

The three public entry points, `systura_review.py`, `systura_relationships.py`,
and `systura_maintain.py`, use `systura/2`. Each non-help invocation emits one JSON
object on stdout. Success exits 0; tool-produced errors exit 2. Outstanding freshness
findings do not change a successful exit. Help prints usage, not this envelope.

## Explicit protocol selection

All three entry points require `decisions` after global options and before the
operation. This is a breaking invocation change; unscoped commands have no alias.
For example:

```sh
python3 scripts/systura_review.py --root /absolute/worktree decisions graph --state working
python3 scripts/systura_maintain.py decisions reindex --non-material --apply
python3 scripts/systura_relationships.py decisions check --state working
```

Missing or unsupported selectors return `usage` and exit 2 before repository
admission. `--help` before `--` remains informational without a selector or repository.
Operation operands after `--` remain data. The `systura/2` envelope and operation
semantics are unchanged. Only Decisions is implemented: no Entities or analysis
operations are available. The three entry points are a transition toward CLI-D3,
not the unified executable. See [CLI-D4](decisions/archived/CLI-D4-require-explicit-decisions-selection-on-current-entry-points.md).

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
