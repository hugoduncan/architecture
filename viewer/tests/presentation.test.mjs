import test from 'node:test';
import assert from 'node:assert/strict';
import { listItems, detail, observation, modelSummary, listMembership, neighborhood } from '../presentation.mjs';

const huge = '9'.repeat(100);
const isolated = { id: 'ISO', title: 'Isolated', lifecycle: 'active', revision: huge };
const retired = { id: 'OLD', title: '<img src="https://example.invalid">', lifecycle: 'retired' };
const graph = { nodes: [isolated, retired], edges: [] };

test('list search uses ID or title without losing isolated or retired nodes', () => {
  assert.deepEqual(listItems(graph).items.map(item => item.id), ['ISO', 'OLD']);
  assert.equal(listItems(graph, ' old ').items[0].lifecycle, 'retired');
  assert.equal(listItems(graph, 'ISOLATED').items[0].revision, huge);
  assert.equal(listItems(graph, 'nothing').status, 'no-match');
  assert.equal(listItems({nodes: []}).status, 'empty-model');
  assert.equal(listItems(graph, 'nothing').total, 2);
  assert.equal(listItems(graph, '').visible, 2);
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
  assert.equal(listItems(graph).total, 2);
});

const facetedGraph = {nodes: [
  {id: 'A', title: 'Alpha', entity: 'viewer', type: 'requirements', lifecycle: 'active', pending_states: ['index', 'working']},
  {id: 'B', title: 'Beta', entity: 'cli', type: 'decisions', lifecycle: 'retired', pending_states: []},
  {id: 'C', title: 'Gamma', entity: 'viewer', type: 'decisions', lifecycle: 'active', pending_states: ['working']},
]};

test('facets AND with search while exclusion counts overlap over the whole graph', () => {
  const before = structuredClone(facetedGraph);
  const view = listItems(facetedGraph, 'alpha', {
    entity: 'viewer', type: 'requirements', lifecycle: 'active',
  });
  assert.deepEqual(view.items.map(item => item.id), ['A']);
  assert.equal(view.visible, 1);
  assert.equal(view.total, 3);
  assert.deepEqual(view.hidden, {search: 2, entity: 1, type: 2, lifecycle: 1, attention: 0});
  assert.deepEqual(view.facets.entity, {values: ['cli', 'viewer'], selected: 'viewer', absent: false});
  assert.deepEqual(facetedGraph, before);
  assert.equal(listItems(facetedGraph).visible, 3);
  assert.deepEqual(listItems(facetedGraph).hidden, {search: 0, entity: 0, type: 0, lifecycle: 0, attention: 0});
});

test('an absent selected facet survives a refreshed or empty observation', () => {
  const filters = {entity: 'viewer'};
  for (const nodes of [[facetedGraph.nodes[1]], []]) {
    const view = listItems({nodes}, '', filters);
    assert.equal(view.visible, 0);
    assert.equal(view.facets.entity.selected, 'viewer');
    assert.equal(view.facets.entity.absent, true);
    assert.equal(view.hidden.entity, nodes.length);
  }
  assert.deepEqual(filters, {entity: 'viewer'});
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
  const listed = listItems(facetedGraph, 'alpha');
  assert.equal(listMembership(facetedGraph, listed, 'A'), '');
  assert.equal(listMembership(facetedGraph, listed, 'B'), 'Hidden by current filters');
  assert.equal(listMembership(facetedGraph, listed, 'unknown'), 'Not in loaded graph');
  assert.equal(listMembership(null, {items: []}, 'A'), 'Not in loaded graph');
  assert.equal(listMembership(facetedGraph, listItems(facetedGraph), 'B'), '');
});

test('neighborhood uses only node detail and preserves typed arrows and cycles', () => {
  const edge = (source, kind, target, pin = huge) => ({source, kind, target,
    pin, reviewable: kind !== 'refines'});
  const result = {node: isolated, incoming: [edge('Z', 'refines', 'ISO', null),
    edge('B', 'depends-on', 'ISO'), edge('A', 'depends-on', 'ISO')],
    outgoing: [edge('ISO', 'refines', 'A', null), edge('ISO', 'depends-on', 'A'),
      edge('ISO', 'addresses', 'A'), edge('ISO', 'depends-on', 'ISO')], scope: 'node'};
  const input = detail(result, 'now');
  const before = structuredClone(input);
  const view = neighborhood(input);
  assert.deepEqual(input, before);
  assert.deepEqual(view.center.node, isolated);
  assert.equal(view.center.intent, 'overview');
  assert.deepEqual(view.incoming.map(row => row.endpoint.id), ['A', 'B', 'Z']);
  assert.deepEqual(view.outgoing.map(row => [row.edge.kind, row.endpoint.id]),
    [['addresses', 'A'], ['depends-on', 'A'], ['depends-on', 'ISO'], ['refines', 'A']]);
  for (const row of view.incoming) {
    assert.ok(row.from.x < view.center.x);
    assert.equal(row.to.x, view.center.x);
  }
  for (const row of view.outgoing) {
    assert.equal(row.from.x, view.center.x);
    assert.ok(row.to.x > view.center.x);
  }
  for (const row of [...view.incoming, ...view.outgoing]) {
    assert.equal(row.endpoint.id, row.edge.endpoint);
    for (const field of ['title', 'revision', 'lifecycle', 'pending',
      'pending_states', 'committed_reference', 'entity', 'type', 'content']) {
      assert.ok(!(field in row.endpoint), `endpoint must not borrow ${field}`);
    }
    for (const point of [row.from, row.to]) {
      assert.ok(point.x > 0 && point.x < view.width);
      assert.ok(point.y > 0 && point.y < view.height);
    }
  }
  assert.equal(view.outgoing[0].edge.pinLabel, huge);
  assert.equal(view.outgoing[3].edge.meaning, 'Child-to-parent');
  assert.match(view.alternative, /3 incoming and 4 outgoing/);
  assert.match(view.alternative, /relationship lists for navigation/);
  assert.deepEqual(neighborhood(input), view);
});

test('neighborhood includes isolated centers and does not cap relationship rows', () => {
  const input = detail({node: isolated, incoming: [], outgoing: [], scope: 'node'}, 'now');
  const empty = neighborhood(input);
  assert.ok(empty.center.x > 0 && empty.center.x < empty.width);
  assert.ok(empty.center.y > 0 && empty.center.y < empty.height);
  assert.deepEqual(neighborhood(input).outgoing, []);
  input.outgoing = Array.from({length: 150}, (_, index) => ({
    kind: 'depends-on', endpoint: `R${index}`, pinLabel: huge,
  }));
  const view = neighborhood(input);
  assert.equal(view.outgoing.length, 150);
  assert.deepEqual(view.outgoing.map(row => row.edge),
    [...input.outgoing].sort((a, b) => a.endpoint < b.endpoint ? -1 : 1));
  assert.ok(view.outgoing.every((row, index, rows) =>
    row.endpoint.y > 0 && row.endpoint.y < view.height &&
    (index === 0 || rows[index - 1].endpoint.y < row.endpoint.y)));
  assert.deepEqual(neighborhood(input), view);
});
