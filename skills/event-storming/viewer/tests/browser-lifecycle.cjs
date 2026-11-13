/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-lifecycle.cjs
   Browser regressions for the load lifecycle (AC1, AC5, AC6): start/loading/empty/error
   states, admission rejection keeps the accepted board, stale reads never win,
   the renderer-failure outcome table (including export identity), and inert unsafe text. */
'use strict';
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const sample = require('../sample.js');
const fixture = name => fs.readFileSync(path.join(__dirname, 'fixtures', `${name}.json`), 'utf8');
const sampleText = JSON.stringify(sample, null, 2) + '\n';

(async () => {
  const browser = await chromium.launch({channel: 'chrome', headless: true});
  try {
    const context = await browser.newContext({acceptDownloads: true, viewport: {width: 1440, height: 1000}});
    const page = await context.newPage();
    const errors = [], network = [], dialogs = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('dialog', dialog => { dialogs.push(dialog.message()); dialog.dismiss(); });
    page.on('request', request => { if (!request.url().startsWith('file:') && !request.url().startsWith('blob:')) network.push(request.url()); });
    // Test hook: reads of files named slow-* resolve only when the test releases them.
    await page.addInitScript(() => {
      const original = File.prototype.text;
      window.releaseRead = {};
      File.prototype.text = function () {
        if (!this.name.startsWith('slow-')) return original.call(this);
        return new Promise(resolve => { window.releaseRead[this.name] = () => original.call(this).then(resolve); });
      };
    });
    await page.goto(pathToFileURL(path.resolve(__dirname, '../index.html')).href);
    const text = id => page.locator(`#${id}`).textContent();
    const set = (selector, name, data) => page.locator(selector).setInputFiles({name, mimeType: 'application/json', buffer: Buffer.from(data)});
    const upload = async (selector, name, data) => {
      await set(selector, name, data);
      await page.waitForFunction(s => document.querySelector(s).value === '', selector);
    };
    const exported = async () => {
      const [download] = await Promise.all([page.waitForEvent('download'), page.locator('#export').click()]);
      return fs.readFileSync(await download.path(), 'utf8');
    };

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
    assert.equal(await exported(), sampleText, 'export after rejections is the accepted board');

    // Loading state, and a stale read never replaces a later accepted board.
    const later = structuredClone(sample); later.session.title = 'Later board';
    await set('#file', 'slow-older.json', JSON.stringify(sample));
    await page.waitForFunction(() => window.releaseRead['slow-older.json']);
    assert.match(await text('message'), /Reading slow-older\.json/);
    assert.equal(await page.evaluate(() => document.body.getAttribute('aria-busy')), 'true');
    assert.equal(await exported(), sampleText, 'export during a pending read uses the accepted board');
    await upload('#file', 'later.json', JSON.stringify(later));
    assert.equal(await text('title'), 'Later board');
    await page.evaluate(() => window.releaseRead['slow-older.json']());
    await page.waitForTimeout(100);
    assert.equal(await text('title'), 'Later board', 'stale read ignored');
    assert.match(await text('message'), /Loaded later\.json/);
    assert.equal(await page.evaluate(() => document.body.hasAttribute('aria-busy')), false);
    // A pending read is also superseded by choosing the example.
    await set('#file', 'slow-other.json', JSON.stringify(later));
    await page.waitForFunction(() => window.releaseRead['slow-other.json']);
    await page.locator('#sample').click();
    await page.evaluate(() => window.releaseRead['slow-other.json']());
    await page.waitForTimeout(100);
    assert.equal(await text('title'), sample.session.title);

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

    // Renderer failure where restoration also fails: no accepted board, start state, export disabled, retry works.
    await page.evaluate(() => { window.EventStormingModel.boardSummary = () => { throw new Error('boom'); }; });
    await upload('#file', 'faulty.json', JSON.stringify(faulty));
    assert.match(await text('message'), /No board is shown; open a board file or explore the example/);
    assert.ok(await page.locator('#start').isVisible());
    assert.ok(await page.locator('#loaded').isHidden());
    assert.ok(await page.locator('#export').isDisabled());
    assert.equal(await page.locator('.note').count(), 0);
    await page.evaluate(() => window.restoreSummary());
    await page.locator('#start-sample').click();
    assert.ok(await page.locator('#loaded').isVisible());
    assert.equal(await page.locator('.note').count(), 16);

    // Unsafe fixture: markup stays text, no script runs.
    await upload('#file', 'unsafe.json', fixture('unsafe'));
    assert.equal(await page.locator('#board img, #details img, #results img, script:not([src])').count(), 0);
    assert.ok((await text('board')).includes('<img src=x onerror=alert(1)>'));

    assert.deepEqual(dialogs, []);
    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('Browser lifecycle checks passed: start/error/empty states, rejection keeps accepted board, loading + stale reads, pending-read export, render-fault outcome table with export identity, inert unsafe text, offline.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
