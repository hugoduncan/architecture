# Proposition relationships

## Authoring

Definitions are the source of truth. An optional `## Relationships` section
contains blank lines and one assertion per line, using this exact form:

```markdown
## Relationships

- Addresses: [R-example — Example requirement](../requirements/R-example-example-requirement.md)
```

The example assumes a decision and requirement in the same hypothetical entity;
substitute an indexed requirement and its actual relative path.

Use a literal em dash between the target ID and its current title. Paths are
relative to the source definition; use plain file paths without spaces,
parentheses, query strings, or fragments. The link must resolve to the indexed
definition of that ID and its title must match. These are logical-target navigation
links, not citations of assessed versions. Do not add commit SHAs to this grammar. Put explanations outside this
section, for example under `## Rationale`. The section ends at the next level-one
or level-two heading. Only one Relationships section is allowed per definition.
Code-fenced examples outside the section do not assert relationships.

| Label | Index value | Meaning |
|---|---|---|
| Addresses | addresses | A decision is intended to help satisfy a requirement; not evidence of satisfaction |
| Affects | affects | A proposition has implications for a quality; not necessarily an improvement |
| Depends on | depends-on | Applicability or validity depends on the target proposition |
| Replaces | replaces | The source supersedes the target; does not itself move or retire either record |
| Related to | related-to | A connection is asserted without a stronger meaning |

All relationships are directed from the containing proposition to the linked
proposition. Do not add inverse assertions merely to supply backlinks. `Related
to` is discoverable from either endpoint without storing a reverse edge. Repeating
the same source/relation/target triple is an error; distinct relations between
the same endpoints are allowed. No inverse or transitive edges are inferred.

Addresses also identifies decisions needing reconsideration when the requirement
changes; no Depends on assertion is needed. Its meaning remains intended contribution,
not validity dependence or satisfaction. The [typed review specification](relation-aware-reviews.md)
keeps the two review kinds separate. An Addresses
declaration is not a completed review. The check operation remains dependency-only.

## Versioned assessment references

A Depends on assertion identifies a dependency, not a successful assessment.
Keep exact-version citations and review outcomes outside the Relationships section.
Identify each assessed endpoint as `<ID>@<commit-prefix>` and record an explicit
outcome. Require a hexadecimal SHA prefix uniquely identifying a commit object;
full SHAs are permitted. Resolve internally, then derive the historical path from
the active/archived proposition indexes at that commit and verify the definition.
Reject ambiguous, missing, non-commit, or inconsistent references; never substitute
today's index or path. Split references at the final `@` if the ID contains one.

When either endpoint changes, retain the old basis and review against the new
versions. Missing assessment is unassessed; changed bases need review; an invalid
outcome is not current support. Ordinary links still follow logical identity.
Do not redirect version references on retirement, restoration, or renaming. If an
abbreviation becomes ambiguous, lengthen it only from verified original-commit
evidence. No fixed prefix length is guaranteed unique forever.
The [review operations](revision-tooling.md) record immutable events and check
currency from Git versions. Passing structural relationship validation alone does
not establish that reviews occurred or that their judgments are sound.

## Derived index

`systura/relationships-index.tsv` is generated, never independently edited.
It contains three literal-tab-separated columns, no header:

```text
source-id\trelation\ttarget-id
```

Rows are sorted lexicographically by the three columns. An empty edge set produces
an empty file. Resolve endpoint titles, paths, entities, and status through the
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
those in archived definitions; exact-version citations derive paths from history. Archives are not frozen snapshots; Git retains earlier text.

## Generation, validation, and discovery

**build** takes an adopting repository root. Read all active and archived type
indexes and definitions; validate their identity and location against the
[record rules](../systura.md) and [definition fields](definition-fields.md).
Parse relationship assertions, validate them, sort triples, and replace the derived
index only after validation succeeds. A failed validation must not replace the index.

Reject malformed index rows, duplicate or unindexed definitions, missing targets,
ID/title/path mismatches, unsupported labels, duplicate triples, and malformed
relationship sections. Addresses must originate from a decision and target a
requirement. Affects must target a quality. The other labels permit any proposition
types. Require relative link paths resolving to the indexed target without escaping
the adopting repository. Do not parse fenced examples as assertions.

**check** performs the same validation and generation in memory without writes.
Fail if the existing relationship index is absent or differs from generated output.
Structural checks cover identity, location, relationship grammar, and endpoint types;
required type-specific field content and semantic correctness require separate review.

For outgoing discovery, select rows whose source ID matches the requested ID;
for incoming discovery, select rows whose target ID matches. Retrieve endpoint
metadata from proposition indexes and read selected definitions as needed. Do not
infer inverse or transitive assertions. Regenerate and check after definition/index
changes; do not assume an automatic regeneration hook.
