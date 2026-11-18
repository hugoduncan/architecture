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
from tests.systura_viewer_fixtures import exploration_model, stage_exploration_changes


class BrowserFacetTests(RepoFixture):
    def test_facets_keep_absent_values_after_refresh(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        records = exploration_model()
        self.repo.commit('model', records)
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
  const set = (name, value) => {
    const control = document.querySelector('#filter-' + name);
    if (name === 'type') {
      for (const input of control.querySelectorAll('input')) input.checked = input.value === value;
    } else control.value = value;
    control.dispatchEvent(new Event('change'));
    assert(document.activeElement !== null, 'document focus');
  };
  const text = () => document.querySelector('#filter-counts').textContent;
  const count = () => document.querySelector('#list [role="status"]').textContent;
  const summary = document.querySelector('#model-summary');
  const summaryText = summary.textContent;
  assert(summaryText.includes('Pending index: 0; working: 0; not pending: 7.'), 'whole graph pending counts');
  assert(![...summary.querySelectorAll('button')].some(b => /pending/i.test(b.textContent)), 'pending is not a filter');
  [...summary.querySelectorAll('button')].find(b => b.textContent === 'other: 3').click();
  assert(document.querySelector('#filter-entity').value === 'other', 'summary applies entity');
  set('type', 'requirements');
  set('lifecycle', 'active');
  assert(count().includes('Showing 1 of 7'), 'AND facets');
  assert(text().includes('Hidden by entity: 4') && text().includes('Hidden by type: 3')
    && text().includes('Hidden by lifecycle: 1'), 'overlapping exclusions');
  const search = document.querySelector('#search');
  search.value = 'beacon'; search.dispatchEvent(new Event('input'));
  assert(count().includes('Showing 0 of 7') && text().includes('Hidden by search: 6'), 'AND search');
  assert(summary.textContent === summaryText, 'filters do not change summary');
  [...summary.querySelectorAll('button')].find(b => b.textContent === 'decisions: 2').click();
  assert(search.value === 'beacon' && document.querySelector('#filter-entity').value === 'other'
    && document.querySelector('#filter-lifecycle').value === 'active', 'summary preserves other filters');
  assert([...document.querySelectorAll('#filter-type input:checked')].map(input => input.value).join() === 'decisions', 'summary applies type');
  document.querySelector('#clear-filters').click();
  assert(search.value === '' && count().includes('Showing 7 of 7'), 'clear all');
  assert(text() === '', 'no hidden counts without an active exclusion');
  for (const input of document.querySelectorAll('#filter-type input')) input.click();
  assert(count().includes('Showing 0 of 7'), 'all types disabled');
  document.querySelector('#filter-type input[value="requirements"]').click();
  document.querySelector('#filter-type input[value="decisions"]').click();
  assert(count().includes('Showing 6 of 7'), 'multiple types enabled');
  const attention = document.querySelector('#filter-attention');
  attention.click();
  assert(text().includes('Hidden by attention:'), 'attention exclusions visible');
  document.querySelector('#clear-filters').click();
  assert(!attention.checked && document.querySelectorAll('#filter-type input:checked').length === 3,
    'clear restores types and attention');
  search.value = 'beacon'; search.dispatchEvent(new Event('input'));
  assert(count().includes('Showing 1 of 7'), 'isolated title');
  document.querySelector('#clear-search').click();
  set('entity', 'other');
  await fetch('/test-change-facet', {method: 'POST'});
  document.querySelector('#refresh').click();
  await wait(() => ready('freshness'));
  assert(document.querySelector('#filter-entity').value === 'other', 'kept selection');
  assert(count().includes('Showing 0 of 7') && text().includes('other is not in the loaded graph'), 'absent filter');
  const state = document.querySelector('#state');
  state.value = 'head'; state.dispatchEvent(new Event('change'));
  await wait(() => ready('freshness'));
  assert(count().includes('Showing 3 of 7') && !text().includes('not in the loaded graph'), 'HEAD restores facet');
  document.querySelector('#clear-filters').click();
  assert(count().includes('Showing 7 of 7'), 'clear after refresh');
  await fetch('/test-stage-pending', {method: 'POST'});
  state.value = 'working'; state.dispatchEvent(new Event('change'));
  await wait(() => ready('freshness'));
  assert(count().includes('Showing 8 of 8'), 'working includes new proposition');
  assert(summary.textContent.includes('Pending index: 2; working: 2; not pending: 5.'),
    'dual pending contributes to both counts');
  assert(![...summary.querySelectorAll('button')].some(b => /pending/i.test(b.textContent)),
    'pending totals remain non-interactive');
  const nodeFields = () => Object.fromEntries([...document.querySelectorAll(
    '#detail > [data-role="proposition"] > dl > dt')].map(term =>
      [term.textContent, term.nextElementSibling.textContent]));
  for (const [id, pending, reference] of [
    ['R1', '["index"]', 'R1@1'],
    ['NEW', '["working"]', 'No committed reference'],
    ['D1', '["index","working"]', 'D1@1'],
  ]) {
    const listRow = [...document.querySelectorAll('#list li')].find(row => row.querySelector('button').textContent.startsWith(id + ':'));
    const listFields = Object.fromEntries([...listRow.querySelectorAll('dt')].map(term =>
      [term.textContent, term.nextElementSibling.textContent]));
    assert(listFields.pending_states === pending, id + ' pending list states');
    click(id); await wait(() => ready('detail-status'));
    const fields = nodeFields();
    assert(fields.id === id && fields.pending_states === pending, id + ' pending detail');
    assert(fields.committed_reference === reference, id + ' committed reference');
    assert(document.querySelector('#detail-node-observation').textContent.includes('working'),
      id + ' working observation');
  }
  assert(document.querySelector('#detail pre').textContent.includes('Working decision text.'),
    'working definition is not staged text');
  set('type', 'decisions');
  assert(count().includes('Showing 2 of 8'), 'filter pending graph');
  assert(summary.textContent.includes('Pending index: 2; working: 2; not pending: 5.'),
    'pending totals ignore filters');
  state.value = 'head'; state.dispatchEvent(new Event('change'));
  await wait(() => ready('freshness'));
  assert(count().includes('Showing 2 of 7'), 'HEAD excludes new proposition');
  assert(summary.textContent.includes('Pending index: 2; working: 1; not pending: 5.'),
    'HEAD retains index and working indicators for committed propositions');
  await wait(() => ready('detail-status'));
  assert(nodeFields().pending_states === '["index","working"]'
    && nodeFields().committed_reference === 'D1@1', 'HEAD keeps pending metadata');
  assert(!document.querySelector('#detail pre').textContent.includes('Working decision text.')
    && !document.querySelector('#detail pre').textContent.includes('Staged decision text.'),
    'HEAD definition excludes pending text');
  document.querySelector('#clear-filters').click();
  click('R1'); await wait(() => ready('detail-status'));
  assert(nodeFields().pending_states === '["index"]', 'HEAD index-only pending detail');
  click('D1'); await wait(() => ready('detail-status'));
  set('type', 'decisions');
  const labels = () => [...document.querySelectorAll('#relationships [data-list-endpoint]')];
  assert(labels().some(label => label.dataset.listEndpoint === 'R1'
    && label.textContent === 'Hidden by current filters'), 'detail uses current type filter');
  const definition = document.querySelector('#detail pre').textContent;
  document.querySelector('#clear-filters').click();
  assert(labels().every(label => label.textContent === ''), 'clear updates endpoint membership');
  search.value = 'D1'; search.dispatchEvent(new Event('input'));
  assert(labels().every(label => label.textContent === 'Hidden by current filters'),
    'search updates every endpoint label');
  assert(document.querySelector('#detail pre').textContent === definition,
    'membership does not change node content');
  outcome = 'PASS: app controls';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""")).encode()


        repo = self.repo

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-change-facet':
                    mutation_states.append(tree_state(repo.root))
                    for record in records.values():
                        record['entity'] = 'example'
                    repo.write(records)
                    mutation_states.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-stage-pending':
                    mutation_states.append(tree_state(repo.root))
                    stage_exploration_changes(repo, exploration_model())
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
        ] * 2 + [
            '/api/graph?state=head', '/api/validate?state=head',
            '/api/status?all=true&state=head',
        ] + [
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
            '/api/node?id=R1&state=working', '/api/status?id=R1&state=working',
            '/api/node?id=NEW&state=working', '/api/status?id=NEW&state=working',
            '/api/node?id=D1&state=working', '/api/status?id=D1&state=working',
            '/api/graph?state=head',
            '/api/node?id=D1&state=head', '/api/status?id=D1&state=head',
            '/api/validate?state=head', '/api/status?all=true&state=head',
            '/api/node?id=R1&state=head', '/api/status?id=R1&state=head',
            '/api/node?id=D1&state=head', '/api/status?id=D1&state=head',
        ], reads)
        self.assertEqual(before, mutation_states[0])
        self.assertNotEqual(before, mutation_states[1])
        self.assertEqual(mutation_states[1], mutation_states[2])
        self.assertNotEqual(mutation_states[2], mutation_states[3])
        self.assertEqual(mutation_states[3], tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
