# Systura

Systura stores development requirements, decisions, and qualities as individually
retrievable Markdown records. Indexes support selective reading; Git identifies
historical states; explicit reviews record dependency validity and decision
appropriateness. It is intended for projects where people and AI agents need to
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
6. Supply tools implementing the protocol's operations, or use the implementation
   below. The protocol specifies behavior, not a required executable distribution.

The README and Systura's development description are optional reference material;
neither is needed in the adopting repository's routine LLM context.

## Optional Python implementation

The implementation in this repository uses Python 3.10+ and Git without additional
packages; navigation maintenance requires Unix file locking. To use it elsewhere,
copy these modules together under `scripts/` without overwriting unrelated files:

```text
systura_relationships.py  systura_versions.py  systura_assessments.py
systura_review.py         systura_navigation.py systura_maintain.py
```

Keep the protocol and implementation from a compatible revision. From the adopting
repository root:

```sh
python3 scripts/systura_relationships.py build
python3 scripts/systura_relationships.py check
python3 scripts/systura_review.py current YOUR-ID
python3 scripts/systura_review.py report
python3 scripts/systura_maintain.py reindex
```

`YOUR-ID` is a placeholder. Reindex previews changes; `--apply` before the subcommand
writes them. Tools do not stage or commit. For exact command options use `--help`;
for behavior read the relevant protocol detail. Review events require explicit
judgments and current committed endpoint versions. Never bulk-approve to clear a report.

## Routine use

Search proposition indexes, then read selected definitions and relationships.
Before editing, load the version rules; for title/path/lifecycle changes, load
maintenance rules. After committing changed propositions, inspect review needs and
record justified outcomes. A successful report is not a clean verdict; dependency
check is not overall governance approval. Record unresolved values as Unknown rather
than inventing them.

## Maturity and AI use

The protocol and Python implementation are evolving; no stable compatibility promise
is made. The preceding protocol rewrite passed 103 implementation tests, but that
is bounded evidence, not proof of semantic correctness or independent interoperability.
Retired-source governance blocking, automatic normative-support tracking, and
abbreviation recovery remain limited or unspecified as stated in the protocol.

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
