// Repository read smoke check with page-level network capture and external request blocking.
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';
import {once} from 'node:events';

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
let sequence = 0;
let buffer = '';
const pending = new Map();
let onPaused;
const requests = [];

chrome.stdio[4].on('data', chunk => {
  buffer += chunk.toString();
  let end;
  while ((end = buffer.indexOf('\0')) !== -1) {
    const message = JSON.parse(buffer.slice(0, end));
    buffer = buffer.slice(end + 1);
    if (message.method === 'Network.loadingFailed') {
      console.error('Page request failed:', message.params.errorText);
    }
    if (message.method === 'Network.requestWillBeSent') requests.push(message.params.request.url);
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
    pending.set(id, {resolve, reject, method});
    chrome.stdio[3].write(JSON.stringify({id, method, params, sessionId}) + '\0');
  });
}
const timeout = setTimeout(() => { console.error(`Repository check timed out at ${stage}; pending: ${[...pending.values()].map(value => value.method).join(', ')}`); chrome.kill(); process.exitCode = 1; }, 20000);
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
  markStage('wait for initial graph');
  await until(`document.querySelector('#list button')`);
  markStage('search VIEW-R1');
  await evaluate(`document.querySelector('#search').value = 'VIEW-R1'; document.querySelector('#search').dispatchEvent(new Event('input'))`);
  await until(`document.querySelector('#list button')?.textContent.startsWith('VIEW-R1:')`);
  markStage('select VIEW-R1');
  await evaluate(`document.querySelector('#list button').click()`);
  await until(`document.querySelector('#detail h2')?.textContent === 'VIEW-R1'`);
  await until(`document.querySelector('#detail button')`);
  const definition = await evaluate(`document.querySelector('#detail pre')?.textContent`);
  assert(definition?.startsWith('# VIEW-R1 Explore and Review Systura Models'),
    'Selected definition heading must be visible as literal text');
  assert(definition.includes('Keep exploration read-only until the developer explicitly confirms'),
    'Selected definition body must be visible');
  const endpoint = await evaluate(`document.querySelector('#detail button').textContent.slice(5)`);
  markStage('traverse endpoint');
  await evaluate(`document.querySelector('#detail button').click()`);
  await until(`document.querySelector('#detail h2')?.textContent === ${JSON.stringify(endpoint)}`);
  markStage('Back');
  await evaluate(`document.querySelector('#back').click()`);
  await until(`document.querySelector('#detail h2')?.textContent === 'VIEW-R1'`);
  markStage('refresh');
  await evaluate(`document.querySelector('#refresh').click()`);
  await until(`document.querySelector('#detail h2')?.textContent === 'VIEW-R1' && document.querySelector('#graph-status').textContent.startsWith('Graph loaded.')`);
  assert(requests.some(value => new URL(value).pathname === '/api/graph'));
  assert(requests.some(value => new URL(value).pathname === '/api/node'));
  assert(requests.every(value => new URL(value).origin === new URL(url).origin), JSON.stringify(requests));
  console.log(JSON.stringify({result: 'PASS', endpoint, requests}, null, 2));
} finally {
  clearTimeout(timeout);
  // Graceful close flushes the browser-wide NetLog, including background requests.
  const exited = once(chrome, 'exit');
  await command('Browser.close');
  await exited;
}
