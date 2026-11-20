# EM-D16 Restrict Identifiers and Managed Paths

Revision: 1

## Subject

Identifier, vocabulary-key, and managed storage-path grammar for Systura Entities.

## Alternatives

Use restricted ASCII tokens and exact paths; permit arbitrary Unicode identifiers;
normalize invalid tokens or paths automatically.

## Chosen alternative

Use these ASCII token grammars, matched against the entire value:

| Element | Grammar |
| --- | --- |
| Model ID (already selected) | `[A-Z][A-Z0-9]*` |
| Entity local ID | `[a-z][a-z0-9]*(?:-[a-z0-9]+)*` |
| Kind-label key | Same as entity local ID |
| Decomposition key | Same as entity local ID |
| Model directory name | Same as entity local ID |

A full entity ID is `<model-id>-<local-id>`. Split at the first hyphen to recover
the model prefix: model IDs have no hyphens; local IDs may have them. These grammars
exclude spaces, underscores, consecutive/trailing hyphens, other punctuation, and @.
Do not silently lowercase or normalize invalid identifiers.

Compare IDs and keys exactly, case-sensitively. Preserve existing model/entity
uniqueness and no-reassignment rules. Display-name changes do not change IDs.
Vocabulary keys remain unique within category/model, with shared spelling between
categories permitted. Model directory names remain navigation, not identity.

### Managed paths

Use EM-D11's layout with exact filenames. Active models use:

```text
systura/entities/<model-directory>/model.md
systura/entities/<model-directory>/vocabulary.md
systura/entities/<model-directory>/entities/<full-entity-id>.md
```

Retired models use `systura/entities/archived/<model-directory>/...` with the same
internal layout and selected index filenames. Reserve archived as a model directory
name to avoid collision with the lifecycle container.

Require repository-root-relative catalog paths using forward slashes, with exact
case and spelling matching stored paths. Reject absolute paths, backslashes, empty
components, dot or dot-dot components, query strings, and fragments. Reject symlinks
anywhere in a managed path, including parent directories. Entity filenames exactly
match the declared full ID plus .md. No extra nested model or entity directories.

Reject invalid paths rather than normalize them into another target. Historical
reads apply checks to the selected historical state, not today's filesystem locations.

### Scope

These restrictions apply to IDs, vocabulary keys, and managed storage paths, not
prose or display names. Names may use Unicode but must meet the selected single-field
TSV constraints. Source locators are descriptive references, not managed catalog paths;
do not reinterpret them as files to access. Repository identification in external
citations remains a separate decision.

## Rationale

The user adopted restricted ASCII tokens for unambiguous references, filenames,
and relationship headings while retaining normal Unicode prose and names. Exact
path matching avoids silent target substitution and preserves historical context.

## Consequences

Invalid tokens require explicit correction rather than normalization. The same
lowercase grammar serves local IDs, keys, and directory names without making their
identity scopes interchangeable. Filesystem location and display wording do not
replace logical identity. These rules do not claim universal filesystem portability.

EM-D17 separately selects external repository context with consumer-selected packaging.
Relationship extensions, operation details, standalone publication, and cross-protocol
integration remain open. No parser, store, or new
software component is introduced. Addresses review and requirement satisfaction
remain separate.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
