// Scheduling logic only. The application sends takeRead's request and passes
// its outcome to completeRead. A sent read remains active until it returns.
import {emptyRegion, prepareRegion, removeRegion, staleRegion, startRegion,
  finishRegion, failRegion, skipRegion} from './regions.mjs';

export function emptyQueue() {
  return {regions: {}, pending: [], active: null};
}

function current(regions, entry) {
  return regions[entry.region]?.generation === entry.generation;
}

// Reads are already in change-table order. Each has region, identity,
// requestedState and request. Conditional requests are resolved by the caller
// at send time, after earlier reads have completed.
export function queueChange(queue, {reads = [], remove = [], stale = []}) {
  const regions = {...queue.regions};
  for (const name of remove) regions[name] = removeRegion(regions[name] ?? emptyRegion());
  for (const name of stale) {
    if (regions[name]) regions[name] = staleRegion(regions[name]);
  }
  const entries = reads.map(read => {
    regions[read.region] = prepareRegion(regions[read.region] ?? emptyRegion(),
      read.identity, read.requestedState);
    return {...read, generation: regions[read.region].generation};
  });
  return {...queue, regions,
    pending: [...queue.pending.filter(entry => current(regions, entry)), ...entries]};
}

export function takeRead(queue) {
  if (queue.active || !queue.pending.length) return queue;
  const [active, ...pending] = queue.pending;
  return {...queue, pending, active,
    regions: {...queue.regions,
      [active.region]: startRegion(queue.regions[active.region], active.generation)}};
}

// Skip only an unsent conditional read. This never withdraws an active read.
export function skipRead(queue) {
  if (queue.active || !queue.pending.length) return queue;
  const [entry, ...pending] = queue.pending;
  return {...queue, pending, regions: {...queue.regions,
    [entry.region]: skipRegion(queue.regions[entry.region], entry.generation)}};
}

export function completeRead(queue, entry, outcome, loadedAt) {
  // Entry identity also prevents a duplicate completion from releasing a later read.
  if (queue.active !== entry) return queue;
  const region = queue.regions[entry.region];
  const updated = outcome.error
    ? failRegion(region, entry.generation, outcome.error, loadedAt)
    : finishRegion(region, entry.generation, outcome.result, loadedAt);
  return {...queue, active: null,
    regions: {...queue.regions, [entry.region]: updated}};
}
