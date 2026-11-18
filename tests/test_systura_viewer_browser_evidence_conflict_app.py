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


from tests.systura_viewer_fixtures import write_known_conflict


class BrowserEvidenceConflictAppTests(RepoFixture):
    def test_startup_conflict_fails_status_but_keeps_head_endpoints(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('committed endpoints', {
            'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]}})
        conflict = write_known_conflict(self.repo.root.parent / 'conflicts.json', revision=1)
        conflict_bytes = conflict.read_bytes()
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        requests = []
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
const frame = (id, state) => document.querySelector(`#${id}-observation [data-state="${state}"]`);
let outcome;
try {
  await wait(() => frame('freshness', 'failed'));
  assert(frame('structural', 'ready'), 'conflict does not prevent structural read');
  assert(byId('freshness-observation').textContent.includes('known-conflict'), 'stream conflict displayed');
  [...document.querySelectorAll('#list button')]
    .find(button => button.textContent.startsWith('B:')).click();
  await wait(() => frame('detail-status', 'failed'));
  assert(frame('detail-node', 'ready'), 'node survives status conflict');
  document.querySelector('#relationships [data-inspect-location]').click();
  await wait(() => byId('evidence-comparison').querySelector('[data-role="current-pane"] [data-state="ready"]'));
  assert(frame('evidence-status', 'failed'), 'evidence status fails');
  const status = byId('evidence-status-observation');
  assert(status.textContent.includes('known-conflict'), 'startup conflict error displayed');
  assert(status.textContent.includes('Reported state: working'), 'failed read keeps working provenance');
  assert(frame('evidence-source', 'ready'), 'source HEAD read continues');
  assert(byId('evidence-source-content').querySelector('pre').textContent.includes('A@1'), 'committed source text');
  assert(byId('evidence-comparison').querySelector('[data-role="current-target"] pre').textContent.includes('Text.'), 'committed target text');
  assert(byId('evidence-agreement').textContent.includes('Evidence incomplete'), 'conflict cannot establish agreement');
  assert(byId('evidence-basis-message').textContent === 'Basis unavailable: no single status entry for this edge.', 'basis skip reason');
  const basis = byId('evidence-comparison').querySelector('[data-role="basis-pane"]');
  assert(!basis.querySelector('[data-state]'), 'no invented retained observation');
  assert(!basis.textContent.includes('Text.'), 'no invented retained text');
  outcome = 'PASS: startup conflict evidence';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""").encode()
        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-result':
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

        adapter = ReadAdapter(self.repo.root, known_conflicts=[conflict])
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
                        self.assertEqual(['PASS: startup conflict evidence'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

        self.assertEqual(conflict_bytes, conflict.read_bytes())
        self.assertEqual([
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working', '/api/node?id=B&state=working',
            '/api/status?id=B&state=working', '/api/status?id=B&state=working',
            '/api/node?id=B&state=head', '/api/node?id=A&state=head',
        ], requests)
