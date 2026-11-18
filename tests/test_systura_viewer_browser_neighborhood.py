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
from tests.systura_viewer_fixtures import exploration_model


class BrowserNeighborhoodTests(RepoFixture):
    def test_neighborhood_shapes_and_narrow_navigation(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', exploration_model())
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        reads = []
        page = r'''<!doctype html><html><body>
<iframe title="Viewer under test" src="/" style="width:1000px;height:900px"></iframe>
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const frame = document.querySelector('iframe');
await new Promise(resolve => frame.addEventListener('load', resolve));
const doc = frame.contentDocument;
const wait = predicate => new Promise(resolve => {
  if (predicate()) return resolve();
  const observer = new MutationObserver(() => {
    if (predicate()) { observer.disconnect(); resolve(); }
  });
  observer.observe(doc.body, {subtree:true, childList:true, attributes:true});
});
const ready = id => doc.querySelector(`#${id}-observation [data-state="ready"]`);
const select = async id => {
  [...doc.querySelectorAll('#list button')].find(b => b.textContent.startsWith(id + ':')).click();
  await wait(() => ready('detail-status'));
};
const diagram = () => doc.querySelector('.interactive-neighborhood');
const shown = item => item.checkVisibility({visibilityProperty: true, opacityProperty: true}) &&
  [...item.getClientRects()].some(box => box.width > 0 && box.height > 0);
const rows = () => [...diagram().querySelectorAll('article')];
// Read observable output only: the side region name and the visible row text
// "source → target; kind; ...". The focus-restoration key is not inspected.
const side = row => row.closest('.neighborhood-slots > section').getAttribute('aria-label');
const fact = row => {
  const text = [...row.querySelectorAll('p')].map(p => p.textContent).find(t => t.includes(' → '));
  const [arrow, kind] = text.split('; ');
  const [source, target] = arrow.split(' → ');
  return {source, target, kind};
};
const centerId = () => diagram().querySelector('.neighborhood-center').textContent.replace('Selected: ', '');
const endpoint = row => side(row) === 'incoming' ? fact(row).source : fact(row).target;
const label = row => fact(row).kind;
// Direction is checked against the side region and the selected center.
const forward = row => side(row) === 'incoming'
  ? fact(row).target === centerId() && fact(row).source !== undefined
  : fact(row).source === centerId() && fact(row).target !== undefined;
const named = row => row.querySelector('a').getAttribute('aria-label')
  .includes(`${fact(row).source} → ${fact(row).target}; ${fact(row).kind}`);
let outcome;
try {
  await wait(() => ready('freshness'));
  for (const state of ['working', 'head']) {
    if (state === 'head') {
      const control = doc.querySelector('#state');
      control.value = state; control.dispatchEvent(new Event('change'));
      await wait(() => ready('freshness'));
    }
    await select('D1');
    assert(rows().length === 4, 'cycle and parallel edges are separate arrows');
    const outgoing = rows().filter(row => side(row) === 'outgoing');
    assert(outgoing.length === 3, 'three outgoing edges');
    const parallel = outgoing.filter(row => endpoint(row) === 'D0');
    assert(parallel.length === 2 && parallel.some(row => label(row).includes('depends-on'))
      && parallel.some(row => label(row).includes('related-to')), 'parallel kinds preserved');
    assert(rows().every(forward), 'arrows follow source to target');
    assert(rows().every(named), 'accessible names state direction and kind');
    assert(shown(diagram()), 'wide diagram visible');
    assert(diagram().querySelectorAll('a').length === 4, 'native graph links');
    const decisions = doc.querySelector('#filter-type input[value="decisions"]');
    decisions.click();
    assert(rows().length === 1 && endpoint(rows()[0]) === 'R1', 'disabled endpoint types hidden');
    assert(diagram().textContent.includes('incoming: 1 relationships; 1 hidden by type')
      && diagram().textContent.includes('outgoing: 3 relationships; 2 hidden by type'), 'per-side hidden counts');
    assert(diagram().querySelector('.neighborhood-center').textContent.includes('D1'), 'hidden selected type retains center');
    assert(doc.querySelectorAll('#relationships [data-inspect-location]').length > 0, 'complete links retain evidence controls');
    decisions.click();
    assert(rows().length === 4, 'reenabled types restore parallel edges');
    const navigate = id => rows().find(row => endpoint(row) === id).querySelector('a').click();
    navigate('D0'); await wait(() => ready('detail-status'));
    assert(diagram().querySelector('.neighborhood-center').textContent.includes('D0'), 'cycle first step');
    navigate('D1'); await wait(() => ready('detail-status'));
    assert(diagram().querySelector('.neighborhood-center').textContent.includes('D1'), 'cycle return step');
    await select('R2');
    assert(rows().length === 1 && endpoint(rows()[0]) === 'R1'
      && label(rows()[0]).includes('refines') && forward(rows()[0])
      && side(rows()[0]) === 'outgoing', 'Refines child to parent');
    frame.style.width = '400px';
    await new Promise(resolve => frame.contentWindow.requestAnimationFrame(resolve));
    assert(frame.contentWindow.matchMedia('(max-width:45rem)').matches, 'narrow viewport');
    assert(shown(diagram()), 'narrow graph reachable');
    navigate('R1'); await wait(() => ready('detail-status'));
    assert(rows().some(row => endpoint(row) === 'R2' && label(row).includes('refines')
      && side(row) === 'incoming' && forward(row)), 'incoming Refines and narrow navigation');
    await select('R9');
    assert(rows().length === 0 && diagram().querySelector('.neighborhood-center').textContent.includes('R9'), 'isolated center');
    assert(diagram().textContent.includes('incoming: 0 relationships') && diagram().textContent.includes('outgoing: 0 relationships'), 'isolated text');
    const mode = doc.querySelector('#graph-mode');
    const definition = doc.querySelector('#detail').textContent;
    const observation = doc.querySelector('#graph-observation').textContent;
    mode.value = 'top-level'; mode.dispatchEvent(new Event('change'));
    assert(doc.querySelector('#neighborhood').hidden, 'overview replaces only graph');
    assert(doc.querySelector('#detail').textContent === definition, 'mode retains definition');
    assert(doc.querySelector('#overview-observation [data-state="ready"]'), 'overview owns graph provenance');
    assert(doc.querySelector('#top-level').textContent.includes('roots shown'), 'root counts');
    const search = doc.querySelector('#search');
    search.value = 'no-such-root'; search.dispatchEvent(new Event('input'));
    assert(doc.querySelector('#top-level').textContent.includes('No top-level requirements match'), 'overview uses list filters');
    doc.querySelector('#clear-search').click();
    assert(doc.querySelector('#graph-observation').textContent === observation, 'presentation retains graph observation');
    const card = [...doc.querySelectorAll('#top-level a')].find(a => a.textContent.startsWith('R1:'));
    assert(card, 'full graph root available');
    card.focus();
    assert(doc.activeElement === card && card.getAttribute('aria-label').includes('Open neighborhood'), 'native named focus target');
    card.click(); await wait(() => ready('detail-status'));
    assert(mode.value === 'neighborhood' && !doc.querySelector('#neighborhood').hidden, 'card returns to neighborhood');
    assert(diagram().querySelector('.neighborhood-center').textContent.includes('R1'), 'card selects root');
    mode.value = 'model-map'; mode.dispatchEvent(new Event('change'));
    const mapNode = id => [...doc.querySelectorAll('#model-map a')]
      .find(a => a.getAttribute('aria-label').startsWith(id + ':'));
    // Rendered position relative to the map canvas, and the canvas size.
    const place = id => {
      const canvas = doc.querySelector('#model-map .model-map-canvas').getBoundingClientRect();
      const bounds = mapNode(id).getBoundingClientRect();
      return JSON.stringify([bounds.left - canvas.left, bounds.top - canvas.top,
        canvas.width, canvas.height].map(Math.round));
    };
    const position = place('R1');
    assert(mapNode('R1').getAttribute('aria-current') === 'true', 'map retains selection');
    search.value = 'R1'; search.dispatchEvent(new Event('input'));
    assert(place('R1') === position, 'map filtering keeps coordinates');
    doc.querySelector('#clear-search').click();
    const target = mapNode('R2');
    target.focus();
    assert(doc.activeElement === target && target.getAttribute('aria-label').includes('outgoing links'), 'map native focus and attention name');
    target.click(); await wait(() => ready('detail-status'));
    assert(mode.value === 'model-map' && !doc.querySelector('#model-map').hidden, 'map selection keeps mode');
    assert(mapNode('R2').getAttribute('aria-current') === 'true', 'map selection highlighted');
    assert(doc.querySelector('#detail').textContent.includes('R2'), 'map selection loads definition');
    assert(place('R1') === position, 'selection keeps coordinates');
    assert(doc.querySelector('#graph-observation').textContent === observation, 'map keeps graph observation');
    doc.querySelector('#widen-graph').click();
    assert(place('R1') === position &&
           mapNode('R2').getAttribute('aria-current') === 'true',
           'widen keeps map coordinates and selection');
    doc.querySelector('#restore-links').click();
    assert(place('R1') === position && mode.value === 'model-map',
           'restore keeps map coordinates and mode');

    mode.value = 'neighborhood'; mode.dispatchEvent(new Event('change'));
    frame.style.width = '1000px';
    await new Promise(resolve => frame.contentWindow.requestAnimationFrame(resolve));
  }
  outcome = 'PASS: neighborhood';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method:'POST', body:outcome});
</script></body></html>'''.encode()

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
                        self.assertEqual(['PASS: neighborhood'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        for state in ('working', 'head'):
            expected = ['D1', 'D0', 'D1', 'R2', 'R1', 'R9', 'R1', 'R2']
            if state == 'head':
                expected.insert(0, 'R2')  # State change reloads the selection.
            self.assertEqual(
                [f'/api/node?id={ident}&state={state}' for ident in expected],
                [path for path in reads if path.startswith('/api/node?')
                 and path.endswith('state=' + state)])
