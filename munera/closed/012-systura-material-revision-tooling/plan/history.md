# Frozen retained history and adoption algorithm

## Retention and exact provenance

Capture all refs except `refs/replace/*` plus HEAD; enumerate every parent reachable
from those captured object IDs, not a moving `--all` lookup or first-parent walk.
All Git reads use `--no-replace-objects`. Ignore replacement interpretation/ref roots;
a repository containing replace refs is not itself invalid. Original reachable commits
remain retrievable. Reject shallow repositories, nonempty graft files, missing objects
and unavailable relevant history. Reflogs/unreachable objects are not retained roots.
An object reachable only as a replacement is not valid exact provenance; if independently
retained it is an ordinary commit and must still match the requested ID/revision.

Resolve paths from the type indexes at EACH commit, including moves/archives. Cache
catalogs/objects in memory for this invocation only. Numbered resolution `resolve ID@N`
returns ALL retained exact states/provenance, including legitimate same-number pin,
wording and metadata changes. Optional full `--commit` must be retained, a commit, and
contain that ID/N; never substitute HEAD or select an arbitrary representative. Optional
content accompanies every returned state. History exposes historical pins/metadata,
not current substitutions or assessment events. Current always uses HEAD's marker,
not maximum retained allocation. Distinguish unknown ID, absent numbered revision,
unavailable history and exact mismatch. Number suffixes never fall back to SHA syntax.

Resolve/history also require the independently validated current pending context in
[snapshots](snapshots.md#retained-reads-required-current-context). Valid retained content
does not bypass malformed current input; current context never changes occurrence bytes.

## Catalog-level lineage classification

Process the captured commit DAG parents-before-child (topological order; timestamps
irrelevant). Maintain `numbered_ancestor[commit]`: true if ANY parent is numbered or
inherits a numbered ancestor. Maintain it through empty catalogs/deletions; removing
an ID does not reset adoption. The lineage here is the repository catalog, not a
per-path/per-ID first marker. Disconnected roots and unnumbered sibling branches have
independent ancestry until merged.

At each commit enumerate canonical definitions plus active/archive type indexes from
its tree, even for ignored files. Validate identity/location/heading/index completeness,
unique IDs and indexed definitions. No model files means pre-model only if numbering
has never been inherited; post-adoption complete model disappearance is corruption.
A valid empty numbered model retains at least one empty type index. A malformed or
partial index/definition set is not prehistory.

Inspect revision metadata outside fenced examples. A revision-like line starts with
`Revision` (case-insensitive, optional indentation) followed by colon, whitespace or
end-of-line; canonical numbered syntax is still exactly the R19/D23 slot/grammar.
Count invalid/duplicate/misplaced attempts as malformed numbering, not absence.
Implementation (S2): revision-like means `Revision` followed by optional spaces and a
colon (the S1 current-catalog rule), because the whitespace/end-of-line variant
rejects ordinary wrapped prose such as current R6 lines beginning "revision;".
Then classify:

1. Any malformed marker attempt: error naming commit/ID/path, even with no numbered
   ancestor. Do not wait for a later valid marker to discover initial malformed adoption.
2. Some but not all definitions numbered: partial-adoption error, independent of ancestry.
3. Nonempty catalog, all definitions correctly numbered: numbered catalog; validate
   current relationship grammar (including missing-pin diagnostics), endpoints and
   Refines. Set this commit's numbered state true.
4. No markers in nonempty catalog: pre-numbering only if no numbered ancestor;
   otherwise corrupt numbered history. Validate catalog metadata, but do not run old
   unnumbered relationship prose through today's pinned grammar or assign numbers.
5. Empty complete catalog: inherit numbered state; otherwise remain pre-numbering.

Only numbered commits contribute occurrences/allocations. History's pre-numbering
commit list contains relevant commits where the requested ID is present without a
marker; a pre-model commit contributes no invented ID. A present logical ID with only
unnumbered history has empty numbered history; numbered resolve is unavailable.

## Branch/merge consequences

- Adoption on one branch does not contaminate a continuing unnumbered sibling:
  the sibling has no numbered ancestor until merged. Its structurally valid unnumbered
  states remain pre-numbering even with later timestamps.
- A merge with ANY numbered ancestry must contain a complete numbered catalog.
  A merge retaining an unnumbered sibling definition is partial adoption/corruption,
  not a new migration opportunity. A fully numbered merge is valid structurally;
  known material conflicts still block affected operations.
- Independent complete adoption roots are allowed. Their merge must satisfy the
  same rule. Same ID/N with differing bytes is not automatically a semantic conflict.
- Moving/archiving a definition does not establish another adoption root: historical
  indexes supply its identity/path and catalog ancestry carries the boundary.
- Rebase/cherry-pick/merge of unchanged numbered meaning retains numbers. Squashing
  retains only reachable occurrences; a retained ref preserves an intermediate exact
  state, while dropping its sole retention makes it unavailable.

No algorithm can detect an entirely erased marker in a disconnected fully unnumbered
root without retained evidence; document this limit, not a guessed migration boundary.
No hard-coded adoption SHA or historical renumbering. Named DAG fixtures and expected
outcomes are in [verification](verification.md).
