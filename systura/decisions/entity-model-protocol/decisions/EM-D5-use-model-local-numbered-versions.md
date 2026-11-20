# EM-D5 Use Model-local Numbered Versions

Revision: 1

## Subject

Numbered material revisions and exact historical references for Systura Entities models.

## Alternatives

Model-local material revision numbers with Git occurrence references; immutable
snapshot numbers; content digests as public version identifiers.

## Chosen alternative

Use Systura Decisions-style material revisions at whole-model scope. A model ID
and revision number identify materially unchanged model meaning, not exact bytes.
Different models have independent revision sequences. No entity revision sequence
is introduced.

Use positive decimal integers without leading zeroes, starting at 1. After reviewing
a material change to a continuing model, allocate the next unused number above all
retained allocations for that model. Gaps are harmless. Never reuse a number for
materially different meaning. Non-material wording, navigation, or metadata changes
may retain the number after review. Do not infer materiality from byte differences
or successful structural checks. The current model declaration selects the current
revision; do not infer it from the largest historical number.

Working and staged differences from HEAD are pending, even when the revision number
is unchanged. A new uncommitted model has no committed reference. Recording uses Git
commits, with authorization; no separate publication operation is introduced.

Git retains exact historical occurrences. A revision can have several occurrences
with different non-material text. Return occurrences with commit provenance rather
than guess one exact state. Exact retrieval additionally requires a full retained,
reachable commit object ID and a matching model ID/revision at that commit. Resolve
historical model content, links, and vocabulary from that occurrence, not current
paths or content. Keep required history reachable; unavailable content, mismatches,
and materially conflicting allocations must be reported, never replaced by HEAD.

Independent allocations require conflict review before integration. Non-material
text differences alone are not allocation conflicts. Never silently choose a branch,
merge materially conflicting allocations, or renumber citations. Matching numbers
prove neither semantic review nor byte equality.

## Rationale

The user selected readable numbered versions and then explicitly selected
Decisions-style material revisions. Protocol independence does not require different
version mechanics. Separating material meaning from exact Git occurrences avoids
allocating a new revision for every wording change while supporting exact citations.

## Consequences

Materiality requires judgment across the whole model. Revision numbers cannot
recover lost history. Git commit IDs identify exact occurrences, not alternatives
to material revision numbers. Entities must state these rules independently of
Decisions tools, pins, and review ledgers; sharing the pattern creates no shared
revision sequence or lifecycle.

EM-D6 supplies materiality examples; EM-D7 supplies retirement/restoration rules.
EM-D9 supplies replica reconciliation. EM-D10 selects reference syntax; EM-D11 selects storage/index layout; exact grammar remains open. No content-digest version
identifier, additional integrity mechanism, or tooling implementation is selected.

## Relationships

- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
