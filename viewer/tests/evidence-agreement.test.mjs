import test from 'node:test';
import assert from 'node:assert/strict';
import {evidenceAgreement} from '../presentation.mjs';

const edge = {source: 'SRC', kind: 'Depends on', target: 'TGT'};
const huge = '9'.repeat(100);
const entry = {...edge, pin: huge, source_committed_revision: '2',
  target_committed_revision: huge};
const status = {dependencies: [entry], addresses: [], head: 'first'};
const source = {node: {revision: '2'}, outgoing: [{...edge, pin: huge}], head: 'second'};
const target = {node: {revision: huge}, head: 'third'};

test('agreement compares exact values, not HEAD, lifecycle, pending flags, or text', () => {
  const result = evidenceAgreement(edge, status, source, target);
  assert.equal(result.result, 'Evidence reads agree on revisions and pin.');
  assert.deepEqual(result.rows.map(row => row.outcome), Array(4).fill('agree'));
  assert.equal(result.rows[1].statusValue, huge);
  assert.equal(result.entry, entry);
  assert.equal(result.note, 'This does not prove identical text or approval.');
  assert.equal(evidenceAgreement(edge, {...status, dependencies: [{...entry,
    pending: true, source_lifecycle: 'retired'}]}, {...source,
    content: 'adverse review prose'}, target).result, result.result);
});

test('absent pins agree while working and committed pin disagreement stays attributed', () => {
  const unpinned = {...status, dependencies: [{...entry, pin: null}]};
  const result = evidenceAgreement(edge, unpinned, source, target);
  assert.equal(result.result, 'Evidence disagrees');
  assert.deepEqual(result.rows[2], {value: 'Pin', read: 'source',
    statusValue: null, nodeValue: huge, outcome: 'disagree'});
  assert.equal(evidenceAgreement(edge, unpinned, {...source,
    outgoing: [{...edge, pin: null}]}, target).rows[2].outcome, 'agree');
});

test('missing exact edge disagrees and makes pin unavailable, even with another matching target', () => {
  const result = evidenceAgreement(edge, status, {...source,
    outgoing: [{...edge, kind: 'Addresses', pin: huge}]}, null);
  assert.equal(result.result, 'Evidence disagrees');
  assert.deepEqual(result.rows.map(row => row.outcome),
    ['agree', 'unavailable', 'unavailable', 'disagree']);
});

test('failed, missing, and ambiguous status never choose an entry', () => {
  for (const [input, reason] of [[null, 'Status read unavailable'],
    [{dependencies: [], addresses: []}, 'Edge not found in this status read'],
    [{dependencies: [entry, entry], addresses: []}, 'Ambiguous edge in this read']]) {
    const result = evidenceAgreement(edge, input, source, target);
    assert.equal(result.entry, null);
    assert.equal(result.reason, reason);
    assert.equal(result.result, 'Evidence incomplete');
    assert.deepEqual(result.rows.map(row => row.outcome), Array(4).fill('unavailable'));
  }
});

test('unavailable endpoints are incomplete unless a remaining revision disagrees', () => {
  assert.equal(evidenceAgreement(edge, status, null, target).result, 'Evidence incomplete');
  assert.equal(evidenceAgreement(edge, status, source, null).result, 'Evidence incomplete');
  const result = evidenceAgreement(edge, status, null, {node: {revision: '3'}});
  assert.equal(result.result, 'Evidence disagrees');
  assert.equal(result.rows[1].nodeValue, '3');
});
