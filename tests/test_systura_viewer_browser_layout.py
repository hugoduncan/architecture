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


class BrowserLayoutTests(RepoFixture):
    def test_narrow_layout_with_long_model_values(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        long_id = 'R' + '1' * 120
        self.repo.commit('long model values', {
            long_id: {'title': 'Title' * 80, 'body': 'Definition' * 100,
                      'revision': 10**99 + 7,
                      'links': [('Depends on', 'R2@1', 'R2')]},
            'R2': {'archived': True, 'title': 'Linked' * 60, 'body': 'Basis' * 100}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        page = b'''<!doctype html><iframe src="/" id="app" style="width:320px;height:800px;border:0"></iframe>
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const frame = document.querySelector('#app');
await new Promise(resolve => frame.addEventListener('load', resolve));
const doc = frame.contentDocument;
// Visibility is the rendered result (test review 13), not the `hidden` property.
const shown = item => item.checkVisibility({visibilityProperty: true, opacityProperty: true}) &&
  [...item.getClientRects()].some(box => box.width > 0 && box.height > 0);
function until(predicate) {
  if (predicate()) return Promise.resolve();
  return new Promise(resolve => {
    const observer = new MutationObserver(() => {
      if (predicate()) { observer.disconnect(); resolve(); }
    });
    observer.observe(doc.body, {subtree: true, childList: true, characterData: true});
  });
}
let outcome;
try {
  await until(() => doc.querySelector('#list button'));
  // Every text fragment shares one horizontal band: the element uses one line.
  const oneLine = element => {
    const rects = [];
    const walker = doc.createTreeWalker(element, 4);
    while (walker.nextNode()) {
      if (!walker.currentNode.textContent.trim()) continue;
      const range = doc.createRange();
      range.selectNodeContents(walker.currentNode);
      rects.push(...[...range.getClientRects()].filter(rect => rect.width > 0));
    }
    return rects.length > 0 &&
      Math.max(...rects.map(rect => rect.top)) < Math.min(...rects.map(rect => rect.bottom));
  };
  // Each region accepts its own scroll offset while the document stays unscrolled.
  const scrollsAlone = (region, content, label) => {
    const filler = doc.createElement('div');
    filler.style.height = '3000px';
    content.append(filler);
    region.scrollTop = 200;
    const scrolled = region.scrollTop > 0;
    assert(scrolled && doc.scrollingElement.scrollTop === 0 &&
           doc.documentElement.scrollHeight <= 900, label + ': independent scrolling');
    region.scrollTop = 0;
    filler.remove();
  };
  const fits = label => {
    assert(doc.documentElement.clientWidth === 320, '320 CSS pixel viewport');
    assert(doc.documentElement.scrollWidth <= 320, label + ': page overflow');
    for (const control of doc.querySelectorAll('button, input, select, summary, a')) {
      const bounds = control.getBoundingClientRect();
      if (!bounds.width) continue;
      const graph = control.closest('.interactive-neighborhood, .model-map');
      if (graph) {
        const pane = graph.getBoundingClientRect();
        assert(pane.left >= 0 && pane.right <= 320, label + ': graph region inside viewport');
        // Controls inside a closed disclosure are not rendered until it opens.
        if (!control.checkVisibility()) continue;
        // Scroll the control into view, then require it inside its graph region and the viewport.
        const scrollers = [];
        for (let node = control.parentElement; node; node = node.parentElement) {
          scrollers.push([node, node.scrollLeft, node.scrollTop]);
        }
        control.scrollIntoView({block: 'nearest', inline: 'nearest'});
        const region = graph.getBoundingClientRect();
        const box = control.getBoundingClientRect();
        const inside = (inner, outer) => inner.left >= outer.left - 1 && inner.right <= outer.right + 1 &&
          inner.top >= outer.top - 1 && inner.bottom <= outer.bottom + 1;
        const viewport = {left: 0, top: 0, right: 320, bottom: doc.documentElement.clientHeight};
        assert(inside(box, region) && inside(box, viewport),
               label + ': graph control reachable by local scrolling ' + control.textContent);
        // Script can scroll a clipped container; a user can scroll only an overflow container.
        for (const [node, left, top] of scrollers) {
          const style = getComputedStyle(node);
          const moved = [[node.scrollLeft !== left, style.overflowX], [node.scrollTop !== top, style.overflowY]];
          assert(moved.every(([changed, overflow]) => !changed || !['hidden', 'clip'].includes(overflow)),
                 label + ': graph control reachable only by script scrolling ' + control.textContent);
        }
        for (const [node, left, top] of scrollers) { node.scrollLeft = left; node.scrollTop = top; }
        continue;
      }
      assert(bounds.left >= 0 && bounds.right <= 320,
             label + ': clipped control ' + control.textContent);
    }
  };
  const drawer = doc.querySelector('#findings-drawer');
  assert(!drawer.open, 'findings drawer starts closed');
  assert(doc.querySelector('#findings-attention-summary').getBoundingClientRect().height > 0,
         'attention summary remains visible while closed');
  drawer.open = true;
  fits('open narrow findings drawer');
  drawer.open = false;
  fits('list');
  frame.style.width = '1440px';
  frame.style.height = '900px';
  const main = doc.querySelector('main').getBoundingClientRect();
  const row = doc.querySelector('#list li');
  const line = row.querySelector('.proposition-line');
  assert(line.textContent.includes('Title'.repeat(80)) && oneLine(line),
         'desktop list row with a long title uses one line');
  assert(!row.querySelector('details').open, 'list metadata is closed initially');
  assert(row.getBoundingClientRect().height < 80, 'compact desktop list row');

  for (const selector of ['.global-bar', '.filter-bar']) {
    const bounds = doc.querySelector(selector).getBoundingClientRect();
    assert(bounds.left === main.left && bounds.right === main.right,
           selector + ': full available width');
  }
  assert(main.width > 1400, 'no former 70rem width cap');
  const panes = [...doc.querySelectorAll('.explorer > section')];
  assert(panes.length === 3, 'three B2 content panes');
  const boxes = panes.map(pane => pane.getBoundingClientRect());
  assert(boxes[0].right <= boxes[1].left && boxes[1].right <= boxes[2].left,
         'list, center, and links occupy separate desktop columns');
  assert(doc.querySelector('.links-pane #relationships') &&
         doc.querySelector('.links-pane #retained-history'), 'links and history share right pane');
  for (const selector of ['.list-pane', '.links-pane', '.graph-slot', '#definition-slot']) {
    const pane = doc.querySelector(selector);
    scrollsAlone(pane, pane, selector);
  }
  const graphBox = doc.querySelector('.graph-slot').getBoundingClientRect();
  const definitionBox = doc.querySelector('#definition-slot').getBoundingClientRect();
  assert(graphBox.height > 0 && definitionBox.height > 0 &&
         graphBox.bottom <= definitionBox.top, 'graph and definition have separate visible space');

  const desktopFits = label => {
    assert(doc.documentElement.scrollHeight <= 900, label + ': no desktop page scroll');
    const drawerBox = drawer.getBoundingClientRect();
    const explorerBox = doc.querySelector('.explorer').getBoundingClientRect();
    assert(explorerBox.bottom <= drawerBox.top && drawerBox.bottom <= 900,
           label + ': drawer and panes share viewport');
    for (const selector of ['.graph-slot', '#definition-slot']) {
      assert(doc.querySelector(selector).getBoundingClientRect().height > 0,
             label + ': visible ' + selector);
    }
  };
  desktopFits('closed drawer');
  drawer.open = true;
  desktopFits('open drawer');
  scrollsAlone(drawer, drawer.querySelector('.findings-body'), 'open drawer');
  drawer.open = false;

  assert(doc.querySelector('.global-bar #graph-observation'), 'global graph provenance');
  assert(doc.querySelector('.filter-bar #model-summary'), 'global model summary');
  frame.style.width = '320px';
  frame.style.height = '800px';
  fits('restored narrow controls');
  const sections = doc.querySelectorAll('.explorer > section');
  assert(sections[1].getBoundingClientRect().top >=
         sections[0].getBoundingClientRect().bottom, 'stacked regions');
  doc.querySelector('#list button').click();
  await until(() => doc.querySelector('#detail h2'));
  doc.querySelector('#graph-observation').parentElement.open = true;
  await until(() => doc.querySelector('#detail-status-observation [data-state="ready"]') &&
    doc.querySelector('#freshness-observation [data-state="ready"]'));
  for (const region of ['graph', 'detail-node', 'detail-status', 'structural', 'freshness']) {
    for (const disclosure of doc.querySelectorAll('#' + region + '-observation details')) disclosure.open = true;
  }
  drawer.open = true;
  fits('detail, completed findings, and expanded model provenance');
  assert(doc.querySelector('#freshness-content [data-inspect-location]'),
         'completed findings expose evidence control');
  assert(doc.querySelector('#freshness-content').textContent.includes('R' + '1'.repeat(120)),
         'findings preserve complete long source identity');
  frame.style.width = '1440px';
  frame.style.height = '900px';
  desktopFits('populated drawer and expanded provenance');
  const relationshipLine = doc.querySelector('#relationships .relationship-line');
  assert(relationshipLine.textContent.includes('Linked'.repeat(60)) && oneLine(relationshipLine),
         'desktop relationship row with a long title uses one line');
  drawer.open = false;
  desktopFits('populated closed drawer');
  const widen = doc.querySelector('#widen-graph');
  const originalDetail = doc.querySelector('#detail').textContent;
  const originalGraph = doc.querySelector('#neighborhood').innerHTML;
  const normalWidth = doc.querySelector('.center-pane').getBoundingClientRect().width;
  widen.focus(); widen.click();
  assert(doc.activeElement === widen && widen.getAttribute('aria-pressed') === 'true',
         'widen retains control focus and exposes state');
  assert(!shown(doc.querySelector('.list-pane')) && !shown(doc.querySelector('.links-pane')),
         'side panes hidden');
  assert(doc.querySelector('.center-pane').getBoundingClientRect().width > normalWidth,
         'graph and definition gain width');
  desktopFits('widened graph');
  assert(doc.querySelector('#detail').textContent === originalDetail &&
         doc.querySelector('#neighborhood').innerHTML === originalGraph,
         'widen preserves selection and graph');
  doc.querySelector('#restore-list').click();
  assert(shown(doc.querySelector('.list-pane')) && shown(doc.querySelector('.links-pane')) &&
         doc.activeElement === widen, 'rail restores panes and visible focus');
  widen.click();

  frame.style.width = '320px';
  frame.style.height = '800px';
  drawer.open = true;
  fits('restored populated narrow drawer');
  doc.querySelector('#restore-links').click();
  fits('narrow restored rails');
  assert(doc.querySelector('#detail h2').textContent.length === 121, 'long identity');
  assert(doc.querySelector('#detail').textContent.includes('Definition'.repeat(100)),
         'long definition preserved');
  assert(doc.querySelector('#detail').textContent.includes('1' + '0'.repeat(98) + '7'),
         'exact revision preserved');
  doc.querySelector('#retained-history').open = true;
  doc.querySelector('#load-history').click();
  await until(() => doc.querySelector('#history-observation [data-state="ready"]'));
  doc.querySelector('#history-content button').click();
  await until(() => doc.querySelector('#historical-text-observation [data-state="ready"]'));
  for (const disclosure of doc.querySelectorAll('#history-content details, #historical-text-content details')) disclosure.open = true;
  fits('history and complete commits');
  assert(doc.querySelector('#historical-text-content').textContent.includes('Definition'.repeat(100)),
         'complete historical definition');
  doc.querySelector('#relationships [data-inspect-location]').click();
  await until(() => doc.querySelector('[data-role="retained-basis"] pre'));
  for (const disclosure of doc.querySelectorAll('#evidence details')) disclosure.open = true;
  fits('evidence and expanded provenance');
  for (const role of ['source-definition', 'current-target', 'retained-basis']) {
    const pane = doc.querySelector('[data-role="' + role + '"]');
    assert(pane, 'comparison pane ' + role);
    assert(pane.getBoundingClientRect().right <= 320, 'pane fits ' + role);
  }
  assert(doc.querySelector('#evidence').textContent.includes('Basis'.repeat(100)),
         'complete basis text');
  widen.click();
  doc.querySelector('#close-evidence').click();
  assert(shown(doc.querySelector('.links-pane')) &&
         doc.activeElement.matches('#relationships [data-inspect-location]'),
         'evidence Close reveals collapsed opener and restores focus');
  doc.querySelector('#relationships button').click();
  await until(() => doc.querySelector('#detail h2')?.textContent === 'R2');
  fits('endpoint');
  doc.querySelector('#back').click();
  await until(() => doc.querySelector('#detail h2')?.textContent.length === 121);
  fits('back');
  const mode = doc.querySelector('#graph-mode');
  const selectedDefinition = doc.querySelector('#detail').textContent;
  const graphObservation = doc.querySelector('#graph-observation').textContent;
  for (const value of ['top-level', 'model-map', 'neighborhood']) {
    mode.value = value;
    mode.dispatchEvent(new Event('change', {bubbles: true}));
    fits(value + ': narrow long-value mode');
    assert(doc.querySelector('#detail').textContent === selectedDefinition,
           value + ': mode preserves complete selected definition');
    assert(doc.querySelector('#graph-observation').textContent === graphObservation,
           value + ': mode preserves graph observation');
    widen.click();
    fits(value + ': narrow restore rails');
    doc.querySelector('#restore-list').click();
    assert(doc.activeElement === widen, value + ': restore focuses visible control');
    frame.style.width = '1440px';
    frame.style.height = '900px';
    desktopFits(value + ': desktop after resize');
    assert(doc.querySelector('#detail').textContent === selectedDefinition,
           value + ': resize preserves selection');
    frame.style.width = '320px';
    frame.style.height = '800px';
    fits(value + ': returned narrow');
  }
  outcome = 'PASS: narrow layout';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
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
                        self.assertEqual(['PASS: narrow layout'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
