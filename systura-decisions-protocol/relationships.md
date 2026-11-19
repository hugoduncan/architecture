# Proposition relationships

## Authoring

Definitions are authoritative. Use at most one `## Relationships` section, containing
blank lines and one assertion per line. It ends at the next level-one or level-two
heading. Keep explanatory prose outside it. Fenced examples do not declare edges.

Pin Depends on and Addresses targets to the material revision last reconciled:

```markdown
- Addresses: [R-example@2 — Example requirement](../requirements/R-example-example-requirement.md)
- Depends on: [D-example@1 — Example decision](../decisions/D-example-example-decision.md)
```

Use logical targets without pins for the other kinds:

```markdown
- Related to: [R-example — Example requirement](../requirements/R-example-example-requirement.md)
```

Examples assume indexed records in the same hypothetical model; substitute actual
IDs, titles, revisions, and paths. A pin uses `<ID>@<N>`, split at the final `@`;
N is positive decimal without leading zeroes. Use a literal em dash before the
current indexed title. The ordinary relative Markdown path navigates to the current
active/archived definition of the logical ID, not necessarily the pinned historical
state. Require matching indexed ID, title, and path; no spaces, parentheses, query
strings, or fragments in paths. Paths must not escape the repository.

| Label | Index value | Target basis | Meaning |
|---|---|---|---|
| Addresses | addresses | Pinned | Decision's intended contribution to a requirement, not satisfaction |
| Depends on | depends-on | Pinned | Source validity/applicability depends on target |
| Affects | affects | Unpinned | Implications for a quality, not necessarily improvement |
| Replaces | replaces | Unpinned | Supersedes target; does not itself retire it or redirect references |
| Related to | related-to | Unpinned | Connection without stronger semantics |
| Refines | refines | Unpinned | More specific child requirement contributes to broader parent requirement |

The containing definition is the source. Addresses requires a decision source and
requirement target; Affects requires a quality target. Refines requires requirement
source and target. Other kinds permit any types.
Record each source/relation/logical-target triple once: two pins for the same triple
are duplicates, not different edges. Distinct kinds are separate. Do not author
inverse backlinks or infer inverse/transitive assertions.

A missing pin on a reviewable link is incomplete/unassessed, never implicitly current.
Represent that incomplete link with the unpinned `ID — Title` form; do not invent a
number or use `@Unknown`. Malformed pins and pins on unreviewable kinds are errors.
A known old revision is a valid basis needing review, not an invalid logical link.
Follow [local review](relation-aware-reviews.md) and [freshness reporting](review-reporting.md).
Matching pins establish neither approval nor completion of source review.

## Requirement refinement

Author `Refines: [PARENT-ID — Parent title](relative-path.md)` from child to parent.
The child must state a more concrete obligation contributing to the parent; explain
that contribution in its rationale or a refinement map. Reject self-links and cycles
in the Refines subgraph, including archived records and cross-model links. Multiple
parents are permitted; each asserted contribution needs justification.

Refines is unpinned and has no automatic freshness stream. It asserts neither complete
parent coverage nor individual/joint satisfaction, AND/OR grouping, inheritance, or
approval. Do not infer or store transitive/inverse assertions. Review adequacy when
meanings change; a separate Depends on assertion is needed for validity dependence.

## Derived index

Generate `systura/decisions/relationships-index.tsv`: no header, three literal-tab-separated
fields `source-id`, `relation`, `target-id`, sorted lexicographically. Store logical
IDs without pins. Include active and archived sources/targets; an empty graph has
no rows. Resolve endpoint metadata/lifecycle through proposition indexes. Never
independently edit the edge index or infer governance support from an archived edge.

The index supports logical incoming/outgoing discovery, not freshness calculation.
Read authoritative definitions for pins. A cache may accelerate lookup but cannot
supply missing authority or silently fill/advance pins.

## Build and structural check

Read all active/archived indexes and definitions. Validate catalog identity/location
under the [record rules](../systura-decisions-protocol.md), heading/revision metadata under
[fields](definition-fields.md), relationship syntax, logical endpoints, paths, titles,
types, and duplicate triples. Reject malformed indexes, duplicate/unindexed definitions,
missing targets, invalid paths, unsupported labels, or malformed sections/pins.
Type-specific substantive field content and materiality need separate review.

An otherwise valid unpinned reviewable link may be indexed but must be returned as
an explicit incomplete/unassessed diagnostic. Do not treat successful structural
validation as pin completeness or freshness. Structural validation does not establish
historical availability of pins; [reporting](review-reporting.md) checks that separately.

**build** validates and generates before replacing the index. Failure leaves prior
output unchanged. **check** computes the same output without writes and fails for
an absent or stale index. Neither operation sets pins, chooses materiality, or reviews
relationships. For discovery filter rows by source or target ID, then read selected
definitions. Regenerate/check after definition/index changes; assume no automatic hook.
