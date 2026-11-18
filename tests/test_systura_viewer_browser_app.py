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


class BrowserAppTests(RepoFixture):
    def test_controls_read_regions_in_selected_state(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {'revision': 10**99 + 7},
                                   'R2': {'links': [('Depends on', 'R1@' + str(10**99 + 7), 'R1')]}})
        self.repo.write({'R1': {'revision': 10**99 + 7},
                         'R2': {'links': [('Depends on', 'R1', 'R1')]}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        mutation_states = []
        reads = []
        page = (Path('viewer/index.html').read_text().replace('</body>', r"""
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const wait = predicate => new Promise(resolve => {
  if (predicate()) return resolve();
  const observer = new MutationObserver(() => {
    if (predicate()) { observer.disconnect(); resolve(); }
  });
  observer.observe(document.body, {subtree: true, childList: true, attributes: true});
});
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
const click = id => [...document.querySelectorAll('#list button')].find(b => b.textContent.startsWith(id + ':')).click();
let outcome;
try {
  await wait(() => ready('freshness'));
  assert(ready('graph') && ready('structural'), 'open observations');
  const findings = () => document.querySelector('#freshness-content');
  const category = label => [...findings().querySelectorAll('fieldset button')]
    .find(button => button.textContent === label);
  category('fresh: 0').click();
  assert(findings().textContent.includes('No items match this filter'), 'zero category');
  assert(findings().textContent.includes('Showing 0 of 1; hidden: 1.'), 'filtered counts');
  assert(category('fresh: 0').getAttribute('aria-pressed') === 'true', 'active category');
  category('Show all findings').click();
  assert(findings().querySelectorAll('article').length === 1, 'restore full stream');
  category('pending: 1').click();
  const structural = () => document.querySelector('#structural-content');
  const severity = label => [...structural().querySelectorAll('fieldset button')]
    .find(button => button.textContent === label);
  severity('incomplete: 1').click();
  assert(structural().querySelectorAll('article').length === 1, 'selected severity');
  category('fresh: 0').click();
  assert(structural().querySelectorAll('article').length === 1, 'status leaves severity items');
  assert(severity('incomplete: 1').getAttribute('aria-pressed') === 'true', 'independent severity');
  severity('Show all findings').click();
  assert(category('fresh: 0').getAttribute('aria-pressed') === 'true', 'severity leaves status');
  severity('incomplete: 1').click();
  category('pending: 1').click();
  const search = document.querySelector('#search');
  search.value = 'missing proposition';
  search.dispatchEvent(new Event('input'));
  assert(findings().querySelectorAll('article').length === 1, 'independent search');
  document.querySelector('#clear-search').click();
  click('R1');
  await wait(() => ready('detail-status'));
  assert(document.querySelector('#detail h2').textContent === 'R1', 'selected R1');
  click('R2');
  await wait(() => ready('detail-status'));
  assert(document.querySelector('#detail h2').textContent === 'R2', 'selected R2');
  document.querySelector('#back').click();
  await wait(() => ready('detail-status'));
  assert(document.querySelector('#detail h2').textContent === 'R1', 'Back');
  const state = document.querySelector('#state');
  state.value = 'head';
  state.dispatchEvent(new Event('change'));
  await wait(() => ready('freshness'));
  for (const id of ['graph', 'detail-node', 'detail-status', 'structural', 'freshness']) {
    assert(ready(id) && document.querySelector(`#${id}-observation`).textContent.includes('Read state: head'), id + ' HEAD');
  }
  assert(category('pending: 1').getAttribute('aria-pressed') === 'true', 'category survives state change');
  assert(structural().textContent.includes('Severity incomplete is not in this read.'), 'absent severity');
  assert(structural().textContent.includes('Active severity: incomplete'), 'absent filter retained');
  assert(!severity('incomplete: 0'), 'absent severity has no count');
  assert(structural().textContent.includes('validate reported no structural diagnostics.'), 'valid empty stream');
  assert(!structural().textContent.includes('No items match this filter'), 'empty is not no-match');
  assert(findings().querySelectorAll('article').length === 1, 'independent populated stream');
  severity('Show all findings').click();
  assert(structural().textContent.includes('Active severity: All'), 'clear absent severity');
  assert(category('pending: 1').getAttribute('aria-pressed') === 'true', 'clear leaves status');
  category('pending: 1').click();
  assert(!document.querySelector('#detail [aria-label="Detail observation"]'), 'one detail observation');
  document.querySelector('#refresh').click();
  await wait(() => ready('freshness'));
  assert(category('pending: 1').getAttribute('aria-pressed') === 'true', 'category survives refresh');
  await fetch('/test-corrupt-catalog', {method: 'POST'});
  document.querySelector('#refresh').click();
  const failed = id => document.querySelector(`#${id}-observation [data-state="failed"]`);
  await wait(() => failed('freshness'));
  for (const id of ['graph', 'detail-node', 'detail-status', 'structural', 'freshness']) {
    const block = failed(id);
    assert(block, id + ' failed');
    const text = block.textContent;
    assert(text.includes('invalid-catalog'), id + ' catalog error');
    assert(text.includes('Requested state: head'), id + ' requested HEAD');
    assert(text.includes('Reported state: working'), id + ' reported working');
    assert(text.includes('Retained result state: head'), id + ' retained HEAD');
    assert(text.includes('Retained result is stale.'), id + ' stale label');
    assert(block.querySelectorAll('details').length === 1, id + ' compact disclosure');
    const reported = block.querySelector('section[aria-label="Reported state"]');
    const retained = block.querySelector('section[aria-label="Retained result state"]');
    assert(reported && retained && reported !== retained, id + ' separate provenance');
    assert(reported.querySelector('dl') && retained.querySelector('dl')
      && reported.querySelector('pre') && retained.querySelector('pre'),
      id + ' complete failure and retained metadata');
  }
  assert(document.querySelector('#detail h2').textContent === 'R1', 'retained same-ID detail');
  assert(document.querySelectorAll('#list button').length === 2, 'retained graph list');
  assert(category('pending: 1').getAttribute('aria-pressed') === 'true', 'category survives failure');
  assert(findings().querySelectorAll('article').length === 1, 'filtered retained findings');
  outcome = 'PASS: app controls';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""")).encode()


        repo = self.repo

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-corrupt-catalog':
                    mutation_states.append(tree_state(repo.root))
                    repo.write({'R1': {'revision': 10**99 + 7},
                                'R2': {'links': [('Depends on', 'R1@x', 'R1')]}})
                    mutation_states.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'ok', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

            def do_GET(self):
                if self.path == '/test-page':
                    self.send_bytes(200, page, 'text/html; charset=utf-8')
                else:
                    if self.path.startswith('/api/'):
                        reads.append(self.path)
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
                        self.assertTrue(completed.wait(30), f'Browser did not report a result: {reads}')
                        self.assertEqual(['PASS: app controls'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual([
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
            '/api/node?id=R1&state=working', '/api/status?id=R1&state=working',
            '/api/node?id=R2&state=working', '/api/status?id=R2&state=working',
            '/api/node?id=R1&state=working', '/api/status?id=R1&state=working',
        ] + [
            '/api/graph?state=head', '/api/node?id=R1&state=head',
            '/api/status?id=R1&state=head', '/api/validate?state=head',
            '/api/status?all=true&state=head',
        ] * 3, reads)
        self.assertEqual(before, mutation_states[0])
        self.assertNotEqual(before, mutation_states[1])
        self.assertEqual(mutation_states[1], tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
