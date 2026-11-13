/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-boundary.cjs
   AC4 read-only boundary: approval-like custom fields create no approval controls or
   computed status; known session.review is shown unchanged and qualified as author text. */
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
    const board = structuredClone(sample);
    board.approval = {status: 'approved', by: 'APPROVER-MARK'};
    board.session.approved = true;
    board.notes[0].approvalStatus = 'APPROVAL-MARK';
    await page.locator('#start-file').setInputFiles({name: 'b.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(board))});
    await page.waitForFunction(() => !document.querySelector('#loaded').hidden);
    await page.locator(`[data-note-id="${board.notes[0].id}"]`).click();

    const body = await page.locator('body').innerText();
    assert.doesNotMatch(body, /APPROVER-MARK|APPROVAL-MARK/, 'approval-like fields are not displayed as status');
    const controls = await page.locator('button, input, select, a, [role="button"]').evaluateAll(els =>
      els.map(e => `${e.textContent} ${e.getAttribute('aria-label') || ''} ${e.id}`));
    assert.deepEqual(controls.filter(t => /approv|withdraw|sign.?off|accept/i.test(t)), [], 'no approval controls');
    assert.equal(await page.locator('.review strong').textContent(), 'Source review (from file, not a viewer approval):');
    assert.equal(await page.locator('#review').textContent(), board.session.review, 'session.review shown unchanged');
    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('Browser boundary checks passed: no approval controls/status from approval-like fields; source review qualified and unchanged.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
