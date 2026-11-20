# EM-D10 Use ID-at-Revision References

Revision: 1

## Subject

Logical references, historical citations, and model-local link targets in Systura Entities.

## Alternatives

Use the Decisions ID-at-revision form with separate commit context; introduce a new
compact compound syntax; put historical revision pins on model-local entity links.

## Chosen alternative

Use `<ID>@<revision>` for historical revision references, adapted to model and entity
IDs. Bare IDs identify continuing models or entities, not particular revisions.

| Form | Example | Meaning |
| --- | --- | --- |
| Logical model | `SYSFCA` | Continuing model |
| Logical entity | `SYSFCA-publication` | Continuing entity within its owning model |
| Model revision | `SYSFCA@3` | Model revision 3, potentially with several exact occurrences |
| Entity at a model revision | `SYSFCA-publication@3` | Entity within model revision 3, not entity revision 3 |

Parse the revision at the final `@`. Use positive decimal integers without leading
zeroes under the selected revision rules. Reserve `@` from identifiers. The model
prefix identifies the owning model: `SYSFCA-publication@3` selects SYSFCA revision 3
and then that full entity ID. Remaining local-ID grammar is separate record-syntax work.

### Exact citations and repository context

Keep the full Git commit ID as a separate component, not another compact delimiter.
An exact entity citation supplies a revision reference such as
`SYSFCA-publication@3` and a full retained, reachable commit object ID. Require that
commit to contain the matching model ID/revision and entity. A commit is not an
alternative to the revision number. Revision-only lookup returns retained occurrences;
it must not silently select one exact state.

References are repository-local. External citations must also identify the repository.
Neither a current file path nor a change in repository location alters the logical
target. Historical lookup follows EM-D8, including explicit failures and no substitute
content. This selects citation components, not a record field layout or repository
identifier encoding.

### Model links versus historical citations

Authored entity-to-entity links use bare full entity IDs, such as
`SYSFCA-publication`, with no revision or commit. Their context is the owning model
occurrence: resolve links within that occurrence, not against the latest entity or
an independently pinned target revision.

Historical citations may select a model revision and exact commit. Neither reference
syntax nor an explicit model prefix grants permission for cross-model links. No
Decisions target pins or freshness mechanism is introduced.

## Rationale

The user adopted the proposed reference rules after selecting Decisions-style
retrieval. Reusing ID-at-revision syntax avoids a new notation while the model prefix
makes ownership explicit. Separating historical citations from model links preserves
whole-model interpretation and avoids implying independent entity revisions.

## Consequences

An entity revision reference always uses its owning model's revision. Exact content
still requires retained Git context; readable revision syntax cannot recover missing
history. Current paths are navigation, not identity.

EM-D11 separately selects storage/index/glossary layout and lifecycle placement.
Exact record grammar and validation operations remain open. Embedding Entities citations in Decisions records is separate
cross-protocol integration work. No tooling support or complete requirement
satisfaction is claimed; Addresses links remain subject to separate review.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
