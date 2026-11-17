import test from 'node:test';
import assert from 'node:assert/strict';
import {ReadDriver} from '../driver.mjs';
import {ReadTransport} from '../reads.mjs';

// Disabled infrastructure is production state, not a replacement response source.
test('disabled transport rejects reads without CLI provenance', async () => {
  const transport = new ReadTransport({fetch: null});
  assert.equal(transport.enabled, false);
  await assert.rejects(transport.readRequest({operation: 'graph'}), error =>
    error.code === 'transport-disabled' && error.cliResult === null);
});

test('driver supersedes waiting selections and drains after disabled reads', async () => {
  const driver = new ReadDriver({transport: null, clock: null});
  driver.change('select', {selected: 'R1'});
  const drained = driver.change('select', {selected: 'R2', previousSelected: 'R1'});
  assert.equal(driver.state.regions['detail-node'].identity, 'R2');
  assert.equal(driver.state.regions['detail-node'].phase, 'waiting');
  assert.ok(driver.state.pending.every(entry => entry.identity === 'R2'));
  await drained;
  assert.equal(driver.state.active, null);
  assert.deepEqual(driver.state.pending, []);
  for (const name of ['detail-node', 'detail-status']) {
    const region = driver.state.regions[name];
    assert.equal(region.identity, 'R2');
    assert.equal(region.phase, 'idle');
    assert.equal(region.good, null);
    assert.equal(region.failure.code, 'transport-disabled');
    assert.equal(region.failure.observation, null);
  }
});

test('disabled evidence reads skip the conditional basis and close clears regions', async () => {
  const driver = new ReadDriver({transport: new ReadTransport({fetch: null}), clock: null});
  await driver.change('inspect', {evidence: {source: 'D1', kind: 'depends-on', target: 'R1'}});
  const basis = driver.state.regions['evidence-basis'];
  assert.equal(basis.phase, 'idle');
  assert.equal(basis.good, null);
  assert.equal(basis.failure, null);
  assert.equal(driver.state.regions['evidence-target'].failure.code, 'transport-disabled');
  await driver.change('close');
  for (const region of Object.values(driver.state.regions)) {
    assert.equal(region.identity, null);
    assert.equal(region.good, null);
    assert.equal(region.failure, null);
  }
});
