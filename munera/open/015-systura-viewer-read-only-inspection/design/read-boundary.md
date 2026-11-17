# Read boundary

## Allowed CLI reads

The service runs only these public reads. It uses the same-checkout CLI, an
explicit `--root`, argument arrays, and no shell (VIEW-D7). `S` is `working` or `head`.

| Purpose | CLI arguments | State |
|---|---|---|
| Model list and summary | `graph --state S` | selected |
| Structural findings | `validate --state S` | selected |
| Freshness findings | `status --all --state S` | selected |
| Proposition detail | `node --state S --content -- ID` | selected |
| Detail freshness | `status --state S -- ID` | selected |
| Retained history | `history -- ID` | retained |
| Historical states | `resolve --content -- ID@N` | retained |
| Evidence definitions | `node --state head --content -- ID` | head |
| Evidence status | `status --state working -- ID` | working |

Do not add `find`, `current`, or `resolve --commit`. Search stays a browser filter
over the graph observation. `node` supplies the `current` fields. One
`resolve --content` read supplies all occurrences, so occurrence choice needs no
second read. Each listed command accepts `--` before its positional argument
(checked against the CLI on 2026-11-17).

Reject every other operation, flag, or state at the service, independent of UI
controls. Write commands (`preview-*`, `apply-*`, `init-marker`) are never allowed.

## Input validation

- **ID:** the task-014 pattern. The service never interprets an ID beyond syntax.
- **N:** a positive decimal, no leading zero, at most 100 digits (CLI limit).
- **State:** exactly `working` or `head`.

An invalid value returns `invalid-request` and starts no CLI process.

## Startup configuration

Keep `--root` and `--port` from task 014. Add the repeatable startup option
`--known-conflict FILE`. At startup, the service makes each relative path absolute
against the service's current directory, not against `--root`. This is the same
base that the service uses for a relative `--root` and that the CLI uses for these
paths. The service passes the absolute paths, in the given order, to every CLI read
as global options. The browser cannot supply or change these files.

The service does not open, read, or validate the files, and it does not check that
they exist. A missing, unreadable, or invalid file does not stop startup. Each CLI
read then reports `invalid-conflict`, and the viewer shows this error. The CLI also
reports `known-conflict`, and the viewer shows it.

## Contract validation

Extend the task-014 validator with the required fields of each new result. Validate
before integer-to-string conversion. Apply the task-014 rules: the format marker
alone does not establish compatibility, error envelopes stay errors, and a result
for another ID, revision, state, or scope is `incompatible-output`. Keep long commit
lists complete in transport. Presentation decides how to show them.

Expected scopes: `complete` (graph), `validate`, `relationship-freshness` (status),
`node`, `history`, and `resolve`. The history and resolve envelopes report state
`retained`. These values were checked against the CLI on 2026-11-17. Contract tests
must assert them against real CLI output.

## Execution and ordering

The service keeps one serialized runner. Viewer reads therefore never contend with
each other for the CLI lock. External CLI use can still cause `writer-busy`.

## Refresh regions

Each region has its own generation counter. A late response for an older generation
is discarded. A failed read affects only its region. The regions and their reads are:

| Region | Read | State |
|---|---|---|
| Graph (proposition list and model summary) | `graph` | selected |
| Detail node (literal detail, relationships, neighborhood diagram) | `node ID` | selected |
| Detail status (detail freshness) | `status ID` | selected |
| Structural findings | `validate` | selected |
| Freshness findings | `status --all` | selected |
| History list | `history ID` | retained |
| Historical text (selected revision in the history list) | `resolve ID@N` | retained |
| Evidence status | evidence read 1 | working |
| Evidence source | evidence read 2 | head |
| Evidence target | evidence read 3 | head |
| Evidence basis | evidence read 4 | retained |

## Reads for each change

| Change | Reads, in this order | Other effects |
|---|---|---|
| Refresh control | graph; detail node, then detail status, when a proposition is selected; evidence reads 1–4, when evidence is open; validate; status --all | Loaded history list and historical text become stale. They are not read again. |
| State change | graph; detail node, then detail status, when a proposition is selected; validate; status --all | Evidence and history regions keep their results and labels. They are not read again and do not become stale. |
| Select a proposition | detail node, then detail status | The history list and historical text of the earlier selection are removed. |
| Load history | history list | — |
| Select a historical revision | historical text | — |
| Inspect evidence | evidence reads 1–4 | — |

The user's current focus therefore loads first. Evidence read 4 runs only as stated
in [link evidence](link-evidence.md).

## Refresh rules

- A full refresh is the Refresh control. A state change is not a full refresh.
- The user reloads a stale history list explicitly.
- A region keeps its last good result after a failure only with a stale label and
  the failure. It never shows a failed read as an empty result.
- No automatic watching or retry.
