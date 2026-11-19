// Pure change-table planning. Requests contain transport parameters, not URLs.
// Identity excludes selected state: retained results keep their own provenance.
import {edgeIdentity} from './basis.mjs';
const historyRegions = ['history', 'historical-text'];
const evidenceRegions = ['evidence-status', 'evidence-source', 'evidence-target', 'evidence-basis'];

function read(region, identity, operation, requestedState, parameters) {
  return {region, identity, requestedState, request: {operation, parameters}};
}

function modelRead(region, operation, state, id = null) {
  return read(region, id ?? 'model', operation, state,
    id === null ? {state} : {id, state});
}

function detailReads(selected, state) {
  return selected === null ? [] : [modelRead('detail-node', 'node', state, selected),
    modelRead('detail-status', 'status', state, selected)];
}

function evidenceReads(edge) {
  if (edge === null) return [];
  const identity = JSON.stringify(edgeIdentity(edge));
  return [read('evidence-status', identity, 'status', 'working', {id: edge.source, state: 'working'}),
    read('evidence-source', identity, 'node', 'head', {id: edge.source, state: 'head'}),
    read('evidence-target', identity, 'node', 'head', {id: edge.target, state: 'head'}),
    // The application obtains the pin from this generation's status at send time.
    {region: 'evidence-basis', identity, requestedState: 'retained',
      request: {operation: 'resolve', parameters: {id: edge.target}}, edge}];
}

export function planChange(action, {state = 'working', selected = null,
  previousSelected = null, evidence = null, previousEvidence = null, revision = null} = {}) {
  const findings = () => [modelRead('structural', 'validate', state),
    read('freshness', 'model', 'status', state, {all: 'true', state})];
  switch (action) {
    case 'open':
      return {reads: [modelRead('graph', 'graph', 'working'),
        modelRead('structural', 'validate', 'working'),
        read('freshness', 'model', 'status', 'working', {all: 'true', state: 'working'})]};
    case 'refresh':
    case 'state':
      return {reads: [modelRead('graph', 'graph', state), ...detailReads(selected, state),
        ...(action === 'refresh' ? evidenceReads(evidence) : []), ...findings()],
      stale: action === 'refresh' ? historyRegions : []};
    case 'select':
      return {reads: detailReads(selected, state),
        remove: selected === previousSelected ? [] : historyRegions};
    case 'history':
      return {reads: [read('history', selected, 'history', 'retained', {id: selected})]};
    case 'revision':
      return {reads: [read('historical-text', JSON.stringify([selected, revision]),
        'resolve', 'retained', {id: selected, revision})]};
    case 'inspect': {
      const reads = evidenceReads(evidence);
      const previous = evidenceReads(previousEvidence);
      return {reads, remove: reads[0]?.identity === previous[0]?.identity ? [] : evidenceRegions};
    }
    case 'close':
      return {remove: evidenceRegions};
    default:
      throw new Error(`Unknown viewer change: ${action}`);
  }
}
