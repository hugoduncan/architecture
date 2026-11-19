// Repository read smoke check with page-level network capture and external request blocking.
import {devtoolsPipe, closeBrowser} from './devtools-pipe.mjs';
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
const chrome = spawn(browser, ['--headless', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`,
  ...(process.env.CHROME_NET_LOG ? [`--log-net-log=${process.env.CHROME_NET_LOG}`] : []),
  'about:blank'],
{stdio: ['ignore', 'ignore', 'inherit', 'pipe', 'pipe']});
let stage = 'browser startup';
function markStage(value) {
  stage = value;
  console.error(`Repository check: ${stage}`);
}
let onPaused;
const requests = [];
const {command, pendingMethods} = devtoolsPipe(chrome, message => {
  if (message.method === 'Network.loadingFailed') {
    console.error('Page request failed:', message.params.errorText);
  }
  if (message.method === 'Network.requestWillBeSent') requests.push(message.params.request.url);
  if (message.method === 'Fetch.requestPaused') onPaused?.(message.params);
});
const timeout = setTimeout(() => { console.error(`Repository check timed out at ${stage}; pending: ${pendingMethods().join(', ')}`); chrome.kill(); process.exitCode = 1; }, 90000);
let scenarioError;
try {
  markStage('create target');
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
  await send('Network.enable');
  // Allow loopback service traffic, but fail all other page requests.
  onPaused = async request => {
    if (new URL(request.request.url).origin === new URL(url).origin) {
      await send('Fetch.continueRequest', {requestId: request.requestId});
    } else {
      await send('Fetch.failRequest', {requestId: request.requestId, errorReason: 'InternetDisconnected'});
    }
  };
  await send('Fetch.enable', {patterns: [{urlPattern: '*', requestStage: 'Request'}]});
  markStage('navigate to viewer');
  const navigation = await send('Page.navigate', {url});
  assert.equal(navigation.errorText, undefined, JSON.stringify(navigation));
  const ready = id => `document.querySelector('#${id}-observation [data-state="ready"]')`;
  markStage('wait for initial graph');
  await until(ready('freshness'));
  await until(`document.querySelector('#list button')`);
  markStage('search VIEW-R1');
  await evaluate(`document.querySelector('#search').value = 'VIEW-R1'; document.querySelector('#search').dispatchEvent(new Event('input'))`);
  await until(`document.querySelector('#list button')?.textContent.startsWith('VIEW-R1:')`);
  markStage('select VIEW-R1');
  await evaluate(`document.querySelector('#list button').click()`);
  await until(`document.querySelector('#detail h2')?.textContent === 'VIEW-R1'`);
  await until(`document.querySelector('#relationships button')`);
  const definition = await evaluate(`document.querySelector('#detail pre')?.textContent`);
  assert(definition?.startsWith('# VIEW-R1 Explore and Review Systura Models'),
    'Selected definition heading must be visible as literal text');
  assert(definition.includes('Keep exploration read-only until the developer explicitly confirms'),
    'Selected definition body must be visible');
  const endpoint = await evaluate(`document.querySelector('#relationships button').textContent.slice(5)`);
  markStage('traverse endpoint');
  await evaluate(`document.querySelector('#relationships button').click()`);
  await until(`document.querySelector('#detail h2')?.textContent === ${JSON.stringify(endpoint)}`);
  markStage('Back');
  await evaluate(`document.querySelector('#back').click()`);
  await until(`document.querySelector('#detail h2')?.textContent === 'VIEW-R1'`);
  await until(ready('detail-status'));
  markStage('retained history and exact text');
  await evaluate(`document.querySelector('#retained-history').open = true; document.querySelector('#load-history').click()`);
  await until(ready('history'));
  await evaluate(`document.querySelector('#history-content button').click()`);
  await until(ready('historical-text'));
  assert(await evaluate(`Boolean(document.querySelector('#historical-text-content pre')?.textContent)`));
  markStage('reviewable link evidence');
  await evaluate(`document.querySelector('#clear-search').click(); document.querySelector('#search').value = 'KAOS-D2'; document.querySelector('#search').dispatchEvent(new Event('input'))`);
  await until(`[...document.querySelectorAll('#list button')].some(b => b.textContent.startsWith('KAOS-D2:'))`);
  await evaluate(`[...document.querySelectorAll('#list button')].find(b => b.textContent.startsWith('KAOS-D2:')).click()`);
  await until(`${ready('detail-status')} && document.querySelector('#detail h2')?.textContent === 'KAOS-D2'`);
  markStage('Inspect KAOS-D2');
  await evaluate(`document.querySelector('#relationships [data-inspect-location]').click()`);
  await until(`document.querySelector('[data-role="retained-basis"] pre')`);
  assert(await evaluate(`Boolean(document.querySelector('#evidence-source-content pre')?.textContent)`));
  const previous = await evaluate(`document.querySelector('#graph-observation').textContent`);
  markStage('refresh');
  await evaluate(`document.querySelector('#refresh').click()`);
  await until(`${ready('freshness')} && ${ready('detail-status')} && document.querySelector('#graph-observation').textContent !== ${JSON.stringify(previous)}`);
  await until(`document.querySelector('[data-role="retained-basis"] pre')`);
  markStage('committed state');
  await evaluate(`document.querySelector('#state').value = 'head'; document.querySelector('#state').dispatchEvent(new Event('change'))`);
  await until(`${ready('freshness')} && ${ready('detail-status')} && document.querySelector('#graph-observation').textContent.includes('Read state: head')`);
  for (const path of ['/api/graph', '/api/node', '/api/validate', '/api/status', '/api/history', '/api/resolve']) {
    assert(requests.some(value => new URL(value).pathname === path), `Missing offline read ${path}`);
  }
  for (const path of ['/api/graph', '/api/node', '/api/validate', '/api/status']) {
    for (const state of ['working', 'head']) {
      assert(requests.some(value => { const request = new URL(value);
        return request.pathname === path && request.searchParams.get('state') === state;
      }), `Missing offline ${state} read ${path}`);
    }
  }
  assert(requests.every(value => new URL(value).origin === new URL(url).origin), JSON.stringify(requests));
  console.log(JSON.stringify({result: 'PASS', endpoint, requests}, null, 2));
} catch (error) {
  scenarioError = error;
  throw error;
} finally {
  try { await closeBrowser(chrome, command, scenarioError); }
  finally { clearTimeout(timeout); }
}
