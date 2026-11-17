// Page-level hostile-content request evidence retained across iframe reloads.
import {devtoolsPipe, closeBrowser} from './devtools-pipe.mjs';
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
const chrome = spawn(browser, ['--headless', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`,
  'about:blank'],
{stdio: ['ignore', 'ignore', 'inherit', 'pipe', 'pipe']});
const requests = [];
const apiRequests = [];
const {command} = devtoolsPipe(chrome, message => {
  if (message.method === 'Network.loadingFailed') {
    console.error('Page request failed:', message.params.errorText);
  }
  if (message.method === 'Network.requestWillBeSent') {
    const request = message.params.request;
    requests.push(request.url);
    if (new URL(request.url).pathname.startsWith('/api/')) apiRequests.push(request);
  }
});
const timeout = setTimeout(() => {
  console.error('Hostile-content page check timed out');
  chrome.kill();
  process.exitCode = 1;
}, 20000);
let scenarioError;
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
  assert.equal(paths.filter(path => path === '/api/node').length, 5, 'all detail and evidence endpoint reads');
  assert.equal(paths.filter(path => path === '/api/history').length, 1, 'history read');
  assert.equal(paths.filter(path => path === '/api/resolve').length, 2, 'historical text and basis reads');
  const readRoutes = new Set(['/api/graph', '/api/node', '/api/validate',
    '/api/status', '/api/history', '/api/resolve']);
  assert(apiRequests.length > 0, 'API request positive control');
  for (const request of apiRequests) {
    assert.equal(request.method, 'GET', 'inspection sends only read requests');
    assert(readRoutes.has(new URL(request.url).pathname), 'only fixed read routes');
    assert.equal(request.postData, undefined, 'no write payload');
  }
  assert(paths.includes('/test-invalid-pin'), 'failed-refresh fixture phase');
  assert(paths.includes('/test-repair'), 'explicit recovery phase');
  assert(requests.every(value => new URL(value).origin === new URL(url).origin),
    `Unexpected page request (including failed attempts): ${JSON.stringify(requests)}`);
  console.log('PASS: full-scenario page requests');
} catch (error) {
  scenarioError = error;
  throw error;
} finally {
  try { await closeBrowser(chrome, command, scenarioError); }
  finally { clearTimeout(timeout); }
}
