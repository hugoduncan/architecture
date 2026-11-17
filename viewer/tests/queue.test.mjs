import test from 'node:test';
import assert from 'node:assert/strict';
import {emptyQueue, queueChange, takeRead, completeRead, skipRead} from '../queue.mjs';

const loadedAt = '2026-11-17T12:00:00Z';
const result = {repository: '/repo', head: 'abc', state: 'working', scope: 'node'};
const read = (region, identity = 'R1') => ({region, identity,
  requestedState: 'working', request: {operation: region, id: identity}});
const finish = queue => completeRead(queue, queue.active, {result}, loadedAt);

test('only one read is sent, and failure releases the next queued read', () => {
  let queue = queueChange(emptyQueue(), {reads: [read('graph'), read('validate'), read('status')]});
  queue = takeRead(queue);
  assert.equal(queue.active.region, 'graph');
  assert.equal(queue.regions.validate.phase, 'waiting');
  assert.equal(takeRead(queue), queue);
  const first = queue.active;
  queue = completeRead(queue, first, {error: new Error('Disconnected')}, loadedAt);
  assert.equal(queue.regions.graph.failure.message, 'Disconnected');
  assert.equal(queue.regions.graph.failure.observation, null);
  queue = takeRead(queue);
  assert.equal(queue.active.region, 'validate');
  assert.equal(completeRead(queue, first, {result}, loadedAt), queue);
  queue = takeRead(finish(queue));
  assert.equal(queue.active.region, 'status');
  queue = finish(queue);
  assert.equal(takeRead(queue), queue);
});

test('selection drops old unsent detail reads without bypassing earlier Refresh reads', () => {
  let queue = queueChange(emptyQueue(), {reads:
    ['graph', 'node', 'detail-status', 'validate', 'status'].map(name => read(name))});
  queue = takeRead(queue);
  queue = queueChange(queue, {reads: [read('node', 'R2'), read('detail-status', 'R2')]});
  assert.deepEqual(queue.pending.map(entry => entry.region), ['validate', 'status', 'node', 'detail-status']);
  for (const name of ['graph', 'validate', 'status', 'node', 'detail-status']) {
    queue = takeRead(queue);
    assert.equal(queue.active.region, name);
    queue = finish(queue);
  }
  assert.equal(queue.regions.node.identity, 'R2');
});

test('a superseded sent response is consumed but cannot replace the new identity', () => {
  let queue = takeRead(queueChange(emptyQueue(), {reads: [read('node')]}));
  queue = queueChange(queue, {reads: [read('node', 'R2')]});
  assert.equal(takeRead(queue), queue);
  queue = finish(queue);
  assert.equal(queue.regions.node.good, null);
  assert.equal(queue.regions.node.phase, 'waiting');
  queue = finish(takeRead(queue));
  assert.equal(queue.regions.node.good.result, result);
});

test('Close removes pending evidence, consumes the sent read, and preserves generation on reopen', () => {
  const names = ['evidence-status', 'source', 'target', 'basis'];
  let queue = takeRead(queueChange(emptyQueue(), {reads: names.map(name => read(name))}));
  const old = queue.active;
  queue = queueChange(queue, {remove: names});
  assert.equal(queue.pending.length, 0);
  queue = queueChange(queue, {reads: names.map(name => read(name))});
  queue = finish(queue);
  assert.equal(queue.regions['evidence-status'].good, null);
  queue = takeRead(queue);
  assert.ok(queue.active.generation > old.generation);
  assert.equal(completeRead(queue, old, {result}, loadedAt), queue);
});

test('Refresh stales pending history without dropping it; state changes leave history alone', () => {
  let queue = queueChange(emptyQueue(), {reads: [read('history')]});
  queue = queueChange(queue, {reads: [read('graph')], stale: ['history']});
  assert.equal(queue.pending[0].region, 'history');
  queue = finish(takeRead(queue));
  assert.equal(queue.regions.history.stale, true);
  const history = queue.regions.history;
  queue = queueChange(queue, {reads: [read('graph')]});
  assert.equal(queue.regions.history, history);
});

test('conditional basis can be skipped only before send and creates no observation', () => {
  let queue = queueChange(emptyQueue(), {reads: [read('evidence-status'), read('basis')]});
  queue = takeRead(queue);
  assert.equal(skipRead(queue), queue);
  queue = finish(queue);
  queue = skipRead(queue);
  assert.equal(queue.pending.length, 0);
  assert.equal(queue.regions.basis.phase, 'idle');
  assert.equal(queue.regions.basis.good, null);
});
