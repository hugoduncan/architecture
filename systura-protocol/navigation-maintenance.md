# Navigation and index maintenance

Operations take this Git worktree root and explicit change inputs. Change, retire, restore,
and reindex preview by default: return a JSON changed-file list and unified diffs
without modifying files. Require explicit apply authorization to write; recovery
also requires explicit apply. No operation stages, commits, chooses
replacement targets, judges materiality, or reconciles relationship pins. If exposed as commands, exit 0 for
valid preview/apply and 2 for validation or operational errors.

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
- **recover:** restore from an interrupted apply's retained before/after journal
  under the recovery conditions below. Reject invocation without explicit apply.

## Authoritative input and scope

Definitions remain authoritative. Title comes from `# ID Title`; entity, type, and
active/retired state come from canonical location. IDs are never inferred from prose
or reassigned. Index output retains the four-column headerless TSV schema and sorts
rows by ID. Existing empty indexes are preserved. Relationship output is regenerated
from validated typed assertions, not independently edited.

- `change` accepts title and/or path. Paths must retain ID/entity/type and lifecycle;
  use `retire`/`restore` for lifecycle changes. No exact title-to-slug conversion is
  required, so changing a title need not rename the file.
- `retire`/`restore` move the definition and index row while preserving logical targets.
  Each transition advances that proposition's revision under the version allocation
  rules. Replacement choices and conflicting applicability still need explicit review.
- `reindex` derives metadata from definitions, repairs links using old index locations,
  and adds new definitions. It refuses missing formerly indexed IDs and entity/type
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
the scan; inspect the preview and search for other consumers before applying a move.

## Safe apply and recovery

Use a stable worktree. The apply operation validates its proposed indexes and relationship
endpoints before writing, then verifies the input snapshot still matches. Existing
paths cannot be overwritten by a move; unsafe symlink destinations are rejected.
Unrelated working changes are not staged or discarded.

Apply retains a before/after byte journal at the Git metadata path returned by:

```sh
git rev-parse --git-path systura-maintenance.json
```

Apply and recovery share an exclusive nonblocking OS advisory lock on the
sibling `.lock` file. A live owner prevents recovery; process exit releases ownership.
The lock file may remain and must not be deleted while a writer is active.
Each file replacement is atomic, but multiple files are not one atomic transaction.
A crash can leave a partial change and the journal. Block new maintenance while
a journal remains; inspect it before explicitly applying recovery. Store each touched
repository-relative path and its original and intended bytes (or absence) in the journal.
Encode the journal as a JSON object keyed by path, each value containing `before` and
`after`: base64 strings for bytes, JSON null for absence. Create it exclusively, flush,
and synchronize it before changing files. Retain it until successful apply or recovery;
then remove it. Recovery must not require process memory or originating-repository artifacts.

Recovery restores the original bytes only when every touched path still matches a
recorded before/after state. It refuses later edits rather than overwriting them.
A damaged/truncated journal or external concurrent edits need manual reconciliation;
do not blindly delete the journal or reset the worktree. Retain the journal until
recovery is complete. The lock coordinates cooperating maintenance operations only, not arbitrary Git/editor
operations. Empty directories left after moves are harmless.

After applying, inspect `git diff`, run both structural and revision checks, and
commit only with authorization. Commit retirement and restoration separately when
both lifecycle states must remain inspectable. Review judgments and pin reconciliation
are explicit operations, not automatically generated consequences of maintenance.
