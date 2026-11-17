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
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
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
  assert(!document.querySelector('#detail [aria-label="Detail observation"]'), 'one detail observation');
  document.querySelector('#refresh').click();
  await wait(() => ready('freshness'));
  outcome = 'PASS: app controls';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""")).encode()


        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-result':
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
        ] * 2, reads)
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
