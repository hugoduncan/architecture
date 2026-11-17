import {ReadDriver} from './driver.mjs';
import {listItems, detail} from './presentation.mjs';
import {emptyRegion, regionDisplay} from './regions.mjs';
import {renderList, renderRegionObservation, renderDetail} from './render.mjs';

const byId = id => document.getElementById(id);
const driver = new ReadDriver();
let selected = null;
const history = [];
let shownGraph = null;
let shownDetail = null;
const region = name => driver.state.regions[name] || emptyRegion();
const context = () => ({selected, state: byId('state').value});

function showList() {
  const graph = region('graph').good?.result;
  if (graph) renderList(byId('list'), listItems(graph, byId('search').value), select);
}

function show() {
  for (const name of ['graph', 'detail-node', 'detail-status', 'structural', 'freshness']) {
    renderRegionObservation(byId(`${name}-observation`), regionDisplay(region(name)));
  }
  const graph = region('graph').good;
  if (graph !== shownGraph) {
    shownGraph = graph;
    showList();
  }
  const node = region('detail-node').good;
  if (node !== shownDetail) {
    shownDetail = node;
    if (node) {
      renderDetail(byId('detail'), detail(node.result, node.observation.loadedAt), select,
        {includeObservation: false});
    } else byId('detail').replaceChildren();
  }
  const absent = graph && selected !== null && !graph.result.nodes.some(node => node.id === selected);
  byId('detail-status').textContent = selected === null ? 'Select a proposition.'
    : absent ? `${selected}: Not in loaded list.` : selected;
  byId('back').disabled = history.length === 0;
}

function select(id) {
  const previousSelected = selected;
  if (selected !== null && selected !== id) history.push(selected);
  selected = id;
  return driver.change('select', {...context(), previousSelected});
}

byId('search').addEventListener('input', showList);
byId('clear-search').addEventListener('click', () => {
  byId('search').value = '';
  showList();
  byId('search').focus();
});
byId('back').addEventListener('click', () => {
  if (!history.length) return;
  const previousSelected = selected;
  selected = history.pop();
  driver.change('select', {...context(), previousSelected});
});
byId('refresh').addEventListener('click', () => driver.change('refresh', context()));
byId('state').addEventListener('change', () => driver.change('state', context()));
driver.addEventListener('change', show);
driver.change('open');
