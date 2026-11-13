# Revision-aware prototype

This is an isolated experiment, not a replacement for the Systura protocol. It uses
Python 3.10+ and the standard library. Do not point it at production records or
edit its ledger manually. Run commands from the repository root.

## Run the comparison and tests

```sh
python3 -m experiments.systura_revisions.compare
python3 -m unittest discover -s tests -p 'test_systura*.py'
```

The checked-in `comparison.json` is reproducible output from the comparison command.
It reports changed authored paths, changed generated files, ledger changes, revisions,
and outstanding reviews. File changes are byte differences, not counts of write
operations, operator effort, or a full Q2 benchmark. A move counts two changed paths.

## Explore either authority

Create a disposable root and initialize one form:

```sh
python3 - <<'PY'
from pathlib import Path
from experiments.systura_revisions.compare import baseline
root = Path('/tmp/systura-revision-demo')
root.mkdir(exist_ok=False)
baseline(root, 'documents')  # or 'graph'
PY
python3 -m experiments.systura_revisions /tmp/systura-revision-demo --mode documents
```

For document authority, edit a file in `documents/`. Each document has a JSON
metadata fence followed by its Markdown body. Metadata includes ID, title, status,
depends, replaces, and supporting-file paths. Dependencies are logical IDs, not
manually repeated target titles or paths. For graph authority, edit equivalent
records in `graph.json`; bodies are JSON strings containing Markdown.

After an edit, run the module again to observe a checkpoint and regenerate views.
To record an explicit review of the now-current source and target:

```sh
python3 -m experiments.systura_revisions /tmp/systura-revision-demo \
  --mode documents --assess B A valid --note 'B remains compatible with the new choice.'
```

`invalid` is also supported. A nonempty explanation is required. Assessment does
not change proposition revisions or silently review other edges. The prototype
has no reviewer authentication or approval workflow.

## Link semantics

- `views/current/B.md` has generated navigation links to current target documents.
- `views/assessments.md` pins source and target revisions in generated links to
  retained files under `views/history/`.
- Historical definitions preserve their logical dependency declarations without
  pretending that those declarations identify a reviewed target revision. The
  assessment record supplies that basis.
- Historical body prose is preserved as authored. Arbitrary prose links are not
  rewritten or captured transitively; only explicit supporting files are captured.

The ledger is prototype persistence, **not disposable generated data**: it retains
snapshots, lifecycle observations, and authored review outcomes. Generated views can
be reconstructed from it; lost observations cannot be reconstructed from current
input alone. Protect and version the ledger if retaining an experiment.

## Limits

Changes are observed at checkpoints. Retirement and restoration must each be
observed; an unobserved round trip is invisible. Sequential revision numbers are
local to this single-writer experiment, not distributed identities. There is no
locking, atomic multi-file transaction, migration, recovery, or tamper detection.
All changed recorded content, including cosmetic titles, creates a revision; input
file moves do not. Supporting content is explicit and shallow, not recursively
inferred. Markdown bodies are not validated against all production fields.

Only declared Depends on edges drive review status. Replacement records do not
redirect dependencies. Retired sources remain visible in review output for historical
inspection; a production UI would need explicit status-sensitive filtering.
Cycle traversal terminates but may enumerate many paths. A clean report means no
outstanding declared dependency review, not truth, completeness, or approval.
