# EM-D12 — Index format design

2026-11-19: The user adopted and authorized committing the exact index rules.
Recorded EM-D12 at revision 1: headerless UTF-8 TSV, three-field model/entity
catalogs, four-field relationship catalogs, repository-root-relative paths,
case-sensitive tuple sorting, identity uniqueness, and authoritative-content agreement.
Non-part-of rows retain an empty fourth field; part-of rows require a declared key.
Conditions stay in source definitions. No Decisions catalog schema is changed.

Updated design, examples, project decisions, steps, family guidance, and orientation.
EM-D11 receives only a navigation update to EM-D12 and retains revision 1. No existing
pins change. EM-D12 adds two unassessed Addresses links to EM-R2 and EM-R3. Markdown
fields, authored link syntax, remaining identifier/path grammar, repository identifier
encoding, and operation details remain open. No new storage component, parser, store,
or tooling implementation is introduced.

Catalog validation and regenerated relationship-index checks pass: 171 records,
428 edges, and 140 incomplete pins. Local Markdown targets and whitespace checks
pass. Design cases cover field counts, empty keys, required decomposition keys,
headers, forbidden field characters, duplicates, actual endpoint membership,
conditions, stale catalogs, historical paths, empty indexes, and ordering. These
are design checks, not parser conformance tests or complete requirement satisfaction.
