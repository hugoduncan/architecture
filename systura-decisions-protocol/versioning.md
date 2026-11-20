# Material revisions and historical references

## Identity and change classification

A logical ID names a continuing proposition. Its positive integer revision number
identifies materially unchanged meaning, not exact bytes. Store the marker using
[definition fields](definition-fields.md). The current definition selects the current
revision; never infer it from the largest number found in history.

Review edits for changes to governing obligations, choices, scope, applicability,
criteria, assessment meaning, or substantive relationship meaning. Tooling must not
infer materiality from byte equality, link edits, or a successful structural check.

| Reviewed change | Action |
|---|---|
| Material change to continuing requirement | Keep ID; advance revision |
| Complete Unknown governing meaning, including an initially Unknown choice | Advance revision; apply replacement rules if also changing an established choice |
| Material established decision choice/scope/applicability or quality characteristic/assessment meaning | New ID, Replaces, retire predecessor |
| Different requirement as replacement | New ID, Replaces, retire predecessor |
| Non-material wording, title/path repair, metadata completion, or successful target-basis update | May retain revision after review |
| Retire or restore | Keep ID; advance revision, including identical restored text |
| Unchanged read, ancestry-only rewrite, or attachment-only edit | No automatic revision |

Never hide governing changes as metadata or repurpose logical IDs. Relationship
addition/removal/retargeting needs materiality review, not an automatic exemption.
Review outgoing links on source edits even if all target pins match.

## Allocation and recording

Apply [recording operation safety](revision-tooling.md) before publishing edits.

New propositions start at 1. For a new material/lifecycle revision, allocate the next
unused number above all retained allocations for that ID; gaps are harmless. Use
positive decimal without leading zeroes. Allocate after the review decision, not on
every save/read/reindex. Never reuse a number for materially different meaning.

Use a worktree with HEAD and complete relevant history. Independently allocated
revisions, including those on separate branches, require explicit identity-conflict
review before integration. Stop on materially conflicting allocations; do not choose
by timestamp/branch or silently renumber citations. Non-material text differences
alone are not identity conflicts. No automated semantic-equivalence proof is supplied.
Allocation coordination is an implementation concern, not a protocol rule.

1. Locate the definition, inspect retained revisions, and classify the intended edit.
2. Edit the definition and changed metadata. For replacement, allocate an unused
   logical ID, archive its predecessor, and declare Replaces.
3. Review outgoing relationships under [local review](relation-aware-reviews.md).
   Apply the chosen revision/lifecycle action and preserve unresolved issues.
4. Repair navigation and indexes without altering pins mechanically. Validate
   structure, meaning, lifecycle, and allocation before recording.
5. Commit the coherent definitions, metadata, pins, and any review prose under the
   [adopting policy](../systura-decisions-protocol.md#authorization-policy).
   Until committed, changes remain pending. Retain separate lifecycle and exact
   intermediate states needed for future review or citations.
6. Inspect direct incoming reviewable links for mismatches after a revision changes.
   Do not propagate needs automatically beyond unchanged intermediate revisions.

## Pending state

Validate committed, staged, and working catalogs separately. Compare exact definitions
and indexed metadata with HEAD, including revision markers, pins, path, and lifecycle.
Any difference makes that ID pending, even if its material revision is unchanged.
New uncommitted definitions have no committed reference. Reject malformed catalogs,
unmerged entries, symlinks, or missing definitions rather than claim cleanliness.
A working/staged pin update is not durable reconciliation until committed.

## References and historical retrieval

Use `<ID>@<N>`, split at the final `@`. Require a positive decimal revision. References
are repository-local; identify the repository in external citations. A Git SHA is
not a revision-number alternative. Git commits may additionally identify exact states.

To resolve a revision, search retained reachable history for indexed definitions
with that ID and marker. Validate each relevant historical catalog, headings, metadata,
and relationship structure; derive paths from indexes at each commit, not today's path.
Return retained occurrences with commit provenance, metadata, and optional content.
Identical occurrences may be grouped only if their provenance remains available.
Do not select a unique exact file merely from `ID@N`: non-material edits and basis
updates can produce several exact states. Exact-content requests must specify a
retained commit or inspect the returned occurrences. For exact lookup require a full
commit object ID, reachability, and matching ID/revision at that commit; reject a
branch expression, missing state, or mismatch. Never silently substitute HEAD.

Reject shallow/grafted or unavailable relevant history; ignore replacement objects.
Missing revisions, inconsistent catalogs, and known material identity conflicts are
errors. Non-material differences require review judgment, not automatic rejection.
Caches are derived and rebuildable. Retain required states in reachable commits/refs;
rewrites preserving them preserve revision identities. Squashing can discard exact
states or entire revisions; stable numbers cannot recover them. Reflogs/unreachable
objects are not durable retention. Git is the historical store; no duplicate snapshots
or mandatory assessment ledger is required.
