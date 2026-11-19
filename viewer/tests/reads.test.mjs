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

// Exercise the real Fetch transport with data URLs, not a substituted response.
test('transport admits only current results and current CLI error evidence', async () => {
  const {ReadTransport} = await import('../reads.mjs');
  const transport = new ReadTransport();
  for (const format of [undefined, null, 'systura/1', 'systura/999', 'systura/2']) {
    const payload = {format};
    const url = value => `data:application/json,${encodeURIComponent(JSON.stringify(value))}`;
    if (format === 'systura/2') {
      assert.deepEqual(await transport.read(url(payload)), payload);
    } else {
      await assert.rejects(transport.read(url(payload)), {code: 'incompatible-output'});
    }
    const failed = {...payload, error: {code: 'invalid-catalog', message: 'Invalid input'}};
    await assert.rejects(transport.read(url(failed)), error => {
      assert.equal(error.code, 'invalid-catalog');
      assert.deepEqual(error.cliResult, format === 'systura/2' ? failed : null);
      return true;
    });
  }
});
