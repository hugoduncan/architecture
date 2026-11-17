// Resolve the conditional request only from the latest completed status read.
// A retained good result is not evidence for a new request's pin.
export function basisRequest(entry, status) {
  if (!status || status.identity !== entry.identity || status.phase !== 'idle' ||
      status.failure || !status.good || status.stale) {
    return {request: null, reason: 'Status read unavailable'};
  }
  const result = status.good.result;
  const matches = [...result.dependencies, ...result.addresses].filter(edge =>
    edge.source === entry.edge.source && edge.kind === entry.edge.kind &&
    edge.target === entry.edge.target);
  if (matches.length !== 1) {
    return {request: null, reason: matches.length === 0
      ? 'Edge not found in this status read' : 'Ambiguous edge in this read'};
  }
  if (matches[0].pin === null) return {request: null, reason: 'No pin in this status read'};
  return {request: {...entry.request,
    parameters: {...entry.request.parameters, revision: matches[0].pin}}, reason: null};
}
