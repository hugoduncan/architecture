# Historical protocol prototype background

This former protocol background is retained as development evidence, not as part
of the standalone protocol or an authoring procedure. Follow the adopted
[Git version procedure](working-with-versions.md) for requirement changes, Unknown resolution,
and historical assessment references. The production policy uses document authority
and Git-retained states; it does not use this experiment's JSON fences, sequential
revision numbers, or ledger. The separate [production commands](revision-tooling.md)
implement numbered revision markers, pinned links and freshness reports (task 012).

## Distinguish navigation, dependency, and evidence

A current navigation link identifies a logical proposition and opens its latest
recorded state. A dependency declaration names a logical target on which the source
depends. Neither alone establishes that the source has been reviewed against the
current target.

An assessment identifies the source revision, target revision, dependency, outcome,
and explanation. Its source and target links must resolve to retained historical
states, not floating current documents. For example:

- B depends on logical proposition A; its generated navigation link opens current A.
- An assessment records B revision 1 against A revision 1.
- A changes to revision 2, including by completion of an Unknown.
- The assessment still identifies revision 1; comparison with current revision 2
  exposes the review need.
- Reassessment can record B revision 1 against A revision 2 without revising B's
  content or rewriting its navigation link.

Thus **assessment references are revision-pinned; ordinary navigation need not be**.
A historical citation intended to identify an exact statement also needs a revision.
A historical declaration of a logical dependency must not invent an assessment basis.
Replacement must not silently redirect existing references.

The prototype's supporting-file snapshots below are historical experiment behavior.
Production [attachment rules](attachments.md) exclude evidence attachments from
proposition version identity; normative support is a different category.

## Prototype mechanism and limits

The experiment compares per-record documents (JSON metadata plus Markdown body)
with JSON graph records containing equivalent metadata and bodies. Dependencies use
IDs; tools generate readable links. Both forms normalize to the same revision model
and retain a ledger of per-ID sequential snapshots and explicit assessments.

A changed body, title, dependency, captured supporting file, or observed lifecycle
state produces a new revision. Moving an input file does not. Retirement followed
by restoration produces distinct revisions only when both transitions are observed.
Assessment-only changes do not revise proposition content. Missing or outdated
assessments and invalid outcomes remain visible. Indirect dependency paths are
reported without automatically declaring dependents false.

Ten paired scripted scenarios produced equivalent histories and review results in
both forms. Generated links avoided manual edits to unchanged incoming sources.
Graph storage did not reduce logical edits relative to the document form; combining
records in one file reduced some file counts only. Document authority is selected:
proposition content and relationships
remain authored in definitions, with graph and navigation views derived. This
selects authority, not the prototype's revision or assessment persistence formats.

The ledger contains retained history and authored review outcomes; it is not a
rebuildable cache of current files. The prototype is single-writer, checkpoint-based,
and lacks production persistence safeguards, distributed revision identity, migration,
reviewer authentication, or recovery. Arbitrary prose links are not versioned;
supporting content must be declared explicitly. All content changes conservatively
invalidate assessments, including title corrections.

The evidence is a scripted fixture comparison, not measured human maintenance time
or general satisfaction of the evolution requirements. Current/historical views are
generated, but complete protocol/development views are not. No production-rule
replacement is authorized by this page.
