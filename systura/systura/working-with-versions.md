# Proposition versions and historical references

A logical proposition ID names a continuing requirement, decision, or quality.
A version identifies one retained state, not merely the logical ID.

## Choose revision or replacement

| Change | Logical identity | Required action |
|---|---|---|
| Any continuing requirement-definition content change, including wording, rationale, relationships, or satisfaction criteria | Retain ID | Record new version |
| Resolve any Unknown in any proposition type or field | Retain ID | Record new version |
| Material change to an established decision choice, scope, or applicability | New ID | Retire predecessor; record Replaces |
| Material change to a quality characteristic or assessment meaning | New ID | Retire predecessor; record Replaces |
| Introduce a different requirement as a replacement | New ID | Retire predecessor; record Replaces |
| Retire or restore the same proposition | Retain ID | Record distinct lifecycle version |
| Unchanged read or separately recorded reassessment | Retain ID | No definition version change |

Unknown resolution combined with a material decision/quality change still requires
replacement. Do not repurpose IDs for unrelated subjects. Meaning-preserving
corrections to decisions or qualities may retain logical IDs.

## Version identity

Author references as `<ID>@<commit-prefix>`, splitting at the final `@`. The suffix
is a hexadecimal full SHA or an abbreviation unique among repository Git objects,
identifying a commit object itself. No fixed seven-character length is required.
Resolve internally to a full SHA; reject missing, ambiguous, or non-commit objects.
Do not accept branch/tag names or revision expressions instead of SHA prefixes.
References are repository-local; specify the repository when outside that context.

Derive the historical path from the proposition indexes at the resolved commit.
Do not require authored paths or titles. The commit must contain that definition
change; unrelated commits do not revise unchanged propositions. No TSV column,
mandatory version field, or sequential counter is introduced. Never write a commit's
own SHA into the file being committed.

An abbreviation may become ambiguous as the repository grows. Lengthen it only using
verified evidence of the original commit; otherwise report unresolved identity.
Full SHAs remain permitted. Cached paths are conveniences, never authoritative.

Preserve cited states in reachable Git history. Uncommitted edits are pending
versions, not durable assessment bases. Record each distinct state intended for
review before relying on it; a commit of only the final state cannot preserve an
intermediate Unknown resolution. History rewrites must not destroy cited states.

## Record a change

1. Locate the ID in the active or archived indexes. Inspect its current definition
   and prior version. Classify the change using the table; do not equate new version
   with new logical ID.
2. Edit the authoritative Markdown. Update its index entry only where metadata or
   location changed. For replacement, allocate an unused repository-wide ID, archive
   the predecessor and its index entry, and author Replaces in the new definition.
3. Repair ordinary navigation links when paths/titles change. Preserve historical
   citations unchanged. Review each reference before redirecting it to a replacement.
   Commit retirement and restoration separately even when restored text is identical.
4. Run `python3 scripts/systura_relationships.py build`, then `check`. Review required
   fields and meaning separately: this checker does not validate versions or currency.
5. Inspect and stage the intended definitions, indexes, link repairs, and generated
   output. Commit that coherent state. Respect repository commit authorization;
   without authorization, leave the change explicitly pending rather than claiming
   a recorded version.
6. Capture the version after committing. From the repository root, substituting the
   actual path and ID:

```sh
path='systura/example/requirements/R-example.md'
sha=$(git log -1 --format=%H -- "$path")
git cat-file -e "${sha}^{commit}"
git show "${sha}:${path}"
prefix=$(git rev-parse --short "$sha")
printf '%s@%s\n' 'R-example' "$prefix"
```

Verify the first-line identity and inspect `git show --format=fuller --name-status
"$sha"`. Last-touch lookup is not semantic approval; inspect parents for unusual
merge histories. Uncommitted differences remain pending.

## Retrieve historical versions

For a retained reference:

1. Parse the logical ID and hexadecimal suffix. Require exactly one matching Git
   object and verify its type is commit. Resolve its full SHA. Never guess from
   an ambiguous prefix, peel a tag, or substitute HEAD.
2. Read all existing `systura/<type>-index.tsv` and
   `systura/archived/<type>-index.tsv` files **at that commit**, for requirements,
   decisions, and qualities. Require exactly one ID-field match across them.
3. Derive the path from that row and retrieve it with
   `git show "${resolved_sha}:${derived_path}"`. Verify the definition's first-line
   ID/title and indexed type/entity/archive location. Missing or inconsistent data
   is an error, not permission to fall back to today's indexes or rename heuristics.

Retirement, restoration, and renaming do not require path edits to version references.
Retired files remain editable records; Git supplies exact historical states.

## Review affected dependencies

After regeneration, query incoming edges, substituting the changed ID:

```sh
awk -F '\t' '$3 == "R-example"' systura/relationships-index.tsv
```

Review Depends on sources and downstream paths, including old edges removed or
retargeted. Addresses triggers separate [reconsideration](decisions/D16-provide-relation-aware-review-tooling.md), not validity dependence.
Check endpoint active/retired status before claiming current support.

An assessment must identify the dependency, both endpoint versions, and an explicit
outcome. Keep that record outside the Relationships assertion section and outside
the definitions it assesses, avoiding review-only version churn. Storage is
provided by immutable JSON events through the [assessment commands](revision-tooling.md);
do not invent an implicit assessment. Missing evidence is unassessed. Changed bases need review;
invalid outcomes are not current support. An old assessment stays historical.

Reassess against committed states; retain previous bases and outcomes. Reviewing
an unchanged source against a new target does not itself revise the source, clear
other reviews, redirect targets, or prove the downstream chain valid. Expose affected
paths without declaring every dependent false. New evidence may require review
without itself choosing a replacement.

## Implementation boundary

Document authority and this Git procedure are adopted. Use the
[revision and assessment commands](revision-tooling.md) for compact resolution,
current-version lookup, pending-state checks, durable evidence, and currency reports.
The experimental ledger is not adopted. [Maintenance commands](navigation-maintenance.md)
automate bounded navigation/index repairs. Attachment-only changes are excluded; see [attachment rules](attachments.md).
Normative-support tracking and semantic validation remain separate work. Structural
relationship checks alone do not validate assessment currency.
