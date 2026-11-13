/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-smoke.cjs */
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
    assert.equal(await page.locator('.note').count(), 16);
    await page.locator('[data-note-id="E2"]').click();
    assert.equal(await page.locator('#detail-title').textContent(), 'Payment requested');
    assert.equal(await page.locator('#links > path').count(), 4);
    assert.match(await page.locator('#details').textContent(), /Provider declines payment/);
    await page.locator('#search').fill('provider terms');
    assert.equal(await page.locator('.note:not(.dimmed)').count(), 1);
    assert.match(await page.locator('#count').textContent(), /^1 \/ 16/);
    await page.locator('#type').selectOption('event');
    assert.equal(await page.locator('.note:not(.dimmed)').count(), 0);
    await page.locator('#reset').click();
    assert.equal(await page.locator('.note.dimmed').count(), 0);
    await page.locator('#all-links').check();
    assert.equal(await page.locator('#links > path').count(), 16);
    await page.locator('#zoom').selectOption('0.7');
    assert.match(await page.locator('#board').getAttribute('style'), /scale\(0.7\)/);
    await page.locator('[data-note-id="H3"]').focus();
    await page.keyboard.press('Enter');
    assert.equal(await page.locator('#detail-title').textContent(), 'Can the customer retry?');
    await page.getByRole('button', {name: 'E4 · Payment declined', exact: true}).click();
    assert.equal(await page.locator('#detail-title').textContent(), 'Payment declined');
    assert.equal(await page.locator('[data-note-id="E4"]').getAttribute('aria-pressed'), 'true');

    const upload = async (name, data) => {
      await page.locator('#file').setInputFiles({name, mimeType: 'application/json', buffer: Buffer.from(data)});
      await page.waitForFunction(() => document.getElementById('file').value === '');
    };
    await upload('invalid.json', '{broken');
    assert.match(await page.locator('#message').textContent(), /previous board is unchanged/);
    assert.equal(await page.locator('.note').count(), 16);
    const broken = structuredClone(sample);
    broken.links[0].to = 'missing';
    await upload('dangling.json', JSON.stringify(broken));
    assert.match(await page.locator('#message').textContent(), /unknown note/);
    await upload('oversized.json', ' '.repeat(2 * 1024 * 1024 + 1));
    assert.match(await page.locator('#message').textContent(), /2 MiB/);

    const custom = structuredClone(sample);
    custom.session.title = 'Imported board';
    custom.notes[0].title = '<img src=x onerror="window.injected=true">';
    custom.notes[0].type = 'aggregate';
    await upload('custom.json', JSON.stringify(custom));
    assert.equal(await page.locator('#title').textContent(), 'Imported board');
    assert.equal(await page.locator('.note img').count(), 0);
    assert.equal(await page.evaluate(() => window.injected), undefined);
    await page.locator('[data-note-id="A1"]').click();
    assert.equal(await page.locator('#detail-title').textContent(), custom.notes[0].title);
    const downloadPromise = page.waitForEvent('download');
    await page.locator('#export').click();
    const download = await downloadPromise;
    const stream = await download.createReadStream();
    const chunks = [];
    for await (const chunk of stream) chunks.push(chunk);
    assert.deepEqual(JSON.parse(Buffer.concat(chunks).toString()), custom);

    custom.notes = []; custom.links = [];
    await upload('empty.json', JSON.stringify(custom));
    assert.equal(await page.locator('.note').count(), 0);
    assert.equal(await page.locator('#count').textContent(), '0 / 0 notes match');
    await page.locator('#sample').click();
    await page.setViewportSize({width: 390, height: 844});
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), true);
    await page.locator('[data-note-id="C1"]').click();
    assert.equal(await page.locator('#detail-title').textContent(), 'Submit order');
    await page.setViewportSize({width: 1440, height: 1000});
    await page.locator('#reset').click();
    if (process.env.SCREENSHOT_PATH) await page.screenshot({path: process.env.SCREENSHOT_PATH, fullPage: true});
    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('Browser smoke checks passed: file://, selection, links, keyboard, filters, zoom, import errors, safe text, export round trip, empty board, mobile width, no network or console errors.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
