// Real browser keyboard input through the Chrome DevTools pipe. No DOM clicks.
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
const chrome = spawn(browser, ['--headless', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`, 'about:blank'],
{stdio: ['ignore', 'ignore', 'ignore', 'pipe', 'pipe']});
let sequence = 0;
let buffer = '';
const pending = new Map();
let onPaused;

chrome.stdio[4].on('data', chunk => {
  buffer += chunk.toString();
  let end;
  while ((end = buffer.indexOf('\0')) !== -1) {
    const message = JSON.parse(buffer.slice(0, end));
    buffer = buffer.slice(end + 1);
    if (message.method === 'Fetch.requestPaused') onPaused?.(message.params);
    if (pending.has(message.id)) {
      const {resolve, reject} = pending.get(message.id);
      pending.delete(message.id);
      if (message.error) reject(Error(JSON.stringify(message.error)));
      else resolve(message.result);
    }
  }
});
function command(method, params = {}, sessionId) {
  return new Promise((resolve, reject) => {
    const id = ++sequence;
    pending.set(id, {resolve, reject});
    chrome.stdio[3].write(JSON.stringify({id, method, params, sessionId}) + '\0');
  });
}
const timeout = setTimeout(() => { console.error('Keyboard check timed out'); chrome.kill(); process.exitCode = 1; }, 20000);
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
  async function focus(selector) {
    for (let i = 0; i < 20; i++) {
      if (await evaluate(`document.activeElement.matches(${JSON.stringify(selector)})`)) {
        assert.equal(await evaluate(`document.activeElement.matches(':focus-visible') && getComputedStyle(document.activeElement).outlineStyle !== 'none'`), true);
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
  await until(`document.querySelector('#list [role="status"]').textContent.includes('1 / 2')`);
  await focus('#list button');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1'`);
  await focus('#detail button');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R2'`);
  await focus('#back');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1'`);
  await focus('#refresh');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#graph-status').textContent.startsWith('Graph loaded.')`);
  await focus('#clear-search');
  await enter();
  assert.equal(await evaluate(`document.activeElement.id`), 'search');
  await until(`document.querySelector('#list [role="status"]').textContent.includes('2 / 2')`);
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
  const statuses = exposed.filter(node => node.role?.value === 'status');
  assert.equal(statuses.length, 3, 'Graph, detail, and list status must be exposed');
  const byNodeId = new Map(nodes.map(node => [node.nodeId, node]));
  const text = node => [node.name?.value || '',
    ...(node.childIds || []).map(id => text(byNodeId.get(id)))].join(' ');
  for (const status of statuses) {
    const properties = Object.fromEntries(status.properties.map(p => [p.name, p.value.value]));
    assert.equal(properties.live, 'polite');
    assert.equal(properties.atomic, true);
  }
  for (const expected of ['Graph loaded.', 'Loaded R1.', '2 / 2']) {
    assert.equal(statuses.some(node => text(node).includes(expected)), true,
      `Status text absent from accessibility tree: ${expected}`);
  }
  // Pause a real graph request; inspect loading before allowing the read to proceed.
  const paused = new Promise(resolve => { onPaused = resolve; });
  await send('Fetch.enable', {patterns: [{urlPattern: '*/api/graph', requestStage: 'Request'}]});
  await focus('#refresh');
  await enter();
  const request = await paused;
  const loadingTree = await send('Accessibility.getFullAXTree');
  const loadingById = new Map(loadingTree.nodes.map(node => [node.nodeId, node]));
  const loadingText = node => [node.name?.value || '',
    ...(node.childIds || []).map(id => loadingText(loadingById.get(id)))].join(' ');
  const loadingStatuses = loadingTree.nodes.filter(node => !node.ignored && node.role?.value === 'status');
  for (const expected of ['Loading graph. Retained list is stale.', 'Detail invalidated. Refreshing…']) {
    assert.equal(loadingStatuses.some(node => loadingText(node).includes(expected)), true,
      `Loading status absent from accessibility tree: ${expected}`);
  }
  for (const status of loadingStatuses) {
    const properties = Object.fromEntries(status.properties.map(p => [p.name, p.value.value]));
    assert.equal(properties.live, 'polite');
    assert.equal(properties.atomic, true);
  }
  assert.equal(await evaluate(`document.querySelector('#detail h2') === null`), true);
  await send('Fetch.continueRequest', {requestId: request.requestId});
  await send('Fetch.disable');
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#graph-status').textContent.startsWith('Graph loaded.')`);
  console.log('PASS: accessible loading status');
  // Disable the browser's network, rather than replacing fetch or the service.
  await send('Network.enable');
  await send('Network.emulateNetworkConditions', {
    offline: true, latency: 0, downloadThroughput: -1, uploadThroughput: -1,
  });
  await focus('#refresh');
  await enter();
  await until(`document.querySelector('#detail-status').textContent.includes('Retry with Refresh.')`);
  const failedTree = await send('Accessibility.getFullAXTree');
  const failedById = new Map(failedTree.nodes.map(node => [node.nodeId, node]));
  const failedText = node => [node.name?.value || '',
    ...(node.childIds || []).map(id => failedText(failedById.get(id)))].join(' ');
  const failedStatuses = failedTree.nodes.filter(node => !node.ignored && node.role?.value === 'status');
  for (const expected of ['Retained list is stale.', 'R1', 'Retry with Refresh.']) {
    assert.equal(failedStatuses.some(node => failedText(node).includes(expected)), true,
      `Failure status absent from accessibility tree: ${expected}`);
  }
  for (const status of failedStatuses) {
    const properties = Object.fromEntries(status.properties.map(p => [p.name, p.value.value]));
    assert.equal(properties.live, 'polite');
    assert.equal(properties.atomic, true);
  }
  assert.equal(await evaluate(`document.querySelector('#detail h2') === null`), true);
  await send('Network.emulateNetworkConditions', {
    offline: false, latency: 0, downloadThroughput: -1, uploadThroughput: -1,
  });
  // Reconnection alone must not replace the retained error observation.
  assert.equal(await evaluate(`document.querySelector('#graph-status').textContent.includes('Retry with Refresh.')`), true);
  await focus('#refresh');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'R1' && document.querySelector('#graph-status').textContent.startsWith('Graph loaded.')`);
  console.log('PASS: accessible disconnection status and keyboard recovery');
  console.log('PASS: accessibility tree regions, controls, and live status');
  console.log('PASS: keyboard search, selection, traversal, Back, refresh, clear, and focus');
} finally {
  clearTimeout(timeout);
  chrome.kill();
}
