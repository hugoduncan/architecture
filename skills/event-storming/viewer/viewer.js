/* global EventStormingModel, EventStormingSample */
(function () {
  'use strict';
  const M = EventStormingModel;
  const $ = id => document.getElementById(id);
  const make = (tag, text, className) => {
    const el = document.createElement(tag);
    if (text !== undefined) el.textContent = text;
    if (className) el.className = className;
    return el;
  };
  let model, index, view = M.initialView(), positions = new Map(), buttons = new Map();
  let width = 0, height = 0, loadGeneration = 0;
  const colWidth = 258, laneWidth = 160, noteWidth = 204, noteHeight = 126;
  const message = (text, error = false) => {
    $('message').textContent = text;
    $('message').classList.toggle('error', error);
  };
  const noteById = id => index.notes.get(id);

  Object.entries(M.types).forEach(([type, label]) => {
    const option = make('option', label);
    option.value = type;
    $('type').append(option);
    const item = make('span');
    const swatch = make('i', undefined, 'swatch');
    swatch.dataset.type = type;
    item.append(swatch, document.createTextNode(label));
    $('legend').append(item);
  });

  M.statuses.forEach(status => {
    const option = make('option', status);
    option.value = status;
    $('status').append(option);
  });

  function select(id, focus = false) {
    view = M.transition(view, {type: 'select', id});
    renderSelection(focus);
  }
  /* Bring the selected note into view without changing filters or zoom. */
  function reveal(focus = true) {
    const button = view.selected && buttons.get(view.selected);
    if (!button) return;
    if (focus) button.focus({preventScroll: true});
    button.scrollIntoView({block: 'nearest', inline: 'nearest'});
  }
  function syncHistory() {
    $('back').disabled = !view.back.length;
    $('forward').disabled = !view.forward.length;
    $('reveal').disabled = !view.selected;
  }
  function renderSelection(focus = false) {
    const id = view.selected;
    syncHistory();
    buttons.forEach((button, key) => button.setAttribute('aria-pressed', String(key === id)));
    const p = M.projection(model, index, view);
    renderResults(p);
    renderDetails(p);
    renderLinks(p);
    if (focus) reveal(true);
  }

  function renderDetails(p) {
    const selected = p.selected;
    const panel = $('details');
    panel.replaceChildren();
    const title = make('h2');
    title.id = 'detail-title';
    if (!selected) {
      title.textContent = 'Inspect a note';
      panel.append(title, make('p', 'Select any note to see its evidence, ownership, and relationships. Nonmatching notes are dimmed, not removed.'));
      return;
    }
    const note = noteById(selected);
    panel.append(make('div', `${note.id} · ${M.types[note.type]}`, 'eyebrow'));
    title.textContent = note.title;
    panel.append(title);
    if (p.selectedOutsideFilters) {
      const outside = make('p', 'This selected note is outside the current filters. ', 'review');
      const clear = make('button', 'Clear filters');
      clear.type = 'button';
      clear.addEventListener('click', clearFilters);
      outside.append(clear);
      panel.append(outside);
    }
    const dl = make('dl');
    const fields = {
      Status: note.status,
      Lane: model.lanes.find(lane => lane.id === note.lane).label,
      Position: model.columns.find(column => column.id === note.column).label,
      Description: note.description || 'Not recorded',
      'Owner / responsible party': note.owner || 'Not recorded',
      'Evidence / source': note.evidence || 'Not recorded — do not infer validation'
    };
    Object.entries(fields).forEach(([key, value]) => dl.append(make('dt', key), make('dd', value)));
    panel.append(dl, make('h3', 'Explicit relationships'));
    const rel = M.relationships(model, index, view, selected);
    const entries = [...rel.outgoing, ...rel.incoming];
    if (!entries.length) panel.append(make('p', 'No relationships recorded. Placement alone does not establish cause.'));
    if (rel.branches) panel.append(make('p', `Branches: ${rel.outgoing.length} outgoing alternatives.`, 'review'));
    const list = make('ul');
    entries.forEach(({link, direction, other, otherOutsideFilters, alternatives}) => {
      const outgoing = direction === 'outgoing';
      const li = make('li');
      li.append(make('span', `${link.id} · ${outgoing ? 'Outgoing →' : 'Incoming ←'} ${link.label}`));
      const button = make('button', `${other.id} · ${other.title}`);
      button.type = 'button';
      button.addEventListener('click', () => select(other.id, true));
      li.append(button);
      if (otherOutsideFilters) li.append(make('small', ' (outside current filters)'));
      const offscreen = make('small', '', 'offscreen');
      offscreen.dataset.endpoint = other.id;
      li.append(offscreen);
      if (link.condition) li.append(make('small', `Condition: ${link.condition}`));
      if (outgoing && alternatives.length) li.append(make('small', `Alternatives: ${alternatives
        .map(a => `${a.target.id}${a.link.condition ? ` when ${a.link.condition}` : ''}`).join('; ')}`));
      list.append(li);
    });
    panel.append(list);
    markOffscreen();
  }
  /* Label inspector endpoints whose notes lie outside the current viewport. */
  function markOffscreen() {
    const vp = $('viewport');
    if (!vp) return;
    const scroll = {left: vp.scrollLeft, top: vp.scrollTop}, size = {width: vp.clientWidth, height: vp.clientHeight};
    document.querySelectorAll('#details .offscreen').forEach(el => {
      const pos = positions.get(el.dataset.endpoint);
      const visible = !pos || M.inViewport({x: pos.x, y: pos.y, width: noteWidth, height: noteHeight}, scroll, size, view.zoom);
      el.textContent = visible ? '' : ' (outside current view)';
    });
  }

  function renderBoard() {
    const board = $('board');
    const svg = $('links');
    board.replaceChildren(svg);
    positions = new Map();
    buttons = new Map();
    width = laneWidth + model.columns.length * colWidth;
    model.columns.forEach((column, index) => {
      const heading = make('div', column.label, 'column-title');
      heading.style.left = `${laneWidth + index * colWidth}px`;
      heading.style.width = `${colWidth}px`;
      heading.title = column.label;
      board.append(heading);
    });
    let y = 54;
    model.lanes.forEach(lane => {
      const cells = model.columns.map(column => model.notes.filter(note => note.lane === lane.id && note.column === column.id));
      const laneHeight = Math.max(1, ...cells.map(cell => cell.length)) * 158 + 24;
      const label = make('div', lane.label, 'lane-title');
      Object.assign(label.style, {top: `${y}px`, height: `${laneHeight}px`});
      const line = make('div', undefined, 'lane-line');
      Object.assign(line.style, {top: `${y}px`, width: `${width - laneWidth}px`});
      board.append(label, line);
      cells.forEach((notes, columnIndex) => notes.forEach((note, index) => {
        const x = laneWidth + columnIndex * colWidth + 24;
        const top = y + 20 + index * 158;
        positions.set(note.id, {x, y: top});
        const button = make('button', undefined, 'note');
        button.type = 'button';
        button.dataset.type = note.type;
        button.dataset.noteId = note.id;
        button.setAttribute('aria-pressed', 'false');
        button.setAttribute('aria-label', `${note.id}: ${M.types[note.type]}. ${note.title}. ${note.status}.`);
        button.title = `${note.title}\n${M.types[note.type]} · ${note.status}`;
        Object.assign(button.style, {left: `${x}px`, top: `${top}px`});
        button.append(make('small', `${note.id} · ${M.types[note.type]}`), make('strong', note.title), make('span', note.status, 'status'));
        button.addEventListener('click', () => select(note.id));
        buttons.set(note.id, button);
        board.append(button);
      }));
      y += laneHeight;
    });
    height = y + 16;
    Object.assign(board.style, {width: `${width}px`, height: `${height}px`});
    svg.setAttribute('width', width);
    svg.setAttribute('height', height);
    applyZoom();
    applyFilters();
  }

  function renderLinks(p) {
    const svg = $('links');
    svg.replaceChildren();
    const svgEl = (tag, attrs) => {
      const el = document.createElementNS('http://www.w3.org/2000/svg', tag);
      Object.entries(attrs).forEach(([key, value]) => el.setAttribute(key, value));
      return el;
    };
    const defs = svgEl('defs', {});
    const marker = svgEl('marker', {id: 'arrow', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse'});
    marker.append(svgEl('polygon', {points: '0,0 10,5 0,10', fill: '#3c666e'}));
    defs.append(marker);
    svg.append(defs);
    p.links.map(id => index.links.get(id)).forEach(link => {
      const from = positions.get(link.from), to = positions.get(link.to);
      let d, tx, ty;
      if (from.x === to.x) {
        const down = to.y > from.y;
        const sx = from.x + noteWidth / 2, ex = to.x + noteWidth / 2;
        const sy = from.y + (down ? noteHeight : 0), ey = to.y + (down ? 0 : noteHeight);
        if (Math.abs(to.y - from.y) <= 158) {
          d = `M ${sx} ${sy} L ${ex} ${ey}`;
          tx = sx + 6; ty = (sy + ey) / 2;
        } else {
          const bend = from.x + noteWidth + 12;
          d = `M ${from.x + noteWidth} ${from.y + noteHeight / 2} C ${bend} ${from.y + noteHeight / 2}, ${bend} ${to.y + noteHeight / 2}, ${to.x + noteWidth} ${to.y + noteHeight / 2}`;
          tx = bend; ty = (from.y + to.y + noteHeight) / 2;
        }
      } else {
        const right = to.x > from.x;
        const sx = from.x + (right ? noteWidth : 0), ex = to.x + (right ? 0 : noteWidth);
        const sy = from.y + noteHeight / 2, ey = to.y + noteHeight / 2;
        const mid = (sx + ex) / 2;
        d = `M ${sx} ${sy} C ${mid} ${sy}, ${mid} ${ey}, ${ex} ${ey}`;
        tx = mid; ty = (sy + ey) / 2 - 6;
      }
      const path = svgEl('path', {d, 'marker-end': 'url(#arrow)'});
      const title = svgEl('title', {});
      title.textContent = `${link.from} → ${link.to}: ${link.label}${link.condition ? ` (${link.condition})` : ''}`;
      path.append(title);
      const label = svgEl('text', {x: tx, y: ty});
      label.textContent = link.label.length > 28 ? `${link.label.slice(0, 25)}…` : link.label;
      svg.append(path, label);
    });
  }

  /* Apply view.zoom; keep the board coordinate at the viewport centre fixed. */
  let appliedZoom = 1, offscreenFrame = 0;
  function applyZoom() {
    const scale = view.zoom, vp = $('viewport');
    const target = M.rescroll({left: vp.scrollLeft, top: vp.scrollTop},
      {width: vp.clientWidth, height: vp.clientHeight}, {width, height}, appliedZoom, scale);
    appliedZoom = scale;
    $('board').style.transform = `scale(${scale})`;
    scheduleOffscreen();
    Object.assign($('board-wrap').style, {width: `${width * scale}px`, height: `${height * scale}px`});
    vp.scrollTo(target.left, target.top);
  }
  function fit() {
    if (!model) return;
    const vp = $('viewport');
    update({type: 'zoom', zoom: M.fitZoom({width, height}, {width: vp.clientWidth, height: vp.clientHeight})}, () => {
      syncControls();
      applyZoom();
    });
  }
  function applyFilters() {
    const p = M.projection(model, index, view);
    model.notes.forEach(note => buttons.get(note.id).classList.toggle('dimmed', !p.visible.has(note.id)));
    $('count').textContent = `${p.count.matching} / ${p.count.total} notes match`;
    renderChips(p);
    renderResults(p);
    renderDetails(p);
    renderLinks(p);
  }
  function renderChips(p) {
    const box = $('filter-chips');
    box.replaceChildren();
    const chips = p.chips;
    chips.forEach(chip => {
      const button = make('button', `${chip.label} ×`, 'chip');
      button.type = 'button';
      button.setAttribute('aria-label', `Remove filter ${chip.label}`);
      button.addEventListener('click', () => { view = M.transition(view, {type: 'clear-filter', key: chip.key}); syncControls(); applyFilters(); });
      box.append(button);
    });
    if (chips.length) {
      const all = make('button', 'Clear all filters');
      all.type = 'button';
      all.addEventListener('click', clearFilters);
      box.append(all);
    }
  }
  function clearFilters() {
    view = M.transition(view, {type: 'clear-filters'});
    syncControls();
    if (model) applyFilters();
  }
  /* Ordered list equivalent of the board; selection is shared via view state. */
  function renderResults(p) {
    const list = $('results');
    list.replaceChildren();
    const hits = p.results.map(noteById);
    if (!hits.length) {
      list.append(make('li', model.notes.length ? 'No notes match the current filters.' : 'This board has no notes.', 'empty'));
      return;
    }
    hits.forEach(note => {
      const item = make('li');
      const button = make('button', note.title);
      button.type = 'button';
      button.dataset.type = note.type;
      button.dataset.resultId = note.id;
      button.setAttribute('aria-current', String(note.id === view.selected));
      button.title = `${note.id} · ${M.types[note.type]} · ${note.status}`;
      button.addEventListener('click', () => select(note.id, true));
      item.append(button);
      list.append(item);
    });
  }
  /* Reflect view state into form controls; controls are inputs, never the source of truth. */
  function syncControls() {
    $('search').value = view.filters.query;
    $('type').value = view.filters.type;
    $('status').value = view.filters.status;
    const zoom = $('zoom'), value = String(view.zoom);
    zoom.querySelector('option[data-custom]')?.remove();
    if (![...zoom.options].some(option => option.value === value)) {
      const custom = make('option', `${Math.round(view.zoom * 100)}%`);
      custom.value = value;
      custom.dataset.custom = 'true';
      zoom.append(custom);
    }
    zoom.value = value;
    $('all-links').checked = view.allLinks;
  }
  function reset() {
    if (!model) return;
    view = M.initialView();
    syncControls();
    buttons.forEach(button => button.setAttribute('aria-pressed', 'false'));
    syncHistory();
    appliedZoom = view.zoom;
    applyZoom();
    applyFilters();
    $('viewport').scrollTo(0, 0);
  }
  function show(admitted) {
    model = admitted.board;
    index = admitted.index;
    view = M.initialView();
    const info = M.boardSummary(model), c = info.counts;
    $('title').textContent = info.title;
    document.title = `${info.title} · EventStorming`;
    $('review').textContent = info.sourceReview;
    ['question', 'scope', 'participants'].forEach(key => { $(key).textContent = info[key]; });
    $('session-tags').textContent = info.tags;
    $('board-info').textContent = `${c.notes} notes · ${c.links} links · ${c.lanes} lanes · ${c.columns} columns`;
    setWorkspace(true);
    renderBoard();
    reset();
  }
  /* Board identity at startup, restored when no board stays accepted. */
  const summaryFields = ['title', 'review', 'question', 'scope', 'participants', 'session-tags', 'board-info'];
  const startSummary = { doc: document.title, text: summaryFields.map(id => $(id).textContent) };
  function clearSummary() {
    document.title = startSummary.doc;
    summaryFields.forEach((id, i) => { $(id).textContent = startSummary.text[i]; });
  }
  /* Start state (no board) vs loaded workspace; the two are never shown together. */
  function setWorkspace(loaded) {
    $('start').hidden = loaded;
    $('loaded').hidden = !loaded;
    $('export').disabled = !loaded;
  }
  /* Commit an admitted board; admission failures never reach this point.
     If rendering the new board throws, re-render the previously accepted board
     (and its reset view) and rethrow so the caller reports the failure.
     If even that fails, the workspace is cleared and marked unavailable. */
  let accepted = null;
  /* The single reset path to "no accepted board": drops the board, its view
     state, and every board-derived element (counts, controls, history, summary). */
  function clearBoard() {
    model = undefined; index = undefined; accepted = null;
    view = M.initialView();
    appliedZoom = view.zoom;
    syncControls();
    syncHistory();
    const svg = $('links');
    svg.replaceChildren();
    $('board').replaceChildren(svg);
    buttons = new Map(); positions = new Map();
    Object.assign($('board-wrap').style, {width: '', height: ''});
    $('count').textContent = '';
    $('details').replaceChildren();
    $('results').replaceChildren();
    $('filter-chips').replaceChildren();
    clearSummary();
    setWorkspace(false);
  }
  function commit(admitted) {
    try {
      show(admitted);
      accepted = admitted;
    } catch (error) {
      const fault = new Error(`The board could not be displayed (${error.message}).`);
      fault.render = true;
      try {
        if (!accepted) throw error;
        show(accepted);
      } catch (_) {
        clearBoard();
        fault.unrecoverable = true;
      }
      throw fault;
    }
  }
  function renderFault(error) {
    message(error.unrecoverable
      ? `${error.message} No board is shown; open a board file or explore the example to continue.`
      : `${error.message} The previous board is shown unchanged.`, true);
  }
  /* Arrow/Home/End in the results list move the shared selection and keep focus in the list. */
  $('results').addEventListener('keydown', event => {
    if (!model || !['ArrowDown', 'ArrowUp', 'Home', 'End'].includes(event.key)) return;
    const ids = M.results(model, index, view).map(note => note.id);
    const next = M.stepResult(ids, view.selected, event.key);
    if (next === undefined) return;
    event.preventDefault();
    if (next !== view.selected) select(next);
    $('results').querySelector('button[aria-current="true"]')?.focus();
  });
  /* Arrow keys on a focused board note move selection spatially among visible notes. */
  $('board').addEventListener('keydown', event => {
    const from = event.target.closest?.('button.note');
    if (!model || !from || !['ArrowDown', 'ArrowUp', 'ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    const ids = M.results(model, index, view).map(note => note.id);
    const next = M.stepNote(model, ids, from.dataset.noteId, event.key);
    if (next === undefined) return;
    event.preventDefault();
    if (next !== view.selected) select(next);
    const target = $('board').querySelector(`button.note[data-note-id="${CSS.escape(next)}"]`);
    target?.focus();
    target?.scrollIntoView?.({block: 'nearest', inline: 'nearest'});
  });
  /* Escape in search clears only the text query. */
  $('search').addEventListener('keydown', event => {
    if (event.key !== 'Escape' || !event.target.value) return;
    event.preventDefault();
    update({type: 'clear-filter', key: 'query'}, () => { syncControls(); applyFilters(); });
  });
  const update = (action, render) => { view = M.transition(view, action); if (model) render(); };
  $('search').addEventListener('input', e => update({type: 'filter', filters: {query: e.target.value}}, applyFilters));
  $('type').addEventListener('change', e => update({type: 'filter', filters: {type: e.target.value}}, applyFilters));
  $('status').addEventListener('change', e => update({type: 'filter', filters: {status: e.target.value}}, applyFilters));
  $('zoom').addEventListener('change', e => update({type: 'zoom', zoom: Number(e.target.value)}, applyZoom));
  $('all-links').addEventListener('change', e => update({type: 'all-links', value: e.target.checked}, () => renderLinks(M.projection(model, index, view))));
  function scheduleOffscreen() { cancelAnimationFrame(offscreenFrame); offscreenFrame = requestAnimationFrame(markOffscreen); }
  $('viewport').addEventListener('scroll', scheduleOffscreen, {passive: true});
  window.addEventListener('resize', scheduleOffscreen);
  $('reset').addEventListener('click', reset);
  $('reset-filters').addEventListener('click', clearFilters);
  $('reset-viewport').addEventListener('click', () => update({type: 'reset-viewport'}, () => {
    syncControls();
    applyZoom();
    $('viewport').scrollTo(0, 0);
  }));
  $('fit').addEventListener('click', fit);
  $('back').addEventListener('click', () => update({type: 'back'}, () => renderSelection(true)));
  $('forward').addEventListener('click', () => update({type: 'forward'}, () => renderSelection(true)));
  $('reveal').addEventListener('click', () => reveal(true));
  const loadSample = () => {
    loadGeneration++; // Supersedes any in-flight file read.
    document.body.removeAttribute('aria-busy');
    try {
      commit(M.admitValue(EventStormingSample));
      message('Loaded the hypothetical example. No stakeholder validation is implied.');
    } catch (error) { renderFault(error); }
  };
  const openFile = async event => {
    const input = event.target;
    const file = input.files[0];
    if (!file) return;
    const generation = ++loadGeneration;
    message(`Reading ${file.name}…`);
    document.body.setAttribute('aria-busy', 'true');
    try {
      const text = file.size > M.maxBytes ? '' : await file.text();
      if (generation !== loadGeneration) return; // A newer read superseded this one.
      const admitted = M.admit(text, file.size);
      if (!admitted.ok) throw new Error(admitted.error);
      commit(admitted);
      message(`Loaded ${file.name}. Data stays in this browser tab.`);
    } catch (error) {
      if (generation !== loadGeneration) return;
      if (error.render) renderFault(error);
      else message(`Could not load board: ${error.message} The previous board is unchanged.`, true);
    } finally {
      input.value = ''; // Always clear, so re-choosing the same file fires `change` even if superseded.
      if (generation === loadGeneration) document.body.removeAttribute('aria-busy');
    }
  };
  $('sample').addEventListener('click', loadSample);
  $('start-sample').addEventListener('click', loadSample);
  $('file').addEventListener('change', openFile);
  $('start-file').addEventListener('change', openFile);
  $('export').addEventListener('click', () => {
    /* Export reads the accepted snapshot itself, never the render-time `model`. */
    if (!accepted) { message('No board is loaded; nothing to export.', true); return; }
    const url = URL.createObjectURL(new Blob([M.serialize(accepted.board)], {type: 'application/json'}));
    const anchor = make('a');
    anchor.href = url;
    anchor.download = 'event-storming-board.json';
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    setTimeout(() => URL.revokeObjectURL(url), 10000);
    message('Download requested; saving is not verified — check your downloads. The JSON includes all notes, not just filter matches. Board and view state are not kept after reload.');
  });
  setWorkspace(false); // Deliberate start: no board until the user opens one or chooses the example.
})();
