// Real browser keyboard input through the Chrome DevTools pipe. No DOM clicks.
import {devtoolsPipe} from './devtools-pipe.mjs';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
const chrome = spawn(browser, ['--headless', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`, 'about:blank'],
{stdio: ['ignore', 'ignore', 'ignore', 'pipe', 'pipe']});
let onPaused;
const {command} = devtoolsPipe(chrome, message => {
  if (message.method === 'Fetch.requestPaused') onPaused?.(message.params);
});
const timeout = setTimeout(() => { console.error('Keyboard check timed out'); chrome.kill(); process.exitCode = 1; }, 45000);
try {
  const {targetId} = await command('Target.createTarget', {url: 'about:blank'});
  const {sessionId} = await command('Target.attachToTarget', {targetId, flatten: true});
  const send = (method, params) => command(method, params, sessionId);
  async function evaluate(expression) {
    const result = await send('Runtime.evaluate', {expression, returnByValue: true, awaitPromise: true});
    assert.equal(result.exceptionDetails, undefined, JSON.stringify(result.exceptionDetails));
    return result.result.value;
  }
  const until = expression => evaluate(`new Promise(resolve => {
    const ready = () => { if (${expression}) { observer.disconnect(); resolve(true); } };
    const observer = new MutationObserver(ready);
    observer.observe(document, {subtree:true, childList:true, characterData:true}); ready();
  })`);
  async function key(key, code, windowsVirtualKeyCode, modifiers = 0) {
    await send('Input.dispatchKeyEvent', {type:'keyDown', key, code, windowsVirtualKeyCode, modifiers, ...(key === 'Enter' ? {text:'\r'} : {})});
    await send('Input.dispatchKeyEvent', {type:'keyUp', key, code, windowsVirtualKeyCode, modifiers});
  }
  const tab = () => key('Tab', 'Tab', 9);
  const enter = () => key('Enter', 'Enter', 13);
  // Visible focus is a change in the rendered indicator, not a specific CSS property.
  const indicator = `(item => { const style = getComputedStyle(item);
    return [style.outlineStyle, style.outlineWidth, style.outlineColor, style.outlineOffset,
      style.boxShadow, style.borderTopStyle, style.borderTopWidth, style.borderTopColor].join('|'); })`;
  async function focus(selector) {
    const target = JSON.stringify(selector);
    // Record unfocused indicators before each Tab, because rendering can replace targets.
    // Records persist across calls for a control that already has focus on entry.
    const record = () => evaluate(`window.unfocusedIndicators ??= new WeakMap();
      document.querySelectorAll(${target}).forEach(item => {
        if (item !== document.activeElement) window.unfocusedIndicators.set(item, ${indicator}(item)); })`);
    for (let i = 0; i < 150; i++) {
      await record();
      if (await evaluate(`document.activeElement.matches(${target})`)) {
        if (!await evaluate(`window.unfocusedIndicators.has(document.activeElement)`)) {
          // Focused on entry with no unfocused record: move back once, record, and Tab again.
          await key('Tab', 'Tab', 9, 8);
          continue;
        }
        assert.equal(await evaluate(`document.activeElement.matches(':focus-visible')`), true);
        assert.equal(await evaluate(`window.unfocusedIndicators.has(document.activeElement) &&
          window.unfocusedIndicators.get(document.activeElement) !== ${indicator}(document.activeElement)`), true,
        `${selector} has a visible focus indicator`);
        return;
      }
      await tab();
    }
    assert.fail(`Keyboard cannot reach ${selector}`);
  }
  await send('Page.navigate', {url});
  await until(`document.querySelector('#list button')`);
  await focus('#search');
  await send('Input.insertText', {text:'R1'});
  await until(`document.querySelector('#list [role="status"]').textContent.includes('Showing 1 of 2')`);
  await focus('#list button');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1'`);
  await focus('#relationships button');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R2'`);
  await focus('#back');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1'`);
  await until(`document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#neighborhood a');
  assert.equal(await evaluate(`document.activeElement.getAttribute('aria-label').includes('R2')`), true);
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R2' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#back');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  console.log('PASS: keyboard neighborhood endpoint navigation');
  await focus('#refresh');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#freshness-observation [data-state="ready"]') && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#clear-search');
  await enter();
  assert.equal(await evaluate(`document.activeElement.id`), 'search');
  await until(`document.querySelector('#list [role="status"]').textContent.includes('Showing 2 of 2')`);
  // Overview controls use native keyboard input; only node activation selects.
  const overviewObservations = await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`);
  for (const [letter, code, mode] of [['t', 84, 'top-level'], ['m', 77, 'model-map']]) {
    await focus('#graph-mode');
    await key(letter, 'Key' + letter.toUpperCase(), code);
    await send('Input.dispatchKeyEvent', {type:'char', text:letter});
    await tab();
    assert.equal(await evaluate(`document.querySelector('#graph-mode').value`), mode);
    assert.equal(await evaluate(`document.querySelector('#detail h2').textContent`), 'R1');
    assert.deepEqual(await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`), overviewObservations);
  }
  // Width controls change visibility only; both rails restore keyboard focus.
  // Rendered node positions relative to the map canvas, and the canvas size.
  const mapPlaces = `(() => {
    const canvas = document.querySelector('#model-map .model-map-canvas').getBoundingClientRect();
    return [[Math.round(canvas.width), Math.round(canvas.height)],
      ...[...document.querySelectorAll('#model-map a')].map(node => {
        const bounds = node.getBoundingClientRect();
        return [node.textContent, Math.round(bounds.left - canvas.left), Math.round(bounds.top - canvas.top)];
      })];
  })()`;
  const mapPositions = await evaluate(mapPlaces);
  for (const [restore, activate] of [
    ['#restore-list', enter], ['#restore-links', () => key(' ', 'Space', 32)],
  ]) {
    await focus('#widen-graph');
    await activate();
    assert.equal(await evaluate(`document.activeElement.id === 'widen-graph' && document.querySelector('#widen-graph').getAttribute('aria-pressed') === 'true' && document.querySelector('#list-pane').hidden && document.querySelector('#links-pane').hidden`), true);
    const widthTree = await send('Accessibility.getFullAXTree');
    for (const name of ['Restore proposition list', 'Restore links and history']) {
      assert.equal(widthTree.nodes.some(node => !node.ignored &&
        node.role?.value === 'button' && node.name?.value === name), true);
    }
    await focus(restore);
    await activate();
    assert.equal(await evaluate(`document.activeElement.id === 'widen-graph' && document.activeElement.matches(':focus-visible') && document.querySelector('#widen-graph').getAttribute('aria-pressed') === 'false' && !document.querySelector('#list-pane').hidden && !document.querySelector('#links-pane').hidden && document.querySelector('#restore-list').hidden && document.querySelector('#restore-links').hidden`), true);
    assert.equal(await evaluate(`document.querySelector('#detail h2').textContent`), 'R1');
    assert.equal(await evaluate(`document.querySelector('#graph-mode').value`), 'model-map');
    assert.deepEqual(await evaluate(mapPlaces), mapPositions);
    assert.deepEqual(await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`), overviewObservations);
  }
  // Resizing must retain the keyboard route, selection, and fixed map slots.
  for (const width of [320, 1440]) {
    await send('Emulation.setDeviceMetricsOverride', {
      width, height: 900, deviceScaleFactor: 1, mobile: false,
    });
    assert.equal(await evaluate(`document.querySelector('#detail h2').textContent`), 'R1');
    assert.equal(await evaluate(`document.querySelector('#graph-mode').value`), 'model-map');
    assert.deepEqual(await evaluate(mapPlaces), mapPositions);
    assert.deepEqual(await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`), overviewObservations);
    await focus('#widen-graph');
    await enter();
    await focus('#restore-links');
    await enter();
    assert.equal(await evaluate(`document.activeElement.id`), 'widen-graph');
    await focus('#model-map a:not([aria-current="true"])');
  }
  console.log('PASS: keyboard graph width and both restore rails');
  await focus('#model-map a:not([aria-current="true"])');
  assert.equal(await evaluate(`document.activeElement.getAttribute('aria-label').includes('R2') && document.activeElement.getAttribute('aria-label').includes('outgoing links')`), true);
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R2' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  assert.equal(await evaluate(`document.querySelector('#graph-mode').value`), 'model-map');
  assert.equal(await evaluate(`document.querySelector('#model-map a[aria-current="true"]').textContent.includes('R2')`), true);
  await focus('#back');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#graph-mode');
  await key('n', 'KeyN', 78);
  await send('Input.dispatchKeyEvent', {type:'char', text:'n'});
  await tab();
  assert.equal(await evaluate(`document.querySelector('#graph-mode').value`), 'neighborhood');
  console.log('PASS: keyboard overview modes and map selection');
  // New retained reads and evidence use real keyboard activation as well.
  await focus('#retained-history > summary');
  await enter();
  await focus('#load-history');
  await enter();
  await until(`document.querySelector('#history-observation [data-state="ready"]')`);
  const historyTree = await send('Accessibility.getFullAXTree');
  assert.equal(historyTree.nodes.some(node => !node.ignored &&
    node.role?.value === 'button' && node.name?.value === 'Read historical R1@1'), true);
  await focus('#history-content button');
  assert.equal(await evaluate(`document.activeElement.textContent`), 'Read historical R1@1');
  await enter();
  await until(`document.querySelector('#historical-text-observation [data-state="ready"]')`);
  assert.equal(await evaluate(`Boolean(document.querySelector('#historical-text-content pre'))`), true);
  await focus('#history-content summary');
  await enter();
  assert.equal(await evaluate(`document.activeElement.parentElement.open`), true);
  await focus('#relationships [data-inspect-location]');
  await enter();
  await until(`document.querySelector('[data-role="retained-basis"] pre')`);
  assert.equal(await evaluate(`document.querySelector('#evidence-agreement').textContent.includes('Evidence reads agree on revisions and pin.')`), true);
  const evidenceTree = await send('Accessibility.getFullAXTree');
  const evidenceNodes = evidenceTree.nodes.filter(node => !node.ignored);
  for (const name of ['Close evidence', 'Select source', 'Select target']) {
    assert.equal(evidenceNodes.some(node =>
      node.role?.value === 'button' && node.name?.value === name), true,
    `Missing named evidence button: ${name}`);
  }
  for (const selector of ['#evidence-select-source', '#evidence-select-target']) {
    await focus(selector);
  }
  await focus('#close-evidence');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#evidence').hidden && document.activeElement.matches('#relationships [data-inspect-location]')`), true);
  // Selecting the target replaces detail controls; Close must find the same edge.
  await enter();
  await until(`document.querySelector('[data-role="retained-basis"] pre')`);
  await focus('#evidence-select-target');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R2' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#close-evidence');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#evidence').hidden && document.activeElement.matches('#relationships [data-inspect-location]')`), true);
  await enter();
  await until(`document.querySelector('[data-role="retained-basis"] pre')`);
  // Source navigation must also work by keyboard, not just expose a named button.
  await focus('#graph-observation summary');
  await enter();
  await focus('[data-role="basis-pane"] details summary');
  await enter();
  const targetDetailTime = await evaluate(`document.querySelector('#detail-node-observation').textContent`);
  await focus('#evidence-select-source');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  assert.notEqual(await evaluate(`document.querySelector('#detail-node-observation').textContent`), targetDetailTime);
  assert.equal(await evaluate(`document.querySelector('#graph-observation details').open && document.querySelector('[data-role="basis-pane"] details').open`), true, 'unrelated reads preserve graph and evidence disclosures');
  assert.equal(await evaluate(`!document.querySelector('#evidence').hidden && Boolean(document.querySelector('[data-role="retained-basis"] pre'))`), true);
  await focus('#close-evidence');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#evidence').hidden && document.activeElement.matches('#relationships [data-inspect-location]')`), true);
  console.log('PASS: keyboard evidence source navigation');
  await focus('#back');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R2' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#back');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  console.log('PASS: keyboard history and evidence, including replacement-control Close focus');
  // Findings use keyboard activation too, including a hidden opener fallback.
  await focus('#findings-drawer > summary');
  await enter();
  await focus('#attention-tab');
  await send('Input.dispatchKeyEvent', {type: 'keyDown', key: 'End', code: 'End'});
  await send('Input.dispatchKeyEvent', {type: 'keyUp', key: 'End', code: 'End'});
  assert.equal(await evaluate(`document.activeElement.id === 'freshness-tab' && !document.querySelector('#freshness-panel').hidden`), true);
  await focus('#freshness-content [data-inspect-location]');
  await enter();
  await until(`document.querySelector('[data-role="retained-basis"] pre')`);
  await focus('[role=tab][aria-selected="true"]');
  await send('Input.dispatchKeyEvent', {type: 'keyDown', key: 'ArrowLeft', code: 'ArrowLeft'});
  await send('Input.dispatchKeyEvent', {type: 'keyUp', key: 'ArrowLeft', code: 'ArrowLeft'});
  await focus('#findings-drawer > summary');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#findings-drawer').open`), false);
  await focus('#close-evidence');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#findings-drawer').open`), true, 'Close reveals the findings opener');
  assert.equal(await evaluate(`document.querySelector('#evidence').hidden && document.activeElement.matches('#freshness-content [data-inspect-location]')`), true);
  await enter();
  await until(`document.querySelector('[data-role="retained-basis"] pre')`);
  const staleIndex = await evaluate(`[...document.querySelectorAll('#freshness-content fieldset button')].findIndex(button => button.textContent.startsWith('stale:')) + 1`);
  assert.ok(staleIndex > 0);
  await focus(`#freshness-content fieldset button:nth-of-type(${staleIndex})`);
  await enter();
  assert.equal(await evaluate(`document.activeElement.matches('#freshness-content fieldset button[aria-pressed="true"]')`), true, 'category activation retains keyboard focus');
  assert.equal(await evaluate(`!document.querySelector('#freshness-content [data-inspect-location]') && !document.querySelector('#evidence').hidden && Boolean(document.querySelector('[data-role="retained-basis"] pre'))`), true);
  await focus('[role=tab][aria-selected="true"]');
  await send('Input.dispatchKeyEvent', {type: 'keyDown', key: 'Home', code: 'Home'});
  await send('Input.dispatchKeyEvent', {type: 'keyUp', key: 'Home', code: 'Home'});
  await focus('[role=tab][aria-selected="true"]');
  await send('Input.dispatchKeyEvent', {type: 'keyDown', key: 'End', code: 'End'});
  await send('Input.dispatchKeyEvent', {type: 'keyUp', key: 'End', code: 'End'});
  assert.equal(await evaluate(`document.querySelector('#freshness-content fieldset button[aria-pressed="true"]').textContent.startsWith('stale:')`), true, 'category survives tab changes');
  await focus('#close-evidence');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#evidence').hidden && document.activeElement.id === 'freshness-content' && !document.querySelector('#evidence-agreement').textContent`), true);
  await focus('#freshness-content fieldset button:last-child');
  await enter();
  assert.equal(await evaluate(`Boolean(document.querySelector('#freshness-content [data-inspect-location]'))`), true);
  console.log('PASS: keyboard findings Inspect, category, Close fallback, and reset');
  // Finding endpoint controls must navigate by keyboard, not only Inspect.
  const findingsObservation = await evaluate(`document.querySelector('#freshness-observation').textContent`);
  const findingTree = await send('Accessibility.getFullAXTree');
  for (const [position, endpoint, id] of [[2, 'target', 'R2'], [1, 'source', 'R1']]) {
    assert.equal(findingTree.nodes.some(node => !node.ignored &&
      node.role?.value === 'button' && node.name?.value === `Open ${endpoint} ${id}`), true);
    const earlierDetail = await evaluate(`document.querySelector('#detail-node-observation').textContent`);
    await focus(`#freshness-content article button:nth-of-type(${position})`);
    await enter();
    await until(`document.querySelector('#detail h2')?.textContent === '${id}' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
    assert.notEqual(await evaluate(`document.querySelector('#detail-node-observation').textContent`), earlierDetail);
    assert.equal(await evaluate(`document.querySelector('#freshness-observation').textContent`), findingsObservation);
  }
  console.log('PASS: keyboard finding endpoint navigation');
  // Inspect Chromium's actual accessibility tree, not inferred DOM semantics.
  const {nodes} = await send('Accessibility.getFullAXTree');
  const exposed = nodes.filter(node => !node.ignored);
  const named = (role, name) => exposed.some(node =>
    node.role?.value === role && node.name?.value === name);
  for (const name of ['Proposition list', 'Selected proposition']) {
    assert.equal(named('region', name), true, `Missing named region: ${name}`);
  }
  for (const name of ['Refresh', 'Back', 'Clear search']) {
    assert.equal(named('button', name), true, `Missing named button: ${name}`);
  }
  assert.equal(named('searchbox', 'Search ID or title'), true);
  for (const name of ['Model state', 'Entity', 'Lifecycle']) {
    assert.equal(named('combobox', name), true, `Missing named selector: ${name}`);
  }
  for (const name of ['Requirements', 'Decisions', 'Qualities', 'Needs attention or unknown (freshness observation)']) {
    assert.equal(named('checkbox', name), true, `Missing named checkbox: ${name}`);
  }
  for (const name of ['Clear all filters', 'Load', 'Inspect evidence']) {
    assert.equal(named('button', name), true, `Missing named read control: ${name}`);
  }
  for (const selector of ['#state', '#filter-entity', '#filter-type input',
    '#filter-lifecycle', '#clear-filters']) {
    await focus(selector);
  }
  console.log('PASS: accessible selector and retained-read names and keyboard focus');
  // Native type-ahead matches visible labels: Committed (HEAD), not value head.
  await focus('#state');
  await key('c', 'KeyC', 67);
  await send('Input.dispatchKeyEvent', {type:'char', text:'c'});
  await tab();
  assert.equal(await evaluate(`document.querySelector('#state').value`), 'head');
  await until(`document.querySelector('#freshness-observation [data-state="ready"]') && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#state');
  await key('w', 'KeyW', 87);
  await send('Input.dispatchKeyEvent', {type:'char', text:'w'});
  await tab();
  assert.equal(await evaluate(`document.querySelector('#state').value`), 'working');
  await until(`document.querySelector('#freshness-observation [data-state="ready"]') && document.querySelector('#detail-status-observation [data-state="ready"]')`);

  const beforeFacets = await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`);
  for (const [selector, letter, code, value] of [
    ['#filter-entity', 'e', 69, 'ex'],
    ['#filter-lifecycle', 'a', 65, 'active'],
  ]) {
    await focus(selector);
    await key(letter, 'Key' + letter.toUpperCase(), code);
    await send('Input.dispatchKeyEvent', {type:'char', text:letter});
    await tab();
    assert.equal(await evaluate(`document.querySelector('${selector}').value`), value);
  }
  for (const selector of ['#filter-type input[value="requirements"]', '#filter-attention']) {
    await focus(selector);
    await key(' ', 'Space', 32);
    assert.equal(await evaluate(`document.querySelector('${selector}').checked`), selector === '#filter-attention');
    await key(' ', 'Space', 32);
  }
  assert.deepEqual(await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`), beforeFacets);
  console.log('PASS: native selector keyboard activation');
  // Clear all filters must also clear search through keyboard activation.
  const observationsBeforeFilters = await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`);
  await focus('#search');
  await send('Input.insertText', {text:'R1'});
  await until(`document.querySelector('#list [role="status"]').textContent.includes('Showing 1 of 2')`);
  await focus('#clear-filters');
  await enter();
  await until(`document.querySelector('#list [role="status"]').textContent.includes('Showing 2 of 2')`);
  for (const selector of ['#search', '#filter-entity', '#filter-lifecycle']) {
    assert.equal(await evaluate(`document.querySelector('${selector}').value`), '');
  }
  assert.deepEqual(await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`), observationsBeforeFilters);
  console.log('PASS: keyboard clear all filters preserves read observations');

  // Summary buttons apply the same facets without reading the model again.
  const summaryTree = await send('Accessibility.getFullAXTree');
  for (const [index, facet, value] of [
    [1, 'entity', 'ex'], [2, 'type', 'requirements'], [3, 'lifecycle', 'active'],
  ]) {
    const label = `${value}: 2`;
    assert.equal(summaryTree.nodes.some(node => !node.ignored &&
      node.role?.value === 'button' && node.name?.value === label), true,
    `Missing named summary control: ${label}`);
    await focus(`#model-summary fieldset:nth-of-type(${index}) button`);
    await enter();
    assert.equal(await evaluate(facet === 'type'
      ? `[...document.querySelectorAll('#filter-type input:checked')].map(input => input.value).join()`
      : `document.querySelector('#filter-${facet}').value`), value);
    assert.equal(await evaluate(`document.querySelector('#list [role="status"]').textContent.includes('Showing 2 of 2')`), true);
  }
  assert.deepEqual(await evaluate(`['graph', 'detail-node', 'detail-status', 'structural', 'freshness'].map(region => document.querySelector('#' + region + '-observation').textContent)`), observationsBeforeFilters);
  await focus('#clear-filters');
  await enter();
  console.log('PASS: keyboard model summary facets and accessible names');

  const statuses = exposed.filter(node => node.role?.value === 'status');
  assert.ok(statuses.length >= 2, 'Selection and list status must be exposed');
  const byNodeId = new Map(nodes.map(node => [node.nodeId, node]));
  const text = node => [node.name?.value || '',
    ...(node.childIds || []).map(id => text(byNodeId.get(id)))].join(' ');
  for (const status of statuses) {
    const properties = Object.fromEntries(status.properties.map(p => [p.name, p.value.value]));
    assert.equal(properties.live, 'polite');
    assert.equal(properties.atomic, true);
  }
  for (const expected of ['R1', 'Showing 2 of 2']) {
    assert.equal(statuses.some(node => text(node).includes(expected)), true,
      `Status text absent from accessibility tree: ${expected}`);
  }
  // Pause a real graph request; inspect loading before allowing the read to proceed.
  const paused = new Promise(resolve => { onPaused = resolve; });
  await send('Fetch.enable', {patterns: [{urlPattern: '*/api/graph?*', requestStage: 'Request'}]});
  await focus('#refresh');
  await enter();
  const request = await paused;
  const loadingTree = await send('Accessibility.getFullAXTree');
  const loadingStatuses = loadingTree.nodes.filter(node => !node.ignored && node.role?.value === 'status');
  const loadingAllText = loadingTree.nodes.filter(node => !node.ignored).map(node => node.name?.value || '').join(' ');
  for (const expected of ['Loading…', 'Retained result is stale.', 'Waiting for earlier reads.']) {
    assert.equal(loadingAllText.includes(expected), true,
      `Loading status absent from accessibility tree: ${expected}`);
  }
  for (const status of loadingStatuses) {
    const properties = Object.fromEntries(status.properties.map(p => [p.name, p.value.value]));
    assert.equal(properties.live, 'polite');
    assert.equal(properties.atomic, true);
  }
  assert.equal(await evaluate(`document.querySelector('#detail h2')?.textContent === 'R1'`), true);
  await send('Fetch.continueRequest', {requestId: request.requestId});
  await send('Fetch.disable');
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#freshness-observation [data-state="ready"]') && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  console.log('PASS: accessible loading status');
  // Disable the browser's network, rather than replacing fetch or the service.
  await send('Network.enable');
  await send('Network.emulateNetworkConditions', {
    offline: true, latency: 0, downloadThroughput: -1, uploadThroughput: -1,
  });
  await focus('#refresh');
  await enter();
  await until(`document.querySelector('#freshness-observation [data-state="failed"]')`);
  const failedTree = await send('Accessibility.getFullAXTree');
  const failedAllText = failedTree.nodes.filter(node => !node.ignored).map(node => node.name?.value || '').join(' ');
  const failedStatuses = failedTree.nodes.filter(node => !node.ignored && node.role?.value === 'status');
  for (const expected of ['Retained result is stale.', 'R1', 'Reported state: unavailable (service failure).']) {
    assert.equal(failedAllText.includes(expected), true,
      `Failure status absent from accessibility tree: ${expected}`);
  }
  for (const status of failedStatuses) {
    const properties = Object.fromEntries(status.properties.map(p => [p.name, p.value.value]));
    assert.equal(properties.live, 'polite');
    assert.equal(properties.atomic, true);
  }
  assert.equal(await evaluate(`document.querySelector('#detail h2')?.textContent === 'R1'`), true);
  await send('Network.emulateNetworkConditions', {
    offline: false, latency: 0, downloadThroughput: -1, uploadThroughput: -1,
  });
  // Reconnection alone must not replace the retained error observation.
  assert.equal(await evaluate(`Boolean(document.querySelector('#graph-observation [data-state="failed"]'))`), true);
  await focus('#refresh');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#freshness-observation [data-state="ready"]') && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  console.log('PASS: accessible disconnection status and keyboard recovery');
  console.log('PASS: accessibility tree regions, controls, and live status');
  console.log('PASS: keyboard search, selection, traversal, Back, refresh, clear, and focus');
} finally {
  clearTimeout(timeout);
  const exited = once(chrome, 'exit');
  chrome.kill();
  await exited;
}
