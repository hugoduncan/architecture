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

One `resolve --content` read supplies all occurrences.

Reject every other operation, flag, or state at the service, independent of UI
controls. Write commands (`preview-*`, `apply-*`, `init-marker`) are never allowed.

## Input validation

- **ID:** the task-014 pattern.
- **N:** a positive decimal, no leading zero, at most 100 digits.
- **State:** exactly `working` or `head`.

An invalid value returns `invalid-request` and starts no CLI process.

## Startup configuration

Keep `--root` and `--port` from task 014. Add the repeatable startup option
`--known-conflict FILE`. At startup, the service makes each relative path absolute
against its current directory, not against `--root`. It passes
the absolute paths, in the given order, to every CLI read as global options. The
browser cannot supply or change these files.

The service does not open, read, or validate the files, or check that they exist.
A missing, unreadable, or invalid file does not stop startup. Each CLI read then
reports `invalid-conflict`. The viewer shows it and each `known-conflict`
error.

## Contract validation

Extend the task-014 validator with the required fields of each new result. Validate
before integer-to-string conversion. Apply the task-014 rules: the format marker
alone does not establish compatibility, error envelopes stay errors, and a result
for another ID, revision, state, or scope is `incompatible-output`. Keep long commit
lists complete in transport.

Expected scopes: `complete` (graph), `validate`, `relationship-freshness` (status),
`node`, `history`, and `resolve`. The history and resolve envelopes report state
`retained`. Contract tests must assert these values against real CLI output.

The ID, revision, state, and scope checks apply to successful results only. An error
envelope has scope `null`. Its state is `error.detail.input_state` when supplied,
else the requested state, so it can differ from the requested state (see
[catalog errors](#catalog-errors)). The viewer shows the reported state beside the
requested state. This difference is not `incompatible-output`.

## Catalog errors

Because the CLI loads the catalogs of both states for every read, a structural
error in the working tree, for example an uncommitted malformed pin (`ID@x`),
fails every read in this boundary. Each read returns an `invalid-catalog` error
envelope with exactly one `error` diagnostic. The envelope reports state
`working`, also for `--state head` and retained reads.

The viewer keeps each envelope as an error:

- Each region that issues a read shows its own failed read with the CLI error and
  its diagnostics. This includes the history and evidence regions.
- Each region applies the [failure retention rule](#refresh-rules).
- The viewer does not combine the failures into one status.

## Execution and ordering

The service runs one read at a time ([ownership](../design.md#ownership-and-invariants)).
External CLI use can still cause `writer-busy`.

A read starts when the browser sends it. The browser sends the reads of all
changes from one queue, one at a time, each after the previous one returns, failed
or not. A change drops the unsent reads of older
[generations](#refresh-regions), then queues its own reads in the order of
[reads for each change](#reads-for-each-change). Sent reads are not withdrawn.

## Refresh regions

Each region has its own generation counter. A change starts a new generation for
each region that it loads or removes. A late response for an older generation is
discarded. A failed read affects only its region. The regions and their reads are:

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
| Open or reload the viewer page | graph; validate; status --all, in the default [state](exploration-and-findings/state-filters-and-overview.md#state-selection) | No proposition is selected and no evidence is open. |
| Refresh control | graph; detail node, then detail status, when a proposition is selected; evidence reads 1–4, when evidence is open; validate; status --all | History list and historical text become stale, also when their reads have not returned. They are not read again. |
| State change | graph; detail node, then detail status, when a proposition is selected; validate; status --all | Evidence and history regions are not read again or marked stale. |
| Select a proposition (any control, for example list, relationship, evidence endpoint, or Back) | detail node, then detail status | A [different ID](exploration-and-findings/relationships-and-detail.md#same-id-selection) removes the history list and historical text. |
| Load history | history list | — |
| Select a historical revision | historical text | — |
| Inspect evidence | evidence reads 1–4 | [While open](link-evidence/opening-and-refresh.md#inspect-while-open) |
| Close evidence | — | Removes the evidence regions and results ([focus](link-evidence/opening-and-refresh.md#close-and-focus)). |

Read 4 runs only as stated in [link evidence](link-evidence/reads-and-agreement.md#reads).

## Refresh rules

- A full refresh is the Refresh control, not a state change.
- The user reloads a stale history list explicitly.
- Failure retention (all regions): a failed read supplies no data, counts, or
  entries of its own. The region keeps its last good result, if any, only with a
  stale label beside the failure. Without one, it shows only the failure, never an
  empty result or zero counts. It does not keep a result for a proposition,
  historical revision, or edge key other than that of the failed read. After a
  state change, the result from the earlier state stays stale with its own state
  label.
- Controls in stale content stay available, for example relationship, history
  Load, and “Inspect evidence” controls. Each starts a new read by ID or edge key.
- No automatic watching or retry.
