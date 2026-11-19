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


class FindingsFreshnessTests(RepoFixture):
    def test_all_statuses_direct_staleness_and_unavailable_history(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        from tests.systura_viewer_fixtures import stage_freshness_changes
        records = stage_freshness_changes(self.repo)
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes, reads, mutation_states = [], [], []
        page = with_rendered_visibility(Path('viewer/index.html').read_text().replace('</body>', r"""
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
/* rendered visibility */
const wait = predicate => new Promise(resolve => {
  if (predicate()) return resolve();
  const observer = new MutationObserver(() => {
    if (predicate()) { observer.disconnect(); resolve(); }
  });
  observer.observe(document.body, {subtree: true, childList: true, attributes: true});
});
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
const content = () => document.querySelector('#freshness-content');
const entries = () => [...content().querySelectorAll('article')].map(row =>
  Object.fromEntries([...row.querySelectorAll('dt')].map(term =>
    [term.textContent, term.nextElementSibling.textContent])));
let outcome;
try {
  await wait(() => ready('freshness'));
  const drawer = document.querySelector('#findings-drawer');
  const summary = () => document.querySelector('#findings-attention-summary').textContent;
  assert(!drawer.open, 'attention summary starts in closed drawer');
  assert(summary().includes('Freshness observation (current): 2 need attention; 0 unknown'),
    'closed summary counts freshness attention, excluding pending with matching committed pin');
  const rows = entries();
  assert(rows.length === 4, 'four reviewable entries; Refines excluded');
  for (const [source, target, status] of [
    ['B', 'A', 'stale'], ['C', 'B', 'fresh'],
    ['U', 'A', 'unassessed'], ['S', 'P', 'pending']]) {
    assert(rows.some(row => row.source === source && row.target === target &&
      row.status === status), source + ' direct status');
  }
  assert(content().textContent.includes('nothing is propagated'), 'direct-only explanation');
  assert(content().textContent.includes('It is not approval'), 'no approval verdict');
  for (const status of ['fresh', 'stale', 'unassessed', 'pending']) {
    assert([...content().querySelectorAll('button')].some(button =>
      button.textContent === status + ': 1'), status + ' count');
  }
  await fetch('/unavailable', {method: 'POST'});
  document.querySelector('#refresh').click();
  await wait(() => document.querySelector('#freshness-observation [data-state="failed"]'));
  assert(!drawer.open, 'refresh does not open drawer');
  assert(summary().includes('current attention counts unavailable'),
    'failed read cannot report retained counts as current');
  assert(summary().includes('Retained stale counts: 2 need attention; 0 unknown'),
    'same retained result is explicitly stale in closed summary');
  assert(ready('structural'), 'unavailable history does not fail validation');
  assert(content().textContent.includes('Freshness unavailable'), 'stream unavailable');
  assert(JSON.stringify(entries()) === JSON.stringify(rows), 'only retained entries');
  const observation = document.querySelector('#freshness-observation').textContent;
  assert(observation.includes('revision-unavailable'), 'CLI error');
  assert(observation.includes('Retained result is stale.'), 'retained result labeled');
  const terms = [...document.querySelectorAll('#freshness-observation dt')]
    .map(term => [term.textContent, term.nextElementSibling.textContent]);
  for (const [key, value] of [['source', 'B'], ['kind', 'depends-on'], ['target', 'A']]) {
    assert(terms.some(([k, v]) => k === key && v === value), 'error attribution ' + key);
  }
  // Retained findings remain usable without treating their old status as current.
  const inspect = () => [...content().querySelectorAll('[data-inspect-location]')]
    .find(control => JSON.parse(control.dataset.edgeKey).source === 'B');
  drawer.open = true;
  document.querySelector('#freshness-tab').click();
  assert(shown(document.querySelector('#freshness-panel')), 'freshness controls are reachable');
  assert(inspect(), 'failed stream retains Inspect for B');
  inspect().click();
  const current = () => document.querySelector('[data-role="current-pane"]');
  await wait(() => ready('evidence-source') && current().querySelector('[data-state="ready"]'));
  const evidenceStatus = document.querySelector('#evidence-status-observation');
  assert(evidenceStatus.querySelector('[data-state="failed"]'), 'Inspect reads status again');
  assert(evidenceStatus.textContent.includes('revision-unavailable'), 'new status reports unavailable pin');
  assert(document.querySelector('#evidence-agreement').textContent.includes('Evidence incomplete'),
    'retained finding cannot establish agreement');
  assert(!document.querySelector('[data-role="basis-pane"] [data-state], [data-role="basis-pane"] pre'),
    'failed status supplies no basis observation or text');
  assert(document.querySelector('#evidence-source-content pre') && current().querySelector('pre'),
    'HEAD endpoint reads complete despite working status failure');
  assert(JSON.stringify(entries()) === JSON.stringify(rows), 'Inspect preserves retained stream');
  assert(document.querySelector('#freshness-observation').textContent === observation,
    'Inspect does not replace stream failure or provenance');
  document.querySelector('#close-evidence').click();
  assert(document.activeElement === inspect(), 'Close restores retained findings control');
  outcome = 'PASS: findings freshness';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""")).encode()
        repo = self.repo

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/unavailable':
                    mutation_states.append(tree_state(repo.root))
                    records['B']['links'] = [('Depends on', 'A@99', 'A')]
                    repo.write(records)
                    mutation_states.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                    return
                if self.path == '/test-result':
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
                        self.assertEqual(['PASS: findings freshness'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual([
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
        ] * 2 + ['/api/status?id=B&state=working', '/api/node?id=B&state=head',
                 '/api/node?id=A&state=head'], reads)
        self.assertEqual(before, mutation_states[0])
        self.assertEqual(mutation_states[1], tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
