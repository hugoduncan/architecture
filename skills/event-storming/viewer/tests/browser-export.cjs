/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-export.cjs
   Browser regressions for export and state lifecycle (AC5): export is the complete unchanged
   parsed version-1 board (custom fields, filtered-out notes) regardless of filters/selection;
   it uses the accepted board at command time (pending read, failed candidate); notices say
   saving is not verified and board/view state does not survive reload. */
'use strict';
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const sample = require('../sample.js');
const fixture = name => fs.readFileSync(path.join(__dirname, 'fixtures', `${name}.json`), 'utf8');

// Custom fields at every level, including approval-like ones, must survive export unchanged.
const custom = structuredClone(sample);
custom.custom = {top: [1, {deep: 'x'}], approval: {status: 'approved'}};
custom.session.extra = 'session-level';
custom.notes[0].approvalStatus = 'rejected';
custom.notes[1].meta = {nested: [true, null, 2.5]};
custom.links[0].weight = 3;
const customText = JSON.stringify(custom);

(async () => {
  const browser = await chromium.launch({channel: 'chrome', headless: true});
  try {
    const context = await browser.newContext({acceptDownloads: true, viewport: {width: 1440, height: 1000}});
    const page = await context.newPage();
    const errors = [], network = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', request => { if (!/^(file|blob):/.test(request.url())) network.push(request.url()); });
    await page.addInitScript(() => {
      const original = File.prototype.text;
      window.releaseRead = {};
      File.prototype.text = function () {
        if (!this.name.startsWith('slow-')) return original.call(this);
        return new Promise(resolve => { window.releaseRead[this.name] = () => original.call(this).then(resolve); });
      };
    });
    const url = pathToFileURL(path.resolve(__dirname, '../index.html')).href;
    await page.goto(url);
    const text = id => page.locator(`#${id}`).textContent();
    const set = (selector, name, data) => page.locator(selector).setInputFiles({name, mimeType: 'application/json', buffer: Buffer.from(data)});
    const upload = async (selector, name, data) => {
      await set(selector, name, data);
      await page.waitForFunction(s => document.querySelector(s).value === '', selector);
    };
    const exported = async () => {
      const [download] = await Promise.all([page.waitForEvent('download'), page.locator('#export').click()]);
      assert.equal(download.suggestedFilename(), 'event-storming-board.json');
      return JSON.parse(fs.readFileSync(await download.path(), 'utf8'));
    };

    // Complete unchanged parsed board, independent of filters and selection.
    await upload('#start-file', 'custom.json', customText);
    assert.deepEqual(await exported(), custom, 'plain export');
    assert.match(await text('message'), /saving is not verified/);
    assert.match(await text('message'), /all notes, not just filter matches/);
    assert.match(await text('message'), /not kept after reload/);
    await page.locator('#search').fill(sample.notes[2].title);
    await page.locator('.note:not(.dimmed)').first().click();
    assert.ok(await page.locator('.note.dimmed').count() > 0, 'some notes filtered out');
    assert.deepEqual(await exported(), custom, 'export ignores search and selection');
    await page.locator('#reset-filters').click();

    // Dense board with filters: still complete.
    await upload('#file', 'dense.json', fixture('dense'));
    await page.locator('#search').fill('zzz-no-match');
    assert.deepEqual(await exported(), JSON.parse(fixture('dense')), 'dense export with nothing matching');
    await page.locator('#reset-filters').click();

    // Pending read: export is the accepted board at command time.
    await upload('#file', 'custom.json', customText);
    await set('#file', 'slow-dense.json', fixture('dense'));
    await page.waitForFunction(() => window.releaseRead['slow-dense.json']);
    assert.deepEqual(await exported(), custom, 'export while read pending');
    await page.evaluate(() => window.releaseRead['slow-dense.json']());
    await page.waitForFunction(() => document.querySelector('#file').value === '');
    assert.deepEqual(await exported(), JSON.parse(fixture('dense')), 'export after read completes is the new board');

    // Failed replacement candidate never exported.
    await upload('#file', 'bad.json', fixture('malformed-dangling-link'));
    assert.match(await text('message'), /previous board is unchanged/);
    assert.deepEqual(await exported(), JSON.parse(fixture('dense')), 'export after rejected candidate');

    // Persistent notice and reload: nothing survives.
    assert.match(await page.locator('.footnote').textContent(), /lost on reload/);
    assert.match(await page.locator('.footnote').textContent(), /download not verified/);
    await page.reload();
    assert.ok(await page.locator('#start').isVisible(), 'reload returns to start state');
    assert.ok(await page.locator('#export').isDisabled(), 'no board after reload');
    assert.equal(await page.locator('#search').inputValue(), '', 'filters not restored');
    assert.deepEqual(await page.evaluate(() => [localStorage.length, sessionStorage.length]), [0, 0], 'no web storage used');

    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('Browser export checks passed: complete unchanged export with custom fields and filtered-out notes, pending-read and rejected-candidate export identity, not-verified-saving and reload notices, no persistence.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
