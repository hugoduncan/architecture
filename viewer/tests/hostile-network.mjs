// Page-level hostile-content request evidence retained across iframe reloads.
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';
import {once} from 'node:events';

const [browser, profile, url] = process.argv.slice(2);
const chrome = spawn(browser, ['--headless', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`,
  'about:blank'],
{stdio: ['ignore', 'ignore', 'inherit', 'pipe', 'pipe']});
let sequence = 0;
let buffer = '';
const pending = new Map();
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
const timeout = setTimeout(() => {
  console.error('Hostile-content page check timed out');
  chrome.kill();
  process.exitCode = 1;
}, 20000);
try {
  const {targetId} = await command('Target.createTarget', {url: 'about:blank'});
  const {sessionId} = await command('Target.attachToTarget', {targetId, flatten: true});
  const send = (method, params) => command(method, params, sessionId);
  // Observe attempts, not completed resources. This array outlives iframe reloads
  // and includes failed requests from the target and its same-origin child frame.
  await send('Network.enable');
  await send('Page.navigate', {url});
  const result = await send('Runtime.evaluate', {
    expression: `new Promise(resolve => {
      const check = () => {
        if (document.body?.dataset.outcome) resolve(document.body.dataset.outcome);
        else setTimeout(check, 10);
      };
      check();
    })`,
    awaitPromise: true, returnByValue: true,
  });
  assert.equal(result.exceptionDetails, undefined, JSON.stringify(result.exceptionDetails));
  assert.equal(result.result.value, 'PASS: browser reads');
  const paths = requests.map(value => new URL(value).pathname);
  // Positive controls cover reads before and after reload and the failure phase.
  assert.equal(paths.filter(path => path === '/').length, 2, 'initial document and reload');
  assert.equal(paths.filter(path => path === '/api/graph').length, 4, 'all graph reads');
  assert.equal(paths.filter(path => path === '/api/node').length, 3, 'all detail reads');
  assert(paths.includes('/test-invalid-pin'), 'failed-refresh fixture phase');
  assert(paths.includes('/test-repair'), 'explicit recovery phase');
  assert(requests.every(value => new URL(value).origin === new URL(url).origin),
    `Unexpected page request (including failed attempts): ${JSON.stringify(requests)}`);
  console.log('PASS: full-scenario page requests');
} finally {
  clearTimeout(timeout);
  const exited = once(chrome, 'exit');
  await command('Browser.close');
  await exited;
}
