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

Use Git-retained states. A version reference contains logical ID, full commit SHA,
and repository-relative definition path **at that commit**. The commit must contain
that definition change; unrelated commits do not revise unchanged propositions.
No new TSV column, mandatory version field, or sequential counter is introduced.
Do not write a commit's own SHA into the file being committed.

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
```

Confirm the first line identifies the expected ID and title, and inspect the change
with `git show --format=fuller --name-status "$sha"`. The command locates a candidate
last-touch commit, not semantic approval. For merged or unusual histories, inspect
the parents and changes; do not choose an unrelated repository HEAD as the version.
If the working definition differs from the committed state, it remains pending.

## Retrieve historical versions

For a retained reference, use its recorded SHA and historical path, not today's path:

```sh
git show "${recorded_sha}:${historical_path}"
```

Verify the referenced ID in the retrieved definition. For discovery across moves,
use `git log --follow --format=fuller -- "$path"` and inspect historical index/path
changes. Current indexes locate current active/retired definitions, not old versions.
Retired files remain editable records; Git supplies exact historical states.

## Review affected dependencies

After regeneration, query incoming edges, substituting the changed ID:

```sh
awk -F '\t' '$3 == "R-example"' systura/relationships-index.tsv
```

Review Depends on sources and their downstream dependency paths; inspect the old
committed graph when dependencies were removed or retargeted. Other relation types
may need human review but do not automatically assert validity dependencies.
Check source and target active/retired status before claiming current support.

An assessment must identify the dependency, both endpoint versions, and an explicit
outcome. Keep that record outside the Relationships assertion section and outside
the definitions it assesses, avoiding review-only version churn. Storage is not yet
standardized; record the evidence location with the review, do not invent an
implicit assessment. Missing evidence is unassessed. Changed bases need review;
invalid outcomes are not current support. An old assessment stays historical.

Reassess against committed states; retain previous bases and outcomes. Reviewing
an unchanged source against a new target does not itself revise the source, clear
other reviews, redirect targets, or prove the downstream chain valid. Expose affected
paths without declaring every dependent false. New evidence may require review
without itself choosing a replacement.

## Implementation boundary

Document authority and this Git procedure are adopted. The experimental ledger,
sequential revisions, and checkpoints are not. Automatic review detection, assessment
storage, and mechanical link maintenance remain gaps. Structural checks neither
enforce commits nor validate version citations. Git history alone does not establish
full satisfaction of the currency and maintenance requirements.
