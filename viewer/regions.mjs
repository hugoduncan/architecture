// Regional read state. Request identity excludes read state so a state change
// can retain the same entity's earlier observation with its own provenance.
import {observation} from './presentation.mjs';

export function emptyRegion(generation = 0) {
  return {generation, identity: null, requestedState: null, phase: 'idle',
    good: null, failure: null, stale: false};
}

export function prepareRegion(region, identity, requestedState) {
  const good = region.identity === identity ? region.good : null;
  return {generation: region.generation + 1, identity, requestedState,
    phase: 'waiting', good, failure: null, stale: good !== null};
}

// Removal advances, rather than resets, the counter to reject in-flight reads.
export function removeRegion(region) {
  return emptyRegion(region.generation + 1);
}

export function startRegion(region, generation) {
  return generation === region.generation && region.phase === 'waiting'
    ? {...region, phase: 'loading'} : region;
}

export function finishRegion(region, generation, result, loadedAt) {
  if (generation !== region.generation || region.phase !== 'loading') return region;
  return {...region, phase: 'idle', failure: null,
    good: {result, observation: observation(result, loadedAt)},
    // Refresh can mark a pending history read stale before it returns.
    stale: region.staleOnArrival === true, staleOnArrival: false};
}

export function failRegion(region, generation, error, loadedAt) {
  if (generation !== region.generation || region.phase !== 'loading') return region;
  return {...region, phase: 'idle', stale: region.good !== null,
    failure: {code: error.code || 'read-error', message: error.message,
      observation: error.cliResult ? observation(error.cliResult, loadedAt) : null},
    staleOnArrival: false};
}

export function staleRegion(region) {
  return {...region, stale: region.good !== null,
    staleOnArrival: region.phase === 'waiting' || region.phase === 'loading'};
}

// A conditional basis read can be skipped. No read means no invented block;
// an earlier good basis still has its own stale observation.
export function skipRegion(region, generation) {
  if (generation !== region.generation || region.phase !== 'waiting') return region;
  return {...region, phase: 'idle', failure: null, stale: region.good !== null};
}

export function regionFrame(region) {
  if (region.phase === 'loading') return 'loading';
  if (region.failure) return 'failed';
  if (region.good) return region.stale ? 'stale' : 'ready';
  return null;
}
