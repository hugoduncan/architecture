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


class BrowserReadTests(RepoFixture):
    def test_same_origin_reads_and_literal_missing_id(self):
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
        page = b'''<!doctype html><pre id="result">NOT RUN</pre>
<script type="module">
import {readGraph, readNode, ReadError} from '/reads.mjs';
import {ReadDriver} from '/driver.mjs';
const assert = (value, message) => { if (!value) throw Error(message); };
try {
  const graph = await readGraph();
  assert(graph.scope === 'complete' && graph.nodes.length === 2, 'graph');
  const node = await readNode('R1');
  assert(node.scope === 'node' && node.node.id === 'R1', 'node');
  assert(node.node.revision === '1' + '0'.repeat(98) + '7', 'exact revision');
  for (const id of ['--help', 'missing&root=/tmp?x=#fragment']) {
    try { await readNode(id); throw Error('accepted missing ID'); }
    catch (error) {
      assert(error instanceof ReadError && error.code === 'unknown-id', 'literal ID');
      assert(error.cliResult.diagnostics.length > 0, 'retained CLI diagnostics');
    }
  }
  const driver = new ReadDriver();
  await driver.change('open');
  assert(driver.state.regions.graph.good.result.scope === 'complete', 'queued graph');
  assert(driver.state.regions.structural.good.result.scope === 'validate', 'queued validate');
  assert(driver.state.regions.freshness.good.result.scope === 'relationship-freshness', 'queued status');
  const edge = {source: 'R2', kind: 'depends-on', target: 'R1'};
  await driver.change('inspect', {evidence: edge});
  const basis = driver.state.regions['evidence-basis'];
  assert(basis.good.result.revision === '1' + '0'.repeat(98) + '7', 'conditional exact pin');
  assert(basis.good.result.state === 'retained', 'retained basis');
  // A failed status still permits both endpoint reads; no earlier basis is borrowed.
  await driver.change('inspect', {evidence: {...edge, source: 'missing'}, previousEvidence: edge});
  assert(driver.state.regions['evidence-status'].failure.code === 'unknown-id', 'failed status');
  assert(driver.state.regions['evidence-target'].good.result.node.id === 'R1', 'continued target');
  assert(driver.state.regions['evidence-basis'].good === null, 'skipped basis');
  assert(driver.state.pending.length === 0 && driver.state.active === null, 'drained');
  document.querySelector('#result').textContent = 'PASS: browser reads';
} catch (error) { document.querySelector('#result').textContent = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: document.querySelector('#result').textContent});
</script>'''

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
                        self.assertTrue(completed.wait(20), 'Browser did not report a result')
                        self.assertEqual(['PASS: browser reads'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual([
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
            '/api/status?id=R2&state=working', '/api/node?id=R2&state=head',
            '/api/node?id=R1&state=head',
            '/api/resolve?id=R1&revision=' + str(10**99 + 7),
            '/api/status?id=missing&state=working', '/api/node?id=missing&state=head',
            '/api/node?id=R1&state=head',
        ], reads[4:])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
