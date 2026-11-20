# Systura viewer

[Current CLI result contract](../systura/decisions/systura-cli/result-contract.md) documents the versioned envelope and operation payloads.

Inspect Systura propositions and relationships in a local browser. This read-only
prototype uses the public CLI for model reads. It does not parse repository files
itself. The browser and service run on the same computer; no build, database,
hosted assets, or runtime package installation is required.

This application was developed with AI assistance. It is a prototype, not a stable
interface or a complete implementation of the viewer requirements. Review the
limits and verification evidence below before use.

## Start and stop

Prerequisites: Python 3.10 or later, Git on PATH, this complete checkout (including
`scripts/systura.py`), and current desktop Chromium. The current CLI uses
Unix file locking. Windows support has not been established.

The viewer inserts the required `decisions review` selectors into its six public CLI reads,
after global options and before the operation. The viewer launch command below is
unchanged. Use the CLI from this checkout: older separate-entry and unscoped CLI invocations are no
longer supported. Entities and cross-protocol analysis are not implemented.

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
[CLI documentation](../systura/decisions/systura-decisions-protocol/revision-tooling.md) for the input format.

Keep the terminal open. Press Ctrl-C there to stop the service and its active CLI
child. To change repositories, stop and restart with another `--root`. The browser
cannot change the root. Browser state is disposable and is not saved across reloads.

## Decisions storage

The target is still the Git worktree root, not `systura/decisions/`. The CLI reads
current Decisions data under that directory; the protocol model is
`systura-decisions-protocol`. Working and HEAD can show different paths and model
names during migration. Retained detail keeps the original indexed path, model,
and exact text, including the old `systura` protocol model. The viewer does not
rewrite these occurrences or read an Entities store. These storage rules do not
change CLI names or the `systura/2` result marker. Earlier verification results
below retain their original scope; they are not evidence for this storage migration.

## Explore

- Choose Working (default) or HEAD for model reads. Filter by model, type,
  lifecycle, and ID/title search. Type checkboxes allow multiple types or none. A proposition must match all active filters.
  Each “Hidden by” count uses the whole loaded graph independently. Counts can
  overlap, so their sum can exceed the total number hidden. The model summary
  also describes the whole loaded graph, not only the filtered list.
  Selected facets remain active after Refresh or a state change, even when their
  values are absent from the new graph. An empty filtered result does not mean
  the model is empty. Clear all filters resets search and facets; Clear search
  resets only search. Clear all filters also restores all types and turns off
  Needs attention. This toggle retains sources with outgoing attention or unknown
  links; it does not filter by incoming links.
- Select a proposition for literal definition text, relationships, a neighborhood
  graph, and outgoing freshness. Select endpoints in the graph or links pane to
  navigate; Back reads the
  previous ID. Hidden or absent list membership does not prevent a detail read.
- Open the bottom findings drawer for Needs attention, Structural, and Freshness
  tabs. Its closed summary reports freshness attention and unknown counts.
  Inspect structural and freshness findings in separate streams. Category filters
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
  choice; no occurrence is selected by default. Evidence replaces the definition
  below the graph. Close restores the definition, reveals the opener's pane or
  findings tab, and
  returns focus to its opener, or to the containing region if that opener is gone.
- Use Refresh after external edits. It rereads model regions and open evidence,
  and marks loaded history stale without reloading it. Load history or select its
  revision again explicitly. A state change rereads model regions but leaves
  history and evidence unchanged. There is no automatic watching or retry.

### Layout and graph modes

At desktop widths (1280 px and above), global controls and filters span the page.
The list is on the left, the graph and definition are in separate center slots,
and links and retained history are on the right. Scroll each pane to reach its
content. Open row disclosures for exact metadata, pins, and observation details.
At narrower widths, panes stack and the page scrolls. Graphs keep readable node
sizes and scroll locally; they do not shrink to fit the page.

Use the graph mode control without changing the selected definition:

- **Neighborhood:** direct incoming and outgoing links. Type checkboxes filter
  endpoints, but keep the selected center and endpoints whose type is unavailable.
  Other list filters do not hide neighbors. Attention and unknown links stay
  individual. More than six eligible links of one kind form an expandable bundle;
  more than eight displayed nodes on one side use compact two-column rows.
  Full titles appear on focus or hover. The links pane always retains all links.
- **Top level:** active requirements that refine nothing, grouped by model.
  Cards show full-model scope counts, even when descendants are filtered out.
  Selecting a card opens its neighborhood.
- **Model map:** propositions grouped by model at fixed positions. Filters and
  selection do not move nodes. Node boxes have a fixed size and show a shortened
  label; the full title appears in the box on focus or hover and scrolls in the
  box, so it does not cover adjacent nodes. Accessible names contain the full
  identity. Selecting a node stays in map mode and highlights
  its links. Status text and line styles supplement color.

Top level and Model map use all list filters and show hidden counts. Use
**Widen graph** to hide both side panes; either labeled restore rail restores both.
Selection and the definition stay available. There is no map zoom or dragging.
Graph links and bundle buttons support keyboard activation. In the findings
tabs, use arrow keys or Home/End to move between tabs.

### Attention and provenance

Attention comes only from the freshness observation: stale links, missing reviewed
pins, and pending links with a committed-target mismatch. Pending links with a
matching pin remain pending, not fresh or approved. Missing, ambiguous, or
unavailable classifications are unknown. Failed or stale reads do not establish
zero attention; retained counts are labeled stale. Structural findings remain
separate and can describe the same links without forming a combined verdict.

Endpoint titles and types are separate graph annotations; relationship facts
remain from the node read. Unavailable annotations show their cause rather than
silently borrowing values from another observation.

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

Compatibility is limited to their tested `systura/2` result subset, with required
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
editing, Git operations, computed text diffs, persistent
preferences, or performance guarantees. Write tokens and publication
checks are deferred. Use separate Git tools for diffs, staging, and commits.

## Verification evidence

Task 019 slice 5e on 2026-11-19 passed 124 Node tests and the full 426-test
Systura Python regression. Real Chrome checks covered model filters, grouping,
and retained detail through the public HTTP/CLI boundary. Later test-review
changes removed duplicate test discovery, strengthened byte-exact retained-content
checks, and isolated request-version rejection. Those changes have focused checks
only; no subsequent full Python or browser rerun is recorded. See the
[task-019 verification record](../munera/closed/019-decisions-model-scope-terminology/implementation.md).
These results do not establish approval.

Earlier task-016 evidence: the 2026-11-18 full regression passed 408 Python and
113 Node tests. Later reviews reached 123 passing Node tests. The full viewer run
after implementation review 10 passed 146 viewer Python tests, including 4 launcher
tests, but did not repeat the other Systura Python tests. Task-016 follow-ups 49–54
then had Node, renderer, and selected browser checks only. These are historical
task-016 results, not current suite counts or the latest full regression.
Tests use real repositories, child processes, HTTP, and Chromium, without mocks.
Node is a test tool, not a service runtime dependency.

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

Task 016 adds automated checks for graph modes, bundles, type filters, drawer
tabs, restore rails, keyboard navigation, and long-value layout at 1440×900 and
320×800. The final automated keyboard review and measurements of a 142-proposition
model are complete. At 1440×900, measured modes had no page scrolling; at 320 px,
all modes stayed within the page width but required long document scrolling.
The review follow-ups corrected long-ID map overlap and stale handoff
documentation. Test-review follow-ups then removed test-only product code and
made tests independent of CSS mechanisms and internal representations. The
viewer run after implementation review 10 covers all earlier test-review,
code-shaper, and implementation-review follow-ups. The task-016 full
Systura Python regression (408 tests) ran in slice 5a; task-019 evidence is above. No manual visual inspection, spoken
screen-reader check, large-model performance claim, or full layout conformance is
implied. See the [task-016 checklist](../munera/closed/016-systura-viewer-layout-redesign/steps.md)
and [implementation evidence](../munera/closed/016-systura-viewer-layout-redesign/implementation.md)
for completed work and verification limits.

See the [task-015 checklist](../munera/closed/015-systura-viewer-read-only-inspection/steps.md)
and [acceptance evidence](../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md)
for coverage and limits. VIEW-D13–VIEW-D20 record the eight task-015 choices.
VIEW-D24 replaces retired VIEW-D18. VIEW-D23–VIEW-D29 record the task-016
choices: graph-first layout, selectable neighborhoods, graph-sourced titles,
freshness-derived attention, three graph modes, neighborhood bundling, and
multi-select type filters. Record, index, and documentation-link validation is
complete. No full viewer conformance, production readiness,
or acceptance of CLI tasks 012/013 is claimed.
