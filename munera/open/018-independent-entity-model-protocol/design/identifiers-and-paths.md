# Selected identifiers and paths

EM-D16 selects ASCII token grammars matched against the entire value:

| Element | Grammar |
| --- | --- |
| Model ID | `[A-Z][A-Z0-9]*` |
| Entity local ID, kind-label key, decomposition key, model directory name | `[a-z][a-z0-9]*(?:-[a-z0-9]+)*` |

Full entity IDs are `<model-id>-<local-id>`. Split at the first hyphen; model IDs
cannot contain hyphens. Tokens exclude whitespace, underscores, consecutive/trailing
hyphens, other punctuation, and @. Compare exactly and case-sensitively; do not
silently lowercase or normalize invalid tokens.

Existing model/entity uniqueness and no-reassignment rules remain. Display-name
changes do not change IDs; directory names remain navigation. Vocabulary uniqueness
is per category/model, with same spelling across categories allowed.

## Paths

Follow EM-D11's fixed layout and filenames. Model directories use the lowercase
grammar above; archived is reserved and cannot name a model directory. Active models
sit directly below systura/entities/; retired models below systura/entities/archived/.
Entity filenames are the exact full entity ID plus .md, directly in entities/.
No extra nested model or entity directories.

Catalog paths are repository-root-relative, use / separators, and match stored
case/spelling exactly. Reject absolute paths, backslashes, empty components, dot or
dot-dot components, query strings, and fragments. Reject symlinks in any managed
path component, including parent directories. Reject rather than normalize invalid
paths. Historical checks use the selected commit's state, not current locations.

These rules do not restrict prose or display names to ASCII. Names still meet TSV
single-field constraints. Source locators are descriptive references, not catalog
paths or instructions to access files. External repository identification is separate.
No parser/store is implemented. See [identifier/path cases](../model-boundary-examples/identifiers-and-paths.md).
