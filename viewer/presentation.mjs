import {sameEdge, statusEntries, exactStatusEntry} from './basis.mjs';

// Pure representation inputs. Only validated viewer transport values enter here.
// Summary counts cover every facet; entity and lifecycle are also single-value
// select filters. The type filter is a multi-select array with its own match.
const facetNames = ['entity', 'type', 'lifecycle'];
const selectFacets = ['entity', 'lifecycle'];
// The one list of proposition types and graph modes. index.html labels them, and
// app.mjs checks its controls against these lists at start.
export const nodeTypes = ['requirements', 'decisions', 'qualities'];
// Each graph mode names its panel ID.
export const graphModes = ['neighborhood', 'top-level', 'model-map'];

// Group items into a Map by key(item). Groups and members keep first-seen order.
function groupBy(items, key) {
  const groups = new Map();
  for (const item of items) {
    const k = key(item);
    if (groups.has(k)) groups.get(k).push(item);
    else groups.set(k, [item]);
  }
  return groups;
}

// The cleared list filters: every type selected, no facet value, no attention filter.
export function initialFilters() {
  return {entity: '', type: [...nodeTypes], lifecycle: '', attention: false};
}

// `outgoing` is the filter-independent output of outgoingAttention. It carries its
// graph, so a list cannot pair one graph with the attention of another.
export function listItems(outgoing, search, filters) {
  const query = search.trim().toLowerCase();
  const {graph, attention} = outgoing;
  const matches = {
    search: node => node.id.toLowerCase().includes(query)
      || node.title.toLowerCase().includes(query),
    // The empty type selection hides all types.
    type: node => filters.type.includes(node.type),
    ...Object.fromEntries(selectFacets.map(name => [name,
      node => !filters[name] || node[name] === filters[name]])),
    attention: node => !filters.attention || needsAttention(attention[node.id]),
  };
  const items = graph.nodes.filter(node =>
    Object.values(matches).every(match => match(node))
  ).map(node => ({ intent: 'list-item', ...node }));
  // Each exclusion count uses the entire observation, not the filtered list.
  const hidden = Object.fromEntries(Object.entries(matches).map(([name, match]) =>
    [name, graph.nodes.filter(node => !match(node)).length]));
  const facets = Object.fromEntries(selectFacets.map(name => {
    const values = [...new Set(graph.nodes.map(node => node[name]))].sort();
    const selected = filters[name];
    return [name, {values, selected, absent: selected !== '' && !values.includes(selected)}];
  }));
  // The list, the map, and the top-level cards read attention from this one value.
  return { items, outgoing, visible: items.length, total: graph.nodes.length, hidden, facets,
    status: graph.nodes.length === 0 ? 'empty-model' : items.length === 0 ? 'no-match' : 'ready' };
}

export function modelSummary(graph) {
  const facets = Object.fromEntries(facetNames.map(name => {
    const counts = new Map();
    for (const node of graph.nodes) counts.set(node[name], (counts.get(node[name]) ?? 0) + 1);
    return [name, [...counts].sort(([left], [right]) => left < right ? -1 : left > right ? 1 : 0)
      .map(([value, count]) => ({value, count}))];
  }));
  return {...facets, pending: {
    index: graph.nodes.filter(node => node.pending_states.includes('index')).length,
    working: graph.nodes.filter(node => node.pending_states.includes('working')).length,
    notPending: graph.nodes.filter(node => node.pending_states.length === 0).length,
  }};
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
  history: 'list-item', edgeFacts: 'detail',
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

// Membership describes the loaded list only, never relationship validity.
export function listMembership(graph, listed, id) {
  if (!graph?.nodes.some(node => node.id === id)) return 'Not in loaded graph';
  return listed.items.some(node => node.id === id) ? '' : 'Hidden by current filters';
}

// Category state belongs to the caller: missing categories never clear a filter.
function findingList(items, field, selected, categories, priorityMap) {
  const counts = categories.map(value => ({value,
    count: items.filter(item => item[field] === value).length}));
  const matching = selected === '' ? items : items.filter(item => item[field] === selected);
  return {items: prioritize(matching, priorityMap), counts, selected,
    absent: selected !== '' && !categories.includes(selected),
    visible: matching.length, total: items.length, hidden: items.length - matching.length,
    status: items.length === 0 ? 'empty' : matching.length === 0 ? 'no-match' : 'ready'};
}

export function structuralFindings(result, selected = '', priorityMap = priority) {
  const categories = [...new Set(result.diagnostics.map(item => item.severity))];
  return {...findingList(result.diagnostics, 'severity', selected, categories, priorityMap),
    totals: {nodes: result.node_count, edges: result.edge_count,
      reviewable: result.reviewable_count, incomplete: result.incomplete_count}};
}

export function freshnessFindings(result, selected = '', priorityMap = priority) {
  const entries = [...result.dependencies, ...result.addresses];
  return {...findingList(entries, 'status', selected,
    ['pending', 'unassessed', 'stale', 'fresh'], priorityMap),
    diagnostics: result.diagnostics};
}

// Node relationships and status entries remain separate observations. The caller
// owns loading/failure displays and must pass only that region's good result.
export function detailFreshness(edge, statusResult = null) {
  if (!edge.reviewable) return {entries: [], source: null,
    message: 'No freshness stream for this kind.'};
  if (edge.direction === 'incoming') return {entries: [], source: edge.source,
    message: `Freshness belongs to source ${edge.source}`};
  if (!statusResult) return {entries: [], source: null, message: ''};
  const entries = statusEntries(edge, statusResult)
    .map(entry => ({entry, nodePin: edge.pin, disagreement: entry.pin !== edge.pin,
      message: entry.pin !== edge.pin ? 'Reads disagree; refresh.' : ''}));
  return {entries, source: null,
    message: entries.length === 0 ? 'No freshness entry in status read.' : ''};
}

// Keep retained occurrences in CLI order, including distinct states at one revision.
// The observation belongs to the enclosing read, not to an individual occurrence.
export function retainedHistory(result) {
  return {items: result.occurrences.map(occurrence => ({occurrence,
    reference: `${occurrence.id}@${occurrence.revision}`,
    commitCount: occurrence.commits.length})),
  preNumberingCount: result.pre_numbering_commits.length};
}

export function historicalText(result) {
  return result.occurrences.map((occurrence, index) => ({occurrence,
    label: `${occurrence.id}@${occurrence.revision}, occurrence ${index + 1} of ${result.occurrences.length}`,
    historical: true}));
}

// Inputs are successful results from three separate reads, or null when unavailable.
// Keep both values in each row so a renderer can attribute them to their reads.
export function evidenceAgreement(edge, statusResult, sourceResult, targetResult) {
  const matches = statusEntries(edge, statusResult);
  const entry = exactStatusEntry(edge, statusResult);
  const outgoing = sourceResult?.outgoing.find(item => sameEdge(item, edge));
  const row = (value, read, available, statusValue, nodeValue) => ({value, read,
    statusValue, nodeValue, outcome: !available ? 'unavailable'
      : statusValue === nodeValue ? 'agree' : 'disagree'});
  const rows = [
    row('Source committed revision', 'source', entry && sourceResult,
      entry?.source_committed_revision, sourceResult?.node.revision),
    row('Target committed revision', 'target', entry && targetResult,
      entry?.target_committed_revision, targetResult?.node.revision),
    row('Pin', 'source', entry && outgoing, entry?.pin, outgoing?.pin),
    row('Edge key', 'source', entry && sourceResult,
      entry ? true : undefined, sourceResult ? Boolean(outgoing) : undefined),
  ];
  return {entry, rows,
    reason: !statusResult ? 'Status read unavailable' : matches.length === 0
      ? 'Edge not found in this status read' : matches.length > 1
        ? 'Ambiguous edge in this read' : '',
    result: rows.some(item => item.outcome === 'disagree') ? 'Evidence disagrees'
      : rows.some(item => item.outcome === 'unavailable') ? 'Evidence incomplete'
        : 'Evidence reads agree on revisions and pin.',
    note: 'This does not prove identical text or approval.'};
}

// Only current status supplies the message decision. Retained status is for facts,
// not for deciding whether the latest basis request was skipped.
export function basisMessage(basis, currentStatus, currentEntry) {
  if (basis.good && basis.phase === 'idle' && !basis.failure && basis.stale) {
    return currentEntry?.pin === null
      ? 'Basis not read again: the status entry has no pin.'
      : 'Basis not read again: no single status entry for this edge.';
  }
  if (basis.failure) return 'Basis unavailable';
  if (currentStatus && !currentEntry) {
    return 'Basis unavailable: no single status entry for this edge.';
  }
  if (currentEntry?.pin === null) return 'No pin. There is no retained basis to compare.';
  if (!currentStatus && basis.phase === 'idle') {
    return 'Basis unavailable: no single status entry for this edge.';
  }
  return '';
}

// A choice identifies an exact occurrence by its complete commit list, not its
// position. Call only for a successful basis read; failures retain the old view.
export function basisSelection(result, previousResult = null, chosenCommits = null) {
  const key = occurrence => JSON.stringify(occurrence.commits);
  const items = result.occurrences;
  const sameReference = previousResult?.id === result.id &&
    previousResult?.revision === result.revision;
  const previousKeys = previousResult?.occurrences.map(key).sort();
  const unchanged = sameReference &&
    JSON.stringify(previousKeys) === JSON.stringify(items.map(key).sort());
  const selected = items.length === 1 ? items[0] : unchanged && chosenCommits
    ? items.find(item => key(item) === JSON.stringify(chosenCommits)) ?? null : null;
  return {selected, chosenCommits: selected ? [...selected.commits] : null,
    message: !items.length ? 'No retained occurrences.' : !selected
      ? 'Choose a retained occurrence.' : !selected.exact_available
        ? 'Exact content unavailable for this occurrence.' : '',
    content: selected?.exact_available ? selected.content : null};
}

// The caller supplies the uniquely matched status entry (or null). Keep working
// flags separate from HEAD fields; unavailable reads must not borrow those fields.
export function evidenceDetails(edge, entry, sourceResult, targetResult) {
  const endpoint = (role, result) => ({id: edge[role],
    committed: result ? {read: role, state: 'head', revision: result.node.revision,
      lifecycle: result.node.lifecycle, content: result.content} : null,
    pending: entry ? {read: 'status', state: 'working', value: entry[`${role}_pending`]} : null,
    message: entry?.[`${role}_pending`]
      ? 'Uncommitted changes; committed content shown' : '',
    unavailable: result ? '' : 'Committed endpoint unavailable.'});
  return {edge, facts: entry ? {read: 'status', state: 'working', entry} : null,
    question: edge.kind === 'depends-on'
      ? 'Is the source valid and applicable under this target revision?'
      : edge.kind === 'addresses'
        ? 'Is this decision appropriate for this requirement revision?' : '',
    judgmentNote: 'This viewer records no judgment.',
    sourceNote: 'Authored review notes are part of the definition text. The viewer does not classify them.',
    source: endpoint('source', sourceResult), target: endpoint('target', targetResult)};
}

// One availability rule for every regional read. Only a current region supplies
// current values; other states give a cause that names the read.
export function regionAvailability(region, name) {
  const state = region?.failure ? 'failed' : region?.phase === 'waiting' ? 'waiting'
    : region?.phase === 'loading' ? 'loading' : region?.stale ? 'stale'
      : !region?.good ? 'not loaded' : 'current';
  return {state, cause: state === 'current' ? ''
    : state === 'not loaded' ? `${name} not loaded` : `${name} read ${state}`};
}

// The attention groups in display and sort order. Each classification has a
// group and a rank inside that group (0 first).
export const attentionGroupOrder = ['attention', 'unknown', 'other'];

// The flagged groups and the count noun of each, in display order: the drawer
// shows them, summaries count them, and their links never bundle. Every other
// group is unflagged.
const flaggedNouns = {attention: 'need attention', unknown: 'unknown'};
const flaggedGroups = Object.keys(flaggedNouns);

// One rule: flagged links stay individual; only unflagged links bundle.
function bundleEligible(attention) {
  return !flaggedGroups.includes(attention.group);
}

// Attention is a status-all annotation, not a structural or approval verdict.
function attentionValue(entry) {
  if (entry.pin === null) return {group: 'attention', rank: 1,
    message: 'No reviewed pin'};
  if (entry.status === 'stale' || (entry.status === 'pending' && entry.comparison === 'mismatch')) {
    return {group: 'attention', rank: 0, message: entry.status === 'pending'
      ? 'Pending; committed-target mismatch' : 'Stale'};
  }
  if (entry.status === 'pending' && entry.comparison === 'no-committed-target') {
    return unknownAttention('No committed target');
  }
  if (entry.status === 'pending' && entry.comparison === 'match') {
    return {group: 'other', rank: 0, message: 'Pending; committed target matches'};
  }
  if (entry.status === 'fresh') return {group: 'other', rank: 1,
    message: 'Fresh; not approval'};
  return unknownAttention('Unclassified freshness entry');
}

function unknownAttention(message) {
  return {group: 'unknown', rank: 0, message};
}

// One result shape for every edge. `status` is the count key: the CLI status of
// the matched entry, `not-reviewable`, or `unavailable` with no unique entry.
function edgeAttention(edge, region) {
  if (!edge.reviewable) return {group: 'other', rank: 2, message: 'Not reviewable',
    entry: null, observation: null, status: 'not-reviewable', retained: null};
  const observation = region?.good?.observation ?? null;
  const entries = statusEntries(edge, region?.good?.result);
  const entry = entries.length === 1 ? entries[0] : null;
  const matched = !entry ? unknownAttention(entries.length ? 'Ambiguous freshness entry'
    : 'Missing freshness entry') : entry.pin !== edge.pin
    ? unknownAttention('Pin disagreement; refresh') : attentionValue(entry);
  const unavailable = regionAvailability(region, 'Freshness').cause;
  return {...(unavailable ? unknownAttention(unavailable) : matched), entry, observation,
    status: entry?.status ?? 'unavailable', retained: unavailable && region?.good ? {...matched, stale: true} : null};
}

// Attention order: group position, then rank in the group, then kind, then a
// caller-supplied tie comparison. The links pane, the neighborhood, and the
// findings drawer share it.
function attentionComparator(attentionOf, tie) {
  const position = item => attentionGroupOrder.indexOf(attentionOf(item).group);
  return (a, b) => position(a) - position(b) || attentionOf(a).rank - attentionOf(b).rank
    || a.edge.kind.localeCompare(b.edge.kind) || tie(a, b);
}

function tally(items) {
  const count = group => items.filter(item => item.group === group).length;
  return {items, ...Object.fromEntries(flaggedGroups.map(group => [group, count(group)]))};
}

// One rule: a summary needs attention when it has a link in a flagged group.
export function needsAttention(summary) {
  return flaggedGroups.some(group => summary[group] > 0);
}

function attentionSummary(edges, region) {
  // Duplicate rows in an observation do not inflate edge counts. Ambiguous status
  // entries still yield unknown, rather than an arbitrary classification.
  const unique = edges.filter((edge, index) =>
    edges.findIndex(candidate => sameEdge(candidate, edge)) === index);
  return tally(unique.map(edge => ({edge, ...edgeAttention(edge, region)})));
}

const findingsOrder = attentionComparator(item => item, (a, b) =>
  a.edge.source.localeCompare(b.edge.source) || a.edge.target.localeCompare(b.edge.target));

// Drawer totals use status-all itself, never graph membership or structural counts.
export function findingsAttention(region) {
  const result = region?.good?.result;
  const edges = result ? [...result.dependencies, ...result.addresses]
    .map(entry => ({...entry, reviewable: true})) : [];
  const {state} = regionAvailability(region, 'Freshness');
  const available = state === 'current';
  const summary = attentionSummary(edges, region);
  // Retained rows use the stale classification that edgeAttention keeps for an
  // unavailable region; they are not a current verdict.
  const retained = !available && result ? tally(summary.items.map(item => ({
    edge: item.edge, entry: item.entry, observation: item.observation, ...item.retained}))) : null;
  // Keep unavailable current groups distinct from valid empty groups.
  const groups = value => value ? flaggedGroups.map(group => ({
    group, items: value.items.filter(item => item.group === group).sort(findingsOrder)
  })) : null;
  return {observation: region?.good?.observation ?? null,
    groups: available ? groups(summary) : null, retainedGroups: groups(retained),
    message: `Freshness observation (${state}): ${available ? attentionCounts(summary)
      : 'current attention counts unavailable'}.` + (retained
      ? ` Retained stale counts: ${attentionCounts(retained)}.` : '')};
}

// One count text for every attention summary: one part for each flagged group.
// The subject names the counted links (for example "outgoing links") in the
// first part; callers add their own prefix.
export function attentionCounts(summary, subject = '') {
  const noun = subject ? `${subject} ` : '';
  return flaggedGroups.map((group, index) =>
    `${summary[group]} ${index === 0 ? noun : ''}${flaggedNouns[group]}`).join('; ');
}

// Per-source attention for one graph and freshness read. It does not depend on
// search or filters, so callers compute it once for each read. Edges are grouped
// by source in one pass. The result carries the graph it came from, so a list
// cannot pair one graph with the attention of another. The viewer contract
// requires each edge source to be a graph node.
export function outgoingAttention(graph, region) {
  const bySource = new Map(graph.nodes.map(node => [node.id, []]));
  for (const edge of graph.edges) bySource.get(edge.source).push(edge);
  return {graph, attention: Object.fromEntries(graph.nodes.map(node =>
    [node.id, attentionSummary(bySource.get(node.id), region)]))};
}

// The classified item of one graph edge in the outgoing value. attentionSummary
// removes duplicate links from each source, so the item is matched by sameEdge.
function classifiedItem(outgoing, edge) {
  return outgoing.attention[edge.source].items.find(item => sameEdge(item.edge, edge));
}

// A short reference to the read; the region observation block shows the full
// provenance and diagnostics once.
function observationReference(value) {
  return value ? {state: value.state, head: value.head, loadedAt: value.loadedAt} : null;
}

// Displayed freshness facts: one shape for every annotation disclosure. Sort and
// bundle fields stay internal.
export function freshnessFacts(attention) {
  const retained = attention.retained;
  return {message: attention.message, observation: observationReference(attention.observation),
    // Use the one count key: a non-reviewable edge has no freshness stream to miss.
    'CLI status': attention.status,
    'retained classification': retained
      ? {group: retained.group, message: retained.message, stale: true} : null};
}

// Displayed graph-annotation facts, separate from freshness provenance.
export function graphFacts(annotation) {
  return {title: annotation.title, type: annotation.type,
    observation: observationReference(annotation.observation), cause: annotation.cause || null};
}

// These fields belong to the graph observation, never to the node-read edge.
export function endpointAnnotation(id, region) {
  const unavailable = regionAvailability(region, 'Graph').cause;
  const node = !unavailable ? region.good.result.nodes.find(item => item.id === id) : null;
  const cause = unavailable || (!node ? 'Endpoint absent from graph' : '');
  return {id, title: node?.title ?? null, type: node?.type ?? null,
    observation: region?.good?.observation ?? null, cause};
}

// Keep complete node-owned rows separate from the filtered graph inputs. Count
// relationship rows, not endpoint IDs: parallel edges must remain visible.
function neighborhoodMembership(input, graphRegion, types) {
  const side = direction => {
    const complete = input[direction].map(edge => {
      const annotation = endpointAnnotation(edge.endpoint, graphRegion);
      return {edge, annotation, hidden: annotation.type !== null
        && !types.includes(annotation.type)};
    });
    return {items: complete.filter(row => !row.hidden),
      total: complete.length, hidden: complete.filter(row => row.hidden).length,
      unknown: complete.filter(row => row.annotation.type === null).length};
  };
  return {center: input.node, incoming: side('incoming'), outgoing: side('outgoing')};
}

// Local graph interaction values only; callers retain ownership of read actions.
export function graphViewState() {
  return {mode: 'neighborhood', selected: null, expanded: [],
    graphObservation: null, nodeObservation: null};
}

// The one encoding of an expanded-bundle key.
function bundleKey(selected, direction, kind) {
  return JSON.stringify([selected, direction, kind]);
}

// A transition that changes nothing keeps the values that the renders key on:
// the neighborhood keys on selected and expanded (the same array), and the model
// map keys on selected.
export function graphViewTransition(state, action) {
  switch (action.type) {
    case 'mode':
      if (!graphModes.includes(action.mode)) {
        throw new RangeError(`Unknown graph mode: ${action.mode}`);
      }
      return action.mode === state.mode ? state : {...state, mode: action.mode};
    case 'select': {
      const mode = action.origin === 'top-level' ? 'neighborhood' : state.mode;
      if (action.id === state.selected) return mode === state.mode ? state : {...state, mode};
      return {...state, selected: action.id, mode, expanded: []};
    }
    case 'observations':
      // Pass region.good, not region or good.result: a new successful read resets
      // expansion even for the same result; stale/loading transitions do not.
      return action.graph === state.graphObservation && action.node === state.nodeObservation
        ? state : {...state, graphObservation: action.graph, nodeObservation: action.node,
          expanded: []};
    case 'expand': {
      if (!['incoming', 'outgoing'].includes(action.direction)) {
        throw new RangeError(`Unknown bundle direction: ${action.direction}`);
      }
      const key = bundleKey(state.selected, action.direction, action.kind);
      return state.expanded.includes(key) ? state
        : {...state, expanded: [...state.expanded, key]};
    }
    default:
      throw new RangeError(`Unknown graph action: ${action.type}`);
  }
}

// view: the selection and the expanded bundle keys of the graph state.
function graphBundleExpanded({selected, expanded}, direction, kind) {
  return expanded.includes(bundleKey(selected, direction, kind));
}

// A side bundles one kind's bundle-eligible rows when it has more than this many.
const bundleThreshold = 6;
// A side wraps into two slot columns when it shows more than this many nodes.
const wrapThreshold = 8;

// Links-pane and neighborhood order: attention order, then endpoint.
// Items keep their other fields, so a renderer can carry its rows through.
const linksOrder = attentionComparator(item => item.attention,
  (a, b) => a.edge.endpoint.localeCompare(b.edge.endpoint));

// The classification of each link of one detail input for one freshness read.
// The value carries its input, so the rows and the classification come from the
// same detail input. The links pane and the neighborhood order their rows from
// it, so a bundle expansion or a type filter change does not classify the links
// again.
export function linkAttention(input, freshnessRegion) {
  return {input, attention: new Map([...input.incoming, ...input.outgoing]
    .map(edge => [edge, edgeAttention(edge, freshnessRegion)]))};
}

export function orderByAttention(items, links) {
  return items.map(item => {
    const attention = links.attention.get(item.edge);
    if (!attention) throw new Error('Link is not in the classified detail input.');
    return {...item, attention};
  }).sort(linksOrder);
}

// Replace each unexpanded large group of bundle-eligible rows of one kind with a
// bundle at the position of its first row. Other rows stay endpoints, in order.
function bundleRows(rows, direction, view) {
  const eligible = groupBy(rows.filter(row => bundleEligible(row.attention)),
    row => row.edge.kind);
  const bundled = kind => eligible.get(kind)?.length > bundleThreshold
    && !graphBundleExpanded(view, direction, kind);
  const emitted = new Set();
  const nodes = [];
  for (const row of rows) {
    const kind = row.edge.kind;
    if (!bundleEligible(row.attention) || !bundled(kind)) {
      nodes.push({type: 'endpoint', direction, ...row});
      continue;
    }
    if (emitted.has(kind)) continue;
    emitted.add(kind);
    const group = eligible.get(kind);
    const statusCounts = {};
    for (const item of group) {
      const {status} = item.attention;
      statusCounts[status] = (statusCounts[status] ?? 0) + 1;
    }
    nodes.push({type: 'bundle', direction, kind, count: group.length, statusCounts,
      unknownTypes: group.filter(item => item.annotation.type === null).length});
  }
  return nodes;
}

// Compose node-owned membership with independent freshness annotations. Bundles
// keep their counts and status counts; expansion shows their rows. A bundle never
// stands for a majority verdict. view holds only the graph-state values that the
// layout reads: {selected, expanded}. links is the linkAttention value of the
// detail input.
export function neighborhoodLayout(links, graphRegion, types, view) {
  const membership = neighborhoodMembership(links.input, graphRegion, types);
  const side = direction => {
    const member = membership[direction];
    const nodes = bundleRows(orderByAttention(member.items, links), direction, view);
    const compact = nodes.length > wrapThreshold;
    return {total: member.total, hidden: member.hidden, unknown: member.unknown,
      nodes: nodes.map((node, index) => ({...node,
        column: compact ? index % 2 : 0, row: compact ? Math.floor(index / 2) : index})),
      compact};
  };
  return {center: membership.center, incoming: side('incoming'), outgoing: side('outgoing')};
}

// Structure is computed before list filtering, once for each graph and freshness
// read. Scope attention reuses the per-source items of the outgoing value, so the
// list, the map, and the cards share one classification. Freshness remains a
// separate annotation; a partial known attention count must retain its unknown count.
export function topLevelScopes(outgoing) {
  const {graph} = outgoing;
  // Per-source items are already deduplicated; a Set keeps each item once when the
  // graph repeats a link.
  const scopeAttention = links => {
    const items = new Set(links.map(edge => classifiedItem(outgoing, edge)));
    return tally([...items]);
  };
  const {children} = requirementRefinements(graph);
  // Sources of refines links have a parent, so they are not roots.
  const refining = new Set(graph.edges.filter(edge => edge.kind === 'refines')
    .map(edge => edge.source));
  const items = graph.nodes
    .filter(node => node.type === 'requirements' && node.lifecycle === 'active'
      && !refining.has(node.id))
    .map(node => {
      const scope = reachable(node.id, id => children.get(id));
      const links = graph.edges.filter(edge =>
        edge.reviewable && scope.has(edge.target));
      return {node, descendantCount: scope.size - 1,
        sourceCount: new Set(links.map(edge => edge.source)).size,
        attention: scopeAttention(links)};
    })
    .sort((a, b) => a.node.entity.localeCompare(b.node.entity) ||
      b.descendantCount - a.descendantCount || a.node.id.localeCompare(b.node.id));
  return {outgoing, items};
}

// Filter root cards only after full-model scope calculation. A hidden parent
// must not promote a visible descendant to a root or reduce a scope count.
// The scopes and the list must come from the same outgoing-attention value.
export function topLevelCards(scoped, listed) {
  if (scoped.outgoing !== listed.outgoing) throw new Error('Top-level scopes and list use different reads.');
  const {graph} = scoped.outgoing;
  const scopes = scoped.items;
  const visibleIds = new Set(listed.items.map(item => item.id));
  const shown = scopes.filter(card => visibleIds.has(card.node.id));
  const groups = groupBy(shown, card => card.node.entity);
  const visible = shown.length;
  return {groups: [...groups].map(([entity, cards]) => ({entity, cards})),
    total: scopes.length, visible, hidden: scopes.length - visible,
    status: graph.nodes.length === 0 ? 'empty-model'
      : scopes.length === 0 ? 'no-roots' : visible === 0 ? 'no-match' : 'ready'};
}

// The refinement relation between requirements: refines links whose two
// endpoints are requirements. parents maps a source to its targets, children a
// target to its sources; each requirement ID has an entry in both.
function requirementRefinements(graph) {
  const ids = graph.nodes.filter(node => node.type === 'requirements').map(node => node.id);
  const parents = new Map(ids.map(id => [id, new Set()]));
  const children = new Map(ids.map(id => [id, new Set()]));
  for (const edge of graph.edges) {
    if (edge.kind !== 'refines' || !parents.has(edge.source) || !parents.has(edge.target)) continue;
    parents.get(edge.source).add(edge.target);
    children.get(edge.target).add(edge.source);
  }
  return {parents, children};
}

// The IDs reachable from start through next, start included. Iterative traversal
// bounds cycles without a call-stack limit.
function reachable(start, next) {
  const seen = new Set();
  const pending = [start];
  while (pending.length) {
    const current = pending.pop();
    if (seen.has(current)) continue;
    seen.add(current);
    pending.push(...next(current) ?? []);
  }
  return seen;
}

// Collapse mutually reachable requirements for levels only; original nodes and
// edges stay intact.
function refinementLevels(graph) {
  const {parents} = requirementRefinements(graph);
  const ancestors = new Map([...parents.keys()].map(id =>
    [id, reachable(id, current => parents.get(current))]));
  const componentOf = new Map();
  const components = [];
  for (const id of [...parents.keys()].sort()) {
    if (componentOf.has(id)) continue;
    const members = [...ancestors.get(id)].filter(other => ancestors.get(other).has(id));
    const component = {members, parents: new Set(), level: null};
    components.push(component);
    for (const member of members) componentOf.set(member, component);
  }
  for (const [id, ids] of parents) {
    const component = componentOf.get(id);
    for (const parent of ids) {
      const target = componentOf.get(parent);
      if (target !== component) component.parents.add(target);
    }
  }
  let remaining = components.length;
  while (remaining) {
    for (const component of components) {
      if (component.level !== null || [...component.parents].some(parent => parent.level === null)) continue;
      component.level = Math.max(-1, ...[...component.parents].map(parent => parent.level)) + 1;
      remaining -= 1;
    }
  }
  return new Map([...componentOf].map(([id, component]) => [id, component.level]));
}

// Map geometry in fixed logical pixels, not viewport sizes. The renderer sizes
// nodes and headings from these values, so edge anchors stay on the nodes.
const mapNode = {width: 180, height: 80, anchorY: 20};
const mapSlot = 200, mapRow = 100, mapColumns = 4, mapInset = 20, mapTop = 48;
const mapClusterGap = 20;
const mapClusterWidth = 2 * mapInset + (mapColumns - 1) * mapSlot + mapNode.width;
const mapClusterStep = mapClusterWidth + mapClusterGap;
// Link curves: each parallel link of one source and target pair bends further,
// a self-loop rises above its node, and an open arrowhead marks the target.
const mapCurve = {bend: 30, parallelStep: 8, loopRise: 70, arrowLength: 6, arrowHalfWidth: 5};

// SVG path data from start to end. Distinct parallel indexes give distinct paths.
function mapLinkPath(start, end, parallelIndex, selfLoop) {
  const {x: x1, y: y1} = start;
  const {x: x2, y: y2} = end;
  const bend = mapCurve.bend + parallelIndex * mapCurve.parallelStep;
  const rise = selfLoop ? mapCurve.loopRise : 0;
  const {arrowLength: length, arrowHalfWidth: half} = mapCurve;
  return `M ${x1} ${y1} C ${x1 + bend} ${y1 - rise}, ${x2 - bend} ${y2 - rise}, ${x2} ${y2}`
    + ` M ${x2 - length} ${y2 - half} L ${x2} ${y2} L ${x2 - length} ${y2 + half}`;
}

// Coordinates use the full graph only, once for each graph read. modelMap filters
// the returned nodes without packing gaps.
export function modelMapLayout(graph) {
  const levels = refinementLevels(graph);
  const entities = groupBy(graph.nodes, node => node.entity);
  let height = 0;
  const clusters = [...entities].sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0]))
    .map(([entity, nodes], index) => {
      const lastLevel = Math.max(-1, ...nodes.filter(node => levels.has(node.id)).map(node => levels.get(node.id)));
      const rowOf = node => levels.get(node.id) ?? (lastLevel + (node.type === 'decisions' ? 1 : 2));
      const rows = groupBy(nodes, rowOf);
      let y = mapTop;
      const positioned = [];
      for (const [, items] of [...rows].sort((a, b) => a[0] - b[0])) {
        items.sort((a, b) => a.id.localeCompare(b.id)).forEach((node, slot) => {
          positioned.push({node,
            x: index * mapClusterStep + mapInset + (slot % mapColumns) * mapSlot,
            y: y + Math.floor(slot / mapColumns) * mapRow});
        });
        y += Math.ceil(items.length / mapColumns) * mapRow;
      }
      height = Math.max(height, y);
      return {entity, x: index * mapClusterStep, width: mapClusterWidth, nodes: positioned};
    });
  return {graph, clusters, node: {width: mapNode.width, height: mapNode.height},
    width: clusters.length ? clusters.length * mapClusterStep - mapClusterGap : 0, height};
}

// Membership and annotations never repack the full-model coordinate canvas.
// Outgoing attention comes from the list input, which counts it before filtering,
// so hidden targets do not clear marks. The list and the map share one value: node
// marks and link attention both come from it, so they use one freshness read and
// links are classified once for each read. The layout and the list must come from
// the same graph.
export function modelMap(layout, listed, selectedId) {
  const {graph, ...geometry} = layout;
  if (graph !== listed.outgoing.graph) throw new Error('Map layout and list use different graphs.');
  const {attention} = listed.outgoing;
  const classifiedLink = edge => {
    const {edge: _, ...value} = classifiedItem(listed.outgoing, edge);
    return value;
  };
  const visibleIds = new Set(listed.items.map(item => item.id));
  const clusters = geometry.clusters.map(cluster => ({...cluster,
    nodes: cluster.nodes.filter(item => visibleIds.has(item.node.id)).map(item => ({...item,
      selected: item.node.id === selectedId, attention: attention[item.node.id]}))}));
  const visible = clusters.reduce((count, cluster) => count + cluster.nodes.length, 0);
  const endpoints = new Map(clusters.flatMap(cluster => cluster.nodes)
    .map(item => [item.node.id, item]));
  const parallelCounts = new Map();
  const edges = graph.edges.filter(edge => endpoints.has(edge.source) && endpoints.has(edge.target))
    .map(edge => {
      // Links leave the source's right side and enter the target's left side.
      const start = {x: endpoints.get(edge.source).x + mapNode.width,
        y: endpoints.get(edge.source).y + mapNode.anchorY};
      const end = {x: endpoints.get(edge.target).x, y: endpoints.get(edge.target).y + mapNode.anchorY};
      const pair = JSON.stringify([edge.source, edge.target]);
      const parallelIndex = parallelCounts.get(pair) ?? 0;
      parallelCounts.set(pair, parallelIndex + 1);
      return {edge,
        path: mapLinkPath(start, end, parallelIndex, edge.source === edge.target),
        selected: edge.source === selectedId || edge.target === selectedId,
        attention: classifiedLink(edge)};
    });
  return {...geometry, clusters, edges, total: graph.nodes.length, visible,
    hidden: graph.nodes.length - visible,
    status: graph.nodes.length === 0 ? 'empty-model' : visible === 0 ? 'no-match' : 'ready'};
}
