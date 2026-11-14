# Proposition versions and historical references

## Revision or replacement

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
replacement. Meaning-preserving corrections to decisions or qualities may retain IDs.
Do not repurpose IDs for unrelated subjects.

## Prerequisites

Use an initialized Git worktree with HEAD and complete relevant history. Require
UTF-8 regular-file definitions/indexes and a stable worktree for writes. Reject
shallow/grafted history; ignore replacement objects. Do not discard cited states.

## State and version calculation

At each commit, read all existing active and archived type indexes and definitions.
Validate the catalog: unique IDs, required row fields, canonical locations,
matching headings, regular files, and no unindexed definitions in canonical locations.
Validate authored relationships against that catalog.

A proposition state contains definition content and indexed ID, entity, title,
type, path, and active/retired status. Evidence attachment content is excluded.
For a proposition present at a selected commit, walk backwards through first
parents while its state is identical. Its version is the earliest commit in that
unchanged run: the commit whose first parent has a different or absent state, or
the root commit. A merge differing from its first parent creates a version.
Unrelated and review-only commits do not revise propositions.

Current versions use HEAD. Compare staged and working catalogs separately with
HEAD. Mark an ID pending if either state differs, including additions, deletions,
metadata, path, or lifecycle changes. A new uncommitted proposition has no committed
reference. Reject malformed catalogs, unmerged index entries, or missing definitions
rather than reporting them as clean states. Review operations cannot assess pending
endpoints. Ignore replacement objects; reject shallow, grafted, unavailable, or
inconsistent history.

## Compact references and resolution

Use `<ID>@<commit-prefix>`, split at the final `@`. The suffix is a hexadecimal
prefix unique among Git objects; full SHAs are permitted. Require exactly one
matching object whose type is commit, not a tag peeled to a commit. Reject branch
names, revision expressions, missing objects, and ambiguity. References are repository-
local; identify the adopting repository when citing them elsewhere.

For the resolved commit:

1. Require reachability from retained Git refs or HEAD.
2. Read all existing `systura/<type>-index.tsv` and
   `systura/archived/<type>-index.tsv` files there for all three types.
3. Validate that historical catalog and its relationships. Require exactly one
   indexed occurrence of the requested ID.
4. Retrieve the definition from the historical row's path and verify its heading,
   entity, type, and lifecycle. Never substitute current paths or rename guesses.
5. Calculate its version at that commit. Require that version commit to equal the
   resolved commit; a later unrelated commit is not a proposition version citation.
6. Return the full commit, compact reference, identity, metadata, lifecycle, and
   historical content when requested.

No fixed abbreviation length remains unique forever. Lengthen an ambiguous reference
only using verified original-commit evidence; otherwise report unresolved identity.
Full stored identities verify resolution but must not silently override ambiguity.
Preserve cited states in reachable history. Do not rewrite history to discard them.

## Record a change

1. Locate the ID through active/archived indexes; inspect its definition and version.
   Classify the change using the table.
2. Edit the definition and update changed index metadata. For replacement, allocate
   an unused ID, archive the predecessor and its entry, and declare Replaces.
3. Apply [lifecycle rules](lifecycle.md) and repair navigation while preserving intended targets. Redirect replacements only
   after explicit review. Commit retirement and restoration as separate transitions.
4. Generate and validate the [relationship index](relationships.md). Review required
   fields and meaning separately; structural validity does not establish currency.
5. Stage and commit the coherent definitions, indexes, and navigation repairs with
   repository authorization. Without authorization, leave the change explicitly pending.
   Record every distinct state intended for review; committing only a final state
   does not preserve intermediate Unknown resolutions.
6. Calculate versions from the committed catalog and first-parent history. Do not
   use path last-touch alone or embed a commit's own SHA in the definition being committed.
7. Inspect incoming Depends on and Addresses relationships. Record explicit reviews
   against committed current endpoints using the [review operations](revision-tooling.md).

## Review effects and limits

Review Depends on sources and downstream paths, including removed or retargeted
edges. Review Addresses directly under the [reconsideration rule](evolution-requirements/decision-reconsideration.md).
Check active/retired status before claiming support. Missing assessment is unassessed;
changed endpoints require review; adverse outcomes are not current support.

Store reviews outside the definitions and Relationships sections they assess.
Reassessing unchanged content does not revise it, clear other reviews, redirect
references, or prove downstream validity. Retain earlier bases and outcomes.

[Maintenance](navigation-maintenance.md) performs bounded navigation repairs.
[Attachment-only changes](attachments.md) do not revise propositions. Automatic
normative-support tracking is unspecified; review supporting-specification changes
explicitly. Structural checks do not establish semantic truth or review currency.
