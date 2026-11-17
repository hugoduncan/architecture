# Exploration and observations

Provide a searchable proposition list and selected detail region. Search by ID or
title. Include isolated and retired nodes; show visible/total counts and clear-search.
Detail shows supplied identity, entity, type, revision, lifecycle, location, pending
state, committed reference, and definition text. Render text literally, not as HTML.

Use only the selected `node --content` result for detail fields, definition text,
and incoming/outgoing relationships. Use `graph` for the list and its counts; do not
merge its edges or node fields into detail. If the observations differ after an
external edit, retain each result with its own provenance. The detail neighborhood
has the node read's restricted scope, not the graph read's complete scope.

Show incoming and outgoing relationships with source, target, kind, direction, and
stored pin. Distinguish an absent reviewable pin from a kind that takes no pin.
Keep different kinds separate. Explain Refines as child-to-parent. Endpoint controls
select the corresponding proposition; a Back control restores the prior selection.
Traversal can reveal a search-hidden endpoint without describing it as missing.
For traversal and Back, request the endpoint by ID even if it is absent from the
loaded graph. On success, show its detail with a “not in loaded list” label; do not
add it to graph counts or imply the graph was refreshed. Use endpoint IDs from the
node result, not titles or revisions borrowed from the graph. If the CLI returns
`unknown-id`, show that the endpoint was not found in that read, keep Back and
Refresh available, and do not show the previous detail as the requested endpoint.
Other read failures retain their distinct error states.

Use shared proposition IDs and direct representation inputs for `list-item` and
`detail`; do not introduce a general context framework. Layout and emphasis must
not change model meaning. Use native keyboard controls, visible focus, labelled
regions, and announced loading/error status.

## Observations and failures

Show repository, captured HEAD, working state, scope, and last-loaded status for each
result. Graph and detail are separate observations, not an atomic snapshot. Refresh
reloads the graph and requests the selected detail by ID, even if the ID is absent
from the replacement graph. Preserve selection on a successful node read; only
`unknown-id` establishes that the selection was not found in that observation.
Graph absence alone does not establish removal. Invalidate old detail while
replacing its graph; identify a removed selection without presenting old content
as current.
Late responses must not replace a newer selection or refresh.

Distinguish initial loading, valid empty model, no matches, unavailable CLI,
unsupported/malformed output, CLI failure, and service disconnection. A failed refresh
may retain data only with an explicit stale label and retry action. Show supplied
diagnostics separately; never turn a failure into an empty model, derive freshness
from graph pins, or display an approval verdict.

