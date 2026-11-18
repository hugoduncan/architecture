import test from 'node:test';
import assert from 'node:assert/strict';
import {detail, endpointAnnotation, neighborhoodMembership, nodeTypes} from '../presentation.mjs';
import {emptyRegion, prepareRegion, startRegion, finishRegion, failRegion, staleRegion} from '../regions.mjs';

const result = {nodes: [
  {id: 'A', title: 'Graph title', type: 'requirements'},
  {id: 'B', title: '<literal title>', type: 'decisions'},
], edges: [], state: 'working', scope: 'complete'};
function loadedGraph() {
  const waiting = prepareRegion(emptyRegion(), 'graph', 'working');
  return finishRegion(startRegion(waiting, waiting.generation), waiting.generation, result, 'now');
}
function nodeDetail() {
  const edge = {source: 'A', target: 'B', kind: 'addresses', pin: null, reviewable: true};
  return detail({node: {id: 'A', title: 'Node title'}, incoming: [],
    outgoing: [edge, {...edge, kind: 'depends-on'}, {...edge, target: 'MISSING'}],
    scope: 'node', state: 'head'}, 'earlier');
}

test('graph annotations keep graph titles and types separate from complete node-owned rows', () => {
  const graph = loadedGraph();
  const input = nodeDetail();
  const before = structuredClone(input);
  const view = neighborhoodMembership(input, graph, ['requirements']);
  assert.equal(view.center, input.node);
  assert.equal(view.center.title, 'Node title');
  assert.equal(view.outgoing.total, 3);
  assert.equal(view.outgoing.hidden, 2);
  assert.equal(view.outgoing.unknown, 1);
  assert.equal(view.outgoing.items[0].edge.endpoint, 'MISSING');
  assert.equal(view.outgoing.complete[0].edge, input.outgoing[0]);
  assert.equal(view.outgoing.complete[0].annotation.title, '<literal title>');
  assert.equal(view.outgoing.complete[0].annotation.observation, graph.good.observation);
  assert.deepEqual(input, before);
  assert.equal(neighborhoodMembership(input, graph, ['decisions']).outgoing.items.length, 3);
  assert.equal(neighborhoodMembership(input, graph, []).outgoing.items.length, 1);
  assert.equal(neighborhoodMembership(input, graph, nodeTypes).outgoing.items.length, 3);
});

test('unavailable graph observations never supply retained titles or types, even with all types off', () => {
  const graph = loadedGraph();
  const waiting = prepareRegion(graph, 'graph', 'head');
  const loading = startRegion(waiting, waiting.generation);
  const failed = failRegion(loading, loading.generation, new Error('Unavailable'), 'later');
  for (const [region, cause] of [[null, 'Graph not loaded'],
    [emptyRegion(), 'Graph not loaded'], [waiting, 'Graph read waiting'],
    [loading, 'Graph read loading'], [staleRegion(graph), 'Graph read stale'],
    [failed, 'Graph read failed']]) {
    const annotation = endpointAnnotation('B', region);
    assert.equal(annotation.cause, cause);
    assert.equal(annotation.title, null);
    assert.equal(annotation.type, null);
    assert.match(annotation.message, /retained despite type filters/);
    const view = neighborhoodMembership(nodeDetail(), region, []);
    assert.equal(view.outgoing.hidden, 0);
    assert.equal(view.outgoing.unknown, 3);
    assert.equal(view.outgoing.items.length, 3);
  }
  const recovered = finishRegion(loading, loading.generation, result, 'later');
  assert.equal(recovered.good.result, graph.good.result);
  assert.equal(neighborhoodMembership(nodeDetail(), recovered, []).outgoing.hidden, 2);
  assert.equal(endpointAnnotation('B', recovered).title, '<literal title>');
  assert.equal(endpointAnnotation('MISSING', recovered).cause, 'Endpoint absent from graph');
});

test('per-side counts preserve parallel rows and the selected center when all types are hidden', () => {
  const input = nodeDetail();
  input.incoming = Array.from({length: 9}, () => ({...input.outgoing[0], endpoint: 'B'}));
  const view = neighborhoodMembership(input, loadedGraph(), []);
  assert.equal(view.center, input.node);
  assert.deepEqual([view.incoming.total, view.incoming.hidden, view.incoming.unknown], [9, 9, 0]);
  assert.equal(view.incoming.complete.length, 9);
  assert.deepEqual([view.outgoing.total, view.outgoing.hidden, view.outgoing.unknown], [3, 2, 1]);
});
