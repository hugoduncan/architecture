# Implementation notes

## 2026-11-18 — Scope transition and model identity

Closed task 017 as superseded, not completed, and created 018 without merging task
contents. Reviewed its choices in carry-forward-review.md. Selected standalone
protocol scope, explicit model purpose/subject/boundary/membership, allocated UUID
model IDs, model-local entity IDs, and isolated link/glossary/decomposition meaning.

Retired R29 at revision 3, preserving its former subject and obligation; EM-R1 is a
new replacement under entity-model-protocol. EM-R2/EM-R3 add plurality and independent
lifecycle obligations; EM-D1/EM-D2 record protocol separation and identity choices.
The prior retained R29 allocation is revision 2. Replacement is explicit rather than
reassigning R29 to the new subject. Addresses pins remain absent/unassessed.

Examples are conceptual, not generator outputs. No standalone protocol, generator,
CLI/viewer implementation, or cross-protocol reference integration was produced.
No commit was requested. The required git move stages task renames; other changes
remain pending and no unrelated content was modified.


Validation: the complete catalog and derived relationship index checks pass with
155 records and 391 edges. There are 119 incomplete pins: 115 pre-existing plus
four new unassessed Addresses links. No old pin was advanced. Task/model document
links and size limits pass; staged and unstaged whitespace checks pass. Reviewed
model examples for local-target isolation, decomposition scope, rename/alternative
identity, and reference limits. The two example UUIDs are canonical and produce
distinct qualified identities for the same local token. These checks do not
establish protocol implementation or approval of semantic links.


## 2026-11-18 — Replace UUIDs with semantic prefixes

The user rejected UUIDs and selected short semantic model IDs with full model-prefixed
entity IDs for comparison clarity. Current design/examples now use SYSFCA-publication
and SYSKAOS-publication, including full link targets. Uniqueness is collection-wide;
independent collections need collision checks, not claims of worldwide uniqueness.

EM-D2's UUID choice is retired at revision 2 and replaced by EM-D3 at revision 1;
EM-R2 advances to revision 2 for explicit readable globally distinguished references.
The initial pending history above is retained, not current guidance. No protocol,
tool implementation, or commit is implied.


## 2026-11-18 — Adopt and commit protocol-family naming

The user selected Systura as the family name, Systura Decisions for the existing
protocol, and Systura Entities for the new one. D34 records this choice. Updated
entry points, skill copy, development orientation, task records, and working state.
Non-material terminology edits to EM-D1, EM-R1, and EM-R3 retain their revisions:
independence and obligations are unchanged; “Systura” now explicitly means Decisions
where required. Historical/retired records are not rewritten. No IDs, paths,
commands, tool names, pin bases, or entity-model lifecycle choices changed.

## 2026-11-19 — Family-directory proposal

- Task 020 migrates Decisions storage to `systura/decisions/`, including Decisions
  records about Entities. Updated current links and task context for that move.
- Recorded `systura/entities/` as a location candidate for the unfinished storage
  design. No Entities layout, format, or implementation is selected by this note.

## 2026-11-19 — Select the version unit

The user selected whole-model versions. EM-D4 records one immutable model state
covering header, entities, outgoing links, and local vocabulary, without independent
entity versions. Updated the current design, plan, and steps. The broader lifecycle
step remains open: version identifiers, publication, retention, retirement, and
replica reconciliation are not selected. Reference syntax and storage remain open.
The new Addresses link is unassessed; no pin or complete requirement satisfaction
is claimed. Changes remain uncommitted.

Validation: regenerated the derived relationship index and passed its structural
check. It reports 127 incomplete-pin diagnostics, including EM-D4's new unassessed
Addresses link. No existing pin changed. Whitespace checks pass. The model example
now distinguishes a whole-model version from continuing entity identity. These
checks do not establish protocol implementation or complete lifecycle design.

## 2026-11-19 — Select numbered versions

The user selected model-local numbered versions. EM-D5 records immutable
model/version allocations, explicit conflict reporting, and no silent citation
renumbering. Updated current design, examples, steps, and orientation. Number
grammar, allocation sequence, publication, retention, retirement, and reconciliation
remain open. EM-D4's open-question note now points to EM-D5; this is a non-material
navigation update and leaves EM-D4 at revision 1. Its whole-model choice is unchanged.
EM-D5's Addresses link remains unassessed. No existing pin is changed. No protocol
implementation, digest mechanism, or commit is implied.

Validation: regenerated and checked the relationship index successfully. The check
reports 128 incomplete pins, including the new unassessed EM-D5 link. Whitespace
checks pass. Examples distinguish equal numbers across models and conflicting
allocations within one model. Changes remain uncommitted.

## 2026-11-19 — Correct the draft to material revisions

The user rejected the divergence from Decisions and explicitly selected
Decisions-style material revisions at whole-model scope. The assistant had added
immutable exact-state semantics to the user's choices of whole-model and numbered
versions. Corrected the uncommitted EM-D4/EM-D5 drafts and all current design guidance;
prior entries above describe the discarded draft, not current rules.

No retained allocation exists for EM-D4/EM-D5. Both are initial, uncommitted drafts
at revision 1; this is correction before initial recording, not replacement of an
established committed choice. Exact historical content now uses retained Git commits;
non-material edits may retain the model revision. Pending state and material
allocation conflicts follow the Decisions pattern. Separate publication was only
proposed, never selected, and is not introduced. Detailed model materiality and
lifecycle cases remain open. No existing pins changed; no commit is authorized.


Validation: the full catalog/relationship check passes with 128 incomplete-pin
diagnostics, unchanged from the previous draft. Current examples cover non-material
edits under one revision, pending state, material revision advance, exact Git
occurrences, missing content, and material versus non-material replica differences.
Local Markdown targets resolve and whitespace checks pass. No tooling support or
complete lifecycle specification is claimed.

## 2026-11-19 — Record the selected revision design

The user authorized committing the corrected whole-model material-revision design.
EM-D4 and EM-D5 enter retained history at revision 1 with unassessed Addresses links.
The discarded immutable-snapshot wording was not committed as a governing choice.
Materiality details, lifecycle, reference syntax, and storage work remain open.


## 2026-11-19 — Materiality rules

User adopted EM-D6. Updated design/examples; EM-D4/EM-D5 navigation edits retain
revision 1. Extracted revision detail for selective reading. Relationship check
passes: 130 incomplete pins. Links/whitespace pass. Lifecycle remains open;
changes uncommitted.


## EM-D7

Adopted; [verification](design/lifecycle.md#verification).

[EM-D8](implementation/retrieval.md).
