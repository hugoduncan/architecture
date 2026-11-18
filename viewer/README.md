# Systura viewer

Inspect Systura propositions and relationships in a local browser. This read-only
prototype uses the public CLI for model reads. It does not parse repository files
itself. The browser and service run on the same computer; no build, database,
hosted assets, or runtime package installation is required.

This application was developed with AI assistance. It is a prototype, not a stable
interface or a complete implementation of the viewer requirements. Review the
limits and verification evidence below before use.

## Start and stop

Prerequisites: Python 3.10 or later, Git on PATH, this complete checkout (including
`scripts/systura_review.py`), and current desktop Chromium. The current CLI uses
Unix file locking. Windows support has not been established.

From this checkout's root, run:

```sh
python3 scripts/systura_viewer.py --root /absolute/path/to/git-worktree
```

Use the Git worktree top level, not a subdirectory. To inspect this checkout:

```sh
python3 scripts/systura_viewer.py --root "$PWD"
```

Open the printed `http://127.0.0.1:PORT` URL. The default port is assigned by the OS.
To choose a port, add `--port 8765`. An invalid root or occupied port causes startup
to fail. Do not replace `127.0.0.1` with `localhost`: the service rejects aliases.
Do not open `index.html` directly from disk.

To supply known-conflict input, add `--known-conflict /path/to/conflicts.json`.
Repeat the option for multiple files. Relative paths use the startup directory,
not `--root`; every read receives them in the supplied order. Restart to change
these paths. Startup does not check file contents or existence: missing or invalid
files cause CLI reads to report `invalid-conflict`. See the
[CLI documentation](../systura/systura/revision-tooling.md) for the input format.

Keep the terminal open. Press Ctrl-C there to stop the service and its active CLI
child. To change repositories, stop and restart with another `--root`. The browser
cannot change the root. Browser state is disposable and is not saved across reloads.

## Explore

- Choose Working (default) or HEAD for model reads. Filter by entity, type,
  lifecycle, and ID/title search. A proposition must match all active filters.
  Each “Hidden by” count uses the whole loaded graph independently. Counts can
  overlap, so their sum can exceed the total number hidden. The model summary
  also describes the whole loaded graph, not only the filtered list.
  Selected facets remain active after Refresh or a state change, even when their
  values are absent from the new graph. An empty filtered result does not mean
  the model is empty. Clear all filters resets search and facets; Clear search
  resets only search.
- Select a proposition for literal definition text, relationships, a neighborhood
  diagram, and outgoing freshness. Select endpoints to navigate; Back reads the
  previous ID. Hidden or absent list membership does not prevent a detail read.
- Inspect structural and freshness findings in separate streams. Category filters
  persist across Refresh and state changes, even when the selected category is
  absent from the new read. They are independent of proposition search and
  facets and do not change model reads. Use Show all findings in each stream to
  reset its category filter; Clear all filters does not reset these categories.
  CLI statuses are information, not approval judgments.
- Open retained history and select Load, then a revision to read its literal text.
  Commit disclosures show complete occurrence provenance.
- Select Inspect evidence on a reviewable link. The viewer reads working status,
  committed source and target definitions, and the retained pinned basis when
  available. It compares shared revision and pin values from those separate reads.
  Agreement is not approval. Multiple retained occurrences require an explicit
  choice; no occurrence is selected by default. Close removes the evidence and
  returns focus to its opener, or to the containing region if that opener is gone.
- Use Refresh after external edits. It rereads model regions and open evidence,
  and marks loaded history stale without reloading it. Load history or select its
  revision again explicitly. A state change rereads model regions but leaves
  history and evidence unchanged. There is no automatic watching or retry.

Each region is a separate observation, not one atomic snapshot. Its disclosure
shows repository, HEAD, state, scope, load time, and diagnostics. Earlier results
remain visibly stale during replacement or failure, with their own provenance.
A different proposition or edge does not inherit the earlier identity's content.
Requested and reported states can differ on CLI failure. Definition text is
literal, never rendered Markdown or active HTML. A stored pin, valid structure,
or active record is not evidence of approval or satisfaction.

## Errors and retry

A failed read can retain its region's earlier result with an explicit stale label.
Do not treat that result as current. Requested identity remains available for retry; `unknown-id` means
that the requested node was not found in that read, not that graph absence proved
removal. Use Back to select another node or Refresh to request new observations.

| Error | Action |
|---|---|
| `unavailable-cli` | Restore the bundled CLI and Python environment, then Refresh. |
| `incompatible-output` | Check that the viewer and CLI are from the same checkout; inspect diagnostics. |
| `writer-busy` | Let the other CLI operation finish, then Refresh. |
| `recovery-required` | Use the CLI's documented recovery procedure outside the viewer. The viewer does not repair journals. |
| `timeout` | The child exceeded its 30-second deadline and was stopped. Inspect the cause before retry. |
| `disconnected` | Check the foreground service. Restart if needed and open its printed URL. |
| Other CLI/process errors | Read the supplied diagnostics; correct the cause outside the viewer, then Refresh. |

Empty model, no search matches, and failed reads are distinct states. Restoration
of a dependency alone does not refresh retained results. Retry history with Load,
historical text with revision selection, and evidence with Inspect or Refresh.
One unavailable or conflicting edge can fail the whole freshness stream. A malformed
working catalog can fail HEAD and retained reads too; their reported state is working.

## Read boundary and limits

The service invokes only these public CLI operations, using the CLI from the
viewer checkout and an explicit target root:

| Read | State |
|---|---|
| `graph`, `validate`, `status --all` | Selected working or HEAD |
| `node --content -- ID`, `status -- ID` | Selected working or HEAD |
| `history -- ID`, `resolve --content -- ID@N` | Retained |
| Evidence `status -- ID` | Working |
| Evidence `node --content -- ID` | HEAD |
| Evidence `resolve --content -- ID@N` | Retained |

The browser sends reads one at a time. New actions discard obsolete unsent reads;
late results cannot replace newer selections. History can delay later reads.

Compatibility is limited to their tested `systura/1` result subset, with required
field validation. The format marker alone does not establish compatibility. In
the viewer's JSON transport, all JSON integers become decimal strings, including
nested diagnostic integers. Revisions and pins remain exact beyond JavaScript's
safe integer range. This conversion does not change the public CLI format.

The service binds only to `127.0.0.1`. It serves fixed assets and GET read routes,
not repository files. API reads require same-origin browser fetch metadata and,
when present, a matching Origin. Direct API navigation and clients without those
headers are rejected. This is a browser request boundary, not authentication of
local programs. Do not expose the service through a proxy or remote tunnel.

Reads must not change model files, the Git index, or HEAD. The CLI can create its
documented Git-metadata operation lock. There are no writes, confirmation controls, review judgments, pin reconciliation,
editing, Git operations, whole-model spatial layout, computed text diffs, persistent
preferences, or performance guarantees. Write tokens and publication
checks are deferred. Use separate Git tools for diffs, staging, and commits.

## Verification evidence

The recorded full regression on 2026-11-17 passed 412 Python tests and 69 Node
tests with Python 3.14.6, Node v26.12.0, Git 2.56.0, and Google Chrome
157.0.8103.79 on macOS. Tests use real repositories, child processes, HTTP, and
Chromium, without mocks. Node is a test tool, not a service runtime dependency.

From the checkout root:

```sh
python3 -m unittest discover -s tests -p 'test_systura*.py'
node --test viewer/tests/*.test.mjs
```

Browser tests accept a `CHROMIUM` executable override. Run Python regression in
the foreground; a background shell can cause child processes to ignore SIGINT.
Evidence covers the fixed reads, exact numbers, filters, findings, history,
evidence agreement, navigation, regional failures, ordering, hostile text, HTTP
admission, and process cleanup. Targeted mutations detected ignored Refresh,
omitted freshness reads, and obsolete-response handling faults.

Keyboard, accessibility-tree, and 320-pixel layout checks cover the added regions.
Native-select keyboard activation and basic accessibility reconciliation pass. Unavailable occurrence content has renderer-only evidence because successful
CLI occurrences supply exact text. Browser incompatible-output checks cover
non-JSON output; malformed-envelope variants have pure contract evidence.

Preservation checks cover worktree bytes, index bytes/entries, and HEAD in ordinary
and linked worktrees, not all Git metadata. Bounded macOS-isolated offline checks
cover new reads with packaged assets and local CLI access. They do not claim silence
from browser background networking. Spoken screen-reader checks are out of scope.
Port-80 rules have parsed-header coverage only, not a live port-80 check.

See the [task-015 checklist](../munera/closed/015-systura-viewer-read-only-inspection/steps.md)
and [acceptance evidence](../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md)
for coverage and limits. VIEW-D13–VIEW-D20 record the eight implemented choices;
record, index, and documentation-link validation is complete. No full viewer conformance, production readiness,
or acceptance of CLI tasks 012/013 is claimed.
