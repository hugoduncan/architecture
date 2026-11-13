/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-orientation.cjs
   Browser regressions for orientation and access (AC3): orientation cues, navigation
   history, fit/zoom/reveal, independent resets that preserve unrelated context,
   keyboard-only paths to equivalent detail, and narrow-screen reflow without loss. */
'use strict';
const {launch, openViewer} = require('./browser-launch.cjs');
const assert = require('node:assert/strict');
const sample = require('../sample.js');

(async () => {
  const browser = await launch();
  try {
    const {page, text, result, resultIds, assertClean} = await openViewer(browser);
    // Snapshot of the independent pieces of view context.
    const context = () => page.evaluate(() => {
      const vp = document.getElementById('viewport');
      return {
        selected: document.querySelector('.note[aria-pressed="true"]')?.dataset.noteId || null,
        query: document.getElementById('search').value,
        type: document.getElementById('type').value,
        zoom: document.getElementById('zoom').value,
        scroll: [Math.round(vp.scrollLeft), Math.round(vp.scrollTop)],
        back: !document.getElementById('back').disabled,
        forward: !document.getElementById('forward').disabled
      };
    });
    const activeId = () => page.evaluate(() =>
      document.activeElement.dataset?.noteId || document.activeElement.id || document.activeElement.tagName);
    const noteTitle = id => sample.notes.find(n => n.id === id).title;

    await page.locator('#start-sample').click();

    // --- Orientation cues (AC3) ---
    assert.equal(await text('title'), sample.session.title);
    assert.ok((await text('board-info')).includes(`${sample.notes.length} notes`));
    assert.match(await page.locator('.board-caption').textContent(), /Earlier → later.*not causality/);
    assert.equal(await page.locator('#legend').locator('*').count() > 0, true, 'legend present');

    // --- History survives filters and zoom; filters/zoom survive history (AC3) ---
    const [a, b, c] = ['C1', 'E1', 'E2'];
    for (const id of [a, b, c]) await page.locator(`[data-note-id="${id}"]`).click();
    await page.locator('#search').fill('payment');
    await page.locator('#zoom').selectOption('0.85');
    await page.locator('#back').click();
    let ctx = await context();
    assert.equal(ctx.selected, b);
    assert.equal(ctx.query, 'payment');
    assert.equal(ctx.zoom, '0.85');
    assert.equal(await text('detail-title'), noteTitle(b));
    await page.locator('#back').click();
    assert.equal((await context()).selected, a);
    assert.ok((await context()).forward);
    await page.locator('#forward').click();
    assert.equal((await context()).selected, b);

    // --- Independent resets (AC3) ---
    await page.locator('#viewport').evaluate(vp => vp.scrollTo(200, 50));
    const beforeFilterReset = await context();
    await page.locator('#reset-filters').click();
    ctx = await context();
    assert.equal(ctx.query, '');
    assert.deepEqual({...ctx, query: beforeFilterReset.query}, beforeFilterReset,
      'reset filters keeps selection, zoom, scroll and history');

    await page.locator('#type').selectOption('event');
    const beforeViewportReset = await context();
    await page.locator('#reset-viewport').click();
    ctx = await context();
    assert.equal(ctx.zoom, '1');
    assert.deepEqual(ctx.scroll, [0, 0]);
    assert.deepEqual({...ctx, zoom: beforeViewportReset.zoom, scroll: beforeViewportReset.scroll}, beforeViewportReset,
      'reset zoom & position keeps selection, filters and history');

    assert.ok(await page.locator('#viewport').evaluate(vp =>
      vp.scrollWidth > vp.clientWidth + 1 || vp.scrollHeight > vp.clientHeight + 1), 'board overflows before fit');
    const beforeFit = await context();
    await page.locator('#fit').click();
    ctx = await context();
    assert.ok(await page.locator('#viewport').evaluate(vp =>
      vp.scrollWidth <= vp.clientWidth + 1 && vp.scrollHeight <= vp.clientHeight + 1), 'fit makes the whole board visible');
    assert.equal(ctx.selected, beforeFit.selected);
    assert.equal(ctx.type, beforeFit.type);
    assert.equal(ctx.back, beforeFit.back);

    // Reveal changes only scroll position.
    await page.locator('#reset-viewport').click();
    await page.locator('#zoom').selectOption('1.2');
    await page.locator('#viewport').evaluate(vp => vp.scrollTo(vp.scrollWidth, vp.scrollHeight));
    const selectedInViewport = () => page.evaluate(() => {
      const vp = document.getElementById('viewport').getBoundingClientRect();
      const n = document.querySelector('.note[aria-pressed="true"]').getBoundingClientRect();
      return n.left >= vp.left - 1 && n.right <= vp.right + 1 && n.top >= vp.top - 1 && n.bottom <= vp.bottom + 1;
    });
    assert.equal(await selectedInViewport(), false, 'selected note is outside the viewport before reveal');
    const beforeReveal = await context();
    await page.locator('#reveal').click();
    ctx = await context();
    assert.deepEqual({...ctx, scroll: beforeReveal.scroll}, beforeReveal, 'reveal changes only scroll');
    assert.equal(await activeId(), beforeReveal.selected);
    assert.ok(await selectedInViewport(), 'reveal scrolls the selected note into the viewport');

    // Reset all clears every piece of context.
    await page.locator('#reset').click();
    assert.deepEqual(await context(), {selected: null, query: '', type: '', zoom: '1', scroll: [0, 0], back: false, forward: false});

    // --- Keyboard-only path to equivalent detail (AC3) ---
    // Tab from the board viewport reaches a board note without a pointer.
    await page.locator('#viewport').focus();
    await page.keyboard.press('Tab');
    const firstNote = await activeId();
    assert.ok(sample.notes.some(n => n.id === firstNote), `Tab from viewport lands on a note (${firstNote})`);
    await page.keyboard.press('Enter');
    assert.equal((await context()).selected, firstNote);
    assert.equal(await text('detail-title'), noteTitle(firstNote));
    await page.keyboard.press('ArrowRight');
    const second = await activeId();
    await page.keyboard.press(' ');
    assert.equal((await context()).selected, second);
    // Inspector relationship buttons are keyboard reachable and navigate.
    await page.locator('.skip-links a', {hasText: 'Details'}).focus();
    await page.keyboard.press('Enter');
    assert.equal(await activeId(), 'details');
    let target = null;
    for (let i = 0; i < 20 && !target; i++) {
      await page.keyboard.press('Tab');
      target = await page.evaluate(() => {
        const el = document.activeElement;
        return el.closest('#details li') ? el.textContent.split(' · ')[0] : null;
      });
    }
    assert.ok(target, 'Tab reaches an inspector relationship');
    await page.keyboard.press('Enter');
    assert.equal((await context()).selected, target);
    assert.equal(await activeId(), target, 'navigating a relationship focuses the endpoint note');
    // History buttons are operable from the keyboard.
    await page.locator('#back').focus();
    await page.keyboard.press('Enter');
    assert.equal((await context()).selected, second);
    await page.locator('#forward').focus();
    await page.keyboard.press('Enter');
    assert.equal((await context()).selected, target);
    await page.locator('#reset').click();

    // --- Narrow-screen reflow keeps equivalent detail (AC3) ---
    await page.setViewportSize({width: 390, height: 844});
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth),
      'no page-level horizontal overflow');
    for (const id of ['viewport', 'results', 'details', 'search', 'back', 'fit', 'export']) {
      assert.ok(await page.locator(`#${id}`).isVisible(), `${id} visible at narrow width`);
    }
    const listed = (await resultIds()).sort();
    assert.deepEqual(listed, sample.notes.map(n => n.id).sort(), 'results list keeps every note');
    const rich = sample.notes.reduce((best, n) =>
      sample.links.filter(l => l.from === n.id || l.to === n.id).length >
      sample.links.filter(l => l.from === best.id || l.to === best.id).length ? n : best);
    await result(rich.id).click();
    assert.equal(await text('detail-title'), rich.title);
    const incident = sample.links.filter(l => l.from === rich.id || l.to === rich.id).map(l => l.id).sort();
    const shown = await page.locator('#details li > span').evaluateAll(ss => ss.map(s => s.textContent.split(' · ')[0]).sort());
    assert.deepEqual(shown, incident, 'all explicit relationships listed at narrow width');
    const clipped = await page.evaluate(() => [...document.querySelectorAll('#details dd, #details li, #details h2')]
      .filter(el => el.scrollWidth > el.clientWidth + 1 || el.getBoundingClientRect().right > window.innerWidth + 1).length);
    assert.equal(clipped, 0, 'inspector content is not clipped');
    // Keyboard stepping still works at narrow width.
    await page.locator('#results button[aria-current="true"]').focus();
    await page.keyboard.press('Home');
    const order = await resultIds();
    assert.equal((await context()).selected, order[0]);
    await page.keyboard.press('ArrowDown');
    assert.equal((await context()).selected, order[1]);
    assert.equal(await page.evaluate(() => document.activeElement.getAttribute('aria-current')), 'true', 'focus follows selection');
    await page.keyboard.press('End');
    assert.equal((await context()).selected, order.at(-1));

    assertClean();
    console.log('Browser orientation checks passed: orientation cues, history across filters/zoom, independent resets, fit/reveal, keyboard-only detail and relationships, narrow-screen reflow.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
