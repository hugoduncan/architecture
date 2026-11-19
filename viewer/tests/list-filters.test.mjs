import {test} from 'node:test';
import assert from 'node:assert/strict';
import {listItems, outgoingAttention, modelSummary, initialFilters, modelMap, modelMapLayout,
  topLevelScopes, topLevelCards} from '../presentation.mjs';

const nodes = [
  {id: 'R1', title: 'Root', type: 'requirements', entity: 'viewer', lifecycle: 'active', pending_states: []},
  {id: 'D1', title: 'First choice', type: 'decisions', entity: 'viewer', lifecycle: 'active', pending_states: []},
  {id: 'D2', title: 'Old choice', type: 'decisions', entity: 'cli', lifecycle: 'retired', pending_states: []},
  {id: 'Q1', title: 'Quality', type: 'qualities', entity: 'viewer', lifecycle: 'active', pending_states: []},
];
const edges = ['D1', 'D2'].map(source => ({source, target: 'R1', kind: 'addresses', pin: null, reviewable: true}));
const graph = {nodes, edges};
const region = {phase: 'idle', good: {observation: {state: 'working'}, result: {
  dependencies: [], addresses: [{...edges[0], status: 'unassessed'}],
}}};
// The app computes outgoing attention once for each graph and freshness read.
const list = (graph, search, filters, region) =>
  listItems(outgoingAttention(graph, region), search, filters);
const ids = view => view.items.map(item => item.id);
// The app passes complete filters.
const filtersWith = overrides => ({...initialFilters(), ...overrides});

test('multi-type and attention filters combine with independent whole-graph exclusion counts', () => {
  const before = structuredClone({graph, region});
  const filters = filtersWith({type: ['requirements', 'decisions'], entity: 'viewer', lifecycle: 'active', attention: true});
  const view = list(graph, 'choice', filters, region);
  assert.deepEqual(ids(view), ['D1']);
  assert.deepEqual(view.hidden, {search: 2, entity: 1, type: 1, lifecycle: 1, attention: 2});
  assert.equal(view.total, 4);
  assert.equal(view.outgoing.attention.D1.attention, 1);
  assert.equal(view.outgoing.attention.D2.unknown, 1);
  // Incoming attention does not retain a target: the attention filter alone keeps only the sources.
  assert.deepEqual(ids(list(graph, '', filtersWith({attention: true}), region)), ['D1', 'D2']);
  // Only the single-value filters are select facets; type has its own hidden count.
  assert.deepEqual(Object.keys(view.facets).sort(), ['entity', 'lifecycle']);
  assert.equal(modelSummary(graph).type[0].count, 2);
  assert.deepEqual({graph, region}, before);
});

test('empty type selection hides all; absent selections persist; clearing restores all nodes', () => {
  assert.equal(list(graph, '', filtersWith({type: []}), null).status, 'no-match');
  assert.equal(list(graph, '', filtersWith({type: []}), null).hidden.type, 4);
  // A selected type with no node in the model hides nothing beyond the other types.
  const filters = filtersWith({type: ['qualities', 'missing'], attention: true});
  assert.equal(list(graph, '', filters, region).hidden.type, 3);
  assert.equal(list(graph, '', filters, region).visible, 0);
  assert.equal(list({nodes: [], edges: []}, '', filters, null).status, 'empty-model');
  const cleared = list(graph, '', initialFilters(), null);
  assert.deepEqual(ids(cleared), nodes.map(node => node.id));
  assert.deepEqual(cleared.hidden, {search: 0, entity: 0, type: 0, lifecycle: 0, attention: 0});
});

test('attention filtering retains unknown outgoing sources across freshness availability changes', () => {
  const fresh = {...region, good: {...region.good, result: {dependencies: [],
    addresses: edges.map(edge => ({...edge, pin: 2, status: 'fresh', comparison: 'match'}))}}};
  const pinnedGraph = {...graph, edges: edges.map(edge => ({...edge, pin: 2}))};
  assert.deepEqual(ids(list(pinnedGraph, '', filtersWith({attention: true}), fresh)), []);
  for (const unavailable of [null, {...fresh, stale: true}, {...fresh, failure: {code: 'failed'}},
    {...fresh, phase: 'loading'}, {...fresh, phase: 'waiting'}]) {
    const view = list(pinnedGraph, '', filtersWith({attention: true}), unavailable);
    assert.deepEqual(ids(view), ['D1', 'D2']);
    assert.equal(view.outgoing.attention.D1.unknown, 1);
    assert.equal(view.outgoing.attention.D1.attention, 0);
  }
  assert.deepEqual(ids(list(pinnedGraph, '', filtersWith({attention: true}), fresh)), []);
});

test('one graph and freshness read gives the same attention in the list, map, and top-level cards', () => {
  const outgoing = outgoingAttention(graph, region);
  const layout = modelMapLayout(graph);
  const scoped = topLevelScopes(outgoing);
  const counts = summary => [summary.attention, summary.unknown];
  const reference = Object.fromEntries(nodes.map(node => [node.id,
    counts(listItems(outgoing, '', initialFilters()).outgoing.attention[node.id])]));
  for (const [search, filters] of [['', initialFilters()],
    ['choice', filtersWith({type: ['decisions'], attention: true})],
    ['root', filtersWith({lifecycle: 'active'})]]) {
    const view = listItems(outgoing, search, filters);
    // List rows and map nodes show the same outgoing counts as the unfiltered read.
    for (const item of view.items) {
      assert.deepEqual(counts(view.outgoing.attention[item.id]), reference[item.id], `list ${item.id}`);
    }
    const mapped = modelMap(layout, view, null).clusters.flatMap(cluster => cluster.nodes);
    assert.deepEqual(mapped.map(item => item.node.id).sort(), ids(view).sort());
    for (const item of mapped) {
      assert.deepEqual(counts(item.attention), reference[item.node.id], `map ${item.node.id}`);
    }
    // Each scope link of a card has the classification of the same link in its source's list row.
    for (const card of topLevelCards(scoped, view).groups.flatMap(group => group.cards)) {
      for (const link of card.attention.items) {
        const row = listItems(outgoing, '', initialFilters()).outgoing.attention[link.edge.source];
        const same = row.items.find(item => item.edge.source === link.edge.source &&
          item.edge.target === link.edge.target && item.edge.kind === link.edge.kind);
        assert.equal(same?.group, link.group, `card ${card.node.id} link ${link.edge.source}`);
      }
    }
  }
  const cards = topLevelCards(scoped, listItems(outgoing, '', initialFilters())).groups.flatMap(group => group.cards);
  assert.deepEqual(cards.map(card => [card.node.id, ...counts(card.attention)]), [['R1', 1, 1]]);
  // Every node has a summary, and each summary holds only that node's outgoing edges.
  assert.deepEqual(Object.keys(outgoing.attention), nodes.map(node => node.id));
  for (const node of nodes) {
    assert.ok(outgoing.attention[node.id].items.every(item => item.edge.source === node.id));
  }
});
