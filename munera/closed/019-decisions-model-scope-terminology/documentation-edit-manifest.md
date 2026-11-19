# Documentation edit manifest

## Allowed edit boundary

The path/section inventory below is the approved candidate boundary, not evidence
that edits have occurred. Slice 4 must record materiality for each governing
definition edit. Content edits are limited to grouping terminology, optional
source declarations, and the selected current contract. Titles may change only
with matching active index title fields; ID, model value, and path must not change.
R0 retains its title. No archive or retained-index edit is allowed.

No title edit is selected in this slice. Preserve all revisions and pins until
the actual edit receives materiality review. Record each reviewed change here
before the final repository comparison. The frozen storage baseline is
[baseline/repository.json](baseline/repository.json).

## Candidate paths and section classifications

Paths are repository-relative. Record IDs identify their unique indexed definition
paths. Classification applies by section: a dated evidence paragraph remains
historical even inside an active definition. Review governing edits for materiality;
being terminology work is not permission to retain a revision without review.

## Current guidance: migrate grouping terminology

| Paths or sections | Treatment |
|---|---|
| `systura.md`; `systura-protocol/{definition-fields,relationships,navigation-maintenance,lifecycle,attachments}.md` | Path notation, index-column name, optional declaration rules, cross-model links, and maintenance constraints |
| `skills/systura/systura.md`; `skills/systura/SKILL.md` | Maintain the standalone entry copy and tool instructions. `skills/systura/systura-protocol` and `scripts` are symlinks to the root sources, not separate copies |
| `systura/INDEX.md`; `systura/systura/{glossary,navigation-maintenance,attachments}.md`; `systura/relationships.md` authoring/validation sections | Independent development description, model filtering, current storage and relationship rules; retain historical adoption counts/accounts |
| Active Decisions definitions D1, D2, D6, D14, D15, D23, D31; R0 and R2 | Grouping/path/index/cross-model clauses. In R0 retain the title and first-class-entity meaning; clarify only its grouping metadata criterion. In D23 distinguish model membership from Subject; do not imply that a subject is contained by a model |
| `systura/systura-cli/INDEX.md`; CLI-R7, CLI-R8, CLI-R15 | Product-model introduction and exported/discovered grouping fields; preserve prototype and authority limits |
| `systura/task-012-material-revision-tooling/requirements/` R19, R26, R27 | Active parser/discovery/export obligations, including cross-model records. These definitions remain governing despite task 012 being closed |
| `systura/systura-viewer/INDEX/integration-boundary.md`; VIEW-D7, VIEW-D24, VIEW-D27, VIEW-R2 | Current result version, facets, top-level groups, map clusters, and detail metadata; retain dated implementation evidence |
| `systura/kaos-skill/INDEX.md`; KAOS-D3 chosen storage clause | Grouping name for `kaos-skill` only. Do not resolve the separate KAOS semantic conflict |
| `systure-README.md`; `viewer/README.md` usage and compatibility sections | Current setup, paths, filtering, graph modes, and supported contract; retain linked dated evidence |
| `.psi/workflows/extract-task-decisions.md`, steps 3–4 | Destination model selection and definition path notation, not generic entity resolution |
| `systura/systura/revision-tooling.md`; `ramora/systura-viewer.md`; `mementum/state.md`; `munera/plan.md` | Update current contract links and migration status only when implementation supports the claim |

D34/D35 and the glossary deliberately explain old/new naming and the two protocols.
Keep those comparisons. Remove stale claims that tools still use entity only when
the migration is implemented. Task 019's own target rules remain current; its dated
implementation notes remain historical. Task 018's actual entity-model work is not
part of this migration.

## Historical evidence: preserve originals

- `munera/closed/**`: designs, plans, implementation/evidence accounts, and task-016
  mockups, including their snapshot JSON and generator. They are not current runtime
  fixtures. Do not rewrite them to pass a terminology search.
- `systura/**/{requirements,decisions,qualities}/archived/**`: preserve definitions,
  titles, paths, and quoted relationship labels. This includes old Decisions grouping
  terms, archived VIEW-D18, R29, and EM-D2.
- `systura/systura-cli/tooling-observations.md`,
  `systura/kaos-skill/reconciliation-status.md` dated checks,
  `systura/baseline-adoption/**`, and `systura/systura/` prototype/evaluation accounts:
  retain observations as made. Do not turn past test results into new evidence.
- Existing `mementum/memories/**` accounts and attributed historical statements in
  active records: preserve their provenance; they are not current schema authority.

## Compatibility references and maintained replacements

The only detailed common result schema is currently the frozen
`munera/closed/012-systura-material-revision-tooling/plan/results.md`.
Implementation must supply `systura/systura-cli/result-contract.md` as the maintained
`systura/2` reference, covering the whole envelope and operation payloads, including
current/pending records, retained metadata, errors, and unchanged input boundaries.
Do not edit the frozen original or present it as the current schema.

Link the maintained reference from the CLI product index, current revision-tooling
usage, viewer integration boundary, and viewer README. Update schema pointers in
`scripts/systura_cli.py`, `systura_catalog.py`, and `systura_graph.py`. Keep task-012
links used as implementation evidence. Its CLI/history/snapshots/publication plans
can remain attributed references for unchanged mechanics; they must not be the
sole authority for renamed fields. The new reference must state the relevant
retained-read and input-version boundaries without requiring old grouping names.
Legacy Entity source-field syntax and rejected `systura/1` results remain explicit
compatibility examples, not active authoring/output recommendations.

## Actual entity usage: retain meaning

Preserve Systura Entities material under `systura/entity-model-protocol/` and task
018; generic ontology/architecture entities in `ramora/system-design/` and
`skills/`; KAOS/domain objects; `AGENTS.md`'s modeled-entity obligation; and semantic
UI entity/intent vocabulary in VIEW-D8, VIEW-D16, VIEW-R9 and viewer semantics.
D3/D9 relationship labels citing R0 retain its actual title. Generic entity-resolution
workflows/skills do not name a Decisions grouping. Never rename these by word match.

Audit both lower/title-case entity/entities and `systura/1`, including hidden
`.psi/workflows`. Classify remaining hits by the roles above; report any new
unclassified grouping use before declaring migration complete.

## Applied edits and materiality

### 2026-11-19 — Root protocol and standalone copy

Updated `systura.md`, `skills/systura/systura.md`, and the five listed
`systura-protocol` documents. Grouping terms now say model; Subject and actual
entity meanings remain distinct. Definition fields document the selected optional
source-label grammar, not a new required field. This applies D35 and project
decision 3; it does not change grouping values, storage, or lifecycle obligations.

These files are protocol guidance, not numbered proposition definitions. No active
numbered definition, title, revision, pin, index, archive, or retained source was
edited. Numbered-definition materiality review remains for the next slice.
The standalone protocol is byte-identical to the root; both skill symlinks remain
unchanged. `skills/systura/SKILL.md` already distinguishes the protocols and needs
no grouping correction.

### 2026-11-19 — Independent development guidance

Updated `systura/INDEX.md`, `systura/systura/glossary.md`,
`systura/systura/navigation-maintenance.md`, `systura/systura/attachments.md`, and
`systura/relationships.md`. Reviewed changes are non-material grouping terminology
and implemented-contract status corrections. Storage, maintenance restrictions,
relationship rules, and Subject meaning are unchanged. The dated task-012 allocation
account retains “entity”; actual Systura Entities meanings remain unchanged.
No numbered definition, title, revision, pin, index, archive, or retained source
was edited. Active-definition review remains open.

### 2026-11-19 — Active grouping definitions

Reviewed D1, D2, D6, D14, D15, D23, D31, R0, R2, CLI-R7, CLI-R8,
CLI-R15, R19, R26, R27, VIEW-D24, VIEW-D27, VIEW-R2, and KAOS-D3.
Each edit is non-material: the same directory/index grouping, exported metadata,
filter, or cross-group rule now uses model. D23 distinguishes grouping membership
from Subject; it does not place the subject inside a model. R0 retains its title
and first-class-entity meaning. KAOS-D3 changes only its storage grouping term.
No title/index edits are needed. Revisions, paths, IDs, outgoing relationship
sections, and pins remain unchanged. This wording review does not reconcile or
approve those relationships. Existing dated implementation statements are retained.

VIEW-D7 remains unchanged: its explicit `systura/1` choice needs separate treatment
with the current result reference, rather than classification as a word-only edit.

### 2026-11-19 — Maintained usage and extraction guidance

Updated `systure-README.md`, `viewer/README.md`, the CLI and KAOS model indexes,
the viewer integration boundary, and steps 3–4 of `extract-task-decisions.md`.
These are non-material corrections to grouping terminology and implemented result
compatibility. Workflow selection, authorization, routing, and variables are
unchanged. Historical evidence and actual entity meanings remain intact. No
numbered definition, revision, pin, index row, or stored path changed. VIEW-D7
and the maintained result reference remain separate work.

### 2026-11-19 — Maintained result reference

Added `systura/systura-cli/result-contract.md` and four topic pages, split for
selective reading. Checked payloads against current CLI, graph, catalog, history,
and publication dispatch. Linked the four required entry points and updated the
three producer schema pointers. Frozen task-012 evidence remains unchanged.
Current lock policy is explicitly CLI-D1, not the historical publication sequence.
No numbered definition, revision, pin, stored index, or component changed.
VIEW-D7 remains a separate materiality/replacement item, not silently reconciled
by this descriptive reference.

### 2026-11-19 — Material result-version choice

VIEW-D30 replaces VIEW-D7 because accepting only systura/2 changes an established
compatibility choice. VIEW-D30 starts at revision 1. VIEW-D7 is retired at revision
2; its old choice remains unchanged, and outgoing relative paths are rebased.
This is the explicit lifecycle exception to the baseline path/index freeze above,
not a grouping-directory migration. Case-C comparison must allow only VIEW-D7’s
active-to-archive row/path move, its lifecycle revision and navigation repair,
VIEW-D30’s new row/file, and its derived relationship rows. All previously archived
records and retained Git states remain unchanged. No model value or pin changes.

The viewer index navigates to both decisions. VIEW-D13 keeps its original unpinned
Depends on target, with its navigation repaired and unresolved applicability stated.
Its revision stays 1: no governing choice or relationship target changes. VIEW-D30’s
three Addresses assertions remain unpinned and unassessed, as in VIEW-D7. Structural
checks and contract tests do not approve these relationships. No new component.
