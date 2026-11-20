# EM-D21 Separate Validation Categories and Evidence

Revision: 1

## Subject

Structural validation, change/history checks, and semantic review of Systura Entities models.

## Alternatives

Report separate scoped validation categories; return one undifferentiated valid result;
infer semantic adequacy, materiality, or approval from structural checks.

## Chosen alternative

Separate structural checks, change/history checks, and semantic review. Report their
scope, evidence, and outcomes independently rather than one ambiguous valid result.

### Structural validation

Select one repository state: committed HEAD, working content, or an exact retained
commit. Support one model or the whole collection. Model-scoped checks must still
check collection-level identity uniqueness without claiming to validate unrelated
model content.

Check canonical layout, permitted paths, regular files, and absence of symlink
components; required record headings/fields, revision-marker placement, identifier
grammar, and known IDs/names; exact catalog columns, ordering, uniqueness, matching
paths/names, and missing/stale entries.

Check agreement between entity prefixes, placement, and actual model membership;
required vocabulary categories, unique keys within category, and local declarations
for every used key; supported relationship types, exact syntax, actual local
endpoints, required Part of keys, and duplicate identities. Reject Part of self-links
and cycles per model/decomposition key. Check active/archived placement and absence
of competing active and retired definitions.

These checks establish structural validity only, not the truth, usefulness, or
semantic adequacy of prose.

### Change and history validation

For proposed changes compare explicitly identified before/after states. Check
revision grammar and allocation against retained history, required lifecycle advances,
preservation of continuing IDs and retained citation targets, and known identity or
material allocation conflicts. Check historical availability and exact-reference
matching when requested.

Materiality and identity continuity are supplied review judgments, not diff-derived
conclusions. Missing required judgments make a change check incomplete; retaining a
revision does not justify itself. History-dependent checks use EM-D8 failure rules.
Structural validation alone must not claim history, allocation, or retained-reference
checks were performed.

### Semantic review

Review interpretable purpose, subject, scope, and membership criteria; cohesive
entity abstractions at the selected granularity; substantive definitions, boundaries,
and identity rationales; vocabulary meanings appropriate to actual uses; appropriate
relationship meaning, endpoint roles, scope, and conditions; useful partial definitions
whose questions do not obscure identity or membership; and justified identity
continuity and material/non-material classification of changes.

Disagreement between distinct models is not itself a defect. Do not require a new
review ledger, approval field, or stored assessment schema. Separately supplied
review evidence must identify the model occurrence or proposed change assessed.

### Results and safety

For each category report repository, state, model scope, and comparison basis when
applicable; checks performed and not performed; findings with affected IDs/locations
where available; and passed, failed, or incomplete outcome.

Structural success implies neither semantic-review success nor retained-history
availability, approval, or requirement satisfaction. Validation is read-only: no
index rebuilding, revision allocation, navigation repair, or automatic reconciliation.
Incomplete checks are not successful completed validation. Commands, if provided,
use exit 0 for success and 2 for error for the requested check scope.

## Rationale

The user adopted separate categories so mechanical consistency cannot be confused
with semantic judgment or historical evidence. Scoped results make unperformed and
incomplete checks visible without introducing a mandatory assessment system.

## Consequences

A structurally valid model can have unresolved semantic judgments or unverified
history. A successful limited check does not validate the entire collection or all
categories. Implementations cannot infer materiality from a clean diff or number.
No semantic-proof algorithm, parser, store, or review-service component is created.

Standalone protocol publication and concrete cross-protocol integration remain
incomplete. Requirement satisfaction and Addresses review remain separate.

## Relationships

- Addresses: [EM-R1 — Keep Entity Models Language Independent and Bounded](../requirements/EM-R1-keep-entity-models-language-independent-and-bounded.md)
- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
