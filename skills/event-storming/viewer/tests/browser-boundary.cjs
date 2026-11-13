/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-boundary.cjs
   AC4 read-only boundary: approval-like custom fields create no approval controls or
   computed status; known session.review is shown unchanged and qualified as author text. */
'use strict';
const {launch, openViewer} = require('./browser-launch.cjs');
const assert = require('node:assert/strict');
const sample = require('../sample.js');
(async () => {
  const browser = await launch();
  try {
    const {page, upload, assertClean} = await openViewer(browser);
    const board = structuredClone(sample);
    board.approval = {status: 'approved', by: 'APPROVER-MARK'};
    board.session.approved = true;
    board.notes[0].approvalStatus = 'APPROVAL-MARK';
    await upload('#start-file', 'b.json', JSON.stringify(board));
    assert.ok(await page.locator('#loaded').isVisible());
    await page.locator(`[data-note-id="${board.notes[0].id}"]`).click();

    const body = await page.locator('body').innerText();
    assert.doesNotMatch(body, /APPROVER-MARK|APPROVAL-MARK/, 'approval-like fields are not displayed as status');
    const controls = await page.locator('button, input, select, a, [role="button"]').evaluateAll(els =>
      els.map(e => `${e.textContent} ${e.getAttribute('aria-label') || ''} ${e.id}`));
    assert.deepEqual(controls.filter(t => /approv|withdraw|sign.?off|accept/i.test(t)), [], 'no approval controls');
    assert.equal(await page.locator('.review strong').textContent(), 'Source review (from file, not a viewer approval):');
    assert.equal(await page.locator('#review').textContent(), board.session.review, 'session.review shown unchanged');
    assertClean();
    console.log('Browser boundary checks passed: no approval controls/status from approval-like fields; source review qualified and unchanged.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
