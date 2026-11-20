# CLI-D6 Route Capabilities through One Guarded Invocation

Revision: 1

## Subject

The unified public routing component and its execution owner.

## Alternatives

- Forward commands to separate subprocesses.
- Nest legacy public dispatchers under a new entry.
- Route in-process to capability handlers through the existing guarded invocation.

## Chosen alternative

Provide a thin public routing component in `scripts/systura.py`. Compose capability
parsers beneath explicit protocol and group selectors. Route directly to the selected
handler in-process through `scripts/systura_cli.py`'s guarded invocation. Keep shared
invocation services independent of capability imports; the router composes them.

One invocation owns argument admission, repository lookup, operation locking, journal
admission, execution, and result construction. Do not introduce subprocess forwarding,
nested dispatch, a second lock, or a second execution lifecycle. Retain explicit
validated `decisions maintain recover --apply` as the journal-barrier exception.
Result construction occurs under ownership; JSON serialization follows lock release.

Keep review, maintenance, and relationships as distinct capability responsibilities.
Preserve their handler contracts and CLI-D2's publication and recovery safeguards.
Shared access does not merge protocol authority, data contracts, or lifecycle.

Describe this component and its direct contracts in the independent Entities model
`UCLI`, named `Unified CLI routing`, at `systura/entities/unified-cli-routing/`.
Include only independently referenceable routing, admission, invocation, and direct
handler/result responsibilities. Exclude publication and catalog internals, viewer
internals, and future Entities/analysis execution. Define vocabulary locally and
preserve historical DCLI/SCLI models. Check retained identity allocations before
creation and record a committed source baseline and verification limits.

## Rationale

Direct routing reuses the existing execution owner instead of duplicating safety
responsibilities. A separate purpose-bounded model explains the current routing
boundary without rewriting historical CLI trials or claiming a complete call graph.

## Consequences

Parser registration and validation must remain composable without public legacy
entry functions. Tests must observe real dispatcher ownership and guarded recovery,
not only parser success or a test-owned lock. The UCLI model requires separate
maintenance under Entities rules; its presence does not establish runtime conformance.
No plugin framework, dependency, result schema, or Entities runtime is selected.
Prototype maturity and existing semantic-review responsibilities remain unchanged.

## Relationships

- Related to: [CLI-D5 — Expose Decisions Capabilities through One Entry](CLI-D5-expose-decisions-capabilities-through-one-entry.md)
- Related to: [CLI-D2 — Use Optional Preview and Direct Guarded Apply](CLI-D2-use-optional-preview-and-direct-guarded-apply.md)
- Addresses: [CLI-R17 — Coordinate Local Repository Operations](../requirements/CLI-R17-coordinate-local-repository-operations.md)
