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


class DetailFreshnessTests(RepoFixture):
    def test_between_read_pin_change_and_failed_status_keep_node_relationships(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('basis', {'R1': {}, 'R2': {
            'links': [('Depends on', 'R1@1', 'R1')]}})
        self.repo.commit('target revision', {'R1': {'revision': 2}, 'R2': {
            'links': [('Depends on', 'R1@1', 'R1')]}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        release_status = threading.Event()
        outcomes, reads, mutation_states = [], [], []
        page = Path('viewer/index.html').read_text().replace('</body>', r"""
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
const select = () => [...document.querySelectorAll('#list button')]
  .find(button => button.textContent.startsWith('R2:')).click();
const freshness = () => document.querySelector('#detail-freshness-content').textContent;
let outcome;
try {
  await wait(() => ready('freshness'));
  select();
  await wait(() => ready('detail-status'));
  assert(ready('detail-node'), 'node succeeds before status');
  assert(freshness().includes('Reads disagree; refresh.'), 'between-read disagreement');
  assert(freshness().includes('Node read pin') && freshness().includes('Status read pin'), 'attributed pins');
  const values = [...document.querySelectorAll('#detail-freshness-content dt')]
    .map(term => [term.textContent, term.nextElementSibling.textContent]);
  assert(values.some(([key, value]) => key === 'Node read pin' && value === '1'), 'node pin unchanged');
  assert(values.some(([key, value]) => key === 'Status read pin' && value === '2'), 'new status pin');
  select();
  await wait(() => document.querySelector('#detail-status-observation [data-state="failed"]'));
  assert(ready('detail-node'), 'status failure does not fail node');
  assert(document.querySelector('#detail h2').textContent === 'R2', 'node remains visible');
  assert(document.querySelector('#relationships').textContent.includes('depends-on'), 'relationship remains visible');
  assert(freshness().includes('Freshness unavailable'), 'unavailable status');
  assert(document.querySelectorAll('#detail-freshness-content article').length === 1, 'retained status entries');
  const observation = document.querySelector('#detail-status-observation').textContent;
  assert(observation.includes('revision-unavailable'), 'real status error');
  assert(observation.includes('Retained result is stale.'), 'retained status labeled');
  const state = document.querySelector('#state');
  state.value = 'head';
  state.dispatchEvent(new Event('change'));
  await wait(() => ready('detail-node') &&
    document.querySelector('#detail-node-observation').textContent.includes('Read state: head'));
  const assertRetainedState = () => {
    const entries = [...document.querySelectorAll('#detail-freshness-content [data-role="finding"]')];
    assert(entries.length === 1 && entries.every(entry => entry.textContent.includes('Read state: working')),
      'each retained freshness entry labels its supplying working state beside HEAD node');
    assert(document.querySelector('#detail-status-observation').textContent.includes('Retained result is stale.'),
      'mixed-state status keeps stale provenance');
  };
  assertRetainedState();
  await fetch('/release-status', {method: 'POST'});
  await wait(() => document.querySelector('#detail-status-observation [data-state="failed"]'));
  assertRetainedState();
  // Wait for the full state-change sequence before reporting and stopping Chromium.
  await wait(() => document.querySelector('#freshness-observation [data-state="failed"]'));
  outcome = 'PASS: detail freshness';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""").encode()
        repo = self.repo
        status_reads = []

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/release-status':
                    release_status.set()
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
                    return
                if self.path.startswith('/api/'):
                    reads.append(self.path)
                if self.path == '/api/status?id=R2&state=head':
                    release_status.wait(15)
                    adapter.close()
                if self.path == '/api/status?id=R2&state=working':
                    # Node has completed. Change real repository input before status runs.
                    mutation_states.append(tree_state(repo.root))
                    status_reads.append(self.path)
                    pin = '2' if len(status_reads) == 1 else '999'
                    repo.write({'R1': {'revision': 2}, 'R2': {
                        'links': [('Depends on', 'R1@' + pin, 'R1')]}})
                    mutation_states.append(tree_state(repo.root))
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
                        self.assertEqual(['PASS: detail freshness'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual([
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
        ] + ['/api/node?id=R2&state=working', '/api/status?id=R2&state=working'] * 2 + [
            '/api/graph?state=head', '/api/node?id=R2&state=head',
            '/api/status?id=R2&state=head', '/api/validate?state=head',
            '/api/status?all=true&state=head',
        ], reads)
        self.assertEqual(before, mutation_states[0])
        self.assertEqual(mutation_states[1], mutation_states[2])
        self.assertEqual(mutation_states[3], tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
