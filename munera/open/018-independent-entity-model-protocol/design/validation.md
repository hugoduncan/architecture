# Selected validation rules

EM-D21 separates structural validation, change/history checks, and semantic review.
Each category reports its own scope and evidence, not one ambiguous valid result.

## Structural validation

Select a repository and HEAD, working content, or an exact retained commit. Support
one model or the whole collection. Model-scoped validation still checks collection
identity uniqueness but does not claim to validate unrelated model content.

Check layout, paths, regular files and no symlink components; required headings and
fields, revision placement, identifier grammar, known IDs/names; catalog columns,
ordering, uniqueness, matching names/paths, and missing/stale entries. Check entity
prefix/placement/membership agreement; vocabulary categories, unique typed keys,
and actual local declarations; relation types/syntax, local endpoints, required keys,
and duplicate link identities. Reject Part of self-links/cycles per model/key.
Check lifecycle placement and competing active/retired definitions.

Structural success does not establish prose truth, usefulness, or semantic adequacy.

## Change/history checks

Compare explicitly identified before/after states. Check revision grammar/allocation
against retained history, lifecycle revision advances, continuing IDs and retained
citation targets, and known identity/material allocation conflicts. Check historical
availability and exact-reference matching when requested, using EM-D8 failure rules.

Materiality/continuity are supplied review judgments, not inferred from diffs. Missing
required judgments make a check incomplete; unchanged revision numbers are not their
own justification. Structural-only results cannot claim historical/allocation checks.

## Semantic review

Review interpretable purpose/subject/scope/membership; cohesive abstractions at the
selected granularity; substantive definitions/boundaries/identity rationales; vocabulary
meaning appropriate to use; relationship meaning/roles/conditions; useful unresolved
questions without obscured identity/membership; and justified continuity/materiality.
Distinct models may disagree without defect.

No mandatory review ledger, approval field, or stored assessment schema. Separately
supplied evidence identifies the occurrence or proposed change assessed.

## Results

For each category report repository/state/model scope/comparison basis, checks
performed and not performed, findings with IDs/locations where available, and passed,
failed, or incomplete outcome. Structural success implies no semantic success,
historical availability, approval, or requirement satisfaction.

Read-only: no rebuild, revision allocation, navigation repair, or reconciliation.
Incomplete checks are not successful completed validation. Commands, if supplied,
exit 0 for success and 2 for error within the requested check scope. No semantic-proof
algorithm or implementation is selected. See [validation cases](../model-boundary-examples/validation.md).
