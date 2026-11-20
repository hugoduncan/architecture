# Identifiers, paths, and references

Match ASCII token grammars against the entire value:

| Element | Grammar |
| --- | --- |
| Model ID | `[A-Z][A-Z0-9]*` |
| Entity local ID, kind-label key, decomposition key, model directory | `[a-z][a-z0-9]*(?:-[a-z0-9]+)*` |

Full entity IDs are `<model-id>-<local-id>`; split at the first hyphen. Model IDs
cannot contain hyphens. Tokens exclude whitespace, underscores, consecutive/trailing
hyphens, other punctuation, and @. Compare exactly, case-sensitively; do not silently
lowercase or normalize invalid input. Preserve [identity/no-reassignment](model-boundary.md).
Vocabulary uniqueness is per category/model; directory names remain navigation.

## Managed paths

Use the [fixed layout](storage-and-indexes.md). Reserve archived as a model directory
name. No extra nested model/entity directories. Entity filenames match full IDs plus
.md exactly. Model headers and vocabulary use model.md and vocabulary.md; catalog
filenames are fixed by the layout.

Catalog paths are repository-root-relative with / separators and exact stored
case/spelling. Reject absolute paths, backslashes, empty components, dot or dot-dot
components, query strings, and fragments. Reject symlinks including parent components.
Reject rather than normalize invalid paths. Historical checks use the selected state,
not today's locations. These rules do not claim universal filesystem portability.

Prose/names can contain Unicode; names still meet TSV single-field rules. Source
locators are descriptive, not managed catalog paths or instructions to access files.

## References

| Form | Example | Meaning |
| --- | --- | --- |
| Logical model | SYSFCA | Continuing model, not revision |
| Logical entity | SYSFCA-publication | Continuing entity within model |
| Model revision | SYSFCA@3 | Material model revision, potentially several occurrences |
| Entity at revision | SYSFCA-publication@3 | Entity within model revision 3, not independent entity revision |

Parse revisions at the final @. Use positive decimal integers without leading zeroes.
The entity prefix supplies its owning model. Exact citations add a separate full
retained reachable Git commit ID; a commit does not replace the model revision.
Require matching model/revision and entity when specified. Revision-only lookup
returns occurrences rather than guessing one. See [retrieval](retrieval-and-discovery.md).

Authored model-local links use bare full entity IDs without revision/commit. Resolve
within that model occurrence, not against latest content. Neither syntax grants
cross-model links or introduces target pins/freshness rules.

## External repository context

References are repository-local. External citations separately identify the intended
repository unambiguously for their consumer, alongside reference and exact commit
when needed. Packaging belongs to the consuming document/interface, not prescribed
fields or serialization. No registry, UUID, new compact syntax, mandatory repository
field in models, canonical hosting/transport, or network discovery is required.

A URL, checkout path, or explicitly bound name can supply context, not proof of trust,
identity, or semantic equivalence. Unexplained origin is insufficient externally.
Repository moves preserve IDs; locator changes must not silently select an unrelated
repository. Clones can supply content, but matching model IDs alone do not establish
the intended repository/model.

Establish context, then apply reference matching/retrieval there. Fail on ambiguity,
unavailability, or mismatch. Never search unrelated repositories and substitute a
matching ID. Context resolution does not authorize network access, cloning, or arbitrary
filesystem access; caller/implementation policy governs access. External locators are
not managed catalog paths. Concrete embedding in other protocols remains separate.
