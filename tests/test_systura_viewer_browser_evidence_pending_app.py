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


class BrowserEvidencePendingAppTests(RepoFixture):
    def test_working_retirement_keeps_head_fields_separate(self):
        self.check_attribution(False)

    def test_adverse_source_note_stays_literal_beside_fresh_edge(self):
        self.check_attribution(True)

    def test_stale_depends_on_shows_validity_question(self):
        self.check_attribution(False, 'Depends on')

    def test_stale_addresses_shows_appropriateness_question(self):
        self.check_attribution(False, 'Addresses')

    def test_pending_source_pin_disagrees_with_committed_source(self):
        self.check_attribution(False, changed_pin=True)

    def check_attribution(self, adverse, stale_kind=None, changed_pin=False):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        records = {'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]}}
        if stale_kind:
            records['B']['links'] = [(stale_kind, 'A@1', 'A')]
            if stale_kind == 'Addresses':
                records['B']['kind'] = 'decisions'
        if adverse:
            records['B']['body'] = (
                'Adverse review: source is not valid under this target. '
                '<strong>Do not approve.</strong>')
        self.repo.commit('committed active endpoints', records)
        if changed_pin:
            records['A'].update(revision=2, body='Revised committed target.')
            self.repo.commit('advance target before pending pin change', records)
            records['B']['links'] = [('Depends on', 'A@2', 'A')]
            self.repo.write(records)
        elif stale_kind:
            records['A'].update(revision=2, body='Revised committed target.')
            self.repo.commit('advance target without reviewing source', records)
        elif not adverse:
            records['A'].update(archived=True, revision=2, body='Working retired target.')
            records['B']['body'] = 'Working source notes.'
            self.repo.write(records)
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
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
const fields = container => Object.fromEntries([...container.querySelectorAll('dt')]
  .map(term => [term.textContent, term.nextElementSibling.textContent]));
let outcome;
try {
  await wait(() => ready('freshness'));
  for (const state of ['working', 'head']) {
    if (state === 'head') {
      byId('close-evidence').click();
      byId('state').value = state;
      byId('state').dispatchEvent(new Event('change'));
      await wait(() => ready('freshness'));
    }
    [...document.querySelectorAll('#list button')]
      .find(button => button.textContent.startsWith('B:')).click();
    await wait(() => ready('detail-status'));
    const listRow = [...document.querySelectorAll('#list [data-role="proposition"]')]
      .find(row => row.querySelector('button').textContent.startsWith('B:'));
    const detailRow = document.querySelector('#detail article[data-role="proposition"]');
    const center = document.querySelector('#neighborhood .neighborhood [data-role="proposition"]');
    const listFields = fields(listRow);
    const detailFields = fields(detailRow);
    assert(detailFields.id === 'B' && center.querySelector('text').textContent === 'B',
      state + ': all representations keep proposition identity');
    for (const key of ['revision', 'lifecycle', 'pending']) {
      assert(listFields[key] === detailFields[key], state + ': list/detail ' + key);
    }
    const pending = JSON.parse(detailFields.pending);
    const pendingStates = JSON.parse(detailFields.pending_states);
    assert(pending === (pendingStates.length > 0), 'pending flag matches named pending states');
    const labels = [...center.querySelectorAll('text')].map(label => label.textContent);
    assert(labels.includes('Revision: ' + detailFields.revision)
      && labels.includes('Lifecycle: ' + detailFields.lifecycle),
      state + ': overview revision and lifecycle match detail');
    assert(labels.includes('Pending: ' + (pendingStates.join(', ') || 'Not pending')),
      state + ': overview pending state matches list and detail');
    assert(listRow.dataset.intent === 'list-item' && detailRow.dataset.intent === 'detail'
      && center.dataset.intent === 'overview', 'distinct normal representations');
    assert(byId('graph-observation').textContent.includes('Read state: ' + state)
      && byId('detail-node-observation').textContent.includes('Read state: ' + state),
      'each representation has its owning selected-state observation');
    assert(!document.querySelector('[data-fallback]'), 'normal representations have no fallback');
    document.querySelector('#relationships [data-inspect-location]').click();
    await wait(() => byId('evidence-comparison').querySelector('[data-role="basis-pane"] [data-state="ready"]'));
    const facts = byId('evidence-status-content');
    const source = byId('evidence-source-content');
    const target = byId('evidence-comparison').querySelector('[data-role="current-target"]');
    if (CHANGED_PIN) {
      assert(fields(facts).status === 'pending', 'uncommitted source pin makes status pending');
      assert(facts.textContent.includes('source B pending (working status read): true'),
        'pending pin belongs to working source');
      assert(source.querySelector('pre').textContent.includes('A@1'),
        'committed source keeps its old pin');
      assert(!source.querySelector('pre').textContent.includes('A@2'),
        'working pin does not replace committed source text');
      assert(target.querySelector('pre').textContent.includes('Revised committed target.'),
        'current target is revision 2');
      const basis = byId('evidence-comparison').querySelector('[data-role="basis-pane"]');
      assert(basis.textContent.includes('Revised committed target.'),
        'basis resolves the working status pin');
      assert(byId('evidence-agreement').textContent.includes('Evidence disagrees'),
        'pending source pin disagrees with HEAD source pin');
    } else if (STALE_KIND) {
      assert(fields(facts).status === 'stale', 'target advance makes the edge stale');
      const question = STALE_KIND === 'Addresses'
        ? 'Is this decision appropriate for this requirement revision?'
        : 'Is the source valid and applicable under this target revision?';
      const otherQuestion = STALE_KIND === 'Addresses'
        ? 'Is the source valid and applicable under this target revision?'
        : 'Is this decision appropriate for this requirement revision?';
      assert(facts.textContent.includes(question), 'kind-specific informational question');
      assert(!facts.textContent.includes(otherQuestion), 'no question from another edge kind');
      assert(facts.textContent.includes('This viewer records no judgment.'), 'no review judgment');
      assert(target.querySelector('pre').textContent.includes('Revised committed target.'),
        'current pane shows advanced target');
      const basis = byId('evidence-comparison').querySelector('[data-role="basis-pane"]');
      assert(basis.textContent.includes('Text.') && !basis.textContent.includes('Revised committed target.'),
        'basis remains the pinned exact text');
    } else if (ADVERSE) {
      assert(fields(facts).status === 'fresh', 'mechanical freshness remains fresh');
      const text = source.querySelector('pre');
      assert(text.textContent.includes('Adverse review: source is not valid under this target. <strong>Do not approve.</strong>'),
        'adverse authored note remains literal beside fresh facts');
      assert(!text.querySelector('strong'), 'authored markup is not rendered');
      assert(source.textContent.includes('The viewer does not classify them.'), 'notes are not classified');
      assert(facts.textContent.includes('This viewer records no judgment.'), 'freshness is not a judgment');
      assert(fields(facts).target_lifecycle === 'active', 'committed target stays active');
    } else {
      assert(fields(facts).target_lifecycle === 'retired', state + ': working retirement');
      assert(fields(facts)['target_revision (working; status read)'] === '2', 'working revision');
      assert(fields(facts)['target_committed_revision (committed; status read)'] === '1', 'committed revision');
      for (const [role, id, pane] of [['source', 'B', source], ['target', 'A', target]]) {
        assert(facts.textContent.includes(role + ' ' + id + ' pending (working status read): true'), 'status pending');
        assert(fields(pane)['Lifecycle (HEAD node read)'] === 'active', 'HEAD active lifecycle');
        assert(!pane.textContent.includes('Working '), 'no working text in committed pane');
        assert(!pane.textContent.includes('pending'), 'no borrowed pending flags');
        assert(pane.querySelector('pre').textContent.includes('Text.'), 'literal committed content');
      }
      assert(facts.textContent.includes('Uncommitted changes; committed content shown'), 'pending explanation');
    }
    assert(byId('evidence-status-observation').textContent.includes('Read state: working'), 'status provenance');
    assert(byId('evidence-source-observation').textContent.includes('Read state: head'), 'source provenance');
    assert(byId('evidence-comparison').querySelector('[data-role="current-pane"]').textContent.includes('Read state: head'), 'target provenance');
    if (!CHANGED_PIN) assert(byId('evidence-agreement').textContent.includes('Evidence reads agree on revisions and pin.'),
      'working lifecycle and revision differences do not change committed agreement');
  }
  // All six fixed-state regions stay unchanged through model state selection.
  byId('retained-history').open = true;
  byId('load-history').click();
  await wait(() => ready('history'));
  byId('history-content').querySelector('button').click();
  await wait(() => ready('historical-text'));
  const fixedIds = ['history-observation', 'history-content',
    'historical-text-observation', 'historical-text-content',
    'evidence-status-observation', 'evidence-status-content',
    'evidence-source-observation', 'evidence-source-content',
    'evidence-comparison', 'evidence-agreement'];
  const fixed = fixedIds.map(id => byId(id).innerHTML);
  for (const state of ['working', 'head']) {
    byId('state').value = state;
    byId('state').dispatchEvent(new Event('change'));
    await wait(() => ready('freshness'));
    assert(byId('freshness-observation').textContent.includes('Read state: ' + state),
      'new model observation uses selected state');
    fixedIds.forEach((id, index) => assert(byId(id).innerHTML === fixed[index],
      state + ': fixed-state content and provenance unchanged: ' + id));
    assert(ready('history') && ready('historical-text'), 'retained reads stay ready');
    assert(!byId('evidence').hidden, 'state selection keeps evidence open');
  }
  outcome = 'PASS: app evidence attribution';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""").replace('CHANGED_PIN', 'true' if changed_pin else 'false').replace('ADVERSE', 'true' if adverse else 'false').replace(
            'STALE_KIND', repr(stale_kind) if stale_kind else 'null').encode()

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
                        self.assertEqual(['PASS: app evidence attribution'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

        model = lambda state: [f'/api/graph?state={state}',
                               f'/api/node?id=B&state={state}',
                               f'/api/status?id=B&state={state}',
                               f'/api/validate?state={state}',
                               f'/api/status?all=true&state={state}']
        self.assertEqual(['/api/history?id=B', '/api/resolve?id=B&revision=1']
                         + model('working') + model('head'), requests[-12:])
