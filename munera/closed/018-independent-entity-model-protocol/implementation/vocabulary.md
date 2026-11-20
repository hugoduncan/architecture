# EM-D14 — Vocabulary format

2026-11-19: The user adopted and authorized committing typed vocabulary sections.
Recorded EM-D14 at revision 1: owning-model heading, Kind labels then Decomposition
keys, level-three entry keys, substantive prose, separate model-local namespaces,
and category-specific resolution within each occurrence. Unused definitions are
allowed; Unknown-only entries are insufficient. Local definitions retain authority
over cited external sources. Apply EM-D6 to edits and review key renames explicitly.

Updated design, examples, decisions, steps, family guidance, and orientation. EM-D13
receives only navigation to EM-D14 and retains revision 1. No existing pins change.
EM-D14 adds two unassessed Addresses links to EM-R2 and EM-R3. This refines the existing
vocabulary component; no parser, store, or software component is created.

Catalog validation and regenerated relationship-index checks pass: 173 records,
432 edges, and 144 incomplete pins. Local Markdown targets and whitespace checks
pass. Design cases cover empty categories, ordering, duplicate and cross-category
keys, actual local declarations, unused entries, partial definitions, fenced examples,
external meaning changes, materiality, and decomposition versus membership. These
are design checks, not parser conformance or complete requirement satisfaction.

Relationship-entry syntax and remaining key/local-ID/path grammar are next. The user
requested a proposal for the next choice after this commit; that proposal is not
adopted by the vocabulary decision.
