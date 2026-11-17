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

// Defaults are passed by the owning region, not inherited from a context store.
export const regionIntents = Object.freeze({
  summary: 'overview', propositions: 'list-item', detail: 'detail',
  findings: 'list-item', evidence: 'review',
});
export const nestedIntents = Object.freeze({
  neighborhood: 'overview', history: 'list-item', edgeFacts: 'detail',
  basisOccurrences: 'list-item', sourcePane: 'detail', basisPane: 'detail',
  currentPane: 'detail',
});

const supportedIntents = {
  proposition: ['overview', 'list-item', 'detail', 'review'],
  relationship: ['overview', 'list-item', 'detail', 'review'],
  finding: ['list-item', 'detail'],
  occurrence: ['list-item', 'detail'],
};

export function representation(kind, regionDefault, override) {
  const requested = override ?? regionDefault;
  const supported = supportedIntents[kind]?.includes(requested) === true;
  return {intent: supported ? requested : 'list-item', fallback: !supported,
    diagnostic: supported ? ''
      : `Unsupported representation: ${requested} for ${kind}; list item shown.`};
}

// Emphasis never rewrites the supplied domain observation or its controls.
export function priority({failed = false, severity, status, disagreement = false,
  stale = false} = {}) {
  if (failed || severity === 'error' || status === 'stale' || status === 'pending'
      || disagreement) return 'high';
  if (status === 'unassessed' || severity === 'incomplete' || stale) return 'medium';
  return 'low';
}

export function prioritize(items, priorityMap = priority) {
  const rank = {high: 0, medium: 1, low: 2};
  return items.map(item => ({item, priority: priorityMap(item)}))
    .sort((left, right) => rank[left.priority] - rank[right.priority]);
}
