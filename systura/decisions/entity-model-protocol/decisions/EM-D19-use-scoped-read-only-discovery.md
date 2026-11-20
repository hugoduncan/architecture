# EM-D19 Use Scoped Read-only Discovery

Revision: 1

## Subject

Model, entity, and relationship discovery in Systura Entities.

## Alternatives

Use a small index-based read-only contract; require a query language, graph export,
fuzzy search, or implicit cross-model discovery; silently repair catalogs during reads.

## Chosen alternative

Add these logical operations alongside EM-D8 historical retrieval. Names describe
operations, not selected CLI names or argument syntax.

| Operation | Behavior |
| --- | --- |
| List models | Return IDs, names, header paths, and active/retired placement; permit active, retired, or both, defaulting to both |
| Find models | Search IDs or names in the selected lifecycle scope; return catalog entries, not full definitions |
| List/find entities | Require an explicit model ID; return entity IDs, names, and paths, optionally searching IDs or names |
| Read entity | Return the definition with owning model revision and occurrence context, without an independent entity revision |
| Find relationships | Require model and full entity ID; return incoming, outgoing, or both, optionally filtered by relation and decomposition key |

### Scope and state

Use one explicitly identified repository and state per operation. Support committed
HEAD and working content and identify the selected state in the result. Do not mix
working definitions with committed indexes.

Historical entity reads and relationship discovery use an exact occurrence selected
through EM-D8. A revision with several occurrences must not silently select one.
Entity and relationship discovery stays within one model; matching names or suffixes
in another model are not substitutes.

### Search and results

Exact-ID lookup uses case-sensitive identity matching. Text search uses literal,
case-sensitive substring matching on the selected ID or name field. No regular
expressions, fuzzy matching, semantic equivalence, or implicit cross-model search
is required. Return results in deterministic index order.

A valid search with no matches returns an empty result. Direct lookup of an unknown
ID is an error. Relationship results contain authored link identity and direction
relative to the requested entity. Incoming discovery finds source-owned assertions;
it does not generate inverse relationships.

When assertion content is requested, return its source-owned scope/condition prose
from the same occurrence. Index rows support discovery, not complete interpretation.

### Safety and validity

Operations are read-only: no index rebuild, navigation repair, revision allocation,
or reconciliation. Validate relevant catalogs and definitions before claiming a
valid result. Missing, stale, duplicate, or inconsistent catalogs are explicit errors,
not partial success or permission for silent rebuilding.

Structural validity establishes neither semantic correctness nor approval or
requirement satisfaction. Reuse EM-D8's structured-result and error conventions,
including success exit 0 and error exit 2 when exposed as commands.

Full graph export, transitive traversal, ranking, and a query language are not required
initially. Concrete command interfaces remain implementation choices.

## Rationale

The user adopted scoped discovery using the selected indexes rather than a broader
query system. Explicit model/state context preserves local interpretation and avoids
mixing historical or working content. Including retired models by default preserves
discoverability without implying current applicability.

## Consequences

Search is predictable and case-sensitive. Catalog defects can prevent otherwise
plausible discovery; consumers must not confuse invalid input with an empty result.
Relationship content remains authoritative in source definitions. No discovery
service, parser, store, or software component is implemented by this contract.

EM-D20 separately selects maintenance. Structural/semantic validation operations,
standalone publication, and cross-protocol integration remain incomplete. Addresses review and requirement
satisfaction remain separate.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
