# EM-D9 — Replica reconciliation design

2026-11-19: The user adopted explicit identity and materiality review before replica
integration. Recorded EM-D9 at revision 1. The design stops on known identity or
material allocation conflicts and does not introduce an automatic repair operation.
Updated task design, examples, project decisions, steps, and orientation. Reference
syntax, storage, record grammar, and validation operations remain open.

EM-D3–EM-D6 and EM-D8 receive only navigation updates to later selected choices;
their governing choices, revision numbers, and pins are unchanged. EM-D9 adds two
unassessed Addresses links to EM-R2 and EM-R3. No existing pin is advanced and no
complete requirement satisfaction is claimed.

Reviewed cases cover identical copies, reviewed non-material differences, distinct
revisions, material integration, conflicting allocations, unrelated ID collisions,
independent alternatives, lifecycle disagreement, and permitted disagreement between
distinct models. A later revision does not repair an earlier allocation conflict.
Review covers the whole result, not just textual merge conflicts. These are design
checks, not tool conformance or a semantic-equivalence algorithm.

Catalog validation and regenerated relationship-index checks pass: 168 records,
422 edges, and 134 incomplete pins. Local Markdown targets and whitespace checks
pass. The implementation log now uses an index with its prior entries retained in
initial-design.md; its relative lifecycle link was repaired for the move. No prior
entry was removed or reinterpreted.

Changes remain uncommitted. No coordination service, repair component, protocol
publication, or tooling implementation is claimed.
