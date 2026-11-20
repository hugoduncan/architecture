# D21 Use Per-proposition Revision Numbers

Revision: 1

## Subject

Material proposition revision identity, change classification, and Git-backed history.

## Alternatives

- Identify every document state by its Git state-transition commit.
- Assign an opaque identifier or sequence number for every definition edit.
- Use per-proposition sequence numbers for material revisions, retaining exact edits in Git.
- Keep a separately authoritative revision ledger or snapshot store.

## Chosen alternative

Store a positive decimal `Revision: N` line below the existing `# <ID> <Title>`
heading, separated by blank lines. Start a new proposition at 1; no leading zeroes.
Cite `<ID>@<N>`, splitting at the final `@`. Numbers are scoped to the proposition,
not the repository. References are repository-local; identify the repository outside
that context. No mandatory new proposition-index column or opaque identifier is added.

The reviewer decides whether a change is material. Advance the revision when the
continuing proposition's governing meaning changes: obligations, choice, scope,
applicability, criteria, assessment meaning, or substantive relationship meaning.
Resolving an Unknown requires this judgment: filling in governing meaning is material;
completing non-governing metadata need not be. Do not conceal material change as
wording or metadata. Retirement and restoration always receive distinct revisions,
even when restored text matches earlier text.

A wording correction, title/path repair, or successful update of a relationship's
review basis may retain the source revision when the reviewer judges that its
meaning is unchanged. Such edits remain visible in Git. Attachment-only changes
remain outside proposition revision identity. An ancestry-only rewrite, unchanged
read, or unchanged review does not advance the sequence.

### Identity and exact states

A revision identifies a materially unchanged proposition, not byte-identical
content or a single reviewed source/target pair. Several document states may share
one revision, including different pinned outgoing target revisions. A same-revision
text difference is not automatically an integrity conflict; materially different
meanings under one ID/number are. Semantic consistency requires review, not merely
a hash comparison.

Git retains exact document states, indexed metadata, lifecycle, and review-basis
edits. `ID@N` identifies the material revision but need not select a unique historical
file. Retrieve its retained occurrences with their provenance; do not silently pick
one occurrence when exact content or a past review basis is requested. An exact audit
citation may additionally specify a Git commit, whose historical indexes determine
the path. That commit is a location, not ordinary revision identity. Missing history
fails explicitly; no second snapshot store or authoritative side ledger is introduced.

### Allocation and replacement

Tooling allocates successive numbers after the review's materiality decision, not
on every save, read, validation, or reindex. Gaps are harmless. Never reuse a number
for a materially different revision. Consider retained allocations, not only the
current file; the current definition selects currency, never the largest number.

Retain logical identity for a continuing requirement, including material changes,
and for completion of an initially Unknown choice. An unrelated/replacement
requirement gets a new ID. Material changes to an established decision's choice,
scope, or applicability, or a quality's characteristic/assessment meaning, still
require replacement under a new logical ID and Replaces. Retire the predecessor;
never repurpose its identity. Review may therefore select a new revision or a
replacement as appropriate, not bypass replacement rules by incrementing a number.
Restoration does not automatically retire replacements. Active means only not retired.

Preserve required historical states through retained reachable Git history, whether
rewritten commits or retained refs. Squashing can discard intermediate exact states
or entire revisions; numbers cannot recover them. Reflogs/unreachable objects are
not durable retention. Pending edits are not durable completed reviews. D22 defines
local review and controlled propagation; D23 defines the revision field.

## Rationale

The user selected readable sequence numbers and reviewer-controlled propagation.
Recording every bookkeeping edit as a revision defeats that simplification: updating
D4's basis from R6@2 to R6@3 must not cascade unless D4 materially changes. Git already
retains exact edits; Systura numbers serve a different, semantic identity purpose.

## Consequences and open choices

This replaces D12's SHA identity and every-edit version boundary. Materiality is a
review obligation; matching numbers cannot prove it was performed correctly. No
semantic-equivalence algorithm, automatic approval, or measured saving is claimed.

Unknown: exact recording/allocation transaction and concurrent-number collision
resolution, including existing citations. Distinguish legitimate non-material edits
from conflicting material revisions; never silently select a branch or renumber
cited history. Historical document authority remains unchanged. Current use is internal
to this repository; no backward-compatible reader or general migration path is required.
Numbered references have only their decimal revision meaning, never SHA fallback.

The protocol specifies material revisions, allocation from retained numbers, and
exact-state retrieval. D33 leaves concurrency policy to implementations; serialization
is not a protocol requirement. The Python CLI implements numbered revisions and pinned
relationships, with operation locking and guarded publication as implementation choices
under CLI-D1. See the [command guide](../revision-tooling.md) for current behavior and
limits. This implementation status does not establish conformance or retroactively
assign numbers to older Git states.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Replaces: [D12 — Use Compact Git Version References](archived/D12-use-compact-git-version-references.md)
- Addresses: [R18@1 — Preserve Revision Identity Across History Rewrites](../requirements/R18-preserve-revision-identity-across-history-rewrites.md)
- Addresses: [R6@1 — Detect Outdated Information](../requirements/R6-detect-outdated-information.md)
- Addresses: [R7@1 — Minimize Mechanical Maintenance](../requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R8@1 — Keep References Compact](../requirements/R8-keep-references-compact.md)
- Addresses: [R4@1 — Preserve Relationship Integrity](../requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D2@1 — Use Separate File for each Proposition](archived/D2-use-separate-file-for-each-item.md)
- Depends on: [D6@1 — Preserve Repository-wide Proposition Identity](D6-preserve-repository-wide-proposition-identity.md)
- Depends on: [D10@1 — Maintain Document Authority](D10-maintain-document-authority.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
