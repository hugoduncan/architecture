# Assertion inventory for B2

This is the slice 1 handoff, not evidence that B2 works. Paths below are relative
to the repository root. Change selectors with the owning UI slice; do not remove
behavior checks to make a layout change pass.

## Slice 2: shell, rows, observations, and evidence

- `viewer/tests/render.html`, run by `tests/test_systura_viewer_render.py`:
  keep literal hostile text, exact revisions, provenance, endpoint identity,
  stable live-count nodes, empty results, pin disagreement, retained states,
  and evidence priority. The blanket ban on `a` elements must distinguish
  application navigation from authored markup when graph links arrive.
- `tests/test_systura_viewer_browser_facets.py`: replace `#filter-type` scalar
  assignments with type toggles. Replace list `dt` lookups with checks of the
  compact representation or its disclosure. Keep AND filtering, independent
  exclusion counts, whole-model pending totals, absent facets after refresh,
  Working/HEAD pending metadata, literal definitions, membership updates, exact
  API sequence, and repository checks. Summary type actions must assert the new
  multi-select state rather than a select value.
- `tests/test_systura_viewer_browser_layout.py`: replace `.explorer > section`
  positional assumptions with the B2 regions. Open the drawer and relevant tab
  before checking findings controls. Move relationship selectors out of `#detail`
  when links move. Keep 320 px page bounds, complete long identities, exact large
  revisions, literal definitions, expanded provenance, history, evidence, Back,
  and repository checks. Add desktop measurements here rather than one browser
  test per acceptance clause.
- `tests/test_systura_viewer_browser_evidence_app.py` and
  `tests/test_systura_viewer_browser_evidence_findings_app.py`: move Inspect
  selectors and Close fallback region checks to the links pane; explicitly open
  findings before activation. Keep selection retention, replacement-opener focus,
  absent-opener fallback, category persistence, evidence cleanup, independent
  failures, retained basis, read order, and repository checks. Add entry-heading
  focus and visible-opener restoration to the same flows.
- `tests/test_systura_viewer_browser_evidence_attribution.py`: retain distinct
  status/HEAD facts, literal content, and basis/current roles. Its wide comparison
  pane bounds must reflect the available center width, not the whole viewport;
  keep narrow stacking and no page overflow.
- `tests/test_systura_viewer_browser_evidence_pending_app.py`: list metadata and
  `#detail .neighborhood` selectors change. Preserve pending states and exact
  revision/reference values in reachable disclosures; keep status/HEAD boundaries,
  no-judgment statements, history retention, and unchanged evidence on state change.
- Other `browser_evidence_*` tests use `#detail [data-inspect-location]` too.
  Update those locations without changing their conflict and incomplete-read
  assertions. Observation/failure and detail-freshness tests must keep separate
  requested/reported state, service/CLI failures, and stale retained annotations.

## Slices 2–4: real keyboard flow

`tests/test_systura_viewer_browser_keyboard.py` runs
`viewer/tests/keyboard.mjs`, `keyboard-occurrences.mjs`, and
`keyboard-structural.mjs` through real Chromium input.

- Replace Type combobox/name/value checks with named type toggles. Keep native
  type-ahead for state, entity, and lifecycle, plus visible focus and Clear filters.
- Open the closed drawer and select its tab before reaching findings. Keep
  category focus, source/target navigation, unchanged findings observations,
  occurrence choice, expanded disclosures, and Close restoration/fallback.
- Update relationship selectors and owning-region names. Keep accessibility-tree
  checks, polite atomic live states, loading/disconnection recovery, and literal
  retained content. Compact observation disclosures may need explicit opening
  before their detailed text is checked in the accessibility tree.
- Extend the main flow for modes, graph links, bundles, and rails. Check focus
  after annotation rerenders by endpoint/bundle identity, not title or position.
  Preserve no-read checks for presentation actions. Do not add a separate browser
  scenario for every control.

## Slice 3: neighborhood

`tests/test_systura_viewer_browser_neighborhood.py` currently requires a
non-interactive SVG, hides it at narrow widths, assumes x=400 is the center,
and navigates through `#detail` relationship buttons. Replace those presentation
assertions with accessible selectable nodes and local narrow scrolling. Keep
source-to-target direction, parallel kinds, cycles, Refines direction, isolated
centers, complete non-spatial navigation, Working/HEAD behavior, exact node-read
sequence, and repository preservation. Add bundle activation to this smoke flow;
thresholds and unknown counts belong in pure tests.

## Unchanged boundaries and verification

Keep pure presentation assertions against borrowed graph metadata in node-owned
endpoints. Keep read ordering, obsolete-result rejection, preservation, hostile
content, HTTP policy, and CLI contract suites. No new route or contract tests are
needed for presentation-only work. Run affected existing browser flows after each
UI slice and the complete suites at handoff. This inventory does not replace the
unchecked implementation and verification items in `steps.md`.
