# Review of task 017 inputs

Source: closed [task 017 project decisions](../../closed/017-systura-entity-definitions-and-links/project-decisions.md)
and its linked detail files. This is a scope review, not a merger of task contents.
The new protocol's published rules must become independently complete; these links
are design inputs, not a future runtime requirement.

| Prior choices | Disposition for task 018 |
| --- | --- |
| 1–5: unrealised entities, type/instance distinction, bounded language independence, selection by need, cohesive abstractions | Retain; no mandatory data/behavior partition or declaration/entity mapping |
| 6–7: common record and optional overlapping kind labels | Retain for entities inside a model; add a separate model header |
| 8: project-defined label meanings | Adapt to model-local meaning; reuse deliberately, not through mutable shared authority |
| 9: useful partial definitions | Retain; model identity and membership must also remain interpretable |
| 10–11: semantic endpoint roles, structural versus semantic checks | Retain within each model; disagreement between models is not structural invalidity |
| 12–14: six relation meanings and exclusions | Retain Part of, Uses, Provides, Calls, Accepts, Returns; EM-D18 closes the initial set without model-local extensions |
| 15: source-owned outgoing links | Retain; local endpoints only initially |
| 16: link identity and uniqueness | Use full model-prefixed entity IDs; no independent link IDs |
| 17: explicit decomposition keys | Retain but scope glossary and cycle checks to model/key |
| R29's Systura-extension subject | Retire, not silently reinterpret; EM-R1 replaces the bounded-model obligation for the new subject |
| Task 017 storage/lifecycle questions | Reframe at model level; no Systura lifecycle inheritance |

## Retained entity/link content

An entity has known ID/name and a substantive definition of cohesive meaning,
responsibility/contract, boundary, and reason for identity. Optional source locators
and overlapping kind labels do not select schemas or relationship permissions.
Substantive gaps are explicit questions; an Unknown-only definition is insufficient.

Outgoing links name relation, full prefixed target ID, and any description needed for scope
or conditions. Part of also names a decomposition key. Identity is the model-qualified
source/type/target tuple plus key for Part of. One assertion per identity; no inverse
or transitive assertions. Prefer a precise relation over redundant Uses.

Part of is composition in a declared decomposition, not ownership or directory
containment; reject self-links/cycles per model/key, permit multiple parents.
Uses is reliance for a responsibility, not proposition-validity dependence.
Provides supplies a contract, not proof of conformance. Calls is possible direct
operation invocation, not unconditional execution. Accepts/Returns describe input
or result values by the target abstraction, not parameter or runtime entities.

## Example reuse limits

The [CLI](../../closed/017-systura-entity-definitions-and-links/cli-entity-link-example.md),
[viewer](../../closed/017-systura-entity-definitions-and-links/viewer-entity-link-example.md),
and [Scry](../../closed/017-systura-entity-definitions-and-links/scry-entity-link-example.md)
examples remain useful entity-level checks. They did not establish independent
model identities, version references, or lifecycle rules. Add model-level cases
rather than claiming these examples already verify the new scope.
