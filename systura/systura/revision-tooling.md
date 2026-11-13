# Revision and assessment commands

Use Python 3.10+ and Git from the repository root. No packages or database are
required. These commands implement document-authoritative Git versions, not the
experimental sequential ledger. Outputs are JSON; errors are JSON on stderr.

```sh
python3 scripts/systura_review.py current R6
python3 scripts/systura_review.py resolve R6@620c6fd --content
python3 scripts/systura_review.py history
python3 scripts/systura_review.py check
```

`--root /absolute/repository` precedes the subcommand and selects an explicit Git
worktree root. `resolve` omits the definition body unless `--content` is supplied.
No command commits or stages files.

## Selected successor, not yet implemented

The [relation-aware design](decisions/D16-provide-relation-aware-review-tooling.md) supersedes the dependency-only design.
It selects schema-2 typed review streams and separate appropriateness judgments for
Addresses. The commands below still implement schema 1 and Depends on only. Do not
author schema-2 events for these commands or treat a clean check as R10 satisfaction.
No combined current-governance verdict is selected; retired-source blocking remains open.

## Version resolution

`resolve ID@prefix` requires a hexadecimal prefix unique among Git objects and a
commit object itself, not a tag, branch, or revision expression. It searches all
active/archived indexes at that commit, validates identities and locations, derives
the definition path, and returns its content/metadata and full commit identity.
The commit must contain a proposition-state transition. Cited commits must be
reachable from retained refs or HEAD. Ambiguity or missing/inconsistent history
fails rather than falling back to current paths. Shallow repositories are rejected.

`current ID` returns the latest transition along HEAD's first-parent history.
State includes definition content and indexed ID, title, path, entity, type, and
lifecycle status. Retirement/restoration therefore changes versions even with
identical text. Merges differing from their first parent create new versions;
explicit historical references may also identify changes on another retained branch.
Unrelated or assessment-only commits do not revise propositions.

Working and staged endpoint states are compared with HEAD. `pending: true` means
uncommitted definition/index changes; a new proposition has no committed reference.
Malformed indexes, missing files, and unmerged Git entries are errors, not clean
states. The displayed committed reference does not include pending edits.

The mechanism relies on one definition file per proposition. The commit identifies
repository state; the indexed file supplies the proposition boundary. If definitions
share files, retrieval and change detection must identify individual records rather
than treat every file edit as a change to all contained propositions. Review the
version mechanism before changing this storage boundary.

## Record an assessment

Retrieve both current references, inspect the dependency and definitions, then make
an explicit judgment. Substitute the actual references below:

```sh
python3 scripts/systura_review.py assess SOURCE@prefix TARGET@prefix \
  --outcome valid --note 'Why the source remains valid under this target version.'
```

`invalid` is also supported. The source must currently declare Depends on the target;
both versions must be current and both endpoints free of staged/working changes.
Recording does not approve another edge, redirect a replacement, or change a definition.
Retired endpoints are allowed for explicit review; their status remains visible.

Events are authored evidence in `systura/assessments/<event-id>.json`, not generated
cache or proposition definitions. Schema version 1 contains:

- `id`, `schema`, and informational `created` timestamp;
- `source` and `target`, each with compact `ref` and automatically retained full `commit`;
- explicit `outcome` (`valid`/`invalid`) and nonempty `note`;
- `supersedes`, the IDs of all observed unsuperseded events for this logical edge.

Retain and commit additions to make evidence durable. Do not edit/delete committed
events: record a new assessment to correct or withdraw validity. The checker verifies
that every event in HEAD's ancestry, including all merge parents, survives with the
same blob; a committed rewrite/deletion or merge dropping evidence fails. Ignored
untracked events remain pending, never counted as durable committed evidence. Full commits verify
reference resolution; they are not separately authored metadata. If an abbreviation
later becomes ambiguous, resolution fails; retained full identities support a verified
repair, not silent guessing. There is not yet an automatic abbreviation-repair command.

Predecessor links order reviews, not timestamps or filenames. Concurrent tips report
conflict; an explicit reassessment supersedes all observed tips. Missing predecessors,
cycles, canonical mismatches, and malformed evidence fail closed. Publication is
atomic and non-overwriting with an exclusive cooperating-writer lock. After a crash,
inspect a remaining `.write-lock` before removing it. Use a stable worktree; the lock
does not coordinate arbitrary external editors or Git commands.

## Check currency

`check` reads authored relationships and validates retained events. It reports:

- `unassessed`: no assessment of this logical dependency;
- `pending`: one endpoint has uncommitted changes;
- `needs-review`: assessment source or target commit differs from the current version;
- `invalid`: latest applicable assessment explicitly rejected validity;
- `conflicting-assessments`: more than one unsuperseded outcome;
- `reviewed`: one valid assessment matches both current committed endpoints.

Every edge includes active/retired endpoint status. Outstanding edges expose indirect
affected paths with cycle-safe traversal. Retired sources are included, not silently
counted as current governing support. Removed assessed or previously committed edges
are listed separately; old review evidence is preserved. A reviewed downstream edge
can still have an outstanding upstream path. No transitive validity is inferred.

Exit status: **0** for successful read/write commands or a clean currency check;
**1** for review needs, pending proposition changes, or uncommitted assessment evidence;
**2** for malformed inputs, unavailable history, or other operational errors.
A clean check means only all declared dependencies have matching committed valid
assessments, not semantic truth, completeness, satisfaction, or authorization.

## Boundaries

The relationship build/check command still validates the generated relationship
index separately. Separate [maintenance commands](navigation-maintenance.md) repair supported navigation.
These review tools do not infer undeclared
relationships, authenticate reviewers, enforce semantic replacement choices, or
monitor evidence attachments. [Attachment-only changes](attachments.md) intentionally
do not revise propositions; adverse evidence can still require a new review outcome.
Cited history must be preserved; discarded ancestry is not audited. Normative supporting
specifications are not evidence attachments; tracking their effects remains separate work.
