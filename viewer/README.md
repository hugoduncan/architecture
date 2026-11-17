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

Keep the terminal open. Press Ctrl-C there to stop the service and its active CLI
child. To change repositories, stop and restart with another `--root`. The browser
cannot change the root. Browser state is disposable and is not saved across reloads.

## Explore

- Search the list by proposition ID or title. Clear search to restore the full list.
  Counts describe only the loaded graph, including isolated and retired entries.
- Select a proposition to read its definition and incoming/outgoing relationships.
  Definition text is literal, not rendered Markdown or active HTML.
- Select a relationship endpoint to read that ID directly. Back reads the previous
  selected ID. An endpoint can load even when it is absent from the loaded list;
  this does not change list counts.
- Use Refresh after external edits. There is no automatic file watching or retry.
  Refresh reads the graph and then the selected ID, including IDs absent from the
  new graph. Old detail is cleared while it is replaced.

Graph and detail are separate observations, not one atomic snapshot. Each shows its
own repository, HEAD, state, scope, and load status. Detail and relationships come
only from the node read. Node diagnostics have restricted scope; they are not a
complete neighborhood validation report. A stored pin, valid structure, or an
active record is not evidence of approval or satisfaction.

## Errors and retry

A failed refresh can retain the list with an explicit stale label. Do not treat that
list as current. Requested identity remains available for retry; `unknown-id` means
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
of a dependency alone does not refresh retained results.

## Read boundary and limits

The service invokes only these public CLI operations, using the CLI from the
viewer checkout and an explicit target root:

```sh
python3 scripts/systura_review.py --root /absolute/path/to/git-worktree graph --state working
python3 scripts/systura_review.py --root /absolute/path/to/git-worktree node --state working --content -- R1
```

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
documented Git-metadata operation lock. There are no writes, review judgments,
pin reconciliation, editing, Git operations, spatial graph layout, history,
persistent preferences, or performance guarantees. Write tokens and publication
checks are deferred. Use separate Git tools for diffs, staging, and commits.

## Verification evidence

On 2026-11-16, the recorded baseline passed 315 Python tests and 3 Node presentation
tests with Python 3.14.6, Node v26.12.0, Google Chrome 157.0.8103.51, and macOS
27.0.1 (26A434). Tests use real temporary repositories, child processes, HTTP
connections, and Chromium, without mocks. Node and Chromium are test tools, not
service runtime dependencies.

From the checkout root:

```sh
python3 -m unittest discover -s tests -p 'test_systura*.py'
node --test viewer/tests/*.test.mjs
```

Browser tests accept a `CHROMIUM` executable override. Evidence covers public reads,
exact numbers, navigation, refresh, response ordering, errors, hostile text, direct
HTTP admission, process cleanup, and fixture preservation. It does not establish
all acceptance criteria. Browser HTTP-policy, keyboard, narrow-layout, and accessibility-tree checks pass.
Spoken screen-reader testing is outside task 014 acceptance scope. Offline acceptance
requires operation without external networking, using packaged assets and local CLI
reads, not browser-wide network silence. OS-isolated exploration and
preservation checks pass against this bounded criterion. Browser
background requests and resolver probes are outside task scope; hostile-content
safety checks remain required.
Repository preservation checks pass in the main checkout and a linked worktree. Port-80 rules have parsed-header coverage only, not a live
port-80 check. No full viewer conformance or acceptance of CLI tasks 012/013 is claimed.

See [task 014](../munera/closed/014-systura-viewer-skeleton/steps.md) for the current
checklist and [implementation notes](../munera/closed/014-systura-viewer-skeleton/implementation.md)
for commands and evidence. Product choices are recorded as VIEW-D4–D10 and VIEW-D12; their Addresses links remain unassessed.
