// Pure representation inputs. Only validated viewer transport values enter here.
export function listItems(graph, search = '') {
  const query = search.trim().toLowerCase();
  const items = graph.nodes.filter(node =>
    node.id.toLowerCase().includes(query) || node.title.toLowerCase().includes(query)
  ).map(node => ({ intent: 'list-item', ...node }));
  return { items, visible: items.length, total: graph.nodes.length,
    status: graph.nodes.length === 0 ? 'empty-model' : items.length === 0 ? 'no-match' : 'ready' };
}

export function observation(result, loadedAt) {
  return { repository: result.repository, head: result.head, state: result.state,
    scope: result.scope, pending: result.pending, loadedAt,
    diagnostics: result.diagnostics,
    diagnosticCoverage: result.scope === 'node'
      ? 'Diagnostics cover the selected source ID, not the complete neighborhood.'
      : result.scope === 'complete' ? 'Diagnostics cover the complete graph read.'
      : 'Diagnostic scope is unavailable; no complete graph or node coverage is claimed.' };
}

export function relationship(edge, direction) {
  return { ...edge, direction,
    pinLabel: edge.pin !== null ? edge.pin
      : edge.reviewable ? 'Missing reviewable pin' : 'Not applicable (non-reviewable)',
    meaning: edge.kind === 'refines' ? 'Child-to-parent' : '',
    endpoint: direction === 'incoming' ? edge.source : edge.target };
}

export function detail(result, loadedAt) {
  // No graph input: detail fields, edges, and provenance belong to this read alone.
  return { intent: 'detail', node: result.node, content: result.content,
    observation: observation(result, loadedAt),
    incoming: result.incoming.map(edge => relationship(edge, 'incoming')),
    outgoing: result.outgoing.map(edge => relationship(edge, 'outgoing')) };
}
