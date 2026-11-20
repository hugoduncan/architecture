# Navigation and index maintenance

## Implementation boundary

These commands maintain navigation under CLI-D2 with D21/D22/D24 material revisions and
target pins. Title/path repair and reindex preserve target pin numbers and logical
identities; they never advance a pin as if a review occurred. Non-material navigation
edits retain the source revision. Retire/restore allocate a lifecycle revision. See
[revision commands](revision-tooling.md) for reads, freshness and explicit authoring.

Use Python 3.10+ and Git on Unix (including macOS/Linux) from the worktree root. Commands preview by default, returning
JSON changed-file lists and unified diffs. Preview is optional; no command stages,
commits, chooses replacement targets, or approves assessments.

Optional preview, direct apply, and no staging/commit are CLI policy under CLI-D2,
not requirements of the protocol's
[authorization boundary](../../../systura-decisions-protocol.md#authorization-policy).
Semantic judgments and pin-preserving repair remain protocol obligations.

```sh
# Optional preview; it does not bind a later write.
python3 scripts/systura.py decisions maintain change R0 --title 'Corrected requirement title' --non-material
# Direct apply; no saved response or token is required.
python3 scripts/systura.py decisions maintain change R0 --title 'Corrected requirement title' --non-material --apply
python3 scripts/systura.py decisions maintain change R0 --path systura/decisions/systura-decisions-protocol/requirements/R0-new-slug.md --non-material
python3 scripts/systura.py decisions maintain retire R0
python3 scripts/systura.py decisions maintain restore R0
python3 scripts/systura.py decisions maintain reindex --non-material
```

These are command examples, not instructions to retire R0. Add `--apply` to an
ordinary operation to write its current proposal. A prior preview is not required.
Changes after an optional preview are read as current inputs, not refused merely
because the preview differs. Review the intended change and avoid external edits
between review and apply. `--non-material` is an explicit classification, not a
permission grant. Maintenance cannot supply relationship-review judgments.

The removed `--preview FILE` and `--token` options return a structured `usage` error
(exit 2) without writes. Old preview files remain inert caller files; the CLI does
not read, migrate, or delete them. Results identify preview or write mode and include
`applied`, `changed`, and `diffs`, without public request or token fields. Successful
writes remain pending; success is not approval.
Retire/restore write an allocated lifecycle `Revision:` marker above every retained one. `--root /absolute/worktree` selects another explicit repository.
Exit 0 means valid preview/apply; exit 2 means a validation or operational error.

Writes require the canonical `systura/decisions/` layout. Legacy catalog admission
supports reads and pending comparison, not maintenance at old paths. These examples
use the current `systura-decisions-protocol` model; historical command records retain
the paths and model names used at the time.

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
  Replacement choices and conflicting applicability still need explicit review.
- `reindex` derives metadata from definitions, repairs links using old index locations,
  and adds new definitions. It refuses missing formerly indexed IDs and model/type
  reassignment. Do not discard the old index before repairing a manual move.

Commands repair supported incoming navigation links, including from archived sources,
and rebase outgoing links in moved definitions. Canonical `ID — Title` labels are
updated; other labels are preserved. Version references and assessment JSON are not
touched. Non-material repairs keep each source's `Revision:` number and every pin;
only retire/restore allocate a new revision. Afterwards run
`python3 scripts/systura.py decisions review status --all` to see which pins are now stale, and
re-pin only after an explicit review (`pin ... --apply`).

## Markdown boundary

Automatic navigation covers plain relative inline links `[label](path)` and
`[label](path#fragment)` in tracked and non-ignored repository Markdown files. Canonical
Systura definitions are included even if ignored, to avoid silently dropping IDs.
External URLs, literal fenced/inline-code examples, and compact version references
are preserved. Destination fragments are retained, not semantically validated.

Reference-style links, HTML, image links, nested labels, destinations with spaces,
parentheses, percent encoding, or optional Markdown titles are not generally supported.
Unsupported local query/encoded destinations and affected unsupported path spellings
cause rejection; moved definitions with unsupported
navigation also require manual repair. This is a bounded transformer, not a complete
Markdown parser. Ignored non-definition documents and external repositories are outside
the scan; inspect the preview and search for other consumers before applying a move.

## Safe apply and recovery

Use a stable worktree. The command validates its proposed indexes and relationship
endpoints before writing, then verifies the invocation-local input snapshot still
matches. Changes during capture or publication cause refusal; this check is separate
from changes since an optional earlier preview. Existing
paths cannot be overwritten by a move; unsafe symlink destinations are rejected.
Unrelated working changes are not staged or discarded.

Apply retains a before/after byte journal at the Git metadata path returned by:

```sh
git rev-parse --git-path systura-maintenance.json
```

Every CLI repository operation (read, preview, apply, and recovery) shares one
exclusive nonblocking OS advisory lock (`fcntl.flock`) on the sibling `.lock` file.
The file is independent of model and journal updates; never delete or replace it.
A live operation makes other operations fail with `writer-busy`; process exit
releases ownership. No lock spans human review or two separate CLI invocations.
Each file replacement is atomic, but multiple files are not one atomic transaction.
A crash can leave a partial change and the journal. Every repository operation except
recovery, including reads, fails `recovery-required` until you inspect it and recover:

```sh
python3 scripts/systura.py decisions maintain recover --apply
```

Recovery restores the original bytes only when every touched path still matches a
recorded before/after state; its result lists `recovered` paths and the `journal`
location. It refuses later edits rather than overwriting them.
A damaged/truncated journal or external concurrent edits need manual reconciliation;
do not blindly delete the journal or reset the worktree. Retain the journal until
recovery is complete. The lock coordinates this tool only, not arbitrary Git/editor
operations. Avoid conflicting editor/Git/automation changes during an operation.
Existing input checks remain defensive detection, not a universal filesystem transaction.
Each linked worktree has its own lock; shared Git history has no cross-worktree lock.
Empty directories left after moves are harmless.

Updates use a temporary file in the destination directory, flush its data, then
`os.replace` it. File contents are old or new, not partially written. Multi-file
publication uses the journal; no multi-file atomicity or power-loss durability guarantee
is claimed. The detailed journal is CLI implementation policy, not a protocol format.

After applying, inspect `git diff`, run `systura.py decisions relationships check` and
`systura.py decisions review validate`/`decisions review status --all`, and
commit only with authorization. Commit retirement and restoration separately when
both lifecycle states must remain inspectable. Pin advancement is separate authored
review (`pin ... --apply`), never an automatic consequence of maintenance.
