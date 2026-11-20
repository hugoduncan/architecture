# Current CLI result contract

The public entry point, `scripts/systura.py`, uses `systura/2`. Each non-help invocation emits one JSON
object on stdout. Success exits 0; tool-produced errors exit 2. Outstanding freshness
findings do not change a successful exit. Help prints usage, not this envelope.

## Explicit protocol selection

The entry accepts optional global options, then requires `decisions`, a capability group, and an
operation. Groups are `review`, `maintain`, and `relationships`. This is a breaking
invocation change; old executable routes and unscoped commands have no aliases.
For example:

```sh
python3 scripts/systura.py --root /absolute/worktree decisions review graph --state working
python3 scripts/systura.py decisions maintain reindex --non-material --apply
python3 scripts/systura.py decisions relationships check --state working
```

Missing or unsupported selectors return `usage` and exit 2 before repository
admission. `--help` before `--` remains informational without a selector or repository.
Help is available at the top, protocol, group, and operation levels. It selects the
deepest recognized leading command path; global values are not command words. An
unknown or misplaced token stops path recognition, without scanning later tokens.
The first `--` ends help recognition. Operation operands after `--` remain data. The `systura/2` envelope and operation
semantics are unchanged. Only Decisions is implemented: no Entities or analysis
operations are available. The old capability files are internal modules and reject
direct execution. See [CLI-D5](decisions/CLI-D5-expose-decisions-capabilities-through-one-entry.md).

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
