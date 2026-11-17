import test from 'node:test';
import assert from 'node:assert/strict';
import { readPath } from '../reads.mjs';

test('read URLs preserve IDs and exact revisions without adding parameters', () => {
  const id = '../x?all=true&state=head#$(echo);%';
  const revision = '9'.repeat(100);
  const url = new URL(readPath('resolve', { id, revision }), 'http://localhost');
  assert.equal(url.pathname, '/api/resolve');
  assert.deepEqual([...url.searchParams], [['id', id], ['revision', revision]]);
  assert.equal(url.hash, '');
  assert.equal(readPath('graph', { state: 'head' }), '/api/graph?state=head');
  assert.equal(readPath('status', { all: 'true', state: 'working' }),
    '/api/status?all=true&state=working');
  assert.deepEqual([...new URL(readPath('history', { id }), 'http://localhost').searchParams],
    [['id', id]]);
});
