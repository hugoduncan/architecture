# Navigation and index maintenance

Operations take this Git worktree root and explicit change inputs. Return a JSON
changed-file list and explicit errors. Apply the
[authorization policy boundary](../systura-decisions-protocol.md#authorization-policy)
to confirmation and Git publication. Maintenance does not choose replacement targets,
judge materiality, or reconcile relationship pins. If exposed as commands, exit 0
for a valid result and 2 for validation or operational errors. A preview, when
provided, must not modify files.

Derive repeated metadata and unchanged logical references from the authored change;
do not require manual per-reference bookkeeping or exhaustive unrelated-definition
reads to discover review needs. Reject unsupported affected syntax instead of guessing.

## Operations

- **change(ID, title?, path?):** supply at least one new value; produce definition,
  navigation, and index changes for that logical proposition.
- **retire(ID)** and **restore(ID):** move the definition and index entry between
  active and archived locations, preserving identity and relationship targets.
- **reindex:** derive indexes from definitions and repair supported navigation using
  the prior index locations.

## Authoritative input and scope

Definitions remain authoritative. Title comes from `# ID Title`; model, type, and
active/retired state come from canonical location. IDs are never inferred from prose
or reassigned. Index output retains the four-column headerless TSV schema and sorts
rows by ID. Existing empty indexes are preserved. Relationship output is regenerated
from validated typed assertions, not independently edited.

- `change` accepts title and/or path. Paths must retain ID/model/type and lifecycle;
  use `retire`/`restore` for lifecycle changes. No exact title-to-slug conversion is
  required, so changing a title need not rename the file.
- `retire`/`restore` move the definition and index row while preserving logical targets.
  Each transition advances that proposition's revision under the version allocation
  rules. Replacement choices and conflicting applicability still need explicit review.
- `reindex` derives metadata from definitions, repairs links using old index locations,
  and adds new definitions. It refuses missing formerly indexed IDs and model/type
  reassignment. Do not discard the old index before repairing a manual move.

Operations repair supported incoming navigation links, including from archived sources,
and rebase outgoing links in moved definitions. Update canonical `ID — Title` and
`ID@N — Title` navigation labels while preserving logical IDs and pinned numbers.
Other labels and standalone revision/exact-state citations are preserved. Never fill
missing pins, advance stale pins, or rewrite optional review evidence. Reindex never
allocates revisions. Non-material title/path repairs may retain source revisions after
review; material meaning changes require revision/replacement. Lifecycle operations
advance only the transitioned proposition automatically, not sources of repaired links.
Inspect direct incoming pins and review outgoing relationships under
[local review](relation-aware-reviews.md).

## Markdown boundary

Automatic navigation covers plain relative inline links `[label](path)` and
`[label](path#fragment)` in tracked and non-ignored repository Markdown files. Canonical
Systura definitions are included even if ignored, to avoid silently dropping IDs.
External URLs, literal fenced/inline-code examples, and standalone revision citations
are preserved. Destination fragments are retained, not semantically validated.

Reference-style links (including definitions in block quotes and lists), HTML,
image links, nested labels, destinations with spaces,
parentheses, percent encoding, or optional Markdown titles are not generally supported.
Unsupported local query/encoded destinations and affected unsupported path spellings
cause rejection; moved definitions with unsupported
navigation also require manual repair. Destination checks apply to navigation
syntax, not ordinary prose punctuation, Markdown escapes, or link labels. This is a bounded transformer, not a complete
Markdown parser. Ignored non-definition documents and external repositories are outside
the scan; inspect proposed changes and search for other consumers before a move.

## Apply results and implementation boundary

Validate proposed indexes and relationship endpoints before recording a completed
change. Existing paths cannot be overwritten by a move; unsafe symlink destinations
are rejected. Unrelated working changes are not staged or discarded. Report failed
or incomplete maintenance explicitly, not as successful repair.

The protocol does not prescribe lock files, serialization, input-capture races,
atomic replacement, transaction journals, or recovery commands. Each implementation
specifies its coordination and interrupted-operation behavior. A partially applied
catalog is not a valid completed result merely because the implementation stopped.

After applying, inspect the resulting changes and validate structure and revisions.
Commit under the adopting policy. Commit retirement and restoration separately when
both lifecycle states must remain inspectable. Review judgments and pin reconciliation
are explicit operations, not automatically generated consequences of maintenance.
