/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-inspection.cjs
   Browser regressions unique to the inspection workspace: start-panel open, filter chips,
   Escape in search, skip links, centre-preserving zoom, branching relationships, and
   outside-view endpoint markers. Surface agreement is covered by browser-synchronized.cjs;
   history/reveal/fit and keyboard stepping by browser-orientation.cjs; render-fault
   recovery by browser-lifecycle.cjs. */
'use strict';
const {launch, openViewer, fixture} = require('./browser-launch.cjs');
const assert = require('node:assert/strict');
const sample = require('../sample.js');
(async () => {
  const browser = await launch();
  try {
    const {page, text, upload, assertClean} = await openViewer(browser);

    // Start state → open via the start panel file input.
    assert.ok(await page.locator('#loaded').isHidden());
    await upload('#start-file', 'sample.json', JSON.stringify(sample));
    assert.ok(await page.locator('#start').isHidden());
    assert.match(await text('message'), /Loaded sample\.json/);
    assert.equal(await page.evaluate(() => document.body.hasAttribute('aria-busy')), false);
    assert.match(await text('board-info'), /16 notes · \d+ links/);

    // Filter chips (each removable, Clear all) and the zero-results message.
    // Board/list/count agreement is covered by browser-synchronized.cjs.
    await page.locator('#search').fill('provider terms');
    assert.equal(await page.locator('#filter-chips .chip').count(), 1);
    await page.locator('#type').selectOption('event');
    assert.equal(await page.locator('#filter-chips .chip').count(), 2);
    assert.match(await text('results'), /No notes match the current filters/);
    await page.locator('#filter-chips .chip').first().click(); // removes query chip
    assert.equal(await page.locator('#search').inputValue(), '');
    assert.equal(await page.locator('#filter-chips .chip').count(), 1);
    await page.getByRole('button', {name: 'Clear all filters'}).click();
    assert.equal(await page.locator('#filter-chips .chip').count(), 0);
    assert.equal(await page.locator('#results button').count(), 16);

    // Escape in search clears the query.
    await page.locator('#search').fill('payment');
    await page.locator('#search').press('Escape');
    assert.equal(await page.locator('#search').inputValue(), '');

    // Skip links move focus to their targets.
    for (const [label, id] of [['Board', 'viewport'], ['Results list', 'results-title'], ['Details', 'details']]) {
      await page.locator('.skip-links a', {hasText: label}).focus();
      await page.keyboard.press('Enter');
      assert.equal(await page.evaluate(() => document.activeElement.id), id, `skip link ${label}`);
    }

    // Zoom keeps the board coordinate at the viewport centre fixed.
    // Centre (600,600) is reachable without scroll clamping at 85–120% for the sample board.
    await page.locator('#viewport').evaluate(vp => vp.scrollTo(600 - vp.clientWidth / 2, 600 - vp.clientHeight / 2));
    const centre = () => page.evaluate(() => {
      const vp = document.getElementById('viewport'), z = Number(document.getElementById('zoom').value);
      return {x: (vp.scrollLeft + vp.clientWidth / 2) / z, y: (vp.scrollTop + vp.clientHeight / 2) / z};
    });
    const before = await centre();
    for (const z of ['1.2', '0.85', '1']) {
      await page.locator('#zoom').selectOption(z);
      const after = await centre();
      assert.ok(Math.abs(after.x - before.x) < 2 && Math.abs(after.y - before.y) < 2,
        `zoom ${z} preserves centre (${JSON.stringify(before)} → ${JSON.stringify(after)})`);
    }

    // Inspector relationships: direction, condition, alternatives, outside-filter endpoints.
    await upload('#file', 'branching.json', fixture('branching'));
    await page.locator('[data-note-id="D"]').click();
    const details = await text('details');
    assert.match(details, /Branches: 3 outgoing alternatives/);
    assert.match(details, /L1 · Outgoing → leads to/);
    assert.match(details, /Condition: no response in 30s/);
    assert.match(details, /Alternatives: O2 when declined; O3 when no response in 30s/);
    await page.locator('#search').fill('Approved');
    assert.equal(await page.locator('#details small', {hasText: 'outside current filters'}).count(), 2);
    await page.locator('#details li button', {hasText: 'O2 · Declined'}).click();
    assert.equal(await text('detail-title'), 'Declined');
    assert.match(await text('details'), /L2 · Incoming ← leads to/);
    await page.locator('#search').fill('');

    // Viewport-outside endpoints: labelled after scrolling away, cleared on return.
    await page.locator('[data-note-id="D"]').click();
    await page.setViewportSize({width: 700, height: 600});
    await page.locator('#zoom').selectOption('1.2');
    // Each marker must agree with real layout: labelled iff the note's box misses the viewport box.
    const agreement = () => page.evaluate(() => {
      const v = document.getElementById('viewport').getBoundingClientRect();
      return [...document.querySelectorAll('#details small.offscreen')].map(el => {
        const r = document.querySelector(`[data-note-id="${el.dataset.endpoint}"]`).getBoundingClientRect();
        const visible = r.right > v.left && r.left < v.right && r.bottom > v.top && r.top < v.bottom;
        return {id: el.dataset.endpoint, labelled: el.textContent.includes('outside current view'), visible};
      });
    });
    // Deterministic settle: wait for the scroll event (if the position changed), then two
    // animation frames so the viewer's rAF-scheduled marker update has run.
    const scrollTo = async (x, y) => {
      await page.evaluate(([x, y]) => new Promise(resolve => {
        const vp = document.getElementById('viewport'), before = [vp.scrollLeft, vp.scrollTop];
        const frames = () => requestAnimationFrame(() => requestAnimationFrame(resolve));
        vp.scrollLeft = x; vp.scrollTop = y;
        if (vp.scrollLeft === before[0] && vp.scrollTop === before[1]) frames();
        else vp.addEventListener('scroll', frames, {once: true});
      }), [x, y]);
      return agreement();
    };
    const states = [await scrollTo(0, 0), await scrollTo(1e6, 1e6)];
    for (const marks of states) for (const m of marks) assert.equal(m.labelled, !m.visible, `endpoint ${m.id} marker matches layout`);
    assert.notDeepEqual(states[0].map(m => m.labelled), states[1].map(m => m.labelled), 'scrolling changes markers');
    await page.locator('#zoom').selectOption('1');
    await page.setViewportSize({width: 1440, height: 1000});

    assertClean();
    console.log('Browser inspection checks passed: start/open, filter chips, Escape in search, skip links, centre-preserving zoom, inspector relationships, outside-view markers.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
