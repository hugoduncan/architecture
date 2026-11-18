import test from 'node:test';
import assert from 'node:assert/strict';
import {graphViewState, graphViewTransition, graphBundleExpanded} from '../presentation.mjs';
import {emptyRegion, prepareRegion} from '../regions.mjs';

const transition = graphViewTransition;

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
  assert.equal(graphBundleExpanded(expanded, 'incoming', 'refines'), true);
  assert.equal(graphBundleExpanded(expanded, 'outgoing', 'refines'), false);
  assert.equal(graphBundleExpanded(expanded, 'incoming', 'addresses'), false);
  assert.deepEqual(transition(expanded, action), expanded);
  assert.deepEqual(selected.expanded, []);
  const both = transition(expanded, {...action, direction: 'outgoing'});
  assert.equal(both.expanded.length, 2);
  assert.deepEqual(transition(both, {type: 'select', id: 'R1'}).expanded, both.expanded);
  assert.deepEqual(transition(both, {type: 'select', id: 'R2'}).expanded, []);
  assert.deepEqual(transition(both, {type: 'mode', mode: 'model-map'}).expanded, both.expanded);
});

test('successful observation replacement resets expansion, not regional availability changes', () => {
  const graph = {...emptyRegion(), good: {result: {nodes: [], edges: []}}};
  const node = {...emptyRegion(), good: {result: {node: {id: 'R1'}}}};
  const observed = transition(graphViewState(), {type: 'observations', graph: graph.good, node: node.good});
  const expanded = transition(observed, {type: 'expand', direction: 'incoming', kind: 'refines'});
  const waiting = prepareRegion(graph, graph.identity, 'working');
  assert.deepEqual(transition(expanded, {type: 'observations', graph: waiting.good,
    node: node.good}).expanded, expanded.expanded);
  for (const replacement of [
    {graph: {...graph.good}, node: node.good},
    {graph: graph.good, node: {...node.good}},
  ]) {
    assert.deepEqual(transition(expanded, {type: 'observations', ...replacement}).expanded, []);
  }
});
