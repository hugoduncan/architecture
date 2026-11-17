# Exploration and findings: State, filters, and overview

Part of [exploration and findings](../exploration-and-findings.md). The task-014
exploration rules apply.

## State selection

One control selects “Working tree” (default) or “Committed (HEAD)”. It applies to
graph, validate, status --all, node, and status ID reads. Every observation shows
its state in one block at the start of the part that it supplies (see
[read-state label](../semantic-presentation/representation-selection.md#read-state-label)).
Pending propositions show their pending states (`index`, `working`) as text. A
proposition with no committed revision shows “No committed reference”. History
and evidence reads keep fixed states and say so.

## Facet filters and counts

Filters: entity, type, and lifecycle. Each is a select with “All” and the values
in the loaded graph. Filters combine with search by AND. The list shows “Showing V
of T”, the number hidden by each active filter and by search, and “Clear all filters”.
Each hidden count is the number of propositions that this filter or search alone
excludes. Counts can overlap, so their sum can exceed T − V. If a selected value is
absent after refresh, keep the filter and state that the value is not in the loaded
graph. Filters never change source data, T, or model-summary counts.

## Overview

**Model summary.** Counts by entity, type, lifecycle, and pending state, over the
whole graph observation. Each entity, type, and lifecycle count is a control that
applies that facet filter. The pending-state counts are `index`, `working`, and
“Not pending”: the propositions whose `pending_states` list contains that value, or
is empty. Pending-state counts are text, not controls. There is no pending filter.

**Neighborhood diagram.** A non-interactive SVG inside the detail region, built
only from the node observation. The selected proposition is in the center column.
Incoming sources are on the left; outgoing targets are on the right. Sort by kind,
then ID. Each edge key is a separate arrow labeled with its kind and pin. The center
node is the `overview` representation of the selected proposition, from the node
observation. Each source and target is an ID label, not a proposition
representation, because node edges supply only source, kind, target, pin, and
reviewable. Do not borrow fields from the graph observation. The layout is
deterministic, with no layout engine and no cap on edge count. A text alternative
states the incoming and outgoing counts and refers to the relationship lists for
navigation. At narrow widths, the diagram can be replaced by a text note; the lists
stay.
