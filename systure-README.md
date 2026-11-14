# Systura

Systura stores development requirements, decisions, and qualities as individually
retrievable Markdown records. Indexes support selective reading; Git identifies
exact historical states. Human-readable revision numbers identify material changes;
pinned relationships expose stale bases for local review. Only material source
changes propagate review needs further. It is intended for projects where people and AI agents need to
retrieve development information without loading an entire design history.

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
4. Create your own `systura/<entity>/<type>/` definitions and matching type indexes,
   following the record rules. Start with the types you need; use repository-wide
   unique IDs. Do not overwrite or reuse an existing proposition's identity.
5. Validate and commit the initial coherent records with repository authorization.
   Generated relationship indexes start empty when no relationships are declared.
6. Supply tools implementing the protocol's operations. The bundled Python tools
   do not yet implement the current numbered/pinned format; see their boundary below.
   The protocol specifies behavior, not a required executable distribution.

The README and Systura's development description are optional reference material;
neither is needed in the adopting repository's routine LLM context.

## Bundled Python tools — not yet conforming

The existing Python 3.10+ tools implement the earlier SHA-based versions, unversioned
relationships, and assessment-event store. They do **not** yet support `Revision: N`,
pinned link syntax, or materiality-controlled propagation. Stored definitions now
have committed numbered baselines; reviewed links carry pins while unresolved/adverse
links remain explicitly unassessed. Pin publication is recorded separately from the baseline.
See the [adoption status](systura/baseline-adoption/INDEX.md). Do not use an old check/report
as proof of current-protocol conformance, or feed pins to the old parser.

[Existing command documentation](systura/systura/revision-tooling.md) describes that
implementation for inspection; it is not the current protocol's operation contract.
Updating tools and this repository's records is separate internal adoption work.
There are no external adopters requiring backward compatibility or a general migration
path. The current protocol contains no SHA-reference fallback or event-schema adapter.

## Routine use

Search proposition indexes, then read selected definitions and relationships.
Before editing, load the version rules and review outgoing relationships. Review
materiality before advancing a source revision. Reconcile stale target pins explicitly;
confirming an unchanged source can update its pin without cascading. For title/path/
lifecycle changes load maintenance rules. Commit coherent edits with authorization.
A fresh pin is not approval or satisfaction; source changes and adverse evidence still
need judgment. Record unresolved values as Unknown rather than inventing them.

## Maturity and AI use

The protocol is evolving and the bundled implementation currently lags it. Historical
tests of SHA-based tooling are not verification of the new protocol. Pin parsing,
recording, freshness reports, and internal record adoption still need implementation
and acceptance checks. Retired-source governance blocking and automatic normative-
support/evidence monitoring remain unspecified or outside scope.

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
