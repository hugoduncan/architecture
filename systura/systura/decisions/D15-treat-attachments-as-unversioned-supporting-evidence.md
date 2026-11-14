# D15 Treat Attachments as Unversioned Supporting Evidence

Revision: 1

## Subject

Evidence attachments and their effect on proposition versions and assessments.

## Alternatives

- Include attachment content or hashes in the proposition version.
- Give attachments separate Systura versions and dependency assessment endpoints.
- Keep attachments as supporting evidence outside proposition version identity.

## Chosen alternative

Keep attachments as supporting evidence only. Do not give them Systura proposition
IDs, version counters, or dependency-assessment endpoints merely because they are
attached. Do not include attachment bytes, hashes, or modification times in the
owning proposition's version. Attachment-only changes leave that version unchanged.

An attachment is a separate report, measurement, example, image, or other evidence
artifact. Store it outside canonical proposition-definition locations, for example
`systura/<entity>/attachments/`. Reference it with an ordinary link outside the typed
Relationships section. No mandatory attachment manifest or special syntax is added.
Git may retain file history; this decision does not disable Git or erase evidence.
Optional citations to exact evidence sources remain permitted when a review needs them.

Do not place governing meaning in an attachment. Requirements, choices, applicability,
criteria, assessment methods, and declared dependencies belong in proposition
definitions. A normative supporting specification is not an evidence attachment.
Existing supporting specifications, such as the relationship grammar used by D4,
remain normative and must not be silently reclassified to evade change review.

Changing a definition's attachment link or evidence text is still a definition edit.
D21's selected rules require review for materiality: governing changes revise or
replace the proposition, while non-material wording or citation repairs may retain
its revision. The Python tools still use D12's every-edit SHA mechanism. The
attachment exemption concerns changes in separate attachment files, not an
ignored region of a definition. Moving a citation into an attachment does not permit
omitting a required field or hiding a governing change.

New evidence can undermine a prior assessment even when both proposition versions
are unchanged. A reviewer must then record a new outcome and explanation. The
legacy current-version checker establishes which exact proposition states were assessed; it does
not monitor attachment truth, completeness, or continuing evidential support. Do not
rewrite existing immutable assessment events or automatically invalidate all dependencies
merely because an attachment changed. D22 no longer requires a separate event for new
reviews: ordinary review prose may record the adverse outcome. Matching pins establish
freshness only and cannot clear known adverse evidence.

## Rationale

R9 requires stable governing meaning while evidence evolves independently. D2's
separate definitions and D10's document authority provide a clear boundary. Avoiding
attachment version bookkeeping supports R7 without hiding changes to propositions.
The production resolver already compares definition/index state rather than following
arbitrary evidence links. The prototype's supporting-content snapshots are not the
adopted attachment policy.

## Consequences

Evidence changes do not cause automatic version or review cascades. Authors and
reviewers must identify evidence that changes their judgment. The checker can still
report matching assessments after attachment changes; that is not proof of continuing
validity. Missing attachments affect evidence availability, not proposition identity.

Separate normative support still requires explicit change review. No automatic
normative-support tracker or evidence-monitoring service is introduced. No measured
maintenance saving is claimed. See [attachment rules](../attachments.md).

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R9 — Separate Supporting Evidence from Proposition Meaning](../requirements/R9-separate-supporting-evidence-from-proposition-meaning.md)
- Addresses: [R7 — Minimize Mechanical Maintenance](../requirements/R7-minimize-mechanical-maintenance.md)
- Depends on: [D2 — Use Separate File for each Proposition](D2-use-separate-file-for-each-item.md)
- Depends on: [D10 — Maintain Document Authority](D10-maintain-document-authority.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
