# D23 Require Proposition Fields and Revision Metadata

Revision: 1

## Subject

The minimum content and identity convention of proposition definitions.

## Alternatives

- Unstructured prose with no required fields.
- A small required field set by proposition type.
- A comprehensive schema covering workflow state, evidence, and approvals.
- Retain the small type-specific field set and add explicit revision metadata.

## Chosen alternative

Require known identity fields: ID, entity of interest, and informative searchable
title. The first line is exactly `# <ID> <Title>`, matching the index. IDs contain
no whitespace or square brackets. Derive entity from the directory; any entity
stated in the content must agree.

Add a tool-managed `Revision: N` line immediately below the heading, separated by
blank lines. N is the positive decimal per-proposition revision number selected by
[D21](D21-use-per-proposition-revision-numbers.md), without leading zeroes. It is
metadata identifying a material revision, not a byte-exact document state. The
reviewer decides whether a change is material before tooling advances it.
No new TSV column or frontmatter is required. Reads and reindexing must not silently
allocate revisions. The exact record-revision operation remains open under D21.

Use identifiable Markdown headings or labelled fields for these required values:

- **Requirement:** subject (what must satisfy it within the entity), required
  outcome or constraint (the obligation), rationale/source (why and, when known,
  where it comes from), and satisfaction criterion (an observable condition or
  check). Assumptions and related propositions are optional.
- **Decision:** subject (what the choice governs), alternatives considered,
  chosen alternative, rationale for selection, and consequences (expected benefits,
  costs, limitations, and trade-offs, distinguishing expectations from observations).
  Commitment, confidence, affected qualities, assumptions, and conditional
  dependencies are optional.
- **Quality:** subject (what is evaluated), characteristic (the property of
  interest), and assessment method (conditions, measures, units, or qualitative
  rubric). Preferred direction, related requirements or decisions, and evidence
  are optional. Quality definitions neither impose targets nor claim achievement;
  required thresholds belong in requirements.

An unresolved required value says `Unknown` and identifies the open question;
optional fields may be omitted. Unknowns do not establish satisfaction, results,
or a settled choice. Resolving them retains the same proposition ID, including
selection of an initially unknown alternative. Review completion for materiality; supplying governing meaning requires revision
or replacement, while non-material metadata completion need not. Apply
[D21](D21-use-per-proposition-revision-numbers.md).

## Rationale

Identity and type-specific fields make a record interpretable without earlier
conversation. Obligations and satisfaction criteria, choices and trade-offs,
and characteristics and assessment methods serve different purposes. A canonical
heading preserves existing identity/index conventions. The user selected readable
revision numbers carried by definitions; adding one explicit metadata line avoids
a separately authored ledger while separating revision identity from Git commits.

## Consequences

This replaces D8 while preserving its substantive type-specific fields. Existing
definitions now carry initial revision-1 metadata as a pending current-state baseline,
not historical renumbering. Reviewable links remain explicitly unassessed until targets
are committed and pins reviewed/published. Python tools still implement D8/D12/D16. No backward compatibility or general migration
path is required for this repository's internal use. Explicit unknowns expose
incompleteness but
do not resolve it. Additional headings and explanations increase record size.
Field presence alone does not establish content quality; the relationship checker
does not validate these type-specific fields. No approval workflow is introduced.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Replaces: [D8 — Require Minimum Proposition Fields](archived/D8-require-minimum-proposition-fields.md)
- Depends on: [D21 — Use Per-proposition Revision Numbers](D21-use-per-proposition-revision-numbers.md)
- Addresses: [R18 — Preserve Revision Identity Across History Rewrites](../requirements/R18-preserve-revision-identity-across-history-rewrites.md)
- Addresses: [R0 — Record System Develepmont as First Class Entities](../requirements/R0-record-system-develepmont-as-first-class-entities.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
