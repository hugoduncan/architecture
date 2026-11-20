# EM-D17 — External repository context

2026-11-19: The user adopted and authorized committing explicit repository context
for external citations. Recorded EM-D17 at revision 1. Require consumer-interpretable
repository context plus reference and, for exact content, the retained reachable
full commit ID. Establish context before applying existing matching/retrieval rules.
Locators do not prove identity/trust or authorize network, cloning, or filesystem
access. Citation packaging belongs to consumers; no new registry, UUID, transport,
mandatory model field, or repository-identifier encoding is required.

Updated design, examples, decisions, steps, family guidance, and orientation. EM-D16
receives navigation to EM-D17 and retains revision 1. EM-D17 adds one unassessed
Addresses link to EM-R3; no existing pin changes. No registry, discovery service,
parser, store, or software component is created. Concrete cross-protocol embedding
remains separate work.

Catalog validation and regenerated relationship-index checks pass: 176 records,
437 edges, and 149 incomplete pins. Local Markdown targets and whitespace checks
pass. Cases cover URL/path/bound-name context, ambiguous origin, clones, locator
moves, missing repositories, exact mismatches, no substitution, access policy,
and consumer-selected packaging. These are design checks, not repository-access
conformance or complete requirement satisfaction.

The next proposal concerns relationship extensions, as requested. It is not adopted
by this citation-context decision.
