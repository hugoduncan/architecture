/* Optional: PLAYWRIGHT_MODULE=/absolute/path/to/playwright node tests/browser-synchronized.cjs
   Browser regressions for synchronized inspection (AC2, AC4): board/list/inspector/count
   agreement across representative filter combinations, full-text and relationship reachability on
   long-text/repeated/dense fixtures. Filter-independent export is covered by browser-export.cjs. */
'use strict';
const {launch, openViewer, fixture} = require('./browser-launch.cjs');
const assert = require('node:assert/strict');
const sample = require('../sample.js');
// The two numbers #count reports (matching, total); its wording is not fixed.
const countNumbers = text => (text.match(/\d+/g) || []).map(Number);

(async () => {
  const browser = await launch();
  try {
    const {page, text, upload: uploadTo, result, assertClean} = await openViewer(browser);
    const upload = (name, data) => uploadTo('#file', name, data);
    // One snapshot of every surface that reports matches or selection.
    const surfaces = () => page.evaluate(() => {
      const board = [...document.querySelectorAll('.note')];
      const resultId = b => b.textContent.split(' · ')[0];
      return {
        total: board.length,
        boardMatching: board.filter(n => !n.classList.contains('dimmed')).map(n => n.dataset.noteId).sort(),
        boardMatchingTypes: [...new Set(board.filter(n => !n.classList.contains('dimmed')).map(n => n.dataset.type))],
        boardMatchingStatuses: [...new Set(board.filter(n => !n.classList.contains('dimmed'))
          .map(n => n.querySelector('.status').textContent))],
        listMatching: [...document.querySelectorAll('#results button')].map(resultId).sort(),
        count: document.getElementById('count').textContent,
        boardSelected: board.filter(n => n.getAttribute('aria-pressed') === 'true').map(n => n.dataset.noteId),
        listSelected: [...document.querySelectorAll('#results button[aria-current="true"]')].map(resultId),
        inspector: document.getElementById('detail-title').textContent
      };
    });

    // --- Agreement across filter combinations on the sample board (AC2) ---
    // Search semantics are tested in model.test.cjs; here the surfaces must agree with each
    // other and with selection. Anchored cases keep agreement from passing vacuously.
    await upload('sample.json', JSON.stringify(sample));
    const allIds = sample.notes.map(n => n.id).sort();
    const types = [...new Set(sample.notes.map(n => n.type))];
    const statuses = [...new Set(sample.notes.map(n => n.status))];
    const cases = [
      {q: '', anchor: allIds},
      {q: 'provider terms', anchor: ['H2']},
      {q: 'zzz-no-match', anchor: []},
      {q: 'payment'},
      ...types.map(type => ({q: '', type})),
      ...statuses.map(status => ({q: '', status})),
      {q: 'payment', type: 'event', status: statuses[0]}
    ];
    await page.locator('[data-note-id="E2"]').click();
    for (const {q, type = '', status = '', anchor} of cases) {
      await page.locator('#search').fill(q);
      await page.locator('#type').selectOption(type);
      await page.locator('#status').selectOption(status);
      const s = await surfaces();
      const label = JSON.stringify({q, type, status});
      assert.equal(s.total, sample.notes.length, `filters never remove notes ${label}`);
      if (anchor) assert.deepEqual(s.listMatching, anchor, `known matches ${label}`);
      // Every type/status option comes from the sample's notes, so a filter-only case must match some.
      if ((type || status) && !q) assert.ok(s.boardMatching.length > 0, `non-empty matches ${label}`);
      if (type) assert.ok(s.boardMatchingTypes.every(t => t === type), `type filter ${label}`);
      if (status) assert.ok(s.boardMatchingStatuses.every(t => t === status), `status filter ${label}`);
      assert.deepEqual(s.boardMatching, s.listMatching, `board and list agree ${label}`);
      assert.deepEqual(countNumbers(s.count), [s.listMatching.length, sample.notes.length], `count ${label}`);
      assert.deepEqual(s.boardSelected, ['E2'], `selection survives filters ${label}`);
      const inList = s.listMatching.includes('E2');
      assert.deepEqual(s.listSelected, inList ? ['E2'] : [], `list selection ${label}`);
      assert.equal(s.inspector, 'Payment requested', `inspector ${label}`);
      assert.equal(await page.locator('#details', {hasText: 'outside the current filters'}).count(),
        inList ? 0 : 1, `outside-filter notice ${label}`);
    }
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
      assert.equal(await result(note.id).count(), 1, `list entry for ${note.id}`);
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
    const target = dense.notes[150];
    await result(target.id).click();
    await page.locator('#search').fill(target.id);
    const s = await surfaces();
    assert.equal(s.total, dense.notes.length);
    assert.deepEqual(s.boardMatching, s.listMatching);
    assert.deepEqual(countNumbers(s.count), [s.listMatching.length, dense.notes.length]);
    const incident = dense.links.filter(l => l.from === target.id || l.to === target.id);
    assert.equal(await page.locator('#details li').count(), incident.length);
    const hidden = incident.map(l => l.from === target.id ? l.to : l.from).find(id => !s.listMatching.includes(id));
    assert.ok(hidden, 'dense fixture yields a filtered-out endpoint');
    await page.locator('#details li button', {hasText: `${hidden} ·`}).first().click();
    assert.equal(await text('detail-title'), dense.notes.find(n => n.id === hidden).title, 'hidden endpoint reachable');

    assertClean();
    console.log('Browser synchronized-inspection checks passed: surface/count agreement across anchored filter combinations, long-text/repeated/dense reachability.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
