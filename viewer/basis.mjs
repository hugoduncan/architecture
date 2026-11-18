// Edge identity excludes pins and other fields supplied by separate reads.
export function sameEdge(left, right) {
  return left.source === right.source && left.kind === right.kind &&
    left.target === right.target;
}

export function statusEntries(edge, result) {
  return result ? [...result.dependencies, ...result.addresses]
    .filter(item => sameEdge(item, edge)) : [];
}

export function exactStatusEntry(edge, result) {
  const entries = statusEntries(edge, result);
  return entries.length === 1 ? entries[0] : null;
}

// Resolve the conditional request only from the latest completed status read.
// A retained good result is not evidence for a new request's pin.
export function basisRequest(entry, status) {
  if (!status || status.identity !== entry.identity || status.phase !== 'idle' ||
      status.failure || !status.good || status.stale) {
    return {request: null, reason: 'Status read unavailable'};
  }
  const result = status.good.result;
  const matches = statusEntries(entry.edge, result);
  if (matches.length !== 1) {
    return {request: null, reason: matches.length === 0
      ? 'Edge not found in this status read' : 'Ambiguous edge in this read'};
  }
  if (matches[0].pin === null) return {request: null, reason: 'No pin in this status read'};
  return {request: {...entry.request,
    parameters: {...entry.request.parameters, revision: matches[0].pin}}, reason: null};
}
