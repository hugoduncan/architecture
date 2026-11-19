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
from tests.systura_viewer_fixtures import with_rendered_visibility


class BrowserEvidenceFindingsAppTests(RepoFixture):
    def test_findings_inspect_and_filtered_close_focus(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        records = {'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]}}
        self.repo.commit('committed active endpoints', records)
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        reads = []
        page = with_rendered_visibility(Path('viewer/index.html').read_text().replace('</body>', r"""
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const byId = id => document.getElementById(id);
/* rendered visibility */
const wait = predicate => new Promise(resolve => {
  if (predicate()) return resolve();
  const observer = new MutationObserver(() => {
    if (predicate()) { observer.disconnect(); resolve(); }
  });
  observer.observe(document.body, {subtree: true, childList: true, attributes: true});
});
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
let outcome;
try {
  await wait(() => ready('freshness'));
  const inspect = () => document.querySelector('#freshness-content [data-inspect-location]');
  const category = value => [...byId('freshness-content').querySelectorAll('fieldset button')]
    .find(button => button.textContent.startsWith(value + ':'));
  const basisReady = () => byId('evidence-comparison')
    .querySelector('[data-role="basis-pane"] [data-state="ready"]');
  byId('findings-drawer').open = true;
  byId('freshness-tab').click();
  assert(shown(byId('freshness-panel')), 'findings Inspect is in the visible tab');
  assert(inspect(), 'findings provide Inspect without a detail selection');
  inspect().click();
  await wait(basisReady);
  assert(byId('back').disabled && !byId('relationships').querySelector('[data-inspect-location]'),
    'findings Inspect does not select detail');
  assert(byId('evidence-agreement').textContent.includes('Evidence reads agree on revisions and pin.'),
    'findings evidence uses real matching reads');
  byId('close-evidence').click();
  assert(document.activeElement === inspect(), 'Close finds the replacement findings control');
  assert(!shown(byId('evidence')), 'Close hides evidence');
  inspect().click();
  await wait(basisReady);
  category('stale').click();
  assert(!inspect(), 'category removes the opening edge control');
  assert(shown(byId('evidence')) && basisReady(), 'filter leaves evidence intact');
  byId('close-evidence').click();
  assert(document.activeElement === byId('freshness-content'), 'Close falls back to findings');
  assert(!shown(byId('evidence')), 'filtered Close hides evidence');
  assert(!byId('evidence-agreement').textContent, 'Close clears agreement');
  [...byId('freshness-content').querySelectorAll('button')]
    .find(button => button.textContent === 'Show all findings').click();
  assert(inspect(), 'clearing the category restores Inspect');
  outcome = 'PASS: findings evidence focus';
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
                if self.path.startswith('/api/'):
                    reads.append(self.path)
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
                        self.assertEqual(['PASS: findings evidence focus'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        evidence = ['/api/status?id=B&state=working', '/api/node?id=B&state=head',
                    '/api/node?id=A&state=head', '/api/resolve?id=A&revision=1']
        self.assertEqual(['/api/graph?state=working', '/api/validate?state=working',
                          '/api/status?all=true&state=working', *evidence, *evidence], reads)
