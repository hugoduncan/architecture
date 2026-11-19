# Evidence attachments

An attachment is a separate evidence artifact, not an obligation, choice,
applicability condition, satisfaction criterion, assessment method, or dependency.
Definitions must state governing meaning without attachments supplying missing fields.

Store attachments outside canonical definition locations, e.g.
`systura/decisions/<model>/attachments/`. Use ordinary Markdown links outside Relationships;
no special manifest is required. Attachments receive no Systura IDs, versions, or
assessment endpoints merely by being attached.

Exclude attachment bytes, hashes, and modification times from proposition versions.
Attachment-only changes leave versions and dependency endpoints unchanged when the
definition and index entry are unchanged. Git history and source-specific evidence
citations are permitted; apply the repository's evidence-retention policy.

Editing evidence text or links *inside a definition* is a definition change; apply
[version rules](versioning.md). Normative supporting specifications supply governing
rules and are not evidence attachments. Their automatic change tracking is unspecified;
review changes explicitly rather than relabelling them as evidence.

Attachment changes neither renew nor automatically invalidate reviews. Contradictory
new evidence may require an explicit adverse judgment even with unchanged endpoints.
Document the issue in ordinary review prose outside Relationships under
[local review](relation-aware-reviews.md); no separate event is required. If governing
meaning changes, apply revision/replacement rules. Non-material citation repairs may
retain the revision after review. Retain required exact judgments and edits in Git.

Matching pins do not prove evidence true, available, complete, sufficient, or approved.
Review operations do not monitor attachment content or choose replacements from it.
