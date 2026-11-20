# EM-D11 — Storage layout design

2026-11-19: The user adopted and authorized committing the proposed storage layout.
Recorded EM-D11 at revision 1: Markdown model headers, individual entity definitions
with outgoing links, model-local vocabulary, derived TSV catalogs, and whole-directory
retirement under `systura/entities/`. Location determines lifecycle state; Git retains
exact history. Decisions storage and authority remain independent.

Updated design, examples, project decisions, steps, family guidance, and orientation.
EM-D11 describes the introduced design components and their authority boundaries.
No Entities store, software component, or tooling was created. Exact TSV columns,
Markdown fields, link grammar, remaining identifier/path rules, repository identifier
encoding, and operation specifications remain separate work.

Navigation-only edits to EM-D4–EM-D6 and EM-D8–EM-D10 retain their revision numbers
and selected choices. No existing pins change. EM-D11 adds two unassessed Addresses
links to EM-R2 and EM-R3; structural validity does not establish their approval or
complete requirement satisfaction.

Catalog validation and regenerated relationship-index checks pass: 170 records,
426 edges, and 138 incomplete pins. Local Markdown targets and whitespace checks
pass. Design cases cover rename/move, whole-directory retirement/restoration,
retired edits, authority versus indexes, vocabulary materiality, no entity archive,
protocol isolation, and unsafe paths. These are design checks, not tool conformance.
