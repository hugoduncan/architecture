# Implementation plan

## Approach

Implement the confirmed B2 design in the existing viewer. Use
[mockups/b2-neighborhood.html](mockups/b2-neighborhood.html) for layout and
`mockups/generate.py` for algorithm reference only. Do not copy its snapshot,
illustrative stale link, status shortcuts, or HTML into the product.

Keep representation logic in `presentation.mjs`, DOM rendering in `render.mjs`,
and local interaction state in `app.mjs`. Change `index.html` and `viewer.css`
for placement. Reuse existing regions; do not add a context framework, layout
engine, dependency, or asset route. If implementation needs a new component,
record that choice in `project-decisions.md` and model its entity at handoff.

### Boundaries

- Keep the six operations: graph, node, validate, status, history, resolve.
  Leave `reads.mjs`, `changes.mjs`, `driver.mjs`, `queue.mjs`, regional read
  semantics, service routes, and CLI unchanged.
- Preserve ordering: open reads graph, validate, status-all; selection reads node,
  then source status; Refresh reads graph, selected detail, open evidence, then
  findings. State change omits evidence reads. Evidence reads working status,
  HEAD source, HEAD target, then conditional retained basis. History stays explicit.
- Filters, graph modes, bundles, drawer, and pane width cause no reads. Graph
  navigation uses the existing selection action. Preserve Back and obsolete-read
  rejection.
- Keep separate observations and failures (VIEW-D13/D17), exact revisions,
  literal definitions (VIEW-D9), retained history, and evidence agreement rules.
  No writes, judgment, or approval claim.

### Presentation choices

Use full-width global/filter bars, independently scrolling side panes, graph
above definition, and a closed findings drawer. Use a desktop breakpoint near
1280 px. Below it, stack regions in document flow. Make hidden panels truly
hidden with an explicit CSS rule. Keep long values reachable; desktop rows can
scroll horizontally inside their pane, while narrow rows can wrap.

Place evidence in an inline center-column panel that temporarily replaces the
definition area, below the graph. No modal focus trap. Inspect moves focus to
its heading; Close restores the definition and opener, revealing its pane/tab
first, or focuses its owning region if the opener is gone. Keep existing evidence
reads and occurrence choice. Normal exploration keeps graph and definition visible.

Use native labeled controls for type toggles, mode selection, bundles, drawer
tabs, and pane rails. Use keyboard-focusable graph links, visible focus, and
focus-visible titles. Keep complete relationship lists and literal text available
without graph use. At 320 px, use local graph scrolling, not unreadable scaling.

Compact provenance means one summary line and a full disclosure per observation,
not a shared snapshot. The global summary identifies the graph observation only.
Neighborhood structure stays owned by the node read, with graph titles and freshness
marks as separate annotations. Link titles are separate graph annotations; stale, failed, or missing graph data
shows the endpoint ID and explicit state, not a borrowed node field.

Derive attention only from status-all: stale or no reviewed pin. Match exact
source/kind/target and retain pin disagreements or ambiguity as explicit states.
Keep pending status distinct; never translate every non-fresh value to stale.
List marks and its attention toggle use outgoing links. Unavailable attention
stays unknown, not clear; the toggle retains unknown rows with an explanation.
Stale annotations retain their provenance; failed streams supply no current counts.
Keep source-status detail facts separate from these status-all annotations.

Keep whole-graph summary counts as filter controls. Type toggles replace the
single type select; Clear filters restores all types and clears attention filtering.
Top level and map use list membership, including attention filtering; neighborhood
uses only type toggles and always keeps its selected center. Report hidden counts.

Use thresholds 6 and 8 unchanged. Per direction, filter types, order attention
first, bundle non-attention links by kind above 6, then wrap above 8 displayed
nodes. Unknown reviewable links stay individual. Expansion is keyed by selection,
direction, and kind; reset on selection or graph/node observation replacement.
Preserve parallel edges, cycles, direction, and all links in the links pane.

Top-level roots and scope come from the full graph before filtering. Count unique
transitive refining requirements, unique sources of addresses/depends-on links
into root-plus-descendants, and attention edges separately. Use visited sets.
Group by entity; sort cards by descending descendant count, then ID.

Compute map coordinates from the complete graph, not filters, selection, freshness,
or width. Use a fixed logical canvas with entity clusters, numeric refinement
levels, decisions, qualities, and ID order. Use stable entity tie-breaks and
cycle-safe traversal. Collapse refinement cycles for level calculation only; assign
roots level zero and children one plus the maximum parent level. Keep every
original node and edge. Order entities by size, then name. CSS and local
scrolling handle width. Widen restores side panes through labeled rails without
resetting selection. Highlight selected links with text and line styles.

## Risks and design reconciliation

No blocking design question remains. These reference differences are resolved:

- “Only the graph read” governs overview structure; attention is a separately
  attributed freshness annotation, as required elsewhere in the design.
- Mockup map coordinates depend on width. Fixed product coordinates follow the
  stronger design rule and preserve VIEW-D16's CSS-only space adaptation.
- Historical notes that defer overview modes are superseded by confirmed scope.
- Threshold tuning is allowed in prose, but acceptance names 6/8; keep them.
- The mockup's majority bundle status and synthetic stale data are not evidence.

Main risks are focus loss during rerender, hidden CSS overrides, long rows,
large attention sets, and stale cross-read annotations. Test those boundaries,
not every control permutation. Do not claim large-model performance.

## Slice order

1. Baseline and observation-safe pure presentation inputs.
2. B2 shell, compact rows/provenance, evidence placement, and findings drawer.
3. Interactive neighborhood, attention, bundles, and compact wrap.
4. Top-level cards, fixed model map, and Widen graph.
5. Regression, final layout/keyboard checks, documentation, and model handoff.

## Verification budget

Follow VIEW-D21: pure tests for algorithms; reuse existing real-browser tests,
with at most one or two smoke scenarios per main flow. No new read/route means
no new contract or HTTP-policy cases. Keep existing behavior, preservation,
identity, hostile-content, and HTTP safety tests. Record pure-only and manual-only
acceptance evidence and skipped checks honestly. See `steps.md` for execution.
