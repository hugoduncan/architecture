# Selected public interface

Provide one repository-local entry point:

```text
python3 scripts/systura.py [GLOBAL_OPTIONS] decisions GROUP OPERATION [ARGUMENTS]
```

| Group | Existing capabilities |
| --- | --- |
| `review` | current, resolve, history, status, find, node, graph, validate, pin, revision, init-marker |
| `maintain` | change, retire, restore, reindex, recover |
| `relationships` | check, build |

The names preserve the existing tool groupings, including authoring under `review`.
Do not flatten operations directly under `decisions`, rename them, or introduce group
aliases. Global options remain before `decisions`; operation options remain after the
operation. Keep explicit `decisions`, repeated `--known-conflict`, and operation-level
`--` handling. Tokens after `--` are operands, including option-like IDs and group names.

Examples of the proposed interface:

```sh
python3 scripts/systura.py --root /absolute/worktree decisions review graph --state working
python3 scripts/systura.py decisions maintain reindex --non-material --apply
python3 scripts/systura.py decisions relationships check --state working
```

### Help and rejection

Top-level help identifies protocol support; Decisions help lists the three groups;
group help documents its operations; operation help describes its arguments. All work
without a repository. Apply T4 as follows:

- Any exact `-h` or `--help` before the first `--` requests informational help:
  stdout text and exit 0, even beside invalid arguments. A help token after `--`
  is data. The first `--` also ends help-path recognition.
- Select the deepest recognized leading path: `decisions`, then a group, then an
  operation in that group. Ignore help flags between command words.
- Before `decisions`, consume recognized global options and their values. This
  includes repeated `--known-conflict`, `--root=VALUE`, and
  `--known-conflict=VALUE`. Values are not command words.
- A missing value, unknown option, misplaced global, or unknown command stops
  recognition at the last recognized level, or top level if none was recognized.
  A help flag cannot supply a missing option value. Never scan later tokens to
  resume a broken path.
- After an operation is recognized, its arguments cannot change help depth.
  These help rules do not admit invalid execution arguments.

Examples below are arguments to `scripts/systura.py`. Help rows return stdout text
and exit 0 without repository admission.

| Arguments | Selected help or behavior |
| --- | --- |
| `--help decisions review graph` | graph operation help |
| `decisions --help review` | review group help |
| `--root review decisions maintain --help` | maintain group help; `review` is a value |
| `--root=review --known-conflict=maintain --known-conflict relationships decisions -h` | Decisions help; global values are not commands |
| `decisions unknown review --help` | Decisions help; do not resume at `review` |
| `decisions review unknown graph --help` | review group help; do not resume at `graph` |
| `--bad decisions review --help` | top-level help; do not resume at `decisions` |
| `decisions --root /tmp review --help` | Decisions help; the global is misplaced |
| `--root --help decisions review` | top-level help; the value is missing |
| `decisions review graph --bad --help` | graph operation help |
| `decisions --help -- review graph` | Decisions help; recognition ends at `--` |
| `decisions review current -- --help` | no informational help; final token is an operand |

Except for informational help, missing or unsupported protocols, groups, operations,
misplaced globals, and invalid operation arguments return one `systura/2` JSON usage
error and exit 2 before repository admission. Do not infer omitted command levels.
Reject Entities and analysis requests without claiming support.

### One execution boundary

Route to the selected capability in-process. Do not launch the old tools as subprocesses,
re-enter their public dispatchers, or acquire nested operation locks. Exactly one
invocation boundary owns argument admission, repository access, operation lock lifetime,
journal admission, execution, and result construction. Explicit `maintain recover --apply`
retains its exception to the unfinished-journal barrier; other operations remain blocked.

Keep result envelopes, `systura/2`, operation scope values, payloads, error codes, and
exit codes unchanged. Command grouping is not a result-schema change. Preserve reads,
optional preview, direct apply, semantic input requirements, pending state, historical
retrieval, conflict handling, publication checks, and no automatic staging or commits.
Existing unfinished Decisions journals remain recoverable through the new entry point;
no lock-path or journal-format migration is selected.

### Retire old executable interfaces

Migrate maintained callers to the single entry point, including the viewer's six reads.
Remove the old public executable interfaces by completion; no compatibility wrappers,
forwarders, or alternate public `main` routes remain. Implementation modules may remain
as internal capability modules, but direct script execution must not execute operations
or silently succeed: it must fail nonzero without repository access. Removed script
paths may fail through Python's normal missing-file error; they need not emit JSON.
The structured public contract applies to `scripts/systura.py`.
