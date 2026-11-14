# Proposition relationships

## Authoring

Definitions are the source of truth. An optional `## Relationships` section
contains blank lines and one assertion per line, using this exact form:

```markdown
## Relationships

- Addresses: [R2 — Sip Decision and Requirement Details](../requirements/R2-sip-proposition-details.md)
```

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
not validity dependence or satisfaction. The [relation-aware review design](systura/decisions/D16-provide-relation-aware-review-tooling.md)
keeps the two review kinds separate. Current commands implement both; an Addresses
declaration is not a completed review. The check command remains dependency-only.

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
Separate revision/assessment tooling records immutable review events and checks
currency from Git versions. Passing this structural relationship checker alone does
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
those in archived definitions; exact-version citations derive paths from history. Stable IDs preserve identity but do not eliminate this
maintenance cost. Archives are not frozen snapshots; Git retains earlier text.

## Commands

From the repository root, using Python 3.10 or later (standard library only):

```sh
python3 scripts/systura_relationships.py build
python3 scripts/systura_relationships.py check
python3 -m unittest discover -s tests -p 'test_systura_relationships.py'
```

Both commands validate proposition indexes, definition identity/location, target
IDs/titles/paths, supported relation labels and endpoint types, and duplicate
edges. `build` replaces the derived file only after validation. `check` makes no
changes and fails if the file is absent or differs from generated output.
`--root PATH` selects a repository root without changing working directory.
This is not a full proposition-field or arbitrary-prose-link validator.

Discover outgoing and incoming assertions without reading definitions:

```sh
awk -F '\t' '$1 == "D2"' systura/relationships-index.tsv
awk -F '\t' '$3 == "R2"' systura/relationships-index.tsv
```

Generation reads definitions; discovery reads the resulting index. Context savings
are expected, not a measured claim. There is no automatic regeneration hook:
run `build`, then `check`, after changing definitions or indexes.
