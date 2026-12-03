// Edge identity excludes pins and other fields supplied by separate reads.
export function sameEdge(left, right) {
  return left.source === right.source && left.kind === right.kind &&
    left.target === right.target;
}

// The one identity tuple of an edge, in the field set of sameEdge. Callers add
// context (direction or group) around it and encode it as JSON.
export function edgeIdentity(edge) {
  return [edge.source, edge.kind, edge.target];
}

// The one text encoding of an edge identity: the evidence control key.
export function edgeKey(edge) {
  return JSON.stringify(edgeIdentity(edge));
}

// Report objects are replaced, not edited, when a read completes.
const statusIndexes = new WeakMap();

export function statusEntries(edge, result) {
  if (!result) return [];
  let index = statusIndexes.get(result);
  if (!index) {
    index = new Map();
    for (const rows of [result.dependencies, result.addresses]) {
      for (const row of rows) {
        const key = edgeKey(row);
        if (!index.has(key)) index.set(key, []);
        index.get(key).push(row);
      }
    }
    statusIndexes.set(result, index);
  }
  return index.get(edgeKey(edge)) ?? [];
}

// Keep the last displayed row when the replacement report cannot identify one.
export function freshnessSelection(row, observation, good) {
  if (good && observation === good.observation) return {row, observation, current: true};
  const matches = statusEntries(row, good?.result);
  return matches.length === 1 ? {row: matches[0], observation: good.observation, current: true}
    : {row, observation, current: false};
}

// A self-link has two node rows. Keep the direction of the inspected row.
export function nodeSelection(previous, observation, assessments, node) {
  for (const [row, attention] of assessments ?? []) {
    if (row.direction === previous.direction && sameEdge(row, previous)) {
      return {row, current: true, attention, observation: node.good.observation};
    }
  }
  return {row: previous, observation, current: false, attention: {message: 'Link is not in the last node read; use Refresh'}};
}
