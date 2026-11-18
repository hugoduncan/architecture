import test from 'node:test';
import assert from 'node:assert/strict';
import { listItems, outgoingAttention, detail, observation, modelSummary, listMembership, initialFilters } from '../presentation.mjs';

const huge = '9'.repeat(100);
const isolated = { id: 'ISO', title: 'Isolated', type: 'requirements', lifecycle: 'active', revision: huge };
const retired = { id: 'OLD', title: '<img src="https://example.invalid">', type: 'decisions', lifecycle: 'retired' };
const graph = { nodes: [isolated, retired], edges: [] };
// The app passes these list inputs: complete filters and an explicit freshness region.
const list = (graph, search = '', filters = {}) =>
  listItems(graph, search, {...initialFilters(), ...filters}, outgoingAttention(graph, null));

test('list search uses ID or title without losing isolated or retired nodes', () => {
  assert.deepEqual(list(graph).items.map(item => item.id), ['ISO', 'OLD']);
  assert.equal(list(graph, ' old ').items[0].lifecycle, 'retired');
  assert.equal(list(graph, 'ISOLATED').items[0].revision, huge);
  assert.equal(list(graph, 'nothing').status, 'no-match');
  assert.equal(list({nodes: [], edges: []}).status, 'empty-model');
  assert.equal(list(graph, 'nothing').total, 2);
  assert.equal(list(graph, '').visible, 2);
});

test('detail preserves its own node, literal content, diagnostics, and provenance', () => {
  const result = { node: { ...isolated, title: 'New title', pending: true,
    pending_states: ['working'], committed_reference: `ISO@${huge}` },
    content: '<script>alert(1)</script> [link](https://example.invalid)',
    incoming: [], outgoing: [], repository: '/new/root', head: 'new-head',
    state: 'working', scope: 'node', pending: ['ISO'],
    diagnostics: [{ message: '<img onerror=alert(1)>', line: huge }] };
  const view = detail(result, 'load-time');
  assert.equal(view.intent, 'detail');
  assert.deepEqual(view.node, result.node);
  assert.equal(view.content, result.content);
  assert.deepEqual(view.observation, observation(result, 'load-time'));
  assert.equal(view.observation.diagnostics[0].line, huge);
  assert.match(view.observation.diagnosticCoverage, /selected source ID/);
});

test('relationships preserve direction, distinct kinds, exact pins, and endpoint IDs', () => {
  const edge = { source: 'ISO', target: 'NEW', kind: 'depends-on', reviewable: true, pin: huge };
  const view = detail({ node: isolated, incoming: [{ ...edge, source: 'OLD', target: 'ISO' }],
    outgoing: [edge, { ...edge, kind: 'addresses', pin: null },
      { ...edge, kind: 'refines', reviewable: false, pin: null }], scope: 'node' }, 'now');
  assert.equal(view.incoming[0].endpoint, 'OLD');
  assert.equal(view.incoming[0].direction, 'incoming');
  assert.deepEqual(view.outgoing.map(item => item.endpoint), ['NEW', 'NEW', 'NEW']);
  assert.deepEqual(view.outgoing.map(item => item.pinLabel),
    [huge, 'Missing reviewable pin', 'Not applicable (non-reviewable)']);
  assert.equal(view.outgoing[2].meaning, 'Child-to-parent');
  assert.equal(list(graph).total, 2);
});

const facetedGraph = {nodes: [
  {id: 'A', title: 'Alpha', entity: 'viewer', type: 'requirements', lifecycle: 'active', pending_states: ['index', 'working']},
  {id: 'B', title: 'Beta', entity: 'cli', type: 'decisions', lifecycle: 'retired', pending_states: []},
  {id: 'C', title: 'Gamma', entity: 'viewer', type: 'decisions', lifecycle: 'active', pending_states: ['working']},
], edges: []};

test('facets AND with search while exclusion counts overlap over the whole graph', () => {
  const before = structuredClone(facetedGraph);
  const view = list(facetedGraph, 'alpha', {
    entity: 'viewer', type: ['requirements'], lifecycle: 'active',
  });
  assert.deepEqual(view.items.map(item => item.id), ['A']);
  assert.equal(view.visible, 1);
  assert.equal(view.total, 3);
  assert.deepEqual(view.hidden, {search: 2, entity: 1, type: 2, lifecycle: 1, attention: 0});
  assert.deepEqual(view.facets.entity, {values: ['cli', 'viewer'], selected: 'viewer', absent: false});
  assert.deepEqual(facetedGraph, before);
  assert.equal(list(facetedGraph).visible, 3);
  assert.deepEqual(list(facetedGraph).hidden, {search: 0, entity: 0, type: 0, lifecycle: 0, attention: 0});
});

test('an absent selected facet survives a refreshed or empty observation', () => {
  const filters = {...initialFilters(), entity: 'viewer'};
  for (const nodes of [[facetedGraph.nodes[1]], []]) {
    const view = listItems({nodes, edges: []}, '', filters, outgoingAttention({nodes, edges: []}, null));
    assert.equal(view.visible, 0);
    assert.equal(view.facets.entity.selected, 'viewer');
    assert.equal(view.facets.entity.absent, true);
    assert.equal(view.hidden.entity, nodes.length);
  }
  assert.deepEqual(filters, {...initialFilters(), entity: 'viewer'});
});

test('summary counts the complete graph and counts dual pending in both states', () => {
  assert.deepEqual(modelSummary(facetedGraph), {
    entity: [{value: 'cli', count: 1}, {value: 'viewer', count: 2}],
    type: [{value: 'decisions', count: 2}, {value: 'requirements', count: 1}],
    lifecycle: [{value: 'active', count: 2}, {value: 'retired', count: 1}],
    pending: {index: 1, working: 2, notPending: 1},
  });
  assert.deepEqual(modelSummary({nodes: []}), {
    entity: [], type: [], lifecycle: [], pending: {index: 0, working: 0, notPending: 0},
  });
});

test('membership distinguishes hidden endpoints from absent graph membership', () => {
  const listed = list(facetedGraph, 'alpha');
  assert.equal(listMembership(facetedGraph, listed, 'A'), '');
  assert.equal(listMembership(facetedGraph, listed, 'B'), 'Hidden by current filters');
  assert.equal(listMembership(facetedGraph, listed, 'unknown'), 'Not in loaded graph');
  assert.equal(listMembership(null, {items: []}, 'A'), 'Not in loaded graph');
  assert.equal(listMembership(facetedGraph, list(facetedGraph), 'B'), '');
});
