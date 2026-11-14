# D14 Automate Navigation and Index Maintenance

Revision: 1

## Subject

Mechanical synchronization of proposition definitions, navigation, and indexes.

## Alternatives

- Continue manual path/title/index repairs.
- Change all authored links to a new ID-only syntax and generate Markdown views.
- Preserve current syntax and provide preview-first maintenance commands.

## Chosen alternative

Provide document-authoritative commands for title/path changes, retirement,
restoration, and index regeneration. Definitions remain authored Markdown; derive
proposition index metadata from canonical first-line IDs/titles and definition
locations. Preserve existing TSV schemas and typed relationship syntax. Generate
relationship indexes only after the proposed state passes structural validation.

A preview lists changed files and unified diffs. Explicit apply updates mechanically
implied metadata and navigation without choosing replacements or review outcomes.
Support plain relative inline Markdown links, including fragments, across tracked
and non-ignored repository Markdown files. Include active and archived definitions;
rebase moved definitions' outgoing links and repair incoming paths and canonical
`ID — Title` labels. Preserve custom labels, external URLs, code examples, compact
version references, and assessment JSON. Historical references still resolve through
Git indexes, not rewritten current paths.

Reject affected unsupported link syntax rather than guessing. General Markdown,
HTML, images, reference-style links, encoded destinations, and external documents
are outside the automatic transformation guarantee. Require stable worktree review
of preview/diffs; do not claim all repository references are automatically repaired.

Reindex may reconcile manually changed headings/paths and add new definitions, but
must not silently delete known IDs or change entity/type. Retirement/restoration
preserves logical identity; replacement selection is always separate semantic work.
Index rows are deterministically sorted; empty existing indexes remain empty files.

Apply checks its input snapshot, refuses collisions/symlinks, and keeps a rollback
journal under Git metadata while writing. Apply and recovery share an OS advisory
lock, so recovery cannot remove a live writer's journal. Each file replacement is atomic; the
multi-file change is recoverable, not globally atomic. An unfinished journal blocks
new maintenance. Explicit recovery restores original bytes only if touched files
still match before/after states; later edits require manual reconciliation. No
automatic staging, commit, replacement redirection, or reassessment is performed.

## Rationale

The user requested dependency assessment followed by navigation/index automation.
The current link grammar provides enough identity/path information for safe bounded
repairs. Preview-first transformations reduce repeated bookkeeping without changing
representation or silently altering historical meaning. Existing assessments remain
pinned; changed definitions must be committed and then reassessed where necessary.

## Consequences

Python 3.10+, Git, and Unix `fcntl.flock` are required; no new packages or graph authority. A rollback
journal coordinates cooperating maintenance invocations, not arbitrary editors,
Git commands, or assessment writers. Interrupted operations require inspection.
Mechanical link edits create new definition versions, potentially requiring review;
the tool does not disguise that cost or certify meaning-preserving changes.

D21/D22 now select material revisions and pinned-link local review; D24 changes
relationship syntax. Selected behavior permits non-material navigation/basis edits
to retain source revision, unlike the every-edit SHA version behavior above. Future
maintenance must preserve pins, never advance them as mechanical title/path repair. This decision's dependency on
retired D12 records its implemented version contract; applicability to the new
record-revision operation requires explicit review, not automatic redirection.
Current maintenance does not allocate revision numbers.

No automatic hook is installed. Unsupported syntax and out-of-repository references
still require human attention. Complete R7 satisfaction and measured maintenance
savings are not claimed. See [maintenance usage](../navigation-maintenance.md).

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R7 — Minimize Mechanical Maintenance](../requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R4 — Preserve Relationship Integrity](../requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D10 — Maintain Document Authority](D10-maintain-document-authority.md)
- Depends on: [D12 — Use Compact Git Version References](archived/D12-use-compact-git-version-references.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
