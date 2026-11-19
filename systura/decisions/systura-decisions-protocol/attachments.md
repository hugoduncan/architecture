# Evidence attachments

## Requirement

Keep supporting evidence separate from governing proposition meaning. Changing an
attachment alone must not create a proposition version or require attachment versions
in dependency assessments. A proposition must state its meaning without requiring
its evidence attachments to supply missing rules or required fields.

## Authoring rules

An attachment is a separate report, measurement, example, image, or other evidence
artifact. It supplies supporting evidence only, not an obligation, choice,
applicability condition, satisfaction criterion, assessment method, or dependency.

Store attachments outside canonical definition locations, for example
`systura/decisions/<model>/attachments/`. Link to them with ordinary Markdown links outside
`## Relationships`. No special manifest or link syntax is required. Attachments do
not receive Systura proposition IDs, version counters, or assessment endpoints merely
because they are attached.

Do not include attachment bytes, hashes, or modification times in proposition version
identity. Adding, editing, or removing a separate attachment leaves the proposition
version unchanged when its definition and index entry remain unchanged. Ordinary Git
history is allowed; optional source-specific evidence citations are also allowed.
This is not a request to stop tracking files in Git or delete their earlier content.

## Definition changes require materiality review

Changing an attachment link or evidence text inside a definition is a definition
edit. Under D21, review its materiality: a non-material citation/wording repair may
retain the revision, while changed governing meaning requires revision or replacement.
Unknown resolution supplying governing meaning is material. Do not hide governing
changes inside evidence prose to evade review.

A normative supporting specification is not an evidence attachment. For example,
the relationship grammar supplies authoring rules; it is not merely evidence for
a decision. Do not relabel such files as attachments to avoid review. The existing
use of normative supporting files remains; automatic tracking of their effects is
separate work.

## Assessment and evidence

Attachment changes do not automatically invalidate or renew dependency assessments.
New evidence may nevertheless undermine a previous judgment. Document the outcome
and explanation when that occurs, even if both endpoint revisions remain unchanged.
D22 permits ordinary review prose rather than requiring a separate event. Preserve
existing immutable legacy assessments; do not edit or delete them.

In the selected design, matching pins indicate target-revision freshness only. It does not prove that evidence is true, available, complete,
or still sufficient. The checker does not monitor attachment content. Missing or
contradictory evidence requires reviewer judgment, not automatic replacement of the
proposition or redirection of its dependencies.

## Checks

- Add, edit, or remove a separate attachment while keeping the definition/index fixed:
  no proposition version or dependency endpoint changes.
- Materially change a requirement or resolve a governing Unknown because of new
  evidence: a new material revision is required. Non-material edits need not advance it.
- Reject the classification of a linked governing specification as evidence-only.
- Document an adverse evidence judgment when appropriate; do not
  infer continued validity solely from unchanged endpoint versions.

The attachment boundary is unchanged by D21/D22: attachment-only edits do not
advance numbered proposition revisions. The bundled Python tools implement numbered
revisions (acceptance pending) and never assign revisions to attachments. The
prototype that snapshots supporting files is experimental evidence, not the
attachment mechanism.
