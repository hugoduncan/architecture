# EventStorming board viewer

Open [index.html](index.html) in a modern browser. No server, build, package
installation, internet connection, or account is required. Keep the adjacent
JavaScript and CSS files together when copying the viewer.

On macOS, from the repository root:

```sh
open skills/event-storming/viewer/index.html
```

## Use

- Start from a deliberate empty state: **Open board** (local JSON) or **Explore example** (the bundled, explicitly hypothetical order-handling example). Nothing loads automatically. The file's `session.review` is shown as "Source review (from file)", never as a viewer approval.
- Scroll the board horizontally and vertically. Columns indicate earlier/later
  positions; lanes separate perspectives or alternatives, not service boundaries.
- Select a note to inspect its full title, status, evidence, owner, and explicit
  incoming/outgoing relationships. Select a connected note in the detail panel
  to navigate to it. Relationship conditions appear in that panel.
- Search titles, IDs, descriptions, evidence, owners, statuses, and type names.
  Combine search with the type and evidence filters. Nonmatching notes are dimmed to preserve
  context; links are drawn only when both endpoints match. The **Results** list
  shows matching notes (ID · title) in reading order with a matching/total count; active
  filters appear as chips (each removable) with **Clear filters**. A selection
  hidden by filters stays inspectable and is flagged. In the list, Arrow keys,
  Home and End step through results; Escape in search clears the query.
- Relationship endpoints in the detail panel are marked "(outside current
  filters)" or "(outside current view)" when hidden or scrolled away.
- Skip links jump to Board, Results list, and Details (useful on narrow screens).
- **Back / Forward** step through selection history; **Reveal selected** scrolls
  the selected note into view without changing filters or zoom.
- Use zoom or **Fit board** for a wider overview; zooming keeps the board point
  at the viewport centre in place. **Reset zoom & position**, **Reset filters**,
  and **Reset all**: the first two are independent and keep the selection.
- “All matching links” shows every relationship
  between matching notes; otherwise only the selected note's links are drawn.
- Tab reaches controls and note buttons; Enter or Space selects a note. Focus the
  board's scroll region and use arrow keys to scroll it. On a focused note,
  arrow keys move selection and focus to the nearest matching note: Up/Down
  within the column, Left/Right to the adjacent column (same lane preferred).
- **Open JSON** loads a local model. Invalid input leaves the previous board intact.
  **Export JSON** downloads the complete model, regardless of current filters.
  **Example board** replaces the displayed model with the bundled example.

Files are read in the browser tab, not uploaded. There is no automatic saving,
editing, approval capabilities, collaboration, or persistence across reloads. Export a copy when needed.

## Design

See the [architectural design](../../../ramora/event-storming-viewer.md)
for purpose, constraints, decisions, state ownership, trust boundaries, trade-offs,
and verification limits, using the repository's system-design model.
The [usability redesign](../../../ramora/event-storming-viewer/design.md)
covers read-only inspection. The inspection workspace described above is
implemented and accepted by the user for current use. Representative-user and
assistive-technology studies and quantitative performance targets remain unverified. Approval actions, review
records, computed approval status, and review packages are excluded from the design,
not pending policy decisions. Source review text is an author claim, not a viewer
endorsement. Export preserves the complete board without changing its values.

## Create a board

See [data-format.md](data-format.md) for the versioned JSON format. To obtain a
full example JSON file, open the viewer and export its example board. The source
example is [sample.js](sample.js); it is JavaScript, not an importable JSON file.

When using the EventStorming skill, request a **viewer-compatible JSON board**
alongside the report. Supply evidence and explicitly mark inferences; the viewer
does not validate domain truth or turn an AI draft into stakeholder consensus.

## Limits

This is a read-only model viewer, not a sticky-note editor. It does not parse
Markdown reports or connect to external whiteboard products. One board has one
behavior (current or proposed); use separate files rather than mixing them.

Layout follows declared column/lane order and note array order within each cell.
Coordinates are not timestamps or proof of causation. Connections use their
explicit labels; conditions and full labels remain available in the detail panel.
Dense or long-range links can cross or overlap notes; select individual notes to
reduce clutter. Aggregates are candidate notes, not nested consistency containers;
bounded-context overlays are not implemented. No architecture boundary is inferred.

The viewer requires a modern browser with local JavaScript enabled. Automated
browser checks passed in Chrome 157, Chromium 158, Firefox 159, and Playwright
WebKit 27.2. Actual Safari and screen readers have not been verified; these checks
are not accessibility certification or measured usability improvement.

## Tests

From the repository root, run dependency-free model tests:

```sh
node --test skills/event-storming/viewer/tests/*.test.cjs
```

An optional browser smoke test requires an existing Playwright installation and
Google Chrome. It opens the actual `file://` page, checks controls, keyboard
navigation, valid/invalid import, text safety, export round trip, mobile layout,
and absence of network requests/browser script errors:

```sh
PLAYWRIGHT_MODULE=/absolute/path/to/playwright \
  node skills/event-storming/viewer/tests/browser-smoke.cjs
PLAYWRIGHT_MODULE=/absolute/path/to/playwright \
  node skills/event-storming/viewer/tests/browser-inspection.cjs
PLAYWRIGHT_MODULE=/absolute/path/to/playwright \
  node skills/event-storming/viewer/tests/browser-boundary.cjs
PLAYWRIGHT_MODULE=/absolute/path/to/playwright \
  node skills/event-storming/viewer/tests/browser-lifecycle.cjs
PLAYWRIGHT_MODULE=/absolute/path/to/playwright \
  node skills/event-storming/viewer/tests/browser-synchronized.cjs
PLAYWRIGHT_MODULE=/absolute/path/to/playwright \
  node skills/event-storming/viewer/tests/browser-orientation.cjs
PLAYWRIGHT_MODULE=/absolute/path/to/playwright \
  node skills/event-storming/viewer/tests/browser-export.cjs
```

Each suite reads `BROWSER` to select the engine: `chrome` (default, installed
Google Chrome), or the Playwright-bundled `chromium`, `firefox`, `webkit`
(install them with `npx playwright install` for the matching Playwright
version). The engine name and version are printed to stderr.

All suites share `tests/browser-launch.cjs`: engine launch, page setup at
`file://`, upload/export helpers, and a `slow-*` file-read hook whose release
waits until the viewer has handled the read. Every suite fails on page script
errors, dialogs, or any request that is not `file:` or `blob:`.

`browser-export.cjs` checks that export is the complete unchanged parsed board
(custom fields, filtered-out notes) regardless of filters and selection, uses the
accepted board while a read is pending or after a rejected candidate, and that
notices say saving is not verified and nothing survives reload.

`browser-orientation.cjs` checks orientation cues, selection history across
filter and zoom changes, that filter/viewport resets and reveal preserve
unrelated context, keyboard-only access to notes, inspector relationships and
history, fit showing the whole board, reveal bringing the selection into view,
results-list Home/Arrow/End stepping, and 390px reflow keeping every note and
relationship reachable.

`browser-synchronized.cjs` checks that board, results list, inspector, and count
agree with each other on matches and selection across representative
search/type/evidence combinations (anchored by known results; search semantics are
tested at model level), that
full text and every explicit relationship (including filtered-out endpoints) stay
reachable on long-text, repeated, and dense fixtures. Filter-independent export
is checked in `browser-export.cjs`.

`browser-lifecycle.cjs` covers loading: start/error/empty states, a malformed
candidate never replacing the accepted board (per-rule admission errors are in
`fixtures.test.cjs`), loading and stale-read ordering,
both renderer-failure outcomes for file and
example replacement (restored board with export identity; unrecoverable → start
state, export disabled), with no network access.

`browser-boundary.cjs` checks the read-only boundary: approval-like custom fields
produce no approval controls or displayed status, and `session.review` is shown
unchanged under its author-text qualification.

`browser-inspection.cjs` covers checks unique to the inspection workspace:
start-panel open, filter chips and zero results, Escape in search, skip links,
centre-preserving zoom, branching inspector relationships, and outside-view
markers.

Set `SCREENSHOT_PATH` to optionally save a desktop screenshot. Neither Playwright
nor Node is required to use the viewer itself.
