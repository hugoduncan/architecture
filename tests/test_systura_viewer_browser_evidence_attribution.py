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


class BrowserEvidenceAttributionTests(RepoFixture):
    def test_working_retirement_keeps_head_fields_separate(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        records = {'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]}}
        self.repo.commit('committed active endpoints', records)
        records['A'].update(archived=True, revision=2, body='Working retired target.')
        records['B']['body'] = 'Working source notes.'
        self.repo.write(records)
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        page = b'''<!doctype html><div id="facts"></div><div id="source"></div><div id="target"></div><pre id="result">NOT RUN</pre>
<script type="module">
import {readStatus, readNode, readResolve} from '/reads.mjs';
import {evidenceDetails, evidenceAgreement, basisSelection} from '/presentation.mjs';
import {renderEvidenceFacts, renderEvidenceEndpoint, renderEvidenceComparison, renderBasis} from '/render.mjs';
const assert = (value, message) => { if (!value) throw Error(message); };
const byId = id => document.getElementById(id);
const fields = container => Object.fromEntries([...container.querySelectorAll('dt')]
  .map(term => [term.textContent, term.nextElementSibling.textContent]));
try {
  const edge = {source: 'B', kind: 'depends-on', target: 'A'};
  const status = await readStatus('B', 'working');
  const source = await readNode('B', 'head');
  const target = await readNode('A', 'head');
  const agreement = evidenceAgreement(edge, status, source, target);
  const input = evidenceDetails(edge, agreement.entry, source, target);
  assert(agreement.entry.target_lifecycle === 'retired' && target.node.lifecycle === 'active',
    'real reads expose different lifecycle values');
  renderEvidenceFacts(byId('facts'), input);
  renderEvidenceEndpoint(byId('source'), input.source, 'source', input.sourceNote);
  renderEvidenceEndpoint(byId('target'), input.target, 'target');
  const facts = fields(byId('facts'));
  assert(facts.target_lifecycle === 'retired', 'working retirement stays in status facts');
  assert(facts['target_revision (working; status read)'] === '2', 'working revision labeled');
  assert(facts['target_committed_revision (committed; status read)'] === '1',
    'status committed revision separately labeled');
  for (const role of ['source', 'target']) {
    assert(byId('facts').textContent.includes(role + ' ' + edge[role]
      + ' pending (working status read): true'), 'pending flags belong to status');
    assert(fields(byId(role))['Lifecycle (HEAD node read)'] === 'active',
      'committed lifecycle is not borrowed from working');
    assert(!byId(role).textContent.includes('Working '), 'working text never enters committed panes');
    assert(!byId(role).textContent.includes('pending'), 'pending flags stay outside HEAD pane');
  }
  assert(byId('facts').textContent.includes('Uncommitted changes; committed content shown'),
    'pending explanation is visible');
  assert(byId('source').querySelector('pre').textContent === source.content
    && byId('target').querySelector('pre').textContent === target.content, 'literal HEAD content');
  const basis = await readResolve('A', '1');
  // Direct semantic inputs change presentation, never the real read values.
  const sourceText = byId('source').textContent;
  const sourceFields = JSON.stringify(fields(byId('source')));
  const targetMarkup = byId('target').innerHTML;
  const factsMarkup = byId('facts').innerHTML;
  assert(byId('facts').querySelector('[data-role="finding"]').dataset.intent === 'detail',
    'edge facts override the evidence review default');
  assert(byId('source').querySelector('article').dataset.intent === 'detail'
    && byId('target').querySelector('article').dataset.intent === 'detail',
    'endpoint panes use their nested detail default');
  assert(!document.querySelector('[data-fallback]'), 'normal evidence has no fallback');
  for (const intent of ['overview', 'list-item', 'detail', 'review']) {
    renderEvidenceEndpoint(byId('source'), {...input.source, intent}, 'source', input.sourceNote);
    assert(byId('source').querySelector('article').dataset.intent === intent,
      'explicit supported source intent is selected');
    assert(byId('source').textContent === sourceText
      && JSON.stringify(fields(byId('source'))) === sourceFields,
      'source identity, committed fields, literal text, and note stay unchanged');
    assert(byId('target').innerHTML === targetMarkup && byId('facts').innerHTML === factsMarkup,
      'nested override does not change sibling parts');
  }
  renderEvidenceEndpoint(byId('source'), {...input.source, stale: true}, 'source', input.sourceNote);
  assert(byId('source').querySelector('article').dataset.priority === 'medium'
    && byId('source').textContent === sourceText, 'priority changes emphasis without meaning');
  renderEvidenceEndpoint(byId('source'), {...input.source, intent: 'unsupported'}, 'source', input.sourceNote);
  assert(byId('source').querySelector('[data-fallback="true"]').dataset.intent === 'list-item',
    'unsupported source intent uses list item fallback');
  assert(byId('source').textContent.includes(
    'Unsupported representation: unsupported for proposition; list item shown.'),
    'fallback diagnostic is visible');
  assert(JSON.stringify(fields(byId('source'))) === sourceFields
    && byId('source').querySelector('pre').textContent === source.content,
    'fallback preserves exact committed identity and content');
  assert(byId('target').innerHTML === targetMarkup && byId('facts').innerHTML === factsMarkup,
    'fallback stays local to its source pane');
  renderEvidenceEndpoint(byId('source'), input.source, 'source', input.sourceNote);
  assert(!document.querySelector('[data-fallback]')
    && byId('source').querySelector('article').dataset.priority === 'low',
    'normal rerender clears fallback and priority override');
  const factsText = byId('facts').textContent;
  const factsFields = JSON.stringify(fields(byId('facts')));
  const sourceMarkup = byId('source').innerHTML;
  for (const intent of ['list-item', 'detail']) {
    renderEvidenceFacts(byId('facts'), input, {intent});
    assert(byId('facts').querySelector('article').dataset.intent === intent,
      'explicit edge-fact intent overrides nested default');
    assert(byId('facts').textContent === factsText
      && JSON.stringify(fields(byId('facts'))) === factsFields,
      'edge identity, labeled revisions, pending flags and review question stay literal');
  }
  renderEvidenceFacts(byId('facts'), input, {status: 'fresh'});
  assert(byId('facts').querySelector('article').dataset.priority === 'low'
    && byId('facts').textContent === factsText,
    'priority override does not replace literal pending status');
  renderEvidenceFacts(byId('facts'), input, {intent: 'review'});
  assert(byId('facts').querySelector('[data-fallback="true"]').dataset.intent === 'list-item'
    && byId('facts').textContent.includes(
      'Unsupported representation: review for finding; list item shown.'),
    'unsupported edge-fact intent shows local fallback');
  assert(JSON.stringify(fields(byId('facts'))) === factsFields,
    'presentation overrides never enter status fields');
  assert(byId('source').innerHTML === sourceMarkup && byId('target').innerHTML === targetMarkup,
    'edge-fact overrides leave HEAD panes unchanged');
  renderEvidenceFacts(byId('facts'), input);
  assert(byId('facts').innerHTML === factsMarkup,
    'normal edge-fact render restores default priority and clears fallback');
  const frame = document.createElement('iframe');
  frame.title = 'Evidence comparison layout';
  frame.style.width = '1000px';
  const loaded = new Promise(resolve => frame.addEventListener('load', resolve, {once: true}));
  frame.srcdoc = '<!doctype html><link rel="stylesheet" href="/viewer.css"><main></main>';
  document.body.append(frame);
  await loaded;
  const comparison = frame.contentDocument.querySelector('main');
  const panes = renderEvidenceComparison(comparison);
  renderBasis(panes.basis.content, basis, basisSelection(basis), () => {});
  renderEvidenceEndpoint(panes.current.content, input.target, 'target');
  panes.basis.observation.textContent = 'Retained observation';
  panes.current.observation.textContent = 'HEAD observation';
  assert(panes.basis.content.querySelector('pre').textContent === basis.occurrences[0].content,
    'basis text stays in basis pane');
  assert(panes.current.content.querySelector('pre').textContent === target.content,
    'current text stays in current pane');
  assert(comparison.querySelector('[data-role="retained-basis"]')
    && comparison.querySelector('[data-role="current-target"]'), 'distinct role hooks');
  const bounds = () => [...comparison.children].map(pane => pane.getBoundingClientRect());
  let boxes = bounds();
  assert(boxes[0].top === boxes[1].top && boxes[0].right < boxes[1].left,
    'wide comparison panes are side by side');
  frame.style.width = '360px';
  await new Promise(resolve => frame.contentWindow.requestAnimationFrame(resolve));
  boxes = bounds();
  assert(boxes[0].bottom < boxes[1].top && boxes[0].left === boxes[1].left,
    'narrow comparison panes stack');
  assert(comparison.scrollWidth <= frame.contentDocument.documentElement.clientWidth,
    'narrow panes do not overflow');
  document.querySelector('#result').textContent = 'PASS: evidence attribution';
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
                        self.assertEqual(['PASS: evidence attribution'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
