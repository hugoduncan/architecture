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

Follow the [read boundaries, slice order, risks, and verification budget](plan/execution.md).

Slice 1 pure inputs and the [assertion inventory](plan/assertion-inventory.md) are complete. Slice 2 compact regional provenance is complete. Full-width global/filter bars and compact proposition rows with metadata disclosures and freshness attention marks are implemented. Definition, relationships, and neighborhood now have separate DOM destinations. Evidence now replaces the definition below the graph; entry focuses its heading and Close restores the opener or owning region. The three content panes are placed, with independently scrolling graph and definition slots and links/history on the right. Relationship rows now have compact navigation lines, exact-fact disclosures, and graph-title annotations that update on every graph-region change. Freshness marks and attention-first groups now update on every freshness-region change; exact pins remain in disclosures. Desktop panes now use remaining-viewport sizing instead of the interim 65vh height. A freshness-only attention summary now reports current or explicitly retained stale counts on every regional change. Pure drawer inputs now also supply separate attention and unknown groups, with unavailable current groups kept distinct from valid empty groups. These groups now render with exact freshness facts, separate unknown rows, source/target navigation, and explicit retained-stale labels. They now sit in a native findings drawer, closed by default, with the attention summary visible in its disclosure control. Keyboard opening and evidence Close restoration are verified. Needs attention, Structural, and Freshness now have keyboard-operated tabs; each stream retains its category controls, counts, and separate observation. Close reveals the original findings tab before restoring focus. The desktop drawer scrolls within a 30vh limit; global/filter regions each have a 25vh limit so expanded provenance remains reachable without displacing the panes. The real-browser layout fixture passes open/closed no-page-scroll checks at 1440×900; final model-scale checks remain open. Drawer/tab and rail visibility restoration must stay integrated with evidence Close when those controls are added. Compact-disclosure assertions in app, empty, history, observation, and failure/recovery flows now pass. Focused freshness and ordering checks also pass; the full viewer run now passes (144 Python tests and 96 Node tests), including repaired keyboard relationship selectors. Repeat verification after further UI changes. List type/attention toggles and summary controls are wired without reads. Graph UI wiring and bundle counts remain in slice 3. Regional attention wiring and the affected renderer, facets, findings, evidence, and layout checks are verified. Pure neighborhood ordering, type exclusions, safe bundles, expansion, and wrap thresholds are implemented and tested. A separate neighborhood renderer now consumes these inputs with native endpoint links and bundle buttons with stable control identities, directed text arrows, fixed slots, and separate annotation disclosures. Application render boundaries now preserve graph focus by stable identity across label and order changes, with owning-region fallback for removed controls. Packaged neighborhood CSS now passes real-Chromium checks for fixed widths, compact non-overlap, focus-visible full titles, and narrow local scrolling. The application now uses the interactive neighborhood with full regional inputs, type filtering, and bundle state. The integrated smoke checks directed and parallel edges, cycles, pointer selection, and narrow visibility. Integrated endpoint keyboard navigation and type-filter hidden counts now pass. The application evidence smoke checks now use the compact graph center and retain exact revision, lifecycle, and pending-state comparisons in the list and definition. Integrated bundle Space/Enter activation, expansion reset on selection, and removed-button focus fallback now pass. The neighborhood now has a text-and-line-style status legend for attention, unknown, and other links, including pending-match and bundle limits. Slice 3 is complete. Pure top-level root, scope, and entity-grouped card inputs are implemented and tested. Card membership uses the list filters without changing full-model scopes; counts distinguish hidden roots from absent roots. The standalone top-level card renderer now shows entity groups, full-scope counts, hidden roots, explicit unknown attention, and separate freshness facts. Real-DOM checks pass. Top-level cards now use the application selection action and return to neighborhood mode. A native mode control switches between these two implemented views without reads or selection changes. Overview content has separate graph provenance, including retained and unavailable states. Working/HEAD navigation and filtering pass the existing browser smoke flow. Pure model-map coordinates now use full-graph refinement components, longest-parent levels, stable entity/ID order, and fixed wrapped slots. Cycle, retired-node, input-order, and filter-membership checks pass. Pure map display inputs now preserve fixed coordinates and canvas bounds while filtering nodes and visible-endpoint edges. Selection highlights and full-model outgoing attention remain separate from coordinates; failed freshness retains unknown marks and separate evidence. The standalone map renderer now shows fixed-position native node links, selection marks, full focus-visible titles, outgoing-attention accessible names, hidden counts, and distinct empty states. Real-DOM checks pass. The standalone map now renders directed edges, faint background links, selected-link emphasis, status line styles, and text disclosures with separate freshness facts. Renderer checks cover hidden endpoints, parallel kinds, and self-loops. The application now exposes all three modes. Map selection uses the existing read action and stays in map mode; filtering and selection keep coordinates. Working/HEAD pointer navigation and native focus pass the existing browser smoke flow. Integrated native keyboard mode changes and map Enter selection now pass, including visible focus, selection retention, unchanged observations for mode changes, and Back. Both overview modes now pass the real-browser initial-loading and empty-model checks, including refresh and search. Both overview modes now pass retained-stale failure and explicit recovery checks in the existing browser smoke flow. Widen graph now hides both side panes behind labeled restore rails without rebuilding content. Either rail restores both panes and returns focus to the width control. Evidence Close reveals a collapsed links pane before restoring its opener. Desktop and narrow pointer checks pass. Native keyboard activation of Widen graph and both restore rails now passes, with focus restoration, unchanged selection, map positions, and observations. Full post-layout regression passes: 113 Node tests and 408 Systura Python tests. The long-value layout smoke now covers all three modes, native links, restore rails, and resize selection retention; top-level links wrap long IDs and titles at narrow widths. The user guide now documents B2 navigation and verified evidence limits. The final automated keyboard pass covers controls, graph links, bundles, tabs, evidence Close, and selection retention across 320/1440 px resize. All seven project choices are reconciled with implementation in `project-decisions.md`; no new component entity was introduced. Final automated model-scale measurements pass on the 142-proposition repository snapshot; narrow document scrolling remains long. See slice 5f in `implementation.md` for measurements and acceptance limits. Systura records VIEW-D23–VIEW-D29 now capture the seven choices. VIEW-D24 replaces retired VIEW-D18 while retaining model-summary filters. Working definitions and indexes validate; reviewable links remain unassessed. Working-state orientation and final diff handoff are complete. No full conformance or approval is claimed.

### Presentation choices

Use the [layout and mode rules](plan/layout-and-modes.md) for pane placement,
evidence focus, native controls, overview algorithms, and fixed map coordinates.

Compact provenance means one summary line and a full disclosure per observation,
not a shared snapshot. The global summary identifies the graph observation only.
Neighborhood structure stays owned by the node read, with graph titles and freshness
marks as separate annotations. Link titles are separate graph annotations; stale, failed, or missing graph data
shows the endpoint ID and explicit state, not a borrowed node field.

### Attention classification

Derive attention only from status-all. Preserve CLI status, comparison, reason,
and observation; a matching pin is not approval. Match source/kind/target exactly.
Missing or ambiguous entries and pin disagreement with the displayed edge are
unknown, not clear. Keep source-status detail facts separate.

For a current, uniquely matched reviewable entry with an agreeing pin:

| Entry | Attention | Neighborhood rank | Bundle eligible |
|---|---|---|---|
| `status: stale` | Yes: stale | 1 | No |
| `status: pending`, non-null pin, `comparison: mismatch` | Yes: committed-target mismatch; still pending | 1 | No |
| Null pin, including `status: pending` | Yes: no reviewed pin | 2 | No |
| `status: pending`, non-null pin, `comparison: no-committed-target` | Unknown: no committed target | 3 | No |
| Missing, ambiguous, disagreeing, or unavailable annotation | Unknown; state the cause | 3 | No |
| `status: pending`, non-null pin, `comparison: match` | No under this attention rule; still pending, not fresh | 4 | Yes |
| `status: fresh` | No; not approval | 5 | Yes |
| Non-reviewable edge | Not applicable | 6 | Yes |

Within each rank, sort by kind then endpoint ID. Preserve separate edges.
A bundle must retain its constituent status counts, including pending; do not
label a mixed or pending bundle fresh. Non-reviewable edges never need a pin.

Count each known attention edge once in the drawer and applicable link/scope
counts. Count unknown edges separately; never present a partial known count as
complete. List/map marks and the attention toggle use outgoing edges: retain a
source with a known attention edge or an unknown edge, with an explanation for
unknowns. Exclude a source only when all outgoing edges are known non-attention
(or absent). Thus pending-match alone does not retain a source; pending-missing,
pending-mismatch, and pending-without-committed-target do. Other list filters
still apply. Links-pane groups are Attention, Unknown, then Other, using these
ranks; the drawer's Needs attention tab includes known attention and a separate
unknown group. Freshness category counts still use the unchanged CLI status, so
all pending cases remain in Pending. Structural counts stay separate.

Stale or failed freshness makes current attention unknown. Retained annotations
can show their old classifications and counts only as stale, with provenance;
failed streams supply no current counts. Retain unknown sources under the toggle
and keep unknown reviewable edges individual. Apply this rule before the table.

### Neighborhood endpoint types

Use the graph node with the endpoint ID for a separate type annotation, never
for node-owned relationship fields. Use its type only when the graph region has
`good`, is idle, and is neither stale nor failed. Otherwise the type is unknown;
this includes missing endpoints, no successful graph, waiting, and loading.
Do not borrow a retained type, infer type from ID/kind, or require the graph to
contain the node-read edge. Independent observations need not share a timestamp.

Hide an endpoint row only when its known graph type is disabled. Retain unknown
types even when all type toggles are off. Show “Type unavailable; retained despite
type filters” with the cause (endpoint absent, not loaded, waiting/loading, stale,
or failed) and graph observation state. Do not show a stale title as a fallback.
Keep the selected center and complete links pane regardless of filtering.

Per side, report total node-read relationship rows, rows hidden by known type,
and retained rows with unknown type. Count parallel edges separately. Unknowns
are not hidden; bundling is not type hiding. Show the unknown count even inside
bundles. Apply attention/bundle rules independently of type availability.

Recompute annotations, type membership, counts, and bundle inputs on type-toggle
changes, node replacement, and every graph-region change, including phase,
stale, failure, and recovery with the same `good.result`. No new reads. A current
graph result can annotate retained node detail, with both observations labeled;
it never adds or removes node-read relationships from the complete links pane.

Keep whole-graph summary counts as filter controls. Type toggles replace the
single type select; Clear filters restores all types and clears attention filtering.
Top level and map use list membership, including attention filtering; neighborhood
uses only type toggles and always keeps its selected center. Report hidden counts.

Use thresholds 6 and 8 unchanged. Per direction, filter types, order attention
first by the ranks above, bundle eligible links by kind above 6, then wrap above 8 displayed
nodes. Unknown reviewable links stay individual. Expansion is keyed by selection,
direction, and kind; reset on selection or graph/node observation replacement.
Preserve parallel edges, cycles, direction, and all links in the links pane.
