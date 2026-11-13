/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-inspection.cjs
   Browser regressions for the inspection workspace: results/chips, surface agreement,
   history/reveal/fit, keyboard + skip links, start/loading, and render-fault recovery. */
'use strict';
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const sample = require('../sample.js');
(async () => {
  const browser = await chromium.launch({channel: 'chrome', headless: true});
  try {
    const page = await browser.newPage({viewport: {width: 1440, height: 1000}});
    const errors = [], network = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', request => { if (/^https?:/.test(request.url())) network.push(request.url()); });
    await page.goto(pathToFileURL(path.resolve(__dirname, '../index.html')).href);
    const text = id => page.locator(`#${id}`).textContent();
    const pressed = () => page.locator('.note[aria-pressed="true"]').evaluateAll(els => els.map(e => e.dataset.noteId));
    const current = () => page.locator('#results button[aria-current="true"]').allTextContents();
    const focusedNote = () => page.evaluate(() => document.activeElement?.dataset?.noteId);
    const upload = async (selector, name, data) => {
      await page.locator(selector).setInputFiles({name, mimeType: 'application/json', buffer: Buffer.from(data)});
      await page.waitForFunction(s => document.querySelector(s).value === '', selector);
    };

    // Start state → open via the start panel file input.
    assert.ok(await page.locator('#loaded').isHidden());
    await upload('#start-file', 'sample.json', JSON.stringify(sample));
    assert.ok(await page.locator('#start').isHidden());
    assert.match(await text('message'), /Loaded sample\.json/);
    assert.equal(await page.evaluate(() => document.body.hasAttribute('aria-busy')), false);
    assert.match(await text('board-info'), /16 notes · \d+ links/);

    // Results list, chips, zero results.
    assert.equal(await page.locator('#results button').count(), 16);
    await page.locator('#search').fill('provider terms');
    assert.equal(await page.locator('#results button').count(), 1);
    assert.equal(await page.locator('#filter-chips .chip').count(), 1);
    await page.locator('#type').selectOption('event');
    assert.equal(await page.locator('#filter-chips .chip').count(), 2);
    assert.match(await text('results'), /No notes match the current filters/);
    await page.locator('#filter-chips .chip').first().click(); // removes query chip
    assert.equal(await page.locator('#search').inputValue(), '');
    assert.equal(await page.locator('#filter-chips .chip').count(), 1);
    const events = await page.locator('#results button').count();
    assert.equal(events, await page.locator('.note:not(.dimmed)').count(), 'list and board agree on matches');
    await page.getByRole('button', {name: 'Clear all filters'}).click();
    assert.equal(await page.locator('#filter-chips .chip').count(), 0);
    assert.equal(await page.locator('#results button').count(), 16);

    // Board, list, inspector agree on selection; selection outside filters is reported.
    await page.locator('[data-note-id="E2"]').click();
    assert.deepEqual(await pressed(), ['E2']);
    assert.deepEqual(await current(), ['Payment requested']);
    assert.equal(await text('detail-title'), 'Payment requested');
    await page.locator('#type').selectOption('command');
    assert.match(await text('details'), /outside the current filters/);
    assert.deepEqual(await current(), [], 'selected note not in filtered list');
    await page.locator('#reset-filters').click();
    assert.deepEqual(await current(), ['Payment requested']);

    // Back / forward / reveal.
    await page.locator('#results button', {hasText: 'Submit order'}).click();
    assert.equal(await text('detail-title'), 'Submit order');
    assert.ok(await page.locator('#forward').isDisabled());
    await page.locator('#back').click();
    assert.equal(await text('detail-title'), 'Payment requested');
    assert.deepEqual(await pressed(), ['E2']);
    await page.locator('#forward').click();
    assert.equal(await text('detail-title'), 'Submit order');
    await page.locator('#viewport').evaluate(vp => vp.scrollTo(vp.scrollWidth, vp.scrollHeight));
    await page.locator('#reveal').click();
    assert.ok(await page.locator('.note[aria-pressed="true"]').isVisible());
    assert.equal(await focusedNote(), 'C1');
    const inView = await page.evaluate(() => {
      const vp = document.getElementById('viewport').getBoundingClientRect();
      const n = document.querySelector('.note[aria-pressed="true"]').getBoundingClientRect();
      return n.left >= vp.left - 1 && n.right <= vp.right + 1 && n.top >= vp.top - 1 && n.bottom <= vp.bottom + 1;
    });
    assert.ok(inView, 'reveal scrolls the selected note into the viewport');

    // Fit / reset viewport leave filters alone.
    await page.locator('#search').fill('payment');
    await page.locator('#fit').click();
    const fitted = await page.evaluate(() => {
      const vp = document.getElementById('viewport');
      return vp.scrollWidth <= vp.clientWidth + 1 && vp.scrollHeight <= vp.clientHeight + 1;
    });
    assert.ok(fitted, 'fit makes the whole board visible');
    assert.equal(await page.locator('#search').inputValue(), 'payment');
    await page.locator('#reset-viewport').click();
    assert.equal(await page.locator('#zoom').inputValue(), '1');
    assert.equal(await page.locator('#search').inputValue(), 'payment');
    assert.equal(await page.locator('#viewport').evaluate(vp => vp.scrollLeft + vp.scrollTop), 0);
    await page.locator('#search').press('Escape');
    assert.equal(await page.locator('#search').inputValue(), '');

    // Keyboard: results list stepping and spatial board navigation.
    await page.locator('#results button').first().focus();
    await page.keyboard.press('Home');
    const first = (await current())[0];
    await page.keyboard.press('ArrowDown');
    assert.notEqual((await current())[0], first);
    assert.equal(await page.evaluate(() => document.activeElement.getAttribute('aria-current')), 'true');
    await page.keyboard.press('End');
    assert.equal((await current())[0], await page.locator('#results button').last().textContent());
    await page.locator('[data-note-id="C1"]').focus();
    await page.keyboard.press('ArrowRight');
    const moved = await focusedNote();
    assert.ok(moved && moved !== 'C1', 'ArrowRight moves focus to another note');
    assert.deepEqual(await pressed(), [moved]);
    assert.equal(await text('detail-title'), sample.notes.find(n => n.id === moved).title);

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
    await upload('#file', 'branching.json', require('node:fs').readFileSync(path.join(__dirname, 'fixtures/branching.json')));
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
    const scrollTo = async (x, y) => {
      await page.evaluate(([x, y]) => { const vp = document.getElementById('viewport'); vp.scrollLeft = x; vp.scrollTop = y; }, [x, y]);
      await page.waitForTimeout(100);
      return agreement();
    };
    const states = [await scrollTo(0, 0), await scrollTo(1e6, 1e6)];
    for (const marks of states) for (const m of marks) assert.equal(m.labelled, !m.visible, `endpoint ${m.id} marker matches layout`);
    assert.notDeepEqual(states[0].map(m => m.labelled), states[1].map(m => m.labelled), 'scrolling changes markers');
    await page.locator('#zoom').selectOption('1');
    await page.setViewportSize({width: 1440, height: 1000});

    // Render fault: prior board is restored and the failure reported.
    await upload('#file', 'sample.json', JSON.stringify(sample));
    await page.locator('[data-note-id="E2"]').click();
    await page.evaluate(() => {
      const M = window.EventStormingModel, original = M.boardSummary;
      M.boardSummary = board => { if (board.session.title === 'Faulty') throw new Error('boom'); return original(board); };
    });
    const faulty = structuredClone(sample);
    faulty.session.title = 'Faulty';
    await upload('#file', 'faulty.json', JSON.stringify(faulty));
    assert.match(await text('message'), /could not be displayed \(boom\).*previous board is (shown )?unchanged/);
    assert.equal(await text('title'), sample.session.title);
    assert.equal(await page.locator('.note').count(), 16);
    assert.ok(await page.locator('#loaded').isVisible());

    // Unrecoverable fault (no accepted board to restore) returns to the start state.
    await page.reload();
    await page.evaluate(() => { window.EventStormingModel.boardSummary = () => { throw new Error('boom'); }; });
    await page.locator('#start-sample').click();
    assert.match(await text('message'), /No board is shown/);
    assert.ok(await page.locator('#start').isVisible());
    assert.ok(await page.locator('#loaded').isHidden());
    assert.ok(await page.locator('#export').isDisabled());

    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('Browser inspection checks passed: start/open, results & chips, surface agreement, history/reveal, fit/reset, centre-preserving zoom, inspector relationships, keyboard, skip links, render-fault recovery.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
