# Layout and graph-mode implementation

Part of the [implementation plan](../plan.md).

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

## Overview algorithms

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


Map slots use logical pixels: entity columns are 840 units apart, clusters are
820 units wide, and nodes use four columns at 200-unit spacing with 100-unit
row spacing. Rows wrap without changing refinement levels. Missing refinement
endpoints do not add a level; only requirement-to-requirement edges set levels.
Cross-entity refinement participates in the full-graph level calculation. These
are presentation constants, not a large-model performance guarantee.
