# Frozen authoring and known-conflict inputs

## Explicit judgments and pending preparation

`preview-revision ID --non-material` retains the committed marker for a continuing
ID; it rejects a different pending marker unless explicitly acknowledged by
`--prepared-revision N`. `--material --reason continuing-requirement` is permitted
only for requirements; `--reason complete-unknown` explicitly asserts completion of
an initially Unknown governing value. Tools do not infer that assertion from prose.
Established decision/quality replacements remain manual new-ID/Replaces preparation,
not an increment shortcut. Lifecycle changes use retire/restore, not these reasons.

For a first material preparation the working marker must equal committed N. Allocate
one above all retained, staged and working allocations under the common publisher.
If the working marker differs from HEAD, never automatically allocate again: require
`--prepared-revision N` matching working bytes, N above every retained allocation and
not below any staged allocation. This flag explicitly affirms that the pending marker
already represents this proposed revision; no side receipt is authoritative. A retained
allocation with that N cannot be adopted as a new preparation. Reject contradictory
flags/markers rather than silently fix them. Subsequent non-material edits to a prepared
revision use the same explicit flag. A new ID already numbered 1 uses initialization
or pinning rules, not material revision advancement before its first commit.

Repeated first-preparation requests without the flag fail `prepared-revision-required`;
with the flag and identical bytes they preview no marker change. A previously consumed
token is stale after a real edit. Retire/restore require the selected ID to have the same lifecycle and revision in
HEAD/index/working before preparing a transition; other explicitly reviewed pending
non-material source bytes may remain. Pending lifecycle transitions require
commit before the opposite transition; do not collapse retire/restore into one pending
state or invent receipt-based history. No tool proves the caller's semantic judgment.

`preview-pin` requires an existing unique reviewable edge, explicit target N and
`--affirm-reconciled`. Target must equal its committed current revision, have retained
provenance and be non-pending in both index/worktree. Source classification is required
even for a clean source:

- `non-material`: exact reviewed working source retains committed revision; pin-only
  publication retains it. Source edits may be pending.
- `prepared-material --prepared-revision N`: source was explicitly prepared under the
  preceding checks; pinning does not allocate again.
- `new`: initialized new source at 1, no retained/HEAD identity; do not invent committed
  provenance. New source may be pending but its target may not.

Capture the complete proposed source bytes, not merely its target blob. A material
source not yet prepared must prepare its revision or replacement first and review
again before pinning. Affirmation applies only to this edge/exact source and target;
other outgoing review obligations remain external. Prose is never edited by pinning.

## Bounded new-definition preparation

`preview-init-marker ID --path PATH` accepts exactly one canonical new unnumbered
working definition, absent from HEAD/retained history. It must have a matching heading
and no revision-like marker (malformed/duplicate markers are not repaired). The selected
ID may be absent from working type indexes or have one otherwise correct row; no other
unindexed/unnumbered definition is permitted. Staged state must omit this ID or contain
a fully valid revision-1 definition; a staged unnumbered draft must first be unstaged.

Parse the selected draft through a preparation-only adapter, insert `Revision: 1`
without changing prose, derive its index row and relationship TSV in memory, then
validate the COMPLETE proposed working catalog. Validate unchanged HEAD/staged catalogs
normally. All references must resolve there; no multi-record partial adoption escape.
Only after this validation return a preview; apply repeats it under the shared lock.
Ordinary reads never accept unnumbered drafts. An already initialized pending ID at 1
with no retained identity can be explicitly previewed again as a no-op; any other
marker/retained identity fails. This is new-ID initialization, not historical migration.

## Material-conflict input

Each repeatable global `--known-conflict FILE` contains exactly:

```json
{"format":"systura-conflicts/1","conflicts":[{"id":"R6","revision":2,"note":"Unresolved materially different meanings"}]}
```

Require valid logical ID, positive integer revision (JSON booleans disallowed), nonempty
note string, no duplicate ID/revision pairs across files, no unknown fields or duplicate
JSON keys. Empty array is valid. Unknown IDs/numbers are allowed as caller assertions
about not-yet-present allocations, not proof of history; never infer conflicts from
prose or same-number different bytes. Revision scope is exactly that ID/N, not an edge.

All commands accept and validate this input. Resolve (including exact selection)
blocks matching ID/N; history blocks any returned revision matching it; current blocks
selected/committed identity matches. Status blocks affected source/target current,
selected or pinned identities with edge-identifying errors before pending/freshness.
Pinning blocks source identity/prepared number and target current/pin identities.
Revision/lifecycle allocation blocks ANY reported revision for the allocated ID, so
it cannot sidestep a collision by choosing a larger number. Init blocks any conflict
for its selected ID. Change/reindex block conflicts for rewritten definitions; build,
validate, find/node/graph only expose authored structure and do not resolve identities
or confer semantic clearance. Recovery validates the input, then only restores journal bytes. Their successful
results do not negate supplied conflicts. Apply re-reads saved conflict paths/digests;
new/deleted/edited conflict input invalidates the preview.

## Definition line boundaries

Authoring uses the same `str.splitlines` boundaries as shared definition parsing.
Pin and marker replacements preserve each existing terminator and all unrelated
bytes, including an absent final terminator. Init uses the heading terminator
for inserted lines (LF if the heading has none). Lifecycle marker edits use the
same replacement helper. No-op classification must not normalize line endings.
