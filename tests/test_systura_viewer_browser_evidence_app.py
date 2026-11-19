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


class BrowserEvidenceAppTests(RepoFixture):
    def test_inspect_fixed_states_and_close(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('evidence model', {'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]},
                                            'C': {'links': [('Depends on', 'A', 'A')]}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        reads = []
        preserved = []
        repeat_preserved = []
        unpinned_preserved = []
        repo = self.repo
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
const byId = id => document.getElementById(id);
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
const inspect = () => document.querySelector('#relationships [data-inspect-location]');
let outcome;
try {
  await wait(() => ready('freshness'));
  [...document.querySelectorAll('#list button')].find(b => b.textContent.startsWith('B:')).click();
  await wait(() => ready('detail-status'));
  inspect().click();
  assert(!byId('evidence').hidden && byId('back').disabled, 'Inspect does not navigate');
  await wait(() => byId('evidence-comparison').querySelector('[data-role="retained-basis"] pre'));
  assert(byId('evidence-agreement').textContent.includes('Evidence reads agree on revisions and pin.'), 'agreement');
  assert(byId('evidence-status-observation').textContent.includes('Read state: working'), 'fixed working');
  assert(byId('evidence-source-observation').textContent.includes('Read state: head'), 'fixed HEAD');
  // Same-key Inspect retains its basis when the replacement status fails.
  const originalBasis = byId('evidence-comparison').querySelector('[data-role="retained-basis"] pre').textContent;
  await fetch('/test-break-same-edge', {method: 'POST'});
  inspect().click();
  assert(byId('evidence-comparison').querySelector('[data-role="retained-basis"] pre').textContent === originalBasis,
    'same edge keeps basis immediately');
  await wait(() => ready('evidence-source') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] [data-state="ready"]'));
  assert(byId('evidence-status-observation').textContent.includes('revision-unavailable'),
    'replacement status fails visibly');
  assert(byId('evidence-status-observation').textContent.includes('Retained result is stale.'),
    'earlier status remains separately stale');
  assert(byId('evidence-agreement').textContent.includes('Evidence incomplete'),
    'retained status cannot establish current agreement');
  const keptBasis = byId('evidence-comparison').querySelector('[data-role="basis-pane"]');
  assert(keptBasis.querySelector('[data-state="stale"]') &&
    keptBasis.textContent.includes('Retained result state: retained'), 'kept basis retains stale provenance');
  assert(byId('evidence-basis-message').textContent ===
    'Basis not read again: no single status entry for this edge.', 'kept basis explains skipped read');
  assert(keptBasis.querySelector('[data-role="retained-basis"] pre').textContent === originalBasis, 'failed status preserves exact basis text');
  await fetch('/test-repair-same-edge', {method: 'POST'});
  inspect().click();
  await wait(() => byId('evidence-comparison').querySelector('[data-role="basis-pane"] [data-state="ready"]'));
  assert(byId('evidence-agreement').textContent.includes('Evidence reads agree on revisions and pin.'),
    'explicit same-key retry recovers agreement');
  assert(!byId('evidence-status-observation').textContent.includes('revision-unavailable'),
    'retry clears earlier failure');
  // Removing this edge's working pin keeps its earlier basis, but not agreement.
  await fetch('/test-unpin-same-edge', {method: 'POST'});
  inspect().click();
  assert(keptBasis.querySelector('[data-role="retained-basis"] pre').textContent === originalBasis,
    'unpin same edge keeps basis immediately');
  await wait(() => ready('evidence-source') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] [data-state="ready"]'));
  assert(ready('evidence-status'), 'unpinned status succeeds');
  assert(byId('evidence-agreement').textContent.includes('Evidence disagrees'),
    'working null pin disagrees with committed pin');
  assert(byId('evidence-basis-message').textContent ===
    'Basis not read again: the status entry has no pin.', 'kept basis explains absent pin');
  assert(keptBasis.querySelector('[data-state="stale"]') &&
    keptBasis.textContent.includes('Retained result state: retained'), 'unpinned basis stays stale');
  assert(keptBasis.querySelector('[data-role="retained-basis"] pre').textContent === originalBasis,
    'unpinned status preserves exact basis');
  // Full Refresh must keep the same no-read basis state, not only Inspect.
  byId('refresh').click();
  assert(keptBasis.querySelector('[data-state="stale"]'), 'Refresh immediately stales kept basis');
  await wait(() => ready('freshness'));
  assert(ready('evidence-status') && ready('evidence-source') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] [data-state="ready"]'),
    'Refresh completes new evidence observations before findings');
  assert(byId('evidence-agreement').textContent.includes('Evidence disagrees'),
    'Refresh preserves working versus committed pin disagreement');
  assert(byId('evidence-basis-message').textContent ===
    'Basis not read again: the status entry has no pin.', 'Refresh explains skipped basis');
  assert(keptBasis.querySelector('[data-state="stale"]') &&
    keptBasis.textContent.includes('Retained result state: retained'),
    'Refresh keeps retained provenance stale without a new basis read');
  assert(keptBasis.querySelector('[data-role="retained-basis"] pre').textContent === originalBasis,
    'Refresh preserves exact earlier basis text');
  await fetch('/test-repin-same-edge', {method: 'POST'});
  inspect().click();
  await wait(() => keptBasis.querySelector('[data-state="ready"]'));
  assert(byId('evidence-agreement').textContent.includes('Evidence reads agree on revisions and pin.'),
    'explicit retry after repinning restores agreement and basis');
  const basis = byId('evidence-comparison').innerHTML;
  byId('state').value = 'head';
  byId('state').dispatchEvent(new Event('change'));
  await wait(() => ready('freshness'));
  assert(byId('evidence-comparison').innerHTML === basis, 'state change leaves evidence intact');
  byId('evidence-select-target').click();
  await wait(() => ready('detail-status'));
  assert(!byId('evidence').hidden && !byId('back').disabled, 'endpoint selection keeps evidence');
  byId('close-evidence').click();
  assert(byId('evidence').hidden, 'Close hides evidence');
  // Attention grouping can put C's unpinned link before B's pinned link.
  // Find B's row from its displayed direction, kind, and endpoint.
  const named = (root, name) => [...root.querySelectorAll('button')].find(b => b.textContent === name);
  const replacement = [...document.querySelectorAll('#relationships article')]
    .filter(row => row.textContent.includes('incoming · depends-on') && named(row, 'Open B'))
    .map(row => named(row, 'Inspect evidence'))[0];
  assert(replacement && document.activeElement === replacement, 'Close finds replacement incoming control');
  replacement.click();
  await wait(() => byId('evidence-comparison').querySelector('[data-role="retained-basis"] pre'));
  assert(byId('detail-status').textContent === 'A', 'Inspect keeps selected target');
  // A different, unpinned edge must not inherit the earlier retained basis.
  [...document.querySelectorAll('#list button')].find(b => b.textContent.startsWith('C:')).click();
  await wait(() => ready('detail-status'));
  inspect().click();
  assert(!byId('evidence-comparison').querySelector('[data-role="retained-basis"] pre'),
    'different edge removes old basis immediately');
  await wait(() => byId('evidence-agreement').textContent.includes('Evidence reads agree on revisions and pin.'));
  assert(byId('evidence-basis-message').textContent === 'No pin. There is no retained basis to compare.',
    'absent pin explains skipped basis');
  const unpinnedBasis = byId('evidence-comparison').querySelector('[data-role="basis-pane"]');
  assert(!unpinnedBasis.querySelector('pre, [data-state]'), 'no invented basis content or read frame');
  assert(ready('evidence-source') && byId('evidence-source-content').textContent.includes('C'),
    'committed source still loads');
  assert(byId('evidence-comparison').querySelector('[data-role="current-pane"] pre'),
    'committed target still loads');
  // Replace detail with another edge: Close must focus the location, not a stale control.
  [...document.querySelectorAll('#list button')].find(b => b.textContent.startsWith('B:')).click();
  await wait(() => ready('detail-status'));
  assert(!byId('evidence').hidden, 'unrelated selection keeps open evidence');
  byId('close-evidence').click();
  assert(document.activeElement === byId('relationships'), 'Close falls back to relationships when edge is absent');
  assert(byId('evidence').hidden, 'fallback Close hides evidence');
  for (const id of ['evidence-status-content', 'evidence-source-content', 'evidence-agreement']) {
    assert(byId(id).textContent === '', 'Close removes ' + id);
  }
  assert(!byId('evidence-comparison').querySelector('[data-role="retained-basis"], [data-role="current-target"]'),
    'Close removes comparison content');
  [...document.querySelectorAll('#list button')].find(b => b.textContent.startsWith('C:')).click();
  await wait(() => ready('detail-status'));
  // Keep the HEAD relationship control, but remove its working status entry.
  await fetch('/test-remove-edge', {method: 'POST'});
  inspect().click();
  await wait(() => ready('evidence-source') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] [data-state="ready"]'));
  assert(ready('evidence-status'), 'empty status is a successful read');
  assert(byId('evidence-agreement').textContent.includes('Evidence incomplete'), 'missing entry is incomplete');
  assert(byId('evidence-agreement').textContent.includes('Edge not found in this status read'),
    'absence is attributed to this read');
  assert(byId('evidence-basis-message').textContent ===
    'Basis unavailable: no single status entry for this edge.', 'missing entry skips basis');
  assert(!byId('evidence-comparison').querySelector('[data-role="basis-pane"] [data-state], [data-role="basis-pane"] pre'),
    'missing entry invents neither basis content nor observation');
  assert(byId('evidence-source-content').querySelector('pre') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] pre'),
    'both committed endpoints remain available without a status entry');
  // A valid working catalog with an unavailable pin fails status, not HEAD nodes.
  byId('close-evidence').click();
  await fetch('/test-unavailable-pin', {method: 'POST'});
  inspect().click();
  await wait(() => ready('evidence-source') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] [data-state="ready"]'));
  assert(byId('evidence-status-observation').querySelector('[data-state="failed"]'),
    'status failure has its own frame');
  assert(byId('evidence-status-observation').textContent.includes('revision-unavailable'),
    'real CLI status error remains visible');
  assert(byId('evidence-agreement').textContent.includes('Evidence incomplete'),
    'failed status cannot establish agreement');
  assert(!byId('evidence-comparison').querySelector('[data-role="basis-pane"] [data-state], [data-role="basis-pane"] pre'),
    'failed status skips basis without an invented observation');
  assert(byId('evidence-source-content').querySelector('pre') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] pre'),
    'both committed endpoints load after status failure');
  // Duplicate keys fail catalog validation before status can return ambiguity.
  byId('close-evidence').click();
  await fetch('/test-duplicate-edge', {method: 'POST'});
  inspect().click();
  await wait(() => byId('evidence-status-observation').querySelector('[data-state="failed"]') &&
    byId('evidence-source-observation').querySelector('[data-state="failed"]') &&
    byId('evidence-comparison').querySelector('[data-role="current-pane"] [data-state="failed"]'));
  for (const part of [byId('evidence-status-observation'), byId('evidence-source-observation'),
      byId('evidence-comparison').querySelector('[data-role="current-pane"]')]) {
    assert(part.textContent.includes('invalid-catalog'), 'duplicate key fails each actual read');
    assert(part.textContent.includes('Reported state: working'), 'catalog failure reports working');
  }
  assert(byId('evidence-agreement').textContent.includes('Evidence incomplete'),
    'duplicate catalog cannot establish agreement');
  assert(!byId('evidence-comparison').querySelector('[data-role="basis-pane"] [data-state], [data-role="basis-pane"] pre'),
    'duplicate catalog skips basis without invented observation');
  outcome = 'PASS: browser evidence';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""").encode()

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-break-same-edge':
                    repeat_preserved.append(tree_state(repo.root) == before)
                    repo.write({'A': {}, 'B': {'links': [('Depends on', 'A@999', 'A')]},
                                'C': {'links': [('Depends on', 'A', 'A')]}})
                    repeat_preserved.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-repair-same-edge':
                    repeat_preserved.append(tree_state(repo.root) == repeat_preserved[1])
                    repo.write({'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]},
                                'C': {'links': [('Depends on', 'A', 'A')]}})
                    repeat_preserved.append(tree_state(repo.root) == before)
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-unpin-same-edge':
                    unpinned_preserved.append(tree_state(repo.root) == before)
                    repo.write({'A': {}, 'B': {'links': [('Depends on', 'A', 'A')]},
                                'C': {'links': [('Depends on', 'A', 'A')]}})
                    unpinned_preserved.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-repin-same-edge':
                    unpinned_preserved.append(tree_state(repo.root) == unpinned_preserved[1])
                    repo.write({'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]},
                                'C': {'links': [('Depends on', 'A', 'A')]}})
                    unpinned_preserved.append(tree_state(repo.root) == before)
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-remove-edge':
                    preserved.append(tree_state(repo.root) == before)
                    repo.write({'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]},
                                'C': {}})
                    preserved.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-unavailable-pin':
                    preserved.append(tree_state(repo.root) == preserved[1])
                    repo.write({'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]},
                                'C': {'links': [('Depends on', 'A@999', 'A')]}})
                    preserved.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-duplicate-edge':
                    preserved.append(tree_state(repo.root) == preserved[3])
                    repo.write({'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]},
                                'C': {'links': [('Depends on', 'A@1', 'A'),
                                                ('Depends on', 'A@1', 'A')]}})
                    preserved.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-result':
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
                        # Measured ~20 s alone (2026-11-18); 60 s keeps margin under full-suite load.
                        self.assertTrue(completed.wait(60), 'Browser did not report a result')
                        self.assertEqual(['PASS: browser evidence'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual([True, True, True], [repeat_preserved[i] for i in (0, 2, 3)])
        self.assertEqual([True, True, True], [unpinned_preserved[i] for i in (0, 2, 3)])
        self.assertTrue(preserved[0], "Reads changed the repository before the fixture mutation")
        self.assertTrue(preserved[2], "Reads changed the repository between fixture mutations")
        self.assertTrue(preserved[4], 'Reads changed the repository before duplicate keys')
        self.assertEqual(preserved[5], tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        evidence = ['/api/status?id=B&state=working', '/api/node?id=B&state=head',
                    '/api/node?id=A&state=head', '/api/resolve?id=A&revision=1']
        self.assertEqual([
            '/api/graph?state=working', '/api/validate?state=working', '/api/status?all=true&state=working',
            '/api/node?id=B&state=working', '/api/status?id=B&state=working', *evidence,
            *evidence[:3], *evidence, *evidence[:3],
            '/api/graph?state=working', '/api/node?id=B&state=working',
            '/api/status?id=B&state=working', *evidence[:3],
            '/api/validate?state=working', '/api/status?all=true&state=working', *evidence,
            '/api/graph?state=head', '/api/node?id=B&state=head', '/api/status?id=B&state=head',
            '/api/validate?state=head', '/api/status?all=true&state=head',
            '/api/node?id=A&state=head', '/api/status?id=A&state=head', *evidence,
            '/api/node?id=C&state=head', '/api/status?id=C&state=head',
            '/api/status?id=C&state=working', '/api/node?id=C&state=head',
            '/api/node?id=A&state=head',
            '/api/node?id=B&state=head', '/api/status?id=B&state=head',
            '/api/node?id=C&state=head', '/api/status?id=C&state=head',
            '/api/status?id=C&state=working', '/api/node?id=C&state=head',
            '/api/node?id=A&state=head',
            '/api/status?id=C&state=working', '/api/node?id=C&state=head',
            '/api/node?id=A&state=head',
            '/api/status?id=C&state=working', '/api/node?id=C&state=head',
            '/api/node?id=A&state=head'], reads)
