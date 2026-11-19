# Lifecycle and authority

Markdown definitions govern content and declared relationships. Generate indexes,
graphs, and navigation from them; do not author competing graph records, synchronize
bidirectionally, or let generated views change meaning. Historical states remain in
Git; archives contain editable retired records, not immutable snapshots.

## Retire and restore

Retire by moving the definition and index entry to:

- `systura/decisions/<model>/<type>/archived/<ID>-<title-slug>.md`
- `systura/decisions/archived/<type>-index.tsv`

Archived indexes use the [same schema](../systura-decisions-protocol.md) as active indexes. Require one
definition and entry per ID, never both active and archived. Do not store an active
flag. Active means not retired, not settled, applicable, or satisfied.

Restore the same proposition by reversing the moves under its original ID. Commit
retirement and restoration separately, even when restored text is identical. Each
transition advances the material revision under [version rules](versioning.md).
Restoration does not retire a replacement: review conflicting active propositions,
relationships, and applicability explicitly.

## Replace and repair references

Apply the [revision/replacement rules](versioning.md). A replacement receives an
unused ID, declares Replaces to its predecessors, and does not reuse their identities.

Repair ordinary navigation paths and labels when moving/renaming records. Preserve
logical targets, including retired ones; redirect to replacements only after explicit
semantic review. Preserve pinned target numbers when repairing navigation titles/paths;
a lifecycle move must not automatically reconcile incoming links. Numbered revision
citations identify material revisions, potentially containing several exact states.
Exact-state citations derive paths from indexes at the specified commit, not today's
locations. Use [maintenance](navigation-maintenance.md)
for mechanical repairs; it must not choose replacements or record judgments.
