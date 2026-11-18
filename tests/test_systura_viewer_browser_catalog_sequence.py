"""Real Chromium fetches through the production HTTP and CLI boundaries."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class BrowserCatalogSequenceTests(RepoFixture):
    def test_malformed_pin_retains_separate_observations(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        records = {'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]}}
        self.repo.commit('valid pinned relationship', records)
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes, requests, mutation_states = [], [], []
        page = Path('viewer/index.html').read_text().replace('</body>', r"""
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const byId = id => document.getElementById(id);
const wait = predicate => new Promise(resolve => {
  if (predicate()) return resolve();
  const observer = new MutationObserver(() => {
    if (predicate()) { observer.disconnect(); resolve(); }
  });
  observer.observe(document.body, {subtree: true, childList: true, attributes: true});
});
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
const fields = container => Object.fromEntries([...container.querySelectorAll('dt')]
  .map(term => [term.textContent, term.nextElementSibling.textContent]));
let outcome;
try {
  await wait(() => ready('freshness'));
  [...document.querySelectorAll('#list button')]
    .find(button => button.textContent.startsWith('B:')).click();
  await wait(() => ready('detail-status'));
  byId('retained-history').open = true;
  byId('load-history').click();
  await wait(() => ready('history'));
  document.querySelector('#relationships [data-inspect-location]').click();
  const basis = () => document.querySelector('[data-role="basis-pane"]');
  const target = () => document.querySelector('[data-role="current-pane"]');
  await wait(() => basis().querySelector('[data-state="ready"]'));
  const historyContent = byId('history-content').innerHTML;
  const sourceContent = byId('evidence-source-content').innerHTML;
  const basisText = basis().querySelector('pre').textContent;
  await fetch('/test-corrupt', {method: 'POST'});
  byId('refresh').click();
  const failed = id => document.querySelector(`#${id}-observation [data-state="failed"]`);
  await wait(() => failed('freshness'));
  const model = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  const checkFailure = (block, requested, retained) => {
    assert(block, 'failed observation exists');
    for (const text of ['invalid-catalog', 'Requested state: ' + requested,
        'Reported state: working', 'Retained result state: ' + retained,
        'Retained result is stale.']) assert(block.textContent.includes(text), text);
  };
  model.forEach(id => checkFailure(failed(id), 'working', 'working'));
  checkFailure(failed('evidence-status'), 'working', 'working');
  checkFailure(failed('evidence-source'), 'head', 'head');
  checkFailure(target().querySelector('[data-state="failed"]'), 'head', 'head');
  assert(basis().querySelector('[data-state="stale"]'), 'basis retained stale without read');
  assert(basis().querySelector('pre').textContent === basisText, 'exact basis retained');
  assert(byId('evidence-source-content').innerHTML === sourceContent, 'source retained unchanged');
  assert(byId('history-content').innerHTML === historyContent, 'history retained unchanged');
  assert(document.querySelector('#history-observation [data-state="stale"]'), 'history unread and stale');
  assert(byId('structural-content').textContent.includes('Structural findings unavailable'), 'structural unavailable');
  assert(byId('structural-observation').textContent.includes('error'), 'structural error diagnostic');
  assert(!byId('load-history').disabled, 'history Load available');
  assert(document.querySelector('#relationships [data-inspect-location]'), 'stale Inspect available');
  byId('load-history').click();
  await wait(() => failed('history'));
  checkFailure(failed('history'), 'retained', 'retained');
  const fixedIds = ['history-observation', 'history-content', 'evidence-status-observation',
    'evidence-status-content', 'evidence-source-observation', 'evidence-source-content',
    'evidence-comparison', 'evidence-agreement'];
  const fixed = fixedIds.map(id => byId(id).innerHTML);
  byId('state').value = 'head';
  byId('state').dispatchEvent(new Event('change'));
  await wait(() => failed('freshness'));
  model.forEach(id => checkFailure(failed(id), 'head', 'working'));
  fixedIds.forEach((id, index) => assert(byId(id).innerHTML === fixed[index],
    'HEAD selection preserves fixed region: ' + id));
  outcome = 'PASS: catalog sequence';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""").encode()

        repo = self.repo
        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-corrupt':
                    mutation_states.append(tree_state(repo.root))
                    records['B']['links'] = [('Depends on', 'A@x', 'A')]
                    repo.write(records)
                    mutation_states.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'ok', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

            def do_GET(self):
                if self.path.startswith('/api/'):
                    requests.append(self.path)
                if self.path == '/test-page':
                    self.send_bytes(200, page, 'text/html; charset=utf-8')
                else:
                    super().do_GET()

        adapter = ReadAdapter(self.repo.root)
        self.addCleanup(adapter.close)
        with ViewerServer(adapter) as server:
            server.RequestHandlerClass = TestPageHandler
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as profile:
                    process = subprocess.Popen([
                        browser, '--headless', '--no-first-run',
                        '--disable-background-networking', f'--user-data-dir={profile}',
                        f'http://127.0.0.1:{server.server_port}/test-page',
                    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    try:
                        self.assertTrue(completed.wait(20), 'Browser did not report a result')
                        self.assertEqual(['PASS: catalog sequence'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, mutation_states[0])
        self.assertNotEqual(before, mutation_states[1])
        self.assertEqual(mutation_states[1], tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

        model = lambda state: [f'/api/graph?state={state}',
                               f'/api/node?id=B&state={state}',
                               f'/api/status?id=B&state={state}']
        findings = lambda state: [f'/api/validate?state={state}',
                                  f'/api/status?all=true&state={state}']
        evidence = ['/api/status?id=B&state=working', '/api/node?id=B&state=head',
                    '/api/node?id=A&state=head']
        self.assertEqual(['/api/graph?state=working'] + findings('working')
                         + model('working')[1:] + ['/api/history?id=B'] + evidence
                         + ['/api/resolve?id=A&revision=1'] + model('working')
                         + evidence + findings('working') + ['/api/history?id=B']
                         + model('head') + findings('head'), requests)
