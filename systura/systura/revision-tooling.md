# Revision and review commands

## Implementation boundary

These commands implement retired D12/D16. The selected model now uses
[D21 material revisions](decisions/D21-use-per-proposition-revision-numbers.md),
[D22 local review](decisions/D22-use-revision-pinned-links-for-local-review.md), and
[D24 target pins](decisions/D24-pin-reviewable-relationship-target-revisions.md).
It no longer requires every edit to revise a proposition or a separate assessment
ledger for freshness detection. The protocol is updated; these tools are not. Do not
pass numbered references to the SHA parser or infer pin support from this guide.
Existing events remain historical evidence; backward compatibility and a general
migration path are not required. The command
contracts below describe legacy behavior, not the selected simplified reports.

Use Python 3.10+ and Git; no packages or database. These commands use authoritative
Markdown definitions and Git versions, not the experimental sequential ledger.
Outputs are JSON; operational errors are JSON on stderr. `--root /absolute/worktree`
precedes the subcommand and must select a Git worktree root. No command stages,
commits, changes definitions, or invents judgments.

```sh
python3 scripts/systura_review.py current R6
python3 scripts/systura_review.py resolve R6@620c6fd --content
python3 scripts/systura_review.py history
python3 scripts/systura_review.py check
python3 scripts/systura_review.py report
```

`resolve` omits the body unless `--content` is supplied. `history` returns original
event objects, including their original schema and fields.

## Versions

`resolve ID@prefix` requires a hexadecimal prefix unique among Git objects and a
commit object itself, not a tag, branch, or revision expression. The final `@`
separates ID and prefix. Paths come from active/archived indexes at that commit,
not today's paths. The commit must change the proposition and remain reachable
from retained refs or HEAD. Ambiguous, unavailable, inconsistent, shallow, or
grafted history fails closed.

`current ID` finds the latest state transition along HEAD's first-parent history.
State includes definition content and indexed identity, title, path, entity, type,
and lifecycle. Retirement and identical restoration in separate commits change
versions. A merge differing from its first parent creates a version; historical
references may identify changes on another retained branch. Unrelated and
review-only commits do not revise propositions.

Working and staged states are compared with HEAD. `pending: true` means an
uncommitted definition/index change; new propositions have no committed reference.
Displayed committed references exclude pending edits. Missing definitions, malformed
indexes/relationships, and unmerged entries fail rather than become clean states.
One file per proposition supplies the version boundary; shared-file definitions
would require a different change-detection mechanism.

## Record an explicit review

Inspect current references and definitions before judging. Substitute actual refs:

```sh
python3 scripts/systura_review.py assess SOURCE@prefix TARGET@prefix \
  --outcome valid --note 'Why this dependency remains valid.'
python3 scripts/systura_review.py assess DECISION@prefix REQUIREMENT@prefix \
  --relation addresses --outcome appropriate --note 'Why this choice remains appropriate.'
```

`--relation` defaults to `depends-on`, with `valid`/`invalid` outcomes. Explicit
`addresses` accepts `appropriate`/`not-appropriate`. Unsupported relations or
incompatible outcomes fail before publication; relation is never inferred.
Both endpoints must be current committed versions without staged/worktree changes.
The source must currently declare that relation. Retired endpoints are allowed.
Neither judgment proves satisfaction; neither clears another source or relation.

New immutable files in `systura/assessments/<event-id>.json` use schema 2:

- `schema`, `id`, `relation`, and informational `created` timestamp;
- `source` and `target`, each with compact `ref` and resolved full `commit`;
- relation-specific `outcome`, nonempty `note`, and `supersedes` predecessor IDs.

Streams are `(source ID, relation, target ID)`. Schema 1 is read as Depends on
without rewriting bytes or returned objects. Schema-2 dependency reviews may
supersede schema-1 tips; Addresses cannot. **Older tools do not support schema-2
events**; upgrade readers before introducing them. No migration is performed.
Historical events must match the relation at the recorded source version.

Commit additions separately for durability. Corrections append new events; never
edit/delete committed evidence. Every event in HEAD ancestry, including merge
parents, must survive byte-identically. Missing/cross-stream predecessors, cycles,
rewrites, deletions, canonical mismatches, and merge-dropped evidence fail closed.
Multiple tips conflict, regardless of timestamps; an explicit new review supersedes
all observed tips only in its own stream.

Publication is atomic and non-overwriting with an exclusive cooperating-writer
lock. Inspect `.write-lock` after interruption before removing it. Use a stable
worktree: locks do not coordinate arbitrary editors or Git commands. Ignored
untracked reviews are still pending evidence. Full identities verify references;
later abbreviation ambiguity fails rather than guessing. Automatic abbreviation
repair remains unresolved.

## Read reports and scoped checks

Both commands read authored relationships, not the cached relationship index.
Status precedence is:

1. `pending`: either endpoint has uncommitted changes;
2. `conflicting-assessments`: multiple tips;
3. `unassessed`: no tip;
4. changed basis: `needs-review` for Depends on, `needs-reconsideration` for Addresses;
5. matching basis: `reviewed` for affirmative, `invalid` or `not-appropriate` for adverse.

Either endpoint changing requires review, including requirement wording corrections
and Unknown resolution. All addressing decisions appear, including retired ones.
Confirming an unchanged decision requires no definition edit.

`check` retains dependency-only `clean`, labelled `scope: "depends-on"`.
Exit **0** means dependencies reviewed with committed evidence and no pending
propositions; **1** means outstanding/pending state; **2** means operational error.
It still validates all event integrity and evidence durability. Addresses needs
alone do not affect dependency clean. Clean is not R10 satisfaction or governance approval.

`report` returns `scope: "relation-aware-reviews"`, `head`, `pending`,
`assessment_count`, `assessment_changes_pending`, `dependencies`, and
`reconsiderations`. Entries include source/relation/target, `source_status` and
`target_status`, committed `source_ref` and `target_ref` (null for new endpoints),
`assessments` tip IDs and `uncommitted_assessments` tip IDs. A matching working-tree
review is visibly non-durable. Only dependencies carry cycle-safe `affected_paths`;
Addresses has no transitive impact. Typed triples in `inactive_dependencies` and
`inactive_reconsiderations` preserve assessed or previously committed relationships.
Legacy check retains inactive pairs. Use history for complete prior review bases.

Report exits **0** for any valid report, even outstanding needs, **2** for errors.
There is no global `clean` or exit-1 gate. `retired_source_governance_blocking` is
`"unresolved"`; visibility does not decide whether retired needs block governance.
Other successful read/write commands exit **0**, operational failures **2**.

## Limits

Relationship-index validation and [navigation maintenance](navigation-maintenance.md)
remain separate. No reviewer authentication, semantic approval, undeclared relationships,
replacement inference, discarded-ancestry audit, or evidence monitoring is supplied.
[Attachment-only changes](attachments.md) do not revise propositions; adverse evidence
can still motivate a new review. Normative-support tracking remains unresolved.
Tests establish bounded behavior, not universal R6/R7/R8/R10 satisfaction or measured benefit.
