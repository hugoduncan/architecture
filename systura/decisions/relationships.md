# Proposition relationships

## Selected design and implementation boundary

[D24](systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md) replaces
D4's unversioned link grammar; [D22](systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
selects local review with materiality-controlled propagation. The protocol now
specifies these rules. Stored definitions have committed revision-1 baselines; 90
reviewed edges now carry pins, while 22 unresolved/adverse edges remain unassessed.
See [baseline adoption](baseline-adoption/INDEX.md). Task 012 tooling
reads and validates numbered markers, pins and Refines (acceptance pending); SHA
commands and assessment events are retired without a compatibility layer. Pin
publication is recorded separately from the baseline.

## Authoring

Definitions are authoritative. Use one `## Relationships` section with blank lines
and one typed assertion per line; it ends at the next level-one or level-two heading.
Keep explanations outside it. Code-fenced examples do not declare relationships.
For Depends on and Addresses, pin the target material revision:

```markdown
- Addresses: [R6@2 — Detect Outdated Information](../requirements/R6-detect-outdated-information.md)
```

For Affects, Replaces, Related to, and Refines, retain unpinned logical targets:

```markdown
- Related to: [R6 — Detect Outdated Information](../requirements/R6-detect-outdated-information.md)
```

Use a literal em dash and matching current indexed title. Paths are plain relative
paths to the current active/archived definition, without spaces, parentheses, query
strings, or fragments. The title/path navigate by logical ID, not to a historical
snapshot. The pin identifies its historical material basis; a newer current target
is a review need, not an invalid logical link. Parse pins at the final `@`; the
number is positive decimal without leading zeroes. Missing reviewable pins are
unassessed/incomplete, not implicitly current. Malformed pins, unknown IDs, unavailable
revisions, or materially conflicting identities cannot yield verified freshness.

| Label | Index value | Meaning |
|---|---|---|
| Addresses | addresses | Intended contribution to a requirement; target-pinned, not satisfaction |
| Depends on | depends-on | Validity/applicability depends on target; target-pinned |
| Affects | affects | Implications for a quality; not necessarily improvement |
| Replaces | replaces | Supersedes target; does not itself retire it or redirect links |
| Related to | related-to | Connection without stronger semantics |
| Refines | refines | More specific child requirement contributes to broader parent; unpinned |

The containing definition is the source. Record one assertion per source/relation/
logical-target triple; different pins do not create distinct edges. Distinct relation
types remain separate. Do not author inverse backlinks or infer undeclared edges.
Addresses requires no Depends on assertion and is not a validity dependency.

## Requirement refinement

[D31](systura-decisions-protocol/decisions/D31-express-requirement-refinement-explicitly.md) adds Refines
from child requirement to parent requirement, using an unpinned logical target.
Both endpoints must be requirements. Reject self-links and cycles in the refinement
subgraph, including archived and cross-model records. Multiple parents are allowed
with explicit contribution rationale. The link does not imply complete coverage,
individual/joint satisfaction, AND/OR grouping, inheritance, or approval. Do not infer
inverse/transitive assertions. Review adequacy when meaning changes; Refines does
not create a validity dependency or automatic freshness stream. Task 012 tooling
validates Refines endpoints and acyclicity (acceptance pending).

## Local review and propagation

Compare the pinned target revision with its current marker. A mismatch requires
local source review. An affirmative reconciliation updates the pin; the reviewer
retains the source revision if its meaning is unchanged. A material source change
advances its revision or requires replacement under D21, making incoming links need
review in turn. Basis-only edits do not automatically cascade. Do not update a pin
for unresolved/adverse judgments; retain the outstanding basis and explanatory prose.

Review outgoing relationships when the source changes, even if target pins match.
New adverse evidence can also require judgment without a version mismatch. Freshness
is not proof of source review, approval, validity, satisfaction, or governance.
Possible downstream paths aid investigation, not transitive staleness inference.
Include retired endpoints; retired-source governance blocking remains unresolved.

No separate assessment ledger is required for detecting stale pins. Git retains exact
basis updates, including multiple exact documents within one material revision.
For exact historical content, expose retained occurrences or request commit provenance;
`ID@N` alone is not a unique snapshot. Preserve existing legacy assessment bytes and
meanings. The protocol specifies reviewed pin publication and freshness reporting;
no legacy interpretation fallback or general migration path is required. Existing
events are historical evidence, not required inputs for pin freshness.

Navigation maintenance preserves pins and logical targets when repairing titles/paths.
Reindexing must not fill absent pins or advance stale ones. A logical-edge index alone
does not contain enough information for freshness: read definitions or a specified
derived pin view. No new mandatory TSV schema is adopted here.

## Existing logical-edge index

`systura/decisions/relationships-index.tsv` is generated, never independently edited.
It contains three literal-tab-separated columns, no header:

```text
source-id\trelation\ttarget-id
```

Rows are sorted lexicographically by the three columns. An empty edge set produces
an empty file. Resolve endpoint titles, paths, models, and status through the
proposition indexes rather than duplicating them here.

Include edges from active and archived definitions. An edge from an archived
source is a historical assertion, not current governing support. Consumers must
consult the active/archived proposition indexes before making status-sensitive
claims. Retirement/restoration requires updating Markdown links and proposition
index paths, then regenerating this index. Edges keep their original IDs.

An active source depending on a retired target requires applicability review;
it is not automatically retired, invalid, or redirected to a replacement. Check
both endpoints before using an assertion as current support. Structural validation
does not establish that the governing propositions are mutually consistent.

Renaming or moving a target requires updating incoming navigation links, including
those in archived definitions; exact-version citations derive paths from history. Stable IDs preserve identity but do not eliminate this
maintenance cost. Archives are not frozen snapshots; Git retains earlier text.

## Commands

`scripts/systura.py decisions relationships check|build` validates the numbered/pinned grammar,
including Refines, and checks or previews the derived TSV; `scripts/systura.py decisions review`
provides current/resolve/history/status/find/node/graph/validate and explicit
authoring. See [usage](systura-decisions-protocol/revision-tooling.md). Structural validation never
establishes semantic refinement, approval, or review completion.

For discovery, filter the logical-edge TSV by source/target ID, then retrieve selected
definitions through proposition indexes. Generation must read authoritative definitions;
no automatic regeneration hook is assumed. Context savings remain unmeasured.
