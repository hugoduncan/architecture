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


class BrowserHistoryAppTests(RepoFixture):
    def test_explicit_history_and_revision_controls(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        from tests.systura_viewer_fixtures import commit_retained_occurrences
        commit_retained_occurrences(self.repo)
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        reads = []
        mutation_states = []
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
let outcome;
try {
  await wait(() => ready('freshness'));
  assert(document.querySelector('#retained-history').hidden, 'no selection history hidden');
  [...document.querySelectorAll('#list button')].find(b => b.textContent.startsWith('A:')).click();
  await wait(() => ready('detail-status'));
  const disclosure = document.querySelector('#retained-history');
  assert(!disclosure.hidden && !disclosure.open, 'history disclosure available and closed');
  disclosure.querySelector('summary').click();
  assert(!document.querySelector('#history-content article'), 'opening does not load');
  await fetch('/test-corrupt-catalog', {method: 'POST'});
  document.querySelector('#load-history').click();
  await wait(() => document.querySelector('#history-observation [data-state="failed"]'));
  const initialFailure = document.querySelector('#history-observation');
  assert(initialFailure.textContent.includes('invalid-catalog'), 'initial history catalog error');
  assert(initialFailure.textContent.includes('Requested state: retained'), 'initial requested retained');
  assert(initialFailure.textContent.includes('Reported state: working'), 'initial reported working');
  assert(!initialFailure.textContent.includes('Retained result'), 'no invented retained observation');
  assert(initialFailure.querySelectorAll('details').length === 1, 'only failure provenance');
  assert(!document.querySelector('#history-content article'), 'no invented history occurrences');
  assert(!document.querySelector('#historical-text-content article'), 'no invented historical text');
  assert(ready('detail-node') && ready('detail-status'), 'history failure leaves detail ready');
  assert(!document.querySelector('#load-history').disabled, 'explicit retry remains available');
  await fetch('/test-restore-catalog', {method: 'POST'});
  document.querySelector('#load-history').click();
  await wait(() => ready('history'));
  const rows = document.querySelectorAll('#history-content article');
  assert(rows.length === 2, 'separate same-revision occurrences');
  assert(document.querySelector('#history-observation').textContent.includes('Read state: retained'),
    'retained history observation');
  assert(document.querySelector('#history-content').textContent.includes('Pre-numbering commits: 1.'),
    'pre-numbering count');
  rows[0].querySelector('button').click();
  await wait(() => ready('historical-text'));
  const panes = document.querySelectorAll('#historical-text-content article');
  assert(panes.length === 2, 'both resolved occurrences');
  for (const pane of panes) {
    assert(pane.querySelector('h3').textContent.includes('Historical text: A@9007199254740993'),
      'exact historical identity');
    assert(pane.querySelector('pre').textContent.includes('Revision: 9007199254740993'),
      'literal exact revision');
    assert(pane.querySelectorAll('details li').length > 0, 'full commit disclosure');
  }
  assert(!document.querySelector('#detail').textContent.includes('Historical text:'),
    'historical text separate from current detail');
  const retainedMarkup = document.querySelector('#history-content').innerHTML;
  const historicalMarkup = document.querySelector('#historical-text-content').innerHTML;
  const preserved = () => {
    assert(document.querySelector('#history-content').innerHTML === retainedMarkup,
      'history content preserved');
    assert(document.querySelector('#historical-text-content').innerHTML === historicalMarkup,
      'historical text preserved');
  };
  const select = id => [...document.querySelectorAll('#list button')]
    .find(b => b.textContent.startsWith(id + ':')).click();
  select('A');
  await wait(() => ready('detail-status'));
  assert(document.querySelector('#back').disabled, 'same ID adds no Back entry');
  assert(ready('history') && ready('historical-text'), 'same ID does not stale history');
  preserved();
  document.querySelector('#state').value = 'head';
  document.querySelector('#state').dispatchEvent(new Event('change'));
  await wait(() => ready('freshness'));
  assert(ready('history') && ready('historical-text'), 'state change does not stale history');
  preserved();
  document.querySelector('#refresh').click();
  for (const id of ['history', 'historical-text']) {
    assert(document.querySelector(`#${id}-observation [data-state="stale"]`),
      'Refresh immediately stales ' + id);
  }
  await wait(() => ready('freshness'));
  preserved();
  document.querySelector('#load-history').click();
  await wait(() => ready('history'));
  assert(document.querySelector('#historical-text-observation [data-state="stale"]'),
    'history reload does not reload historical text');
  document.querySelector('#history-content button').click();
  await wait(() => ready('historical-text'));
  await fetch('/test-corrupt-catalog', {method: 'POST'});
  const failed = id => document.querySelector(`#${id}-observation [data-state="failed"]`);
  document.querySelector('#load-history').click();
  await wait(() => failed('history'));
  assert(ready('historical-text'), 'history failure leaves text observation unchanged');
  document.querySelector('#history-content button').click();
  await wait(() => failed('historical-text'));
  for (const id of ['history', 'historical-text']) {
    const block = failed(id);
    assert(block.textContent.includes('invalid-catalog'), id + ' catalog error');
    assert(block.textContent.includes('Requested state: retained'), id + ' requested retained');
    assert(block.textContent.includes('Reported state: working'), id + ' reported working');
    assert(block.textContent.includes('Retained result state: retained'), id + ' retained provenance');
    assert(block.textContent.includes('Retained result is stale.'), id + ' stale label');
    assert(block.querySelectorAll('details').length === 1, id + ' compact disclosure');
    const reported = block.querySelector('section[aria-label="Reported state"]');
    const retained = block.querySelector('section[aria-label="Retained result state"]');
    assert(reported && retained && reported !== retained, id + ' separate provenance');
    assert(reported.querySelector('dl') && retained.querySelector('dl')
      && reported.querySelector('pre') && retained.querySelector('pre'),
      id + ' complete failure and retained metadata');
  }
  preserved();
  await fetch('/test-restore-catalog', {method: 'POST'});
  document.querySelector('#load-history').click();
  await wait(() => ready('history'));
  assert(failed('historical-text'), 'history recovery does not clear text failure');
  document.querySelector('#history-content button').click();
  await wait(() => ready('historical-text'));
  preserved();
  select('B');
  assert(!document.querySelector('#history-content article'), 'different ID removes history immediately');
  assert(!document.querySelector('#historical-text-content article'), 'different ID removes text immediately');
  await wait(() => ready('detail-status'));
  document.querySelector('#back').click();
  await wait(() => ready('detail-status'));
  assert(document.querySelector('#back').disabled, 'Back returns to A once');
  assert(!document.querySelector('#history-content article'), 'Back does not restore old history');
  assert(!document.querySelector('#historical-text-content article'), 'Back does not restore old text');
  outcome = 'PASS: browser history';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""").encode()

        repo = self.repo
        from tests.systura_viewer_fixtures import retained_model

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path in ('/test-corrupt-catalog', '/test-restore-catalog'):
                    mutation_states.append(tree_state(repo.root))
                    records = retained_model(body='Second literal basis.')
                    if self.path == '/test-corrupt-catalog':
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
                        self.assertEqual(['PASS: browser history'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        self.assertEqual(8, len(mutation_states))
        for offset in (0, 4):
            self.assertEqual(before, mutation_states[offset])
            self.assertNotEqual(before, mutation_states[offset + 1])
            self.assertEqual(mutation_states[offset + 1], mutation_states[offset + 2])
            self.assertEqual(before, mutation_states[offset + 3])

        model = lambda state: [f'/api/graph?state={state}',
                               f'/api/validate?state={state}',
                               f'/api/status?all=true&state={state}']
        detail = lambda ident, state: [f'/api/node?id={ident}&state={state}',
                                      f'/api/status?id={ident}&state={state}']
        retained = ['/api/history?id=A', '/api/resolve?id=A&revision=9007199254740993']
        head_reads = [model('head')[0], *detail('A', 'head'), *model('head')[1:]]
        self.assertEqual([*model('working'), *detail('A', 'working'), '/api/history?id=A', *retained,
                          *detail('A', 'working'), *head_reads, *head_reads,
                          *retained, *retained, *retained, *detail('B', 'head'), *detail('A', 'head')], reads)
