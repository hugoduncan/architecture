# EM-D10 — Reference syntax design

2026-11-19: The user adopted ID-at-revision references at model scope. Recorded
EM-D10 at revision 1. Bare IDs name continuing models/entities; entity citations
use their owning model revision. Exact citations add separate full commit context.
Model-local links remain bare full entity IDs interpreted in the owning occurrence.
No Decisions pins, freshness mechanism, cross-model link permission, or concrete
record-field layout is introduced. Reserve @ from identifiers; remaining local-ID
grammar and repository identifier encoding remain open.

Updated task design, examples, project decisions, steps, and orientation. Extracted
the unchanged acceptance criteria to design/acceptance.md to keep the design entry
small. Earlier decision updates (EM-D3–EM-D6, EM-D8, EM-D9) only point to the separately
selected reference rules; their governing choices, revision numbers, and pins remain
unchanged. EM-D10 adds two unassessed Addresses links to EM-R2 and EM-R3.

Design cases cover logical/revision/exact references, owning-model revisions,
different prefixes, repeated revision occurrences, commit mismatches, absent entities,
invalid revision syntax, reserved @, repository context, occurrence-local links,
and forbidden cross-model links. These are design checks, not parser or tool tests.

Catalog validation and regenerated relationship-index checks pass: 169 records,
424 edges, and 136 incomplete pins. Local Markdown targets and whitespace checks
pass. No existing pin is advanced; no complete requirement satisfaction is claimed.

Changes remain uncommitted. Next: storage and record grammar. Cross-protocol citation
embedding remains separate integration work; no tool implementation is claimed.
