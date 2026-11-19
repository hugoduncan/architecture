# Separation and pending reconciliation

## User direction

The user clarified that Systura remains the authoritative development model, while
KAOS output is an independent architectural description view used to evaluate and
inform updates in a subsequent pass. The prior representation wrongly required
Systura definitions to complete the KAOS analysis.

The [independent view](../../../ramora/kaos-skill-kaos-analysis/INDEX.md) now contains local statements
and criteria, not just aliases for external proposition IDs. It is separately
readable and can disagree with Systura. This is a re-expression of the earlier
analysis, not a fresh blind review or new evidence of correctness.

## Scope of this correction

- Add an independently readable description under Ramora and a skill output policy.
- Replace coupled supporting pages with historical navigation notices.
- Update entry points and working state.
- Leave all Systura proposition definitions, indexes, and assessment events unchanged.

This note records the correction and a handoff. It is not a completed reconciliation,
a Systura review event, or an adoption decision. No skill-analysis finding was
promoted into the governing model in this pass.

## Known discrepancy for the subsequent pass

[KAOS-D3](decisions/KAOS-D3-preserve-kaos-semantics-beside-systura-records.md)
selects a combined representation with Systura propositions and supporting KAOS
tables. That choice conflicts with the clarified separation. It remains discoverable
in the model but must not be read as authority to disregard the user instruction.

A later pass should consider retiring D3 and recording a new independent-view
choice, rather than materially changing a decision under its old ID. Review its
Addresses targets R5/R9/R10 and affected Q3; do not infer replacements or approval
from this note. Other findings may agree with existing requirements, identify gaps,
or require no change. A one-to-one mapping is neither required nor assumed.

## Reconciliation procedure

When requested, capture the view and model states, compare meanings, propose
specific dispositions, obtain applicable authorization, then apply selected
changes with Systura versioning, replacement, navigation, and review rules.
Retain rejected or deferred proposals with reasons. The analysis must remain
understandable without this comparison record, and the governing propositions
must remain understandable without the analysis supplying missing meaning.

## Checks

- All 46 skill, view, and entity Markdown documents are below 1,000 words;
  all 120 relative links resolve.
- Every Markdown link inside the nine-file independent view stays within that
  view. No Systura proposition IDs, index references, or Systura paths remain there.
- Inspected local G1–G12 statements, criteria, RF1, OP/EH tables, assumptions,
  obstacles, and findings for missing externally supplied meaning. This is author
  inspection, not independent semantic validation.
- Git comparison confirms authoritative proposition definitions, indexes, and
  assessment events are unchanged; no new canonical records were added.
- Systura relationship check passes: 148 existing relationships validated.
- `git diff --check` passes. No runtime code or dependencies changed.

These checks establish navigation and representation boundaries only, not
refinement validity, stakeholder agreement, or comparative skill effectiveness.
