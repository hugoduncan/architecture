# Boundaries and model obligations

Add thin public routing, not a plugin framework or second execution lifecycle.
Record the component choice and model unified routing in Systura Entities as
`UCLI`, named `Unified CLI routing`, under `systura/entities/unified-cli-routing/`.
P3 resolves the earlier open identity choice; model authoring remains implementation
work. Recheck active, archived, and retained model catalogs before creation. Report
any new ID collision rather than silently selecting or reusing another identity.

The model's subject is the implemented unified CLI route. Its purpose is to explain
how one public entry selects a Decisions capability and delegates execution to one
guarded invocation boundary. Include public entry, argument/help admission, protocol
and capability-group routing, guarded invocation responsibility, and the handler/result
contracts needed to explain their interactions. An entity belongs only when such a
responsibility or contract needs an independent reference.

Describe the route and its direct contracts, not a complete operation inventory or
call graph. Exclude publication internals, catalog parsing internals, viewer internals,
and future Entities/analysis execution. Keep Decisions groups distinct; shared access
does not imply a shared protocol lifecycle. Define vocabulary and relationships locally;
do not import DCLI or SCLI entities. Leave both historical models unchanged and do not
present them as current runtime evidence.

Author UCLI against the implemented source baseline. Identify that baseline and source
locations supporting modeled responsibilities and interactions; record verification
limits. Model presence alone does not establish runtime conformance. This obligation
adds no Entities runtime tooling.

Cover current callers, fixtures, process tests, CLI/viewer guidance, and governing
model records. Preserve historical task evidence and retained citations. Decisions
operations must remain independent of missing or malformed unrelated Entities data.

Exclude packaging/installers, a shell-installed `systura` command, Entities operations,
cross-protocol analysis, plugin loading, result redesign, storage changes, publication
redesign, viewer features, and unrelated internal refactoring.

## Alternatives

Reject subprocess wrappers, flat operations, and permanent aliases: they add execution
layers, lose the requested groups, or retain multiple interfaces. Select one grouped
entry with existing execution safeguards.
