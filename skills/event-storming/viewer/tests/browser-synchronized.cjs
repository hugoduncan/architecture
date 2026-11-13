/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-synchronized.cjs
   Browser regressions for synchronized inspection (AC2, AC4): board/list/inspector/count
   agreement across every filter combination, full-text and relationship reachability on
   long-text/repeated/dense fixtures, and filters that never change board content. */
'use strict';
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const sample = require('../sample.js');
const fixture = name => fs.readFileSync(path.join(__dirname, 'fixtures', `${name}.json`), 'utf8');

(async () => {
  const browser = await chromium.launch({channel: 'chrome', headless: true});
  try {
    const context = await browser.newContext({acceptDownloads: true, viewport: {width: 1440, height: 1000}});
    const page = await context.newPage();
    const errors = [], network = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', request => { if (!/^(file|blob):/.test(request.url())) network.push(request.url()); });
    await page.goto(pathToFileURL(path.resolve(__dirname, '../index.html')).href);
    const text = id => page.locator(`#${id}`).textContent();
    const upload = async (name, data) => {
      await page.locator('#file').setInputFiles({name, mimeType: 'application/json', buffer: Buffer.from(data)});
      await page.waitForFunction(() => document.querySelector('#file').value === '');
    };
    const exported = async () => {
      const [download] = await Promise.all([page.waitForEvent('download'), page.locator('#export').click()]);
      return JSON.parse(fs.readFileSync(await download.path(), 'utf8'));
    };
    // One snapshot of every surface that reports matches or selection.
    const surfaces = () => page.evaluate(() => {
      const board = [...document.querySelectorAll('.note')];
      return {
        total: board.length,
        boardMatching: board.filter(n => !n.classList.contains('dimmed')).map(n => n.dataset.noteId).sort(),
        listMatching: [...document.querySelectorAll('#results button')].map(b => b.dataset.resultId).sort(),
        count: document.getElementById('count').textContent,
        boardSelected: board.filter(n => n.getAttribute('aria-pressed') === 'true').map(n => n.dataset.noteId),
        listSelected: [...document.querySelectorAll('#results button[aria-current="true"]')].map(b => b.dataset.resultId),
        inspector: document.getElementById('detail-title').textContent
      };
    });
    const expectedMatches = (board, q, type, status) => board.notes.filter(n =>
      oracleMatches(n, q, type, status)).map(n => n.id).sort();
    // Mirror of the documented search semantics, used only as an oracle for counts.
    const typeLabels = {};
    function oracleMatches(n, q, type, status) {
      return (!type || n.type === type) && (!status || n.status === status) &&
        [n.id, n.title, n.description, n.owner, n.evidence, n.status, typeLabels[n.type]]
          .join(' ').toLowerCase().includes(q.toLowerCase());
    }
    Object.assign(typeLabels, await page.evaluate(() => window.EventStormingModel.types));

    // --- Agreement across filter combinations on the sample board (AC2) ---
    await upload('sample.json', JSON.stringify(sample));
    assert.ok(await page.locator('#results button').first().getAttribute('data-result-id'), 'results carry note ids');
    const types = ['', ...new Set(sample.notes.map(n => n.type))];
    const statuses = ['', ...new Set(sample.notes.map(n => n.status))];
    const before = await exported();
    await page.locator('[data-note-id="E2"]').click();
    for (const q of ['', 'payment', 'zzz-no-match']) for (const type of types) for (const status of statuses) {
      await page.locator('#search').fill(q);
      await page.locator('#type').selectOption(type);
      await page.locator('#status').selectOption(status);
      const s = await surfaces();
      const expected = expectedMatches(sample, q, type, status);
      const label = JSON.stringify({q, type, status});
      assert.equal(s.total, sample.notes.length, `filters never remove notes ${label}`);
      assert.deepEqual(s.boardMatching, expected, `board matches ${label}`);
      assert.deepEqual(s.listMatching, expected, `list matches ${label}`);
      assert.equal(s.count, `${expected.length} / ${sample.notes.length} notes match`, `count ${label}`);
      assert.deepEqual(s.boardSelected, ['E2'], `selection survives filters ${label}`);
      assert.deepEqual(s.listSelected, expected.includes('E2') ? ['E2'] : [], `list selection ${label}`);
      assert.equal(s.inspector, 'Payment requested', `inspector ${label}`);
      assert.equal(await page.locator('#details', {hasText: 'outside the current filters'}).count(),
        expected.includes('E2') ? 0 : 1, `outside-filter notice ${label}`);
    }
    // Filters/search are presentation only: exported content is unchanged (AC2, AC4).
    assert.deepEqual(await exported(), before, 'filtered export equals unfiltered accepted board');
    await page.locator('#reset-filters').click();

    // --- Long text: full content reachable in inspector and list (AC2) ---
    const longBoard = JSON.parse(fixture('long-text'));
    await upload('long-text.json', JSON.stringify(longBoard));
    assert.equal(await text('title'), longBoard.session.title);
    for (const note of longBoard.notes) {
      await page.locator(`[data-note-id="${note.id}"]`).click();
      assert.equal(await text('detail-title'), note.title, `full title for ${note.id}`);
      const details = await text('details');
      for (const value of [note.description, note.owner, note.evidence].filter(Boolean))
        assert.ok(details.includes(value), `full field text reachable for ${note.id}`);
      assert.ok((await page.locator(`#results button[data-result-id="${note.id}"]`).textContent()).includes(note.title.slice(0, 200)));
    }
    for (const link of longBoard.links) {
      await page.locator(`[data-note-id="${link.from}"]`).click();
      const details = await text('details');
      assert.ok(details.includes(link.label), 'full link label reachable');
      if (link.condition) assert.ok(details.includes(link.condition), 'full condition reachable');
    }

    // --- Repeated occurrences stay distinct; every explicit link reachable from both ends ---
    const repeated = JSON.parse(fixture('repeated'));
    await upload('repeated.json', JSON.stringify(repeated));
    assert.equal(await page.locator('#results button').count(), repeated.notes.length);
    for (const link of repeated.links) for (const [end, other] of [[link.from, link.to], [link.to, link.from]]) {
      await page.locator(`[data-note-id="${end}"]`).click();
      assert.equal(await page.locator('#details li', {hasText: link.id}).locator('button', {hasText: `${other} ·`}).count(), 1,
        `${link.id} reachable from ${end}`);
    }
    // Links shown are only explicit ones: one inspector entry per incident link, none inferred.
    for (const note of repeated.notes) {
      await page.locator(`[data-note-id="${note.id}"]`).click();
      const incident = repeated.links.filter(l => l.from === note.id || l.to === note.id).length;
      assert.equal(await page.locator('#details li').count(), incident, `no inferred relationships for ${note.id}`);
    }

    // --- Dense board: hidden (filtered-out) endpoints remain reachable via the inspector ---
    const dense = JSON.parse(fixture('dense'));
    await upload('dense.json', JSON.stringify(dense));
    const denseBefore = await exported();
    const target = dense.notes[150];
    await page.locator(`#results button[data-result-id="${target.id}"]`).click();
    await page.locator('#search').fill(target.id);
    const s = await surfaces();
    assert.equal(s.total, dense.notes.length);
    assert.deepEqual(s.boardMatching, s.listMatching);
    assert.equal(s.count, `${s.listMatching.length} / ${dense.notes.length} notes match`);
    const incident = dense.links.filter(l => l.from === target.id || l.to === target.id);
    assert.equal(await page.locator('#details li').count(), incident.length);
    const hidden = incident.map(l => l.from === target.id ? l.to : l.from).find(id => !s.listMatching.includes(id));
    assert.ok(hidden, 'dense fixture yields a filtered-out endpoint');
    await page.locator('#details li button', {hasText: `${hidden} ·`}).first().click();
    assert.equal(await text('detail-title'), dense.notes.find(n => n.id === hidden).title, 'hidden endpoint reachable');
    assert.deepEqual(await exported(), denseBefore, 'dense export unchanged by filters/navigation');

    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('Browser synchronized-inspection checks passed: surface/count agreement across filter combinations, long-text/repeated/dense reachability, presentation-only filters.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
