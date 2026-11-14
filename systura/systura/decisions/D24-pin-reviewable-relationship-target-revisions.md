# D24 Pin Reviewable Relationship Target Revisions

Revision: 1

## Subject

Authoritative relationship representation with explicit local review bases.

## Alternatives

- Unversioned typed links plus a mandatory separate assessment ledger.
- Pin every relationship type regardless of its review meaning.
- Pin Depends on and Addresses targets within the authoritative definitions.

## Chosen alternative

Keep a dedicated `## Relationships` section with one typed Markdown assertion per
line. The containing definition is the source; do not duplicate edges as backlinks
or infer undeclared edges. Retain Addresses, Affects, Depends on, Replaces, and Related
to meanings. Add target revision numbers for Depends on and Addresses only:

```markdown
- Addresses: [R6@2 — Detect Outdated Information](../requirements/R6-detect-outdated-information.md)
```

The label's identity component is `<ID>@<N>` using D21's positive decimal revision
number. The title and ordinary Markdown path navigate to the current definition of
that logical ID, not necessarily its pinned historical state. Retrieve the pinned
material revision through retained Git history. The mismatch with the current
revision is intentionally observable, not a malformed logical link. Exact past
review-basis content needs additional Git provenance because one source revision
may contain multiple non-material basis updates.

For Affects, Replaces, and Related to retain `<ID> — <Title>` with no revision pin.
Keep one assertion per source/relation/target logical-ID triple, not multiple assertions
for different revisions of the same target. Distinct relationship types remain separate.
Use literal em dash labels, plain relative paths, matching indexed current titles,
and active/archived target validation. Keep explanations outside the section; its end
is the next level-one or level-two heading. Code examples do not declare relationships.

An absent reviewable pin is unassessed/incomplete, never implicitly current. A malformed
pin or unknown identity is a validation error. A pin naming unavailable historical
material cannot be declared fresh merely because its number is plausible. Missing
or invalid source/target revision metadata prevents verified freshness. Do not fill
pins from current targets during reindexing: that would manufacture review bases.

D22 compares pins and governs local review. Updating a basis after review may retain
the source revision when judged non-material. Meaningful additions, removals, or
retargeting still need materiality judgment. Matching numbers are not approval; source
changes and adverse evidence require review even without target mismatches.

Navigation maintenance may repair paths/titles while preserving logical targets and
pins; it must not change a number, choose a replacement, or imply a completed review.
A derived logical-edge index may retain source/relation/target-ID rows for discovery.
It is not sufficient to compute pin freshness; read authoritative definitions or a
separately specified derived pin view. No new mandatory index schema is selected here.

## Rationale

The user proposed `D4 Addresses R6@2` to make stale bases directly visible. Document
pins avoid mandatory duplicate endpoint bookkeeping while retaining typed relationships
and local context. Unreviewable relationship kinds need no invented assessment semantics.

## Consequences

This replaces D4's unversioned grammar. D5's existing index remains useful for logical
edge discovery but its parser/checker and D14's maintenance implementation require
reconciliation before they can support pins. They must not silently strip numbers or
approve relationships. Document authority, bounded Markdown parsing, and retained Git
history remain; no measured context or maintenance benefit is claimed.

The protocol now specifies pinned syntax, local review, and explicit pin publication.
Definitions now carry a pending numbered baseline; reviewable links remain explicitly
unassessed without pins until targets are committed. Parser/tools still use unversioned
grammar and SHA assessments; pin publication and tool updates remain separate work. No backward-compatible parser
or general migration path is required: current use is internal to this repository.
Existing assessment events retain historical meaning and bytes, not authority over
freshness. Do not claim operational pin support until tools/records are updated.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Replaces: [D4 — Author Typed Relationships in Definitions](archived/D4-author-typed-relationships-in-definitions.md)
- Addresses: [R3 — Discover Incoming and Outgoing Relationships](../requirements/R3-discover-incoming-and-outgoing-relationships.md)
- Addresses: [R4 — Preserve Relationship Integrity](../requirements/R4-preserve-relationship-integrity.md)
- Addresses: [R6 — Detect Outdated Information](../requirements/R6-detect-outdated-information.md)
- Addresses: [R10 — Identify Decisions Needing Reconsideration](../requirements/R10-identify-decisions-needing-reconsideration.md)
- Depends on: [D21 — Use Per-proposition Revision Numbers](D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22 — Use Revision-pinned Links for Local Review](D22-use-revision-pinned-links-for-local-review.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
