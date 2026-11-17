import test from 'node:test';
import assert from 'node:assert/strict';
import {ReadError} from '../reads.mjs';
import {emptyRegion, prepareRegion, removeRegion, startRegion, finishRegion,
  failRegion, staleRegion, skipRegion, regionFrame, regionDisplay} from '../regions.mjs';

const working = {repository: '/repo', head: 'abc', state: 'working',
  scope: 'node', pending: [], diagnostics: [], node: {id: 'R1'}};
const loadedAt = '2026-11-17T12:00:00Z';
function loaded(identity = 'R1', result = working) {
  const waiting = prepareRegion(emptyRegion(), identity, result.state);
  return finishRegion(startRegion(waiting, waiting.generation),
    waiting.generation, result, loadedAt);
}

test('waiting has no observation until a read starts or a good result is kept', () => {
  const waiting = prepareRegion(emptyRegion(), 'R1', 'head');
  assert.equal(regionFrame(waiting), null);
  assert.equal(waiting.good, null);
  const loading = startRegion(waiting, waiting.generation);
  assert.equal(regionFrame(loading), 'loading');
  assert.equal(loading.requestedState, 'head');
  const ready = loaded();
  assert.equal(regionFrame(ready), 'ready');
  assert.equal(ready.good.result, working);
  assert.equal(ready.good.observation.loadedAt, loadedAt);
});

test('state changes retain only the same identity and retain original provenance', () => {
  const ready = loaded();
  const waiting = prepareRegion(ready, 'R1', 'head');
  assert.equal(regionFrame(waiting), 'stale');
  assert.equal(waiting.good, ready.good);
  assert.equal(waiting.good.observation.state, 'working');
  const loading = startRegion(waiting, waiting.generation);
  const failed = failRegion(loading, loading.generation,
    new ReadError('disconnected', 'Service unavailable'), loadedAt);
  assert.equal(regionFrame(failed), 'failed');
  assert.equal(failed.stale, true);
  assert.equal(failed.failure.observation, null);
  assert.equal(failed.failure.detail, null);
  assert.equal(failed.good, ready.good);
  for (const identity of ['R2', 'R1@2', '["R1","depends-on","R2"]']) {
    const other = prepareRegion(failed, identity, 'head');
    assert.equal(other.good, null);
    assert.equal(other.failure, null);
    assert.equal(regionFrame(other), null);
  }
});

test('CLI failure keeps reported state separate from requested state and good data', () => {
  const waiting = prepareRegion(loaded(), 'R1', 'head');
  const errorResult = {...working, scope: null, error: {code: 'invalid-catalog', detail: {input_state: 'working'}}};
  const failed = failRegion(startRegion(waiting, waiting.generation), waiting.generation,
    new ReadError('invalid-catalog', 'Bad pin', errorResult), loadedAt);
  assert.equal(failed.requestedState, 'head');
  assert.equal(failed.failure.observation.state, 'working');
  assert.equal(failed.failure.observation.scope, null);
  assert.equal(failed.failure.detail, errorResult.error.detail);
  assert.equal(failed.good.result, working);
  const retry = prepareRegion(failed, 'R1', 'head');
  assert.equal(retry.failure, null);
  assert.equal(regionFrame(retry), 'stale');
});

test('obsolete completions and removed regions cannot recover old observations', () => {
  const pending = startRegion(prepareRegion(loaded(), 'R1', 'head'), 2);
  for (const newer of [prepareRegion(pending, 'R2', 'head'), removeRegion(pending)]) {
    assert.equal(finishRegion(newer, pending.generation, working, loadedAt), newer);
    assert.equal(failRegion(newer, pending.generation, new Error('old'), loadedAt), newer);
    assert.equal(startRegion(newer, pending.generation), newer);
    assert.equal(newer.good, null);
  }
});

test('Refresh stales waiting and in-flight history, but an explicit reload clears it', () => {
  const result = {...working, state: 'retained', scope: 'history'};
  for (const started of [false, true]) {
    let region = prepareRegion(emptyRegion(), 'R1', 'retained');
    if (started) region = startRegion(region, region.generation);
    region = staleRegion(region);
    if (!started) region = startRegion(region, region.generation);
    region = finishRegion(region, region.generation, result, loadedAt);
    assert.equal(regionFrame(region), 'stale');
    region = prepareRegion(region, 'R1', 'retained');
    region = finishRegion(startRegion(region, region.generation), region.generation, result, loadedAt);
    assert.equal(regionFrame(region), 'ready');
  }
});

test('skipped basis removes failure, retaining only a good basis for the same edge', () => {
  for (const initial of [emptyRegion(), loaded('edge')]) {
    let region = prepareRegion(initial, 'edge', 'retained');
    region = failRegion(startRegion(region, region.generation), region.generation,
      new ReadError('revision-unavailable', 'Missing basis'), loadedAt);
    assert.equal(regionFrame(region), 'failed');
    region = prepareRegion(region, 'edge', 'retained');
    region = skipRegion(region, region.generation);
    assert.equal(region.failure, null);
    assert.equal(regionFrame(region), initial.good ? 'stale' : null);
  }
});

test('display has no state block for idle or queued reads without content', () => {
  for (const region of [emptyRegion(), prepareRegion(emptyRegion(), 'R1', 'head')]) {
    const display = regionDisplay(region);
    assert.equal(display.hasBlock, false);
    assert.equal(display.frame, null);
    assert.equal(display.request, null);
    assert.equal(display.content, null);
    assert.equal(display.message, region.phase === 'waiting' ? 'Waiting for earlier reads.' : '');
  }
});

test('display separates requested state from stale content through loading and failure', () => {
  const ready = loaded();
  const waiting = prepareRegion(ready, 'R1', 'head');
  const loading = startRegion(waiting, waiting.generation);
  const cliError = {...working, scope: null};
  const failed = failRegion(loading, loading.generation,
    new ReadError('invalid-catalog', 'Bad pin', cliError), loadedAt);
  const disconnected = failRegion(loading, loading.generation,
    new ReadError('disconnected', 'Service unavailable'), loadedAt);
  for (const [region, frame] of [[waiting, 'stale'], [loading, 'loading'],
    [failed, 'failed'], [disconnected, 'failed']]) {
    const display = regionDisplay(region);
    assert.equal(display.hasBlock, true);
    assert.equal(display.frame, frame);
    assert.equal(display.content.result, working);
    assert.equal(display.content.observation, ready.good.observation);
    assert.equal(display.content.observation.state, 'working');
    assert.equal(display.content.stale, true);
    assert.equal(display.content.label, 'Retained result is stale.');
    assert.deepEqual(display.request, region === waiting ? null : {state: 'head'});
  }
  assert.equal(regionDisplay(failed).failure.observation.state, 'working');
  assert.equal(regionDisplay(disconnected).failure.observation, null);
  const display = regionDisplay(ready);
  assert.equal(display.frame, 'ready');
  assert.equal(display.content.stale, false);
  assert.equal(display.content.label, '');
  assert.equal(display.request, null);
});
