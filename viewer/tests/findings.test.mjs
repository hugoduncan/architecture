import test from 'node:test';
import assert from 'node:assert/strict';
import {structuralFindings, freshnessFindings} from '../presentation.mjs';

const diagnostic = {severity: 'incomplete', code: 'missing-pin', message: '<literal>',
  source: 'A', kind: 'depends-on', target: 'B', line: '9007199254740993'};
const structural = {node_count: '12', edge_count: '8', reviewable_count: '7',
  incomplete_count: '1', diagnostics: [diagnostic, {severity: 'warning', message: 'Other'}]};

test('structural filters keep CLI totals and absent severity selections', () => {
  const view = structuralFindings(structural, 'incomplete');
  assert.deepEqual(view.totals, {nodes: '12', edges: '8', reviewable: '7', incomplete: '1'});
  assert.equal(view.items[0].item, diagnostic);
  assert.deepEqual([view.visible, view.total, view.hidden], [1, 2, 1]);
  const absent = structuralFindings(structural, 'error');
  assert.equal(absent.selected, 'error');
  assert.equal(absent.absent, true);
  assert.equal(absent.status, 'no-match');
  assert.deepEqual(absent.counts.map(item => item.value), ['incomplete', 'warning']);
  assert.equal(structuralFindings({...structural, diagnostics: []}, 'error').status, 'empty');
  assert.equal(structuralFindings(structural).visible, 2);
});

const entry = (source, status) => ({source, kind: 'depends-on', target: 'T',
  pin: '9007199254740993', status, reason: 'CLI reason'});
const freshness = {dependencies: [entry('A', 'fresh'), entry('B', 'stale'),
  entry('C', 'unassessed')], addresses: [{...entry('D', 'pending'), kind: 'addresses'}],
  diagnostics: [diagnostic]};

test('freshness counts all four statuses and never filters stream diagnostics', () => {
  const view = freshnessFindings(freshness, 'stale');
  assert.deepEqual(view.counts.map(item => item.count), [1, 1, 1, 1]);
  assert.deepEqual([view.visible, view.total, view.hidden], [1, 4, 3]);
  assert.equal(view.diagnostics, freshness.diagnostics);
  const zero = freshnessFindings({...freshness, dependencies: [], addresses: []}, 'stale');
  assert.equal(zero.selected, 'stale');
  assert.equal(zero.absent, false);
  assert.equal(zero.status, 'empty');
  assert.deepEqual(zero.counts.map(item => item.count), [0, 0, 0, 0]);
  assert.equal(freshnessFindings({...freshness, addresses: []}, 'pending').status, 'no-match');
});

test('finding priority preserves meaning and CLI order within each priority', () => {
  const before = structuredClone(freshness);
  const view = freshnessFindings(freshness);
  assert.deepEqual(view.items.map(({item}) => item.source), ['B', 'D', 'C', 'A']);
  const neutral = freshnessFindings(freshness, '', () => 'low');
  assert.deepEqual(neutral.items.map(({item}) => item.source), ['A', 'B', 'C', 'D']);
  for (const {item} of view.items) {
    assert.ok(neutral.items.some(other => other.item === item));
  }
  assert.deepEqual(freshness, before);
});
