# EM-D15 — Relationship-entry format

2026-11-19: The user adopted and authorized committing headed relationship entries.
Recorded EM-D15 at revision 1: one source-owned assertion per level-three heading,
exact relation tokens, bare full target IDs, required keys only for Part of, and
optional scope/condition prose when endpoints/relation suffice for interpretation.
Existing identity, local membership, typed-key, and cycle rules remain unchanged.

Updated design, examples, project decisions, steps, family guidance, and orientation.
EM-D14 receives only navigation to EM-D15 and retains revision 1. EM-D15 adds two
unassessed Addresses links to EM-R1 and EM-R2; no existing pin changes. No new relation
meaning, extension mechanism, parser, store, or software component is introduced.

Catalog validation and regenerated relationship-index checks pass: 174 records,
434 edges, and 146 incomplete pins. Local Markdown targets and whitespace checks
pass. Design cases cover heading tokens, condition prose, boundaries, fenced
examples, duplicate identities, local targets, typed keys, self-links/cycles,
multiple parents, and derived discovery versus authoritative meaning. These are
design checks, not parser conformance or complete requirement satisfaction.

The user requested the next proposal after this commit. Remaining key/local-ID/path
rules will be proposed separately; they are not adopted by this decision.
