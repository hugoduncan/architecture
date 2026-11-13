/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-lifecycle.cjs
   Browser regressions for the load lifecycle (AC1, AC5, AC6): start/loading/empty/error
   states, admission rejection keeps the accepted board, stale reads never win,
   the renderer-failure outcome table (including its export identity), and inert unsafe text.
   Pending-read and rejected-candidate export identity: browser-export.cjs. */
'use strict';
const {launch, openViewer, fixture} = require('./browser-launch.cjs');
const assert = require('node:assert/strict');
const sample = require('../sample.js');
const sampleText = JSON.stringify(sample, null, 2) + '\n';

(async () => {
  const browser = await launch();
  try {
    const {page, text, set, upload, exported, pendingRead, releaseRead, assertClean} = await openViewer(browser);

    // Startup identity (tab title and summary fields), captured before any load.
    const summaryIds = ['title', 'review', 'question', 'scope', 'participants', 'session-tags', 'board-info'];
    const startupTitle = await page.title();
    const startupSummary = {};
    for (const id of summaryIds) startupSummary[id] = await text(id);

    // Start state: no board, export disabled, both entry paths offered.
    assert.ok(await page.locator('#start').isVisible());
    assert.ok(await page.locator('#loaded').isHidden());
    assert.ok(await page.locator('#export').isDisabled());

    // Malformed file from the start state: error reported, still no board.
    await upload('#start-file', 'bad.json', fixture('malformed-type'));
    assert.match(await text('message'), /Could not load board: .*type/);
    assert.ok(await page.locator('#start').isVisible());
    assert.ok(await page.locator('#export').isDisabled());

    // Empty board is a distinct loaded state.
    await upload('#start-file', 'empty.json', fixture('empty'));
    assert.ok(await page.locator('#loaded').isVisible());
    assert.match(await text('results'), /This board has no notes/);
    assert.equal(await page.locator('.note').count(), 0);

    // Accepted board survives every malformed candidate (structure, references, self-link, ids, version, non-JSON).
    await upload('#file', 'sample.json', sampleText);
    const malformed = ['malformed-type', 'malformed-version', 'malformed-dangling-link', 'malformed-duplicate-id', 'malformed-self-link'];
    for (const name of malformed) {
      await upload('#file', `${name}.json`, fixture(name));
      assert.match(await text('message'), /Could not load board: .*previous board is unchanged/, name);
      assert.equal(await text('title'), sample.session.title, name);
      assert.equal(await page.locator('.note').count(), 16, name);
    }
    await upload('#file', 'garbage.json', '{not json');
    assert.match(await text('message'), /Could not load board/);

    // Loading state, and a stale read never replaces a later accepted board.
    const later = structuredClone(sample); later.session.title = 'Later board';
    await set('#file', 'slow-older.json', JSON.stringify(sample));
    await pendingRead('slow-older.json');
    assert.match(await text('message'), /Reading slow-older\.json/);
    assert.equal(await page.evaluate(() => document.body.getAttribute('aria-busy')), 'true');
    await upload('#file', 'later.json', JSON.stringify(later));
    assert.equal(await text('title'), 'Later board');
    await releaseRead('slow-older.json');
    assert.equal(await text('title'), 'Later board', 'stale read ignored');
    assert.match(await text('message'), /Loaded later\.json/);
    assert.equal(await page.evaluate(() => document.body.hasAttribute('aria-busy')), false);
    // A pending read is also superseded by choosing the example.
    await set('#file', 'slow-other.json', JSON.stringify(later));
    await pendingRead('slow-other.json');
    await page.locator('#sample').click();
    await releaseRead('slow-other.json');
    assert.equal(await text('title'), sample.session.title);
    assert.equal(await page.locator('#file').inputValue(), '', 'superseded read clears its file input');

    // Renderer failure, previous board restored: board/list/inspector/counts/export refer to it.
    await upload('#file', 'sample.json', sampleText);
    await page.evaluate(() => {
      const M = window.EventStormingModel, original = M.boardSummary;
      window.restoreSummary = () => { M.boardSummary = original; };
      M.boardSummary = board => { if (board.session.title === 'Faulty') throw new Error('boom'); return original(board); };
    });
    const faulty = structuredClone(sample); faulty.session.title = 'Faulty'; faulty.notes = faulty.notes.slice(0, 3);
    faulty.links = faulty.links.filter(l => [l.from, l.to].every(id => faulty.notes.some(n => n.id === id)));
    await upload('#file', 'faulty.json', JSON.stringify(faulty));
    assert.match(await text('message'), /could not be displayed \(boom\).*previous board is shown unchanged/);
    assert.equal(await text('title'), sample.session.title);
    assert.equal(await page.locator('.note').count(), 16);
    assert.equal(await page.locator('#results button').count(), 16);
    assert.match(await text('board-info'), /^16 notes/);
    await page.locator('[data-note-id="E2"]').click();
    assert.equal(await text('detail-title'), 'Payment requested');
    assert.equal(await exported(), sampleText, 'export after restore is the previous board, not the failed candidate');

    // Example replacement, previous board restored: a non-sample board stays accepted when the example fails to render.
    const otherText = JSON.stringify(later, null, 2) + '\n';
    await upload('#file', 'later.json', otherText);
    await page.evaluate(title => {
      const M = window.EventStormingModel, original = M.boardSummary;
      M.boardSummary = board => { if (board.session.title === title) throw new Error('boom'); return original(board); };
    }, sample.session.title);
    await page.locator('#sample').click();
    assert.match(await text('message'), /could not be displayed \(boom\).*previous board is shown unchanged/);
    assert.equal(await text('title'), 'Later board');
    const restoredTitle = await page.title();
    assert.ok(restoredTitle.includes('Later board'), 'tab title names the restored board');
    assert.notEqual(restoredTitle, startupTitle, 'tab title is not the startup title');
    assert.equal(await page.locator('.note').count(), 16);
    assert.equal(await page.locator('#results button').count(), 16);
    assert.match(await text('board-info'), /^16 notes/);
    assert.equal(await exported(), otherText, 'export after example restore is the previous board');

    // Renderer failure where restoration also fails: no accepted board, start state, export disabled, retry works.
    await page.locator('[data-note-id="E3"]').click();
    await page.locator('#search').fill('payment');
    assert.match(await text('count'), /notes match/);
    assert.ok(await page.locator('#back').isEnabled());
    assert.ok(await page.locator('#reveal').isEnabled());
    await page.evaluate(() => { window.EventStormingModel.boardSummary = () => { throw new Error('boom'); }; });
    await upload('#file', 'faulty.json', JSON.stringify(faulty));
    assert.match(await text('message'), /No board is shown; open a board file or explore the example/);
    assert.ok(await page.locator('#start').isVisible());
    assert.ok(await page.locator('#loaded').isHidden());
    assert.ok(await page.locator('#export').isDisabled());
    assert.equal(await page.locator('.note').count(), 0);
    assert.equal(await page.title(), startupTitle, 'no accepted board restores the startup tab title');
    for (const id of summaryIds)
      assert.equal(await text(id), startupSummary[id], `#${id} restored to startup text when no board is accepted`);
    assert.equal(await text('count'), '', 'no counts when no board is accepted');
    assert.equal(await page.locator('#search').inputValue(), '', 'filter controls reset');
    for (const id of ['back', 'forward', 'reveal'])
      assert.ok(await page.locator(`#${id}`).isDisabled(), `#${id} disabled when no board is accepted`);
    assert.equal(await page.locator('#filter-chips button, #results li').count(), 0);
    // Example replacement with no previous board: still no accepted board, start state, export disabled.
    await page.locator('#start-sample').click();
    assert.match(await text('message'), /could not be displayed \(boom\).*No board is shown/);
    assert.ok(await page.locator('#start').isVisible());
    assert.ok(await page.locator('#loaded').isHidden());
    assert.ok(await page.locator('#export').isDisabled());
    await page.evaluate(() => window.restoreSummary());
    await page.locator('#start-sample').click();
    assert.ok(await page.locator('#loaded').isVisible());
    assert.equal(await page.locator('.note').count(), 16);

    // Unsafe fixture: markup stays text, no script runs.
    await upload('#file', 'unsafe.json', fixture('unsafe'));
    assert.equal(await page.locator('#board img, #details img, #results img, script:not([src])').count(), 0);
    assert.ok((await text('board')).includes('<img src=x onerror=alert(1)>'));

    assertClean();
    console.log('Browser lifecycle checks passed: start/error/empty states, rejection keeps accepted board, loading + stale reads, render-fault outcome table (file and example replacement) with export identity, inert unsafe text, offline.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
