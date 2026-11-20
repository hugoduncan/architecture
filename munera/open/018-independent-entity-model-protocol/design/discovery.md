# Selected discovery operations

EM-D19 selects read-only index-based discovery alongside EM-D8 historical retrieval.
These are logical operations, not CLI names or argument syntax.

| Operation | Result and scope |
| --- | --- |
| List models | IDs, names, header paths, active/retired placement; active, retired, or both, default both |
| Find models | Search IDs or names within lifecycle scope; catalog entries, not full definitions |
| List/find entities | Explicit model ID; IDs, names, paths; optional ID/name search |
| Read entity | Definition with owning model revision and occurrence context; no entity revision |
| Find relationships | Explicit model/full entity ID; incoming, outgoing, or both, with optional relation/key filters |

## State and search

Identify one repository and state per operation. Support committed HEAD and working
content and identify which was read. Never mix working definitions and committed
indexes. Historical entity reads and relationship discovery use an exact occurrence
selected through EM-D8; no silent selection among same-revision occurrences.

Entity/relationship discovery stays within one model. Other models' matching names
or suffixes are not substitutes. Exact lookup uses case-sensitive IDs. Text search
is literal case-sensitive substring matching on the selected ID or name field.
Return deterministic index order. No regex, fuzzy/semantic search, or implicit
cross-model search is required.

Valid searches with no matches return empty results; unknown direct lookup IDs
are errors. Relationship results identify authored links and direction relative to
the requested entity. Incoming discovery does not create inverse assertions. When
content is requested, return source-owned scope/condition prose from the same
occurrence, not an index row presented as complete meaning.

## Safety

No rebuilds, navigation repair, revision allocation, or reconciliation during reads.
Validate relevant catalogs and definitions. Missing, stale, duplicate, or inconsistent
catalogs fail explicitly, not with partial success or silent rebuilding. Structural
validity is not semantic correctness, approval, or requirement satisfaction.

Use EM-D8 structured results and errors; commands, if provided, exit 0 on success
and 2 on error. Full graph export, transitive traversal, ranking, and a query language
are not required initially. No parser/store is implemented. See [discovery cases](../model-boundary-examples/discovery.md).
