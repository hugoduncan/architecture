# Retrieval and discovery

Read whole-model occurrences without a Decisions runtime, target pins, freshness
reports, or mandatory review ledger.

## Read operations

These names describe operations, not selected command or citation syntax.

- **current(model ID):** validate committed, staged, and working catalogs separately.
  Return identity, metadata, lifecycle, current committed revision/reference, and
  pending status. Compare exact model content and indexed metadata with HEAD,
  including revision, path, and lifecycle. Any difference is pending even when the
  revision is unchanged. A new uncommitted model has no committed reference. Unknown
  IDs fail; a pending declaration is not a committed basis.
- **history(model ID):** return retained exact whole-model occurrences with material
  revision markers, indexed metadata, lifecycle, and commit provenance. Do not
  reconstruct history from current content or assume Git topology orders revisions.
- **resolve(model ID, revision, optional commit, include-content=false):** search
  retained reachable history for matching model declarations and return occurrences
  with provenance, metadata, and content only when requested. Exact retrieval is a
  mode of this operation, not a separate operation. An exact request requires a full
  retained, reachable commit object ID and matching model ID/revision at that commit.
  Reject branch expressions, missing states, and mismatches.

A whole-model occurrence includes the header, entities, source-owned links, and
local vocabulary. Permit selection of an entity by its full ID within the occurrence,
without independent entity revisions. Resolve its links and vocabulary there, not
against current content. An entity absent from the selected occurrence is an error,
not permission to search another occurrence for a substitute.

## Validation and failure

Use each historical state's own catalogs and metadata to locate content. Validate
relevant historical catalogs, identity and revision metadata, and relationship
structure. Do not apply today's paths to earlier occurrences. Reject malformed
catalogs, unmerged entries, symlinks, and missing definitions rather than claim a
clean or valid state. Use [storage rules](storage-and-indexes.md) and [record fields](record-fields.md).

A revision can have several exact occurrences. Return them rather than guess one.
Identical occurrences may be grouped only if all commit provenance remains available.
Non-material differences alone are not allocation conflicts; semantic judgment is
required. Known material identity/allocation conflicts are errors.

Reject shallow or grafted repositories and unavailable relevant history. Do not
return partial success with a warning. Ignore Git replacement objects. Missing
revisions, inconsistent catalogs, absent entities, and identity/revision mismatches
fail explicitly. Never substitute HEAD, another revision, or another model.

Return structured results and explicit errors. If exposed as commands, success exits
0 and errors exit 2. Reads do not modify definitions, restore models, allocate
revisions, reconcile replicas, or establish approval.

## Retention

Keep required states in reachable commits/refs. Reflogs and unreachable objects are
not durable retention. Rewrites that preserve required states preserve revision
identities; squashing can lose exact states or entire revisions. Stable revision
numbers cannot recover lost content. Caches are derived and rebuildable. Git is the
historical store; no duplicate snapshots or mandatory assessment ledger is required.

## Discovery

The following discovery operations complement historical retrieval. Names describe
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
through the historical retrieval rules above. A revision with several occurrences must not silently select one.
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
requirement satisfaction. Use the same structured-result and error conventions as historical retrieval,
including success exit 0 and error exit 2 when exposed as commands.

Full graph export, transitive traversal, ranking, and a query language are not required
initially. Concrete command interfaces remain implementation choices.
