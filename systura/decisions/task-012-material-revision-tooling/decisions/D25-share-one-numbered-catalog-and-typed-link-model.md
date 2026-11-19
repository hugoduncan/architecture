# D25 Share One Numbered Catalog and Typed Link Model

Revision: 1

## Subject

Internal representation and authority boundaries for Python operations.

## Alternatives

- Keep separate parser implementations for working, staged, Git, and navigation reads.
- Use one canonical pure catalog/link model over explicit byte-snapshot adapters.
- Introduce an authoritative database or general graph framework.

## Chosen alternative

Select a shared immutable-by-convention catalog record and typed edge representation.
The catalog owns logical identity, marker, indexed metadata/lifecycle, and exact source
bytes. An edge owns source, relation, logical target, optional target revision, and
source location for diagnostics/editing. Missing pin is distinct from malformed pin.
Working/staged/commit adapters supply snapshots; parsing and validation do not perform
writes or semantic judgments. Navigation and report consumers use the same grammar.
Keep the current four-column proposition and three-column logical-edge TSV projections;
read pins from definitions, not new authoritative side storage.

## Rationale

One grammar prevents the old parser from treating R6@1 as an unknown logical ID and avoids divergent safety checks. Existing document authority and bounded Markdown remain.

## Consequences

D31 extends the shared grammar with requirement-only, acyclic Refines edges; R19
allocates those checks. D32 adds read-only consumers of this representation without
changing document authority or introducing another parser.

Pure parsing can be tested without mocking Git. Adapter boundaries and exact bytes avoid accidental normalization of evidence; no promise of parser performance or universal Markdown support.

These are task-012 implementation choices, not implemented behavior. Addresses links
remain unpinned/unassessed until their bases receive explicit review; revised targets
are pending. Intended contribution is not approval.
Dependencies on committed general decisions are reconciled within this task's scope.

## Relationships

- Addresses: [R19 — Parse Numbered Definitions and Pinned Relationships](../requirements/R19-parse-numbered-definitions-and-pinned-relationships.md)
- Addresses: [R21 — Report Direct Pin Freshness Without Approval](../requirements/R21-report-direct-pin-freshness-without-approval.md)
- Addresses: [R23 — Preserve Pins Through Navigation and Lifecycle Maintenance](../requirements/R23-preserve-pins-through-navigation-and-lifecycle-maintenance.md)
- Depends on: [D23@1 — Require Proposition Fields and Revision Metadata](../../systura-decisions-protocol/decisions/D23-require-proposition-fields-and-revision-metadata.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
