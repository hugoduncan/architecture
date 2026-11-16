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
        self.repo.commit('model', {'R1': {'revision': 10**99 + 7}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        page = b'''<!doctype html><pre id="result">NOT RUN</pre>
<script type="module">
import {readGraph, readNode, ReadError} from '/reads.mjs';
const assert = (value, message) => { if (!value) throw Error(message); };
try {
  const graph = await readGraph();
  assert(graph.scope === 'complete' && graph.nodes.length === 1, 'graph');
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
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
