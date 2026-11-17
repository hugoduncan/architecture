import test from 'node:test';
import assert from 'node:assert/strict';
import {basisRequest} from '../basis.mjs';
import {planChange} from '../changes.mjs';
import {emptyQueue, queueChange, takeRead, completeRead} from '../queue.mjs';

const edge = {source: 'S', kind: 'depends-on', target: 'T'};
const pin = '9007199254740993';
function prepared(entries = [{...edge, pin}]) {
  let queue = takeRead(queueChange(emptyQueue(), planChange('inspect', {evidence: edge})));
  queue = completeRead(queue, queue.active, {result: {
    state: 'working', scope: 'relationship-freshness', dependencies: entries, addresses: []
  }}, '2026-11-17T12:00:00Z');
  return {entry: queue.pending.at(-1), status: queue.regions['evidence-status'], queue};
}

test('basis keeps the exact pin and target from the matching edge', () => {
  const {entry, status} = prepared([{...edge, target: 'Other', pin: '2'}, {...edge, pin}]);
  assert.deepEqual(basisRequest(entry, status), {request: {
    operation: 'resolve', parameters: {id: 'T', revision: pin}}, reason: null});
});

test('missing, ambiguous, and unpinned edges do not produce requests', () => {
  for (const [entries, reason] of [
    [[], 'Edge not found in this status read'],
    [[{...edge, pin}, {...edge, pin}], 'Ambiguous edge in this read'],
    [[{...edge, pin: null}], 'No pin in this status read']
  ]) {
    const {entry, status} = prepared(entries);
    assert.deepEqual(basisRequest(entry, status), {request: null, reason});
  }
});

test('a repeated Inspect cannot use retained status while waiting, loading, or failed', () => {
  const initial = prepared();
  let queue = queueChange(initial.queue, planChange('inspect', {
    evidence: edge, previousEvidence: edge}));
  const entry = queue.pending.at(-1);
  const unavailable = () => assert.deepEqual(basisRequest(entry, queue.regions['evidence-status']),
    {request: null, reason: 'Status read unavailable'});
  unavailable();
  queue = takeRead(queue);
  unavailable();
  queue = completeRead(queue, queue.active, {error: new Error('unavailable')}, 'later');
  unavailable();
  assert.equal(queue.regions['evidence-status'].good, initial.status.good);
});

test('removed or different-edge status cannot supply a basis pin', () => {
  const {entry, status} = prepared();
  for (const unavailable of [undefined, {...status, identity: 'another edge'}, {...status, stale: true}]) {
    assert.equal(basisRequest(entry, unavailable).request, null);
  }
});
