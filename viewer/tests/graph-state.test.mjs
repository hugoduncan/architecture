import test from 'node:test';
import assert from 'node:assert/strict';
import {graphViewState, graphViewTransition, neighborhoodLayout, linkAttention, initialFilters} from '../presentation.mjs';
import {emptyRegion, prepareRegion} from '../regions.mjs';

const transition = graphViewTransition;
// Observe expansion through the nodes that neighborhoodLayout returns: seven
// non-reviewable rows per side and kind form a bundle unless that bundle is expanded.
const kinds = ['refines', 'addresses'];
const sideRows = direction => kinds.flatMap(kind => Array.from({length: 7}, (_, index) => {
  const endpoint = `${kind}-${index}`;
  return {source: direction === 'incoming' ? endpoint : 'R1',
    target: direction === 'incoming' ? 'R1' : endpoint,
    endpoint, direction, kind, reviewable: false, pin: null};
}));
const center = {node: {id: 'R1'}, incoming: sideRows('incoming'), outgoing: sideRows('outgoing')};
const expandedBundles = state => {
  const view = neighborhoodLayout(center, null,
    linkAttention([...center.incoming, ...center.outgoing], null), initialFilters().type, state);
  return ['incoming', 'outgoing'].flatMap(direction => kinds
    .filter(kind => !view[direction].nodes.some(node => node.type === 'bundle' && node.kind === kind))
    .map(kind => `${direction}/${kind}`));
};

test('mode changes retain selection; only top-level navigation returns to neighborhood', () => {
  const initial = graphViewState();
  assert.equal(initial.mode, 'neighborhood');
  const selected = transition(initial, {type: 'select', id: 'R1'});
  for (const mode of ['top-level', 'model-map', 'neighborhood']) {
    const changed = transition(selected, {type: 'mode', mode});
    assert.equal(changed.selected, 'R1');
    assert.equal(changed.mode, mode);
  }
  const map = transition(selected, {type: 'mode', mode: 'model-map'});
  const mapSelection = transition(map, {type: 'select', id: 'R2', origin: 'model-map'});
  assert.equal(mapSelection.selected, 'R2');
  assert.equal(mapSelection.mode, 'model-map');
  const top = transition(map, {type: 'mode', mode: 'top-level'});
  const root = transition(top, {type: 'select', id: 'R3', origin: 'top-level'});
  assert.equal(root.mode, 'neighborhood');
  assert.equal(root.selected, 'R3');
  assert.equal(initial.selected, null);
});

test('expansion is independent by side and kind and resets on selection changes', () => {
  const selected = transition(graphViewState(), {type: 'select', id: 'R1'});
  const action = {type: 'expand', direction: 'incoming', kind: 'refines'};
  const expanded = transition(selected, action);
  assert.deepEqual(expandedBundles(expanded), ['incoming/refines']);
  assert.deepEqual(expandedBundles(transition(expanded, action)), ['incoming/refines']);
  assert.deepEqual(expandedBundles(selected), []);
  const both = transition(expanded, {...action, direction: 'outgoing'});
  const bothExpanded = ['incoming/refines', 'outgoing/refines'];
  assert.deepEqual(expandedBundles(both), bothExpanded);
  assert.deepEqual(expandedBundles(transition(both, {type: 'select', id: 'R1'})), bothExpanded);
  assert.deepEqual(expandedBundles(transition(both, {type: 'select', id: 'R2'})), []);
  assert.deepEqual(expandedBundles(transition(both, {type: 'mode', mode: 'model-map'})), bothExpanded);
});

test('successful observation replacement resets expansion, not regional availability changes', () => {
  const graph = {...emptyRegion(), good: {result: {nodes: [], edges: []}}};
  const node = {...emptyRegion(), good: {result: {node: {id: 'R1'}}}};
  const observed = transition(graphViewState(), {type: 'observations', graph: graph.good, node: node.good});
  const expanded = transition(observed, {type: 'expand', direction: 'incoming', kind: 'refines'});
  const waiting = prepareRegion(graph, graph.identity, 'working');
  assert.deepEqual(expandedBundles(expanded), ['incoming/refines']);
  assert.deepEqual(expandedBundles(transition(expanded, {type: 'observations', graph: waiting.good,
    node: node.good})), ['incoming/refines']);
  for (const replacement of [
    {graph: {...graph.good}, node: node.good},
    {graph: graph.good, node: {...node.good}},
  ]) {
    assert.deepEqual(expandedBundles(transition(expanded, {type: 'observations', ...replacement})), []);
  }
});

test('transitions that change nothing keep the selection, mode, and expanded bundles', () => {
  const graph = {result: {nodes: [], edges: []}};
  const state = transition(transition(graphViewState(), {type: 'select', id: 'R1'}),
    {type: 'observations', graph, node: null});
  const expanded = transition(state, {type: 'expand', direction: 'incoming', kind: 'refines'});
  const values = state => ({selected: state.selected, mode: state.mode, bundles: expandedBundles(state)});
  const before = values(expanded);
  assert.deepEqual(before, {selected: 'R1', mode: 'neighborhood', bundles: ['incoming/refines']});
  for (const action of [{type: 'select', id: 'R1'}, {type: 'select', id: 'R1', origin: 'model-map'},
    {type: 'mode', mode: 'neighborhood'}, {type: 'observations', graph, node: null},
    {type: 'expand', direction: 'incoming', kind: 'refines'}]) {
    assert.deepEqual(values(transition(expanded, action)), before, JSON.stringify(action));
  }
  const top = transition(expanded, {type: 'mode', mode: 'top-level'});
  assert.equal(top.mode, 'top-level');
  const root = transition(top, {type: 'select', id: 'R1', origin: 'top-level'});
  assert.equal(root.mode, 'neighborhood');
  assert.deepEqual(expandedBundles(root), ['incoming/refines']);
});
