# Systura Decisions

Systura Decisions stores requirements, decisions, and qualities as Markdown records
within the Systura protocol family. Indexes support selective reading; Git retains
exact states. Revision numbers identify material changes; pinned relationships expose
stale bases for local review. People and AI agents can retrieve development information
without loading the full design history.

## Operating context

Use by one developer on a non-shared computer; no multi-user writes are expected.
Editors, Git, and local automation may access the repository. The protocol specifies
record meaning and valid operations, not concurrency behavior. Implementations choose
operation coordination, input-capture checks, atomic file updates, and crash recovery.
No locking, serialization, or shared-session mechanism is mandated here.

Authorization and confirmation follow the
[adopting policy boundary](systura-decisions-protocol.md#authorization-policy).
Select editing, review, automation, and Git permissions locally. No protocol approval
exchange is required; explicit semantic judgments and valid records remain required.

## Documentation boundary

- **This README:** adoption instructions, orientation, maturity, and usage guidance.
  It is not part of the protocol and need not be loaded during routine work.
- **[systura-decisions-protocol.md](systura-decisions-protocol.md) and `systura-decisions-protocol/`:** rules used inside an adopting
  repository. Start with the short entry point; load only the detail needed for the
  operation. Required behavior must not depend on this README or originating scripts.
- **[Development description](systura/decisions/INDEX.md):** Systura's requirements, choices,
  rationale, alternatives, evidence, and history. These are not an adopter's records.

The protocol specifies mechanisms, not adoption guidance, design rationale, or project
status. Keep each rule in one primary location. Concision must preserve obligations,
formats, errors, safety limits, and required adopter rationale fields.

## Adopt

1. Choose a Git repository for your project's records. Version and review operations
   need an initialized worktree, a HEAD commit, and complete relevant history.
2. Copy `systura-decisions-protocol.md` and the entire `systura-decisions-protocol/` directory together to its root.
   Preserve their relative layout. Do **not** copy this repository's `systura/`
   records, assessments, tasks, or working memory as your own development history.
3. Add an instruction to your agent entry point to read `systura-decisions-protocol.md` when discovering,
   authoring, changing, or reviewing development propositions. Do not eagerly include
   every protocol detail document in every prompt.
4. Create your own `systura/decisions/<model>/<type>/` definitions and matching type indexes,
   following the record rules. Start with the types you need; use repository-wide
   unique IDs. Do not overwrite or reuse an existing proposition's identity.
5. Validate and commit the initial coherent records with repository authorization.
   Generated relationship indexes start empty when no relationships are declared.
6. Supply tools implementing the protocol's operations. The bundled Python tools
   implement the numbered/pinned format (acceptance pending); see their boundary below.
   No executable distribution is prescribed.

## Bundled Python tools — acceptance pending

The Python 3.10+ tools (stdlib and Git) use:
`Revision: N` markers, final-`@` pins on Depends on/Addresses, the six relationship
kinds including acyclic Refines, retained numbered history, and direct freshness
(`pending`/`unassessed`/`stale`/`fresh`; never approval). Preview is optional;
explicit `--apply` builds and publishes from current inputs without a prior preview.
Saved-request/token transport is removed. Required semantic judgments, invocation-local
input rechecks, validation, locking, atomic replacement, and recovery remain.
These safeguards and no automatic staging/commits are CLI policy, not universal
protocol requirements. Task 022's [implementation acceptance review](munera/closed/022-simplify-cli-approval-flow/acceptance-review.md)
and bounded regression are complete; they do not establish human acceptance,
semantic approval, or full browser verification. Human acceptance remains pending. See the
[command documentation](systura/decisions/systura-decisions-protocol/revision-tooling.md) and the
[adoption status](systura/decisions/baseline-adoption/INDEX.md).

The former SHA-version and assessment-event commands are removed, not adapted:
`assess`, event `check`, `report`, argument-less `history` and SHA references are
usage errors. Historical evidence from `systura/assessments/*.json` is now stored
under `systura/decisions/assessments/`, with its bytes unchanged. The current CLI does
not read or write these legacy events. There is no SHA-reference fallback,
event-schema adapter, or general migration command. This does not remove support
for retained numbered catalogs at their original paths.

Proposition bodies [R10](systura/decisions/systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md),
[D10](systura/decisions/systura-decisions-protocol/decisions/D10-maintain-document-authority.md),
[D15](systura/decisions/systura-decisions-protocol/decisions/D15-treat-attachments-as-unversioned-supporting-evidence.md),
[D22](systura/decisions/systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md),
[D23](systura/decisions/systura-decisions-protocol/decisions/D23-require-proposition-fields-and-revision-metadata.md)
and [D24](systura/decisions/systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
still describe the earlier SHA-based tool status. Updating them is a proposition change
that needs an explicit revision judgment; until then this boundary supersedes that
status prose only, not their requirements or choices.

## CLI result migration

All non-help CLI results now use `systura/2`; grouping metadata uses only
`model`. Bundled consumers reject old results. Task 019 changed the result format,
not stored paths or index values. Optional legacy Entity source declarations remain
supported. The separate storage migration uses `systura/decisions/` and names the
protocol model `systura-decisions-protocol`. Command names were unchanged by task
019 and that storage migration; this does not describe task 022's write changes.
Task 022 removes version-1 publication requests and token-bound apply. Authoring
commands now take explicit current inputs with optional preview or direct `--apply`;
old preview/apply command forms and saved-request arguments are rejected, not adapted.
The `systura/2` read contract and viewer reads are unchanged. See the [current result contract](systura/decisions/systura-cli/result-contract.md)
for compatibility and input boundaries.

Task 024 provides one entry, `scripts/systura.py`, with `decisions` followed by
`review`, `maintain`, or `relationships`, then the operation. Global options precede
`decisions`. For example:

```sh
python3 scripts/systura.py --root /absolute/worktree decisions review graph --state working
```

Unscoped operations are rejected. Top-level `--help` remains available without a
selector or repository. Old executable routes are removed without aliases. Entities
operations and analysis remain unimplemented. See the [current command contract](systura/decisions/systura-cli/result-contract.md#explicit-protocol-selection)
for the invocation rules. This change does not alter the `systura/2` result format.

## Decisions storage and retained reads

Use `systura/decisions/` for current definitions, indexes, and supporting material.
The [family index](systura/INDEX.md) separates this from Systura Entities. Its
[selected store](systura-entities-protocol/storage-and-indexes.md) uses Markdown
model records and derived TSV indexes under `systura/entities/`. The
[model catalog](systura/entities/models-index.tsv) includes the authored
[UCLI model](systura/entities/unified-cli-routing/model.md). Entities CLI operations
remain unimplemented; model presence does not establish runtime conformance.
The protocols have independent authority and lifecycles. Decisions records about
Entities remain in the Decisions branch.

Reads preserve original paths, model names, and bytes in legacy HEAD/index and
retained commits. Old HEAD/index can coexist with migrated working files; location
and model changes remain pending. Writes use only the new root. Two populated
layouts in one state are invalid. Readers exclude Entities data. This support does
not restore retired commands or result formats.

## Routine use

Search proposition indexes, then read selected definitions and relationships.
Before editing, load the version rules and review outgoing relationships. Review
materiality before advancing a source revision. Reconcile stale target pins explicitly;
confirming an unchanged source can update its pin without cascading. For title/path/
lifecycle changes load maintenance rules. Commit coherent edits under your repository's
authorization policy; this may use standing permission or per-change confirmation.
A fresh pin is not approval or satisfaction; source changes and adverse evidence still
need judgment. Record unresolved values as Unknown rather than inventing them.

## Maturity and AI use

The protocol evolves. The bundled tools implement numbered revisions, pin parsing
and publication, retained history, freshness reports and graph export, with tests and
an actual-repository smoke check; human acceptance is pending. Historical tests of the
removed SHA-based tooling are not verification of the current protocol. Retired-source
governance blocking and automatic normative-support/evidence monitoring remain
unspecified or outside scope.

AI assists development and documentation. This project's policy retains human review
for design choices, evidence, and approval; it is not a universal protocol approval
gate. Neither generated text nor a mechanically current review establishes truth,
completeness, or requirement satisfaction.

## Evaluating changes

See [evaluation guide](systura/decisions/systura-decisions-protocol/evaluating-changes.md)
for independent protocol/model checks and evidence needed to claim improvements.
