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


class BrowserHistoryTests(RepoFixture):
    def test_retained_occurrence_dom(self):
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
        page = b'''<!doctype html><div id="part"></div><pre id="result">NOT RUN</pre>
<script type="module">
import {readHistory, readResolve} from '/reads.mjs';
import {retainedHistory, historicalText, basisSelection} from '/presentation.mjs';
import {renderHistory, renderHistoricalText, renderRegionObservation, renderBasis} from '/render.mjs';
import {emptyRegion, prepareRegion, startRegion, finishRegion, regionDisplay} from '/regions.mjs';
const assert = (value, message) => { if (!value) throw Error(message); };
try {
  const result = await readHistory('A');
  const part = document.querySelector('#part');
  const observation = document.createElement('div');
  document.body.prepend(observation);
  let region = prepareRegion(emptyRegion(), 'A', 'retained');
  region = startRegion(region, region.generation);
  region = finishRegion(region, region.generation, result, 'history read');
  renderRegionObservation(observation, regionDisplay(region));
  assert(observation.textContent.includes('Read state: retained')
    && observation.textContent.includes(result.head), 'retained provenance');
  let revision;
  const input = retainedHistory(result);
  renderHistory(part, input, value => { revision = value; });
  const rows = [...part.querySelectorAll('article')];
  assert(rows.length === 2, 'same-revision states stay separate');
  assert(part.textContent.includes('Pre-numbering commits: 1.'), 'pre-numbering count');
  for (const [index, row] of rows.entries()) {
    const occurrence = result.occurrences[index];
    assert(row.dataset.role === 'occurrence' && row.dataset.intent === 'list-item'
      && !row.hasAttribute('data-state'), 'occurrence semantics');
    const disclosure = row.querySelector('details');
    assert(!disclosure.open, 'commits initially collapsed');
    assert(JSON.stringify([...disclosure.querySelectorAll('li')].map(item => item.textContent))
      === JSON.stringify(occurrence.commits), 'complete ordered commit group');
    for (const [key, value] of Object.entries(occurrence)) {
      if (key !== 'commits') assert(row.textContent.includes(typeof value === 'string'
        ? value : JSON.stringify(value)), 'literal occurrence metadata: ' + key);
    }
    row.querySelector('button').click();
    assert(revision === '9007199254740993', 'exact revision control');
  }
  const resolved = await readResolve('A', revision);
  let choice = basisSelection(resolved);
  const choose = commits => {
    choice = basisSelection(resolved, resolved, commits);
    renderBasis(part, resolved, choice, choose);
  };
  renderBasis(part, resolved, choice, choose);
  assert(!part.querySelector('pre') && part.querySelectorAll('button').length === 2,
    'multiple basis occurrences require explicit choice');
  assert(part.textContent.includes('Choose a retained occurrence.'), 'choice instruction');
  part.querySelectorAll('button')[1].click();
  assert(part.querySelector('pre').textContent === resolved.occurrences[1].content,
    'chosen basis is literal exact content');
  assert(part.querySelector('[data-role="retained-basis"] h3').textContent
    === 'Retained basis \\u2014 A@9007199254740993, occurrence 2 of 2', 'basis identity');
  assert(part.querySelectorAll('article')[1].dataset.intent === 'list-item', 'basis occurrence override');
  assert(JSON.stringify([...part.querySelectorAll('article')[1].querySelectorAll('li')]
    .map(item => item.textContent)) === JSON.stringify(resolved.occurrences[1].commits),
    'basis full commits');
  const reordered = {...resolved, occurrences: [...resolved.occurrences].reverse()};
  const kept = basisSelection(reordered, resolved, choice.chosenCommits);
  renderBasis(part, reordered, kept, choose);
  assert(part.querySelector('pre').textContent === resolved.occurrences[1].content
    && part.querySelectorAll('button')[0].getAttribute('aria-pressed') === 'true'
    && part.querySelectorAll('button')[1].getAttribute('aria-pressed') === 'false',
    'choice follows complete commit list after reordering');
  assert(part.querySelector('[data-role="retained-basis"] h3').textContent
    .endsWith('occurrence 1 of 2'), 'kept choice uses new occurrence position');
  // Explicit display inputs exercise changed sets without replacing CLI responses.
  const changed = {...reordered, occurrences: reordered.occurrences.map((item, index) =>
    index === 1 ? {...item, commits: [...item.commits, 'b'.repeat(40)]} : item)};
  renderBasis(part, changed, basisSelection(changed, reordered, kept.chosenCommits), choose);
  assert(!part.querySelector('pre') && !part.querySelector('[data-role="retained-basis"]')
    && [...part.querySelectorAll('button')].every(control =>
      control.getAttribute('aria-pressed') === 'false'),
    'any changed occurrence set clears choice even when chosen commits remain');
  assert(part.textContent.includes('Choose a retained occurrence.'),
    'changed set requires a new explicit choice');
  const single = {...resolved, occurrences: [resolved.occurrences[0]]};
  renderBasis(part, single, basisSelection(single), choose);
  assert(!part.querySelector('button') && part.querySelector('pre').textContent
    === single.occurrences[0].content, 'single basis displayed directly');
  const texts = historicalText(resolved);
  renderHistoricalText(part, texts);
  const panes = [...part.querySelectorAll('article')];
  assert(panes.length === 2, 'all resolved occurrences');
  for (const [index, pane] of panes.entries()) {
    assert(pane.dataset.role === 'occurrence' && pane.dataset.intent === 'detail'
      && !pane.hasAttribute('data-state'), 'historical semantics');
    assert(pane.querySelector('h3').textContent === 'Historical text: ' + texts[index].label,
      'historical exact identity and occurrence label');
    assert(pane.querySelector('pre').textContent === resolved.occurrences[index].content,
      'unchanged literal historical content');
    assert(JSON.stringify([...pane.querySelectorAll('li')].map(item => item.textContent))
      === JSON.stringify(resolved.occurrences[index].commits), 'resolved full commits');
  }
  // Semantic inputs wrap real retained values; no read response is replaced.
  const observationMarkup = observation.innerHTML;
  for (const kind of ['history', 'historical text']) {
    const values = kind === 'history' ? input.items : texts;
    const render = items => kind === 'history'
      ? renderHistory(part, {...input, items}, value => { revision = value; })
      : renderHistoricalText(part, items);
    render(values);
    const original = [...part.querySelectorAll('article')];
    const meaning = original[0].textContent;
    const sibling = original[1].outerHTML;
    const defaultIntent = kind === 'history' ? 'list-item' : 'detail';
    for (const intent of ['list-item', 'detail']) {
      render(values.map((item, index) => index === 0 ? {...item, intent} : item));
      const row = part.querySelector('article');
      assert(row.dataset.intent === intent && row.textContent === meaning
        && !row.hasAttribute('data-fallback'), kind + ' supported intent preserves meaning');
      assert(part.querySelectorAll('article')[1].outerHTML === sibling,
        kind + ' override leaves sibling unchanged');
    }
    render(values.map((item, index) => index === 0 ? {...item, stale: true} : item));
    assert(part.querySelector('article').dataset.priority === 'medium'
      && part.querySelector('article').textContent === meaning,
      kind + ' priority does not change meaning');
    render(values.map((item, index) => index === 0 ? {...item, intent: 'review'} : item));
    const fallback = part.querySelector('article');
    const diagnostic = 'Unsupported representation: review for occurrence; list item shown.';
    assert(fallback.dataset.fallback === 'true' && fallback.dataset.intent === 'list-item'
      && fallback.textContent === diagnostic + meaning,
      kind + ' visible fallback preserves complete occurrence');
    assert(part.querySelectorAll('article')[1].outerHTML === sibling
      && observation.innerHTML === observationMarkup,
      kind + ' fallback leaves sibling and owning provenance unchanged');
    assert(!part.querySelector('[data-state]') && !part.textContent.includes('Read state:'),
      kind + ' occurrences do not invent observation labels');
    if (kind === 'history') {
      revision = null;
      fallback.querySelector('button').click();
      assert(revision === '9007199254740993', 'fallback retains exact revision navigation');
    }
    render(values);
    assert(!part.querySelector('[data-fallback]')
      && part.querySelector('article').dataset.intent === defaultIntent
      && part.querySelector('article').dataset.priority === 'low'
      && part.querySelector('article').textContent === meaning,
      kind + ' normal rerender restores defaults');
  }
  const selectedBasis = basisSelection(resolved, resolved, resolved.occurrences[1].commits);
  const renderBasisOverride = override => renderBasis(part, resolved, selectedBasis,
    commits => { revision = commits; }, [override]);
  renderBasisOverride({});
  const basisMeaning = part.querySelector('article').textContent;
  const basisSibling = part.querySelectorAll('article')[1].outerHTML;
  const basisPane = part.querySelector('[data-role="retained-basis"]').outerHTML;
  for (const intent of ['list-item', 'detail']) {
    renderBasisOverride({intent});
    assert(part.querySelector('article').dataset.intent === intent
      && part.querySelector('article').textContent === basisMeaning,
      'basis supported intent preserves meaning');
  }
  renderBasisOverride({stale: true});
  assert(part.querySelector('article').dataset.priority === 'medium'
    && part.querySelector('article').textContent === basisMeaning,
    'basis priority preserves meaning');
  renderBasisOverride({intent: 'review'});
  const basisFallback = part.querySelector('article');
  assert(basisFallback.dataset.fallback === 'true'
    && basisFallback.dataset.intent === 'list-item'
    && basisFallback.textContent ===
      'Unsupported representation: review for occurrence; list item shown.' + basisMeaning,
    'basis fallback preserves complete occurrence');
  basisFallback.querySelector('button').click();
  assert(JSON.stringify(revision) === JSON.stringify(resolved.occurrences[0].commits),
    'basis fallback choice keeps complete commit identity');
  assert(part.querySelectorAll('article')[1].outerHTML === basisSibling
    && part.querySelector('[data-role="retained-basis"]').outerHTML === basisPane
    && observation.innerHTML === observationMarkup,
    'basis override leaves sibling, chosen text, and provenance unchanged');
  assert(!part.querySelector('[data-state]') && !part.textContent.includes('Read state:'),
    'basis occurrences do not invent observation labels');
  renderBasisOverride({});
  assert(!part.querySelector('[data-fallback]')
    && part.querySelector('article').dataset.intent === 'list-item'
    && part.querySelector('article').dataset.priority === 'low'
    && part.querySelector('article').textContent === basisMeaning,
    'basis normal rerender restores defaults');
  // Direct renderer input, not a substituted CLI response: the current CLI
  // returns exact_available=true for every successful retained occurrence.
  const unavailable = {
    id: 'LOST', revision: '9007199254740993', exact_available: false,
    metadata: {model: 'example', type: 'requirements', title: 'Unavailable text',
      lifecycle: 'retired', location: 'systura/decisions/example/requirements/archived/LOST.md'},
    outgoing: [], commits: ['a'.repeat(40)],
    content: '<script>must not appear<' + '/script>',
  };
  const unavailableBasis = {id: unavailable.id, revision: unavailable.revision,
    occurrences: [unavailable]};
  renderBasis(part, unavailableBasis, basisSelection(unavailableBasis), choose);
  assert(part.textContent.includes('Exact content unavailable for this occurrence.')
    && !part.querySelector('pre') && !part.querySelector('script')
    && !part.textContent.includes('must not appear'), 'unavailable basis suppresses text');
  assert(part.querySelector('[data-role="retained-basis"] h3').textContent
    === 'Retained basis \\u2014 LOST@9007199254740993, occurrence 1 of 1'
    && part.querySelector('li').textContent === unavailable.commits[0],
    'unavailable basis keeps identity and complete commits');
  assert(!part.querySelector('[data-state]') && !part.querySelector('button'),
    'single unavailable basis needs no choice and invents no read failure');
  renderBasis(part, resolved, basisSelection(resolved), choose);
  assert(!part.querySelector('pre')
    && !part.textContent.includes('Exact content unavailable for this occurrence.'),
    'replacement multiple basis requires a choice without old availability text');
  const mixedBasis = {...resolved, occurrences: [resolved.occurrences[0],
    {...resolved.occurrences[1], exact_available: false, content: unavailable.content}]};
  const owningObservation = observation.outerHTML;
  const chooseMixed = commits => {
    renderBasis(part, mixedBasis, basisSelection(mixedBasis, mixedBasis, commits), chooseMixed);
  };
  renderBasis(part, mixedBasis, basisSelection(mixedBasis), chooseMixed);
  assert(!part.querySelector('[data-role="retained-basis"]'),
    'unavailable occurrence does not cause an automatic choice');
  part.querySelectorAll('button')[0].click();
  assert(part.querySelector('pre').textContent === mixedBasis.occurrences[0].content,
    'available choice displays exact content');
  part.querySelectorAll('button')[1].click();
  assert(part.querySelectorAll('button')[1].getAttribute('aria-pressed') === 'true'
    && part.querySelectorAll('button')[0].getAttribute('aria-pressed') === 'false',
    'unavailable occurrence can be explicitly selected');
  assert(part.textContent.includes('Exact content unavailable for this occurrence.')
    && !part.querySelector('pre') && !part.querySelector('script')
    && !part.textContent.includes('must not appear'),
    'unavailable choice removes earlier text and suppresses supplied content');
  assert(part.querySelector('[data-role="retained-basis"] h3').textContent
    === 'Retained basis \\u2014 A@9007199254740993, occurrence 2 of 2'
    && JSON.stringify([...part.querySelectorAll('article')[1].querySelectorAll('li')]
      .map(item => item.textContent)) === JSON.stringify(mixedBasis.occurrences[1].commits),
    'unavailable choice keeps exact identity and full commits');
  part.querySelectorAll('button')[0].click();
  assert(part.querySelector('pre').textContent === mixedBasis.occurrences[0].content
    && !part.textContent.includes('Exact content unavailable for this occurrence.'),
    'available choice replaces unavailable display');
  assert(observation.outerHTML === owningObservation && !part.querySelector('[data-state]'),
    'occurrence choices do not change owning provenance or invent a read failure');
  renderHistoricalText(part, historicalText({occurrences: [unavailable]}));
  const missing = part.querySelector('article');
  assert(missing.textContent.includes('Historical text: LOST@9007199254740993, occurrence 1 of 1'),
    'unavailable occurrence retains historical identity');
  assert(missing.textContent.includes('Exact historical content is unavailable.'),
    'explicit unavailable-content message');
  assert(!missing.querySelector('pre') && !missing.querySelector('script')
    && !missing.textContent.includes('must not appear'), 'unavailable content is not displayed');
  assert(missing.textContent.includes('retired')
    && missing.querySelector('li').textContent === unavailable.commits[0],
    'unavailable occurrence retains metadata and complete provenance');
  assert(missing.dataset.role === 'occurrence' && missing.dataset.intent === 'detail'
    && !missing.hasAttribute('data-state'), 'availability is not a read failure frame');
  renderHistoricalText(part, texts);
  assert(part.querySelectorAll('pre').length === 2
    && !part.textContent.includes('Exact historical content is unavailable.'),
    'available rendering replaces unavailable content');
  renderHistoricalText(part, []);
  assert(part.textContent.includes('No retained occurrences.'), 'empty resolve');
  renderHistoricalText(part, null);
  assert(part.textContent === '', 'no invented initial historical text');
  renderHistory(part, {...input, items: []}, () => {});
  assert(part.textContent.includes('No retained occurrences.'), 'empty history');
  renderHistory(part, null, () => {});
  assert(part.textContent === '', 'no invented initial history');
  document.querySelector('#result').textContent = 'PASS: browser history';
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
                        self.assertEqual(['PASS: browser history'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
