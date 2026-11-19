# Systura

Systura stores development requirements, decisions, and qualities as individually
retrievable Markdown records. Indexes support selective reading; Git identifies
exact historical states. Human-readable revision numbers identify material changes;
pinned relationships expose stale bases for local review. Only material source
changes propagate review needs further. It is intended for projects where people and AI agents need to
retrieve development information without loading an entire design history.

## Operating context

Use by one developer on a non-shared computer; no multi-user writes are expected.
Editors, Git, and local automation may access the repository. The protocol specifies
record meaning and valid operations, not concurrency behavior. Implementations choose
operation coordination, input-capture checks, atomic file updates, and crash recovery.
No locking, serialization, or shared-session mechanism is mandated here.

## Documentation boundary

- **This README:** adoption instructions, orientation, maturity, and usage guidance.
  It is not part of the protocol and need not be loaded during routine work.
- **[systura.md](systura.md) and `systura-protocol/`:** rules used inside an adopting
  repository. Start with the short entry point; load only the detail needed for the
  operation. Required behavior must not depend on this README or originating scripts.
- **[Development description](systura/INDEX.md):** Systura's requirements, choices,
  rationale, alternatives, evidence, and history. These are not an adopter's records.

Protocol prose excludes adoption instructions, project descriptions, implementation
status, design rationale, and instructions for maintaining the protocol itself.
Keep each rule in one primary location and link to details rather than repeating
summaries. Compression must preserve obligations, formats, errors, and safety limits;
shorter incomplete instructions are not a context saving. Adopter proposition
rationale fields remain required.

## Adopt

1. Choose a Git repository for your project's records. Version and review operations
   need an initialized worktree, a HEAD commit, and complete relevant history.
2. Copy `systura.md` and the entire `systura-protocol/` directory together to its root.
   Preserve their relative layout. Do **not** copy this repository's `systura/`
   records, assessments, tasks, or working memory as your own development history.
3. Add an instruction to your agent entry point to read `systura.md` when discovering,
   authoring, changing, or reviewing development propositions. Do not eagerly include
   every protocol detail document in every prompt.
4. Create your own `systura/<model>/<type>/` definitions and matching type indexes,
   following the record rules. Start with the types you need; use repository-wide
   unique IDs. Do not overwrite or reuse an existing proposition's identity.
5. Validate and commit the initial coherent records with repository authorization.
   Generated relationship indexes start empty when no relationships are declared.
6. Supply tools implementing the protocol's operations. The bundled Python tools
   implement the numbered/pinned format (acceptance pending); see their boundary below.
   The protocol specifies behavior, not a required executable distribution.

The README and Systura's development description are optional reference material;
neither is needed in the adopting repository's routine LLM context.

## Bundled Python tools — acceptance pending

The Python 3.10+ tools (stdlib and Git only) read and write the current format:
`Revision: N` markers, final-`@` pins on Depends on/Addresses, the six relationship
kinds including acyclic Refines, retained numbered history, and direct freshness
(`pending`/`unassessed`/`stale`/`fresh`; never approval). Every write is an explicit
preview then token-bound apply through one lock and recovery journal. Implementation
review and human acceptance are pending. See the
[command documentation](systura/systura/revision-tooling.md) and the
[adoption status](systura/baseline-adoption/INDEX.md).

The former SHA-version and assessment-event commands are removed, not adapted:
`assess`, event `check`, `report`, argument-less `history` and SHA references are
usage errors. Historical `systura/assessments/*.json` bytes are preserved as legacy
evidence and never read or written. There is no SHA-reference fallback, event-schema
adapter or general migration path; no external adopters require backward compatibility.

Proposition bodies [R10](systura/systura/requirements/R10-identify-decisions-needing-reconsideration.md),
[D10](systura/systura/decisions/D10-maintain-document-authority.md),
[D15](systura/systura/decisions/D15-treat-attachments-as-unversioned-supporting-evidence.md),
[D21](systura/systura/decisions/D21-use-per-proposition-revision-numbers.md),
[D22](systura/systura/decisions/D22-use-revision-pinned-links-for-local-review.md),
[D23](systura/systura/decisions/D23-require-proposition-fields-and-revision-metadata.md)
and [D24](systura/systura/decisions/D24-pin-reviewable-relationship-target-revisions.md)
still describe the earlier SHA-based tool status. Updating them is a proposition change
that needs an explicit revision judgment; until then this boundary supersedes that
status prose only, not their requirements or choices.

## CLI result migration

All non-help CLI results now use `systura/2`; grouping metadata uses only
`model`. Bundled consumers reject old results. This is a breaking output change,
not a stored-data migration: optional legacy Entity source declarations remain
supported, stored paths and index values are unchanged, and publication requests
remain version 1. See the [current result contract](systura/systura-cli/result-contract.md)
for compatibility and input boundaries.

## Routine use

Search proposition indexes, then read selected definitions and relationships.
Before editing, load the version rules and review outgoing relationships. Review
materiality before advancing a source revision. Reconcile stale target pins explicitly;
confirming an unchanged source can update its pin without cascading. For title/path/
lifecycle changes load maintenance rules. Commit coherent edits with authorization.
A fresh pin is not approval or satisfaction; source changes and adverse evidence still
need judgment. Record unresolved values as Unknown rather than inventing them.

## Maturity and AI use

The protocol is evolving. The bundled tools implement numbered revisions, pin parsing
and publication, retained history, freshness reports and graph export, with tests and
an actual-repository smoke check; human acceptance is pending. Historical tests of the
removed SHA-based tooling are not verification of the current protocol. Retired-source
governance blocking and automatic normative-support/evidence monitoring remain
unspecified or outside scope.

AI assists development and documentation. Human review remains necessary for design
choices, evidence, and approval. Neither generated text nor a mechanically current
review establishes truth, completeness, or requirement satisfaction.

## Evaluating changes to Systura

Check the protocol alone for complete operational rules, resolving internal links,
and absence of README/development dependencies. Compare the independent development
description for semantic agreement; neither silently supplies omissions in the other.

For context comparisons, measure tool-response tokens under equal retrieval tasks
and answer adequacy; document word counts alone are not LLM token measurements.
For maintenance comparisons, use equal workloads and correctness conditions; record
elapsed time, authored edits, generated changes, validation failures, and repair
iterations. Treat incomplete/incorrect runs as failures, not low-cost successes.
No measured context or maintenance improvement is claimed without such evidence.
