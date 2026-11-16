import {readGraph, readNode} from './reads.mjs';
import {listItems, observation, detail} from './presentation.mjs';
import {renderList, renderObservation, renderDetail} from './render.mjs';

const byId = id => document.getElementById(id);
let graph = null;
let selected = null;
const history = [];
let graphGeneration = 0;
let selectionGeneration = 0;

function failure(error) {
  return `${error.code || 'read-error'}: ${error.message}`;
}

function showList() {
  if (graph) renderList(byId('list'), listItems(graph, byId('search').value), select);
}

async function loadSelection(id) {
  const generation = ++selectionGeneration;
  byId('detail').replaceChildren();
  byId('detail-status').textContent = `Loading ${id}…`;
  byId('back').disabled = history.length === 0;
  try {
    const result = await readNode(id);
    if (generation !== selectionGeneration) return;
    renderDetail(byId('detail'), detail(result, new Date().toISOString()), select);
    const absent = graph && !graph.nodes.some(node => node.id === id);
    byId('detail-status').textContent = `Loaded ${id}.${absent ? ' Not in loaded list.' : ''}`;
  } catch (error) {
    if (generation !== selectionGeneration) return;
    byId('detail-status').textContent = `${id} — ${failure(error)} Retry with Refresh.`;
    if (error.cliResult) renderObservation(byId('detail'), observation(error.cliResult, new Date().toISOString()));
  }
}

function select(id) {
  if (selected !== null && selected !== id) history.push(selected);
  selected = id;
  return loadSelection(id);
}

async function refresh() {
  const generation = ++graphGeneration;
  ++selectionGeneration;
  byId('detail').replaceChildren();
  byId('detail-status').textContent = selected === null ? 'Select a proposition.' : 'Detail invalidated. Refreshing…';
  byId('graph-failure').replaceChildren();
  byId('graph-status').textContent = graph ? 'Loading graph. Retained list is stale.' : 'Loading graph…';
  try {
    const result = await readGraph();
    if (generation !== graphGeneration) return;
    graph = result;
    showList();
    renderObservation(byId('graph-observation'), observation(result, new Date().toISOString()));
    byId('graph-status').textContent = 'Graph loaded. Graph and detail are separate observations.';
  } catch (error) {
    if (generation !== graphGeneration) return;
    if (error.cliResult) renderObservation(byId('graph-failure'), observation(error.cliResult, new Date().toISOString()));
    byId('graph-status').textContent = `${failure(error)}${graph ? ' Retained list is stale.' : ''} Retry with Refresh.`;
  }
  if (selected !== null) await loadSelection(selected);
}

byId('search').addEventListener('input', showList);
byId('clear-search').addEventListener('click', () => {
  byId('search').value = '';
  showList();
  byId('search').focus();
});
byId('back').addEventListener('click', () => {
  if (!history.length) return;
  selected = history.pop();
  loadSelection(selected);
});
byId('refresh').addEventListener('click', refresh);
refresh();
