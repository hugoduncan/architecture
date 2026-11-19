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
