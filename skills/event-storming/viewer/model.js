/* Shared by classic browser scripts and Node tests. No network dependencies. */
(function (root) {
  'use strict';
  const types = Object.freeze({event: 'Domain event', command: 'Command', actor: 'Actor',
    policy: 'Policy', information: 'Read model / information', external: 'External system',
    aggregate: 'Aggregate candidate', hotspot: 'Hot spot'});
  const statuses = ['observed', 'reported', 'inferred', 'proposed', 'unknown'];
  const formats = ['Big Picture', 'Process Modelling', 'Software Design'];
  const behaviors = ['current', 'proposed'];
  function validate(value) {
    const fail = message => { throw new Error(message); };
    const object = (v, path) => {
      if (!v || typeof v !== 'object' || Array.isArray(v)) fail(`${path} must be an object.`);
    };
    const text = (v, path, required = true) => {
      if (v === undefined && !required) return;
      if (typeof v !== 'string' || (required && !v.trim()) || v.length > 4000)
        fail(`${path} must be ${required ? 'non-empty ' : ''}text (at most 4,000 characters).`);
    };
    const choice = (v, choices, path) => {
      if (!choices.includes(v)) fail(`${path} must be one of: ${choices.join(', ')}.`);
    };
    const array = (v, path, max, min = 0) => {
      if (!Array.isArray(v) || v.length < min || v.length > max)
        fail(`${path} must contain ${min}–${max} items.`);
    };
    const records = (list, path, max, min) => {
      array(list, path, max, min);
      const ids = new Set();
      list.forEach((item, i) => {
        object(item, `${path}[${i}]`);
        if (typeof item.id !== 'string' || !/^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$/.test(item.id))
          fail(`${path}[${i}].id must be 1–64 letters, digits, underscores or hyphens, starting with a letter or digit.`);
        if (ids.has(item.id)) fail(`${path} has duplicate id: ${item.id}.`);
        ids.add(item.id);
      });
      return ids;
    };
    object(value, 'Model');
    if (value.version !== 1) fail('version must be 1.');
    object(value.session, 'session');
    ['title', 'question', 'scope', 'participants', 'review'].forEach(k => text(value.session[k], `session.${k}`));
    choice(value.session.format, formats, 'session.format');
    choice(value.session.behavior, behaviors, 'session.behavior');
    const columns = records(value.columns, 'columns', 30, 1);
    const lanes = records(value.lanes, 'lanes', 12, 1);
    [...value.columns, ...value.lanes].forEach(item => text(item.label, `${item.id}.label`));
    const notes = records(value.notes, 'notes', 300, 0);
    value.notes.forEach(note => {
      text(note.title, `${note.id}.title`);
      choice(note.type, Object.keys(types), `${note.id}.type`);
      choice(note.status, statuses, `${note.id}.status`);
      if (!columns.has(note.column)) fail(`${note.id}.column references an unknown column.`);
      if (!lanes.has(note.lane)) fail(`${note.id}.lane references an unknown lane.`);
      ['description', 'owner', 'evidence'].forEach(k => text(note[k], `${note.id}.${k}`, false));
    });
    records(value.links, 'links', 600, 0);
    value.links.forEach(link => {
      if (!notes.has(link.from) || !notes.has(link.to)) fail(`${link.id} references an unknown note.`);
      if (link.from === link.to) fail(`${link.id} must connect two different occurrences.`);
      text(link.label, `${link.id}.label`);
      text(link.condition, `${link.id}.condition`, false);
    });
    return value;
  }
  function matches(note, query, type, status = '') {
    return (!type || note.type === type) && (!status || note.status === status) &&
      [note.id, note.title, note.description, note.owner, note.evidence, note.status, types[note.type]]
        .filter(Boolean).join(' ').toLowerCase().includes(query.trim().toLowerCase());
  }
  function connections(model, id) {
    return model.links.filter(link => link.from === id || link.to === id);
  }
  const maxBytes = 2 * 1024 * 1024;
  function deepFreeze(value) {
    if (value && typeof value === 'object' && !Object.isFrozen(value)) {
      Object.freeze(value);
      Object.values(value).forEach(deepFreeze);
    }
    return value;
  }
  /* Indexes are derived from an accepted board and never written back to it. */
  function indexBoard(board) {
    const byId = list => new Map(list.map(item => [item.id, item]));
    const incoming = new Map(board.notes.map(note => [note.id, []]));
    const outgoing = new Map(board.notes.map(note => [note.id, []]));
    board.links.forEach(link => { outgoing.get(link.from).push(link); incoming.get(link.to).push(link); });
    return {notes: byId(board.notes), links: byId(board.links), lanes: byId(board.lanes), columns: byId(board.columns), incoming, outgoing};
  }
  /* Staged admission: parse, validate, copy, freeze and index before anything is accepted.
     Returns a result value; callers commit only {ok: true}. */
  function admit(text, size = text.length) {
    try {
      if (size > maxBytes) throw new Error('File exceeds the 2 MiB limit.');
      const board = deepFreeze(validate(structuredClone(JSON.parse(text))));
      return {ok: true, board, index: indexBoard(board)};
    } catch (error) {
      return {ok: false, error: error.message};
    }
  }
  function admitValue(value) {
    return admit(JSON.stringify(value));
  }
  /* Board-only export: the full accepted board (all notes, custom fields), independent of view state. */
  function serialize(board) {
    return JSON.stringify(board, null, 2) + '\n';
  }
  /* View state: selection, filters, viewport and history. Pure transitions; boards are never mutated. */
  const emptyFilters = Object.freeze({query: '', type: '', status: ''});
  const initialView = () => Object.freeze({selected: null, filters: emptyFilters, zoom: 1,
    allLinks: false, back: Object.freeze([]), forward: Object.freeze([])});
  function transition(view, action) {
    const next = patch => Object.freeze({...view, ...patch});
    switch (action.type) {
      case 'select':
        if (action.id === view.selected) return view;
        return next({selected: action.id, back: Object.freeze([...view.back, view.selected]), forward: Object.freeze([])});
      case 'back':
        if (!view.back.length) return view;
        return next({selected: view.back[view.back.length - 1], back: Object.freeze(view.back.slice(0, -1)),
          forward: Object.freeze([view.selected, ...view.forward])});
      case 'forward':
        if (!view.forward.length) return view;
        return next({selected: view.forward[0], forward: Object.freeze(view.forward.slice(1)),
          back: Object.freeze([...view.back, view.selected])});
      case 'filter': return next({filters: Object.freeze({...view.filters, ...action.filters})});
      case 'clear-filters': return next({filters: emptyFilters});
      case 'clear-filter': return next({filters: Object.freeze({...view.filters, [action.key]: ''})});
      case 'zoom': {
        const zoom = Number(action.zoom);
        if (!Number.isFinite(zoom)) return view;
        return next({zoom: Math.max(minZoom, Math.min(maxZoom, zoom))});
      }
      case 'all-links': return next({allLinks: action.value});
      case 'reset-viewport': return next({zoom: 1});
      default: throw new Error(`Unknown view action: ${action.type}`);
    }
  }
  /* Largest zoom (bounded) at which a width×height board fits the viewport. */
  const minZoom = 0.25, maxZoom = 2;
  function fitZoom(size, viewport) {
    if (!(size.width > 0 && size.height > 0)) return 1;
    const z = Math.min(viewport.width / size.width, viewport.height / size.height, 1);
    return Math.max(minZoom, Math.min(maxZoom, Math.floor(z * 100) / 100));
  }
  /* Scroll offset that keeps the same board coordinate at the viewport centre
     when zoom changes from `from` to `to`; clamped to the scrollable range. */
  function rescroll(scroll, viewport, size, from, to) {
    const axis = (pos, extent, total) => {
      const centre = (pos + extent / 2) / from;
      const max = Math.max(0, total * to - extent);
      return Math.max(0, Math.min(max, centre * to - extent / 2));
    };
    return {left: axis(scroll.left, viewport.width, size.width),
      top: axis(scroll.top, viewport.height, size.height)};
  }
  /* Whether an unscaled board rect overlaps the visible viewport region at `zoom`
     (any overlap counts as visible; an edge-touching rect is outside). */
  function inViewport(rect, scroll, viewport, zoom) {
    const l = rect.x * zoom, t = rect.y * zoom, r = (rect.x + rect.width) * zoom, b = (rect.y + rect.height) * zoom;
    return r > scroll.left && l < scroll.left + viewport.width && b > scroll.top && t < scroll.top + viewport.height;
  }
  const noteMatches = (view, note) => matches(note, view.filters.query, view.filters.type, view.filters.status || '');
  function visibleNotes(board, view) {
    return board.notes.filter(note => noteMatches(view, note));
  }
  /* Reading order: column (time) order, then lane order, then file order. */
  function orderedNotes(board, index) {
    const pos = list => new Map(list.map((item, i) => [item.id, i]));
    const col = pos(board.columns), lane = pos(board.lanes), file = pos(board.notes);
    return [...board.notes].sort((a, b) => col.get(a.column) - col.get(b.column) ||
      lane.get(a.lane) - lane.get(b.lane) || file.get(a.id) - file.get(b.id));
  }
  function results(board, index, view) {
    return orderedNotes(board, index).filter(note => noteMatches(view, note));
  }
  /* Active filters as removable chips, in a stable order. */
  function filterChips(view) {
    const f = view.filters, chips = [];
    if (f.query.trim()) chips.push({key: 'query', label: `Text: “${f.query.trim()}”`});
    if (f.type) chips.push({key: 'type', label: `Type: ${types[f.type]}`});
    if (f.status) chips.push({key: 'status', label: `Evidence: ${f.status}`});
    return chips;
  }
  function selectionOutsideFilters(board, index, view) {
    const note = view.selected && index.notes.get(view.selected);
    return Boolean(note) && !noteMatches(view, note);
  }
  /* Inspector relationships for one note: direction, condition, endpoint visibility under the
     current filters, and branch alternatives (other outgoing links of the same source). */
  function relationships(board, index, view, id) {
    const entry = (link, direction) => {
      const other = index.notes.get(direction === 'outgoing' ? link.to : link.from);
      const siblings = index.outgoing.get(link.from).filter(l => l !== link);
      return {link, direction, other, otherOutsideFilters: !noteMatches(view, other),
        alternatives: siblings.map(l => ({link: l, target: index.notes.get(l.to)}))};
    };
    const outgoing = index.outgoing.get(id) || [], incoming = index.incoming.get(id) || [];
    return {outgoing: outgoing.map(l => entry(l, 'outgoing')), incoming: incoming.map(l => entry(l, 'incoming')),
      branches: outgoing.length > 1};
  }
  /* Keyboard step through an ordered result list: ArrowDown/ArrowUp clamp, Home/End jump.
     With no current (or a filtered-out) selection, any step lands on the first/last result. */
  function stepResult(ids, current, key) {
    if (!ids.length) return undefined;
    const last = ids.length - 1, at = ids.indexOf(current);
    if (key === 'Home') return ids[0];
    if (key === 'End') return ids[last];
    if (key === 'ArrowDown') return ids[at < 0 ? 0 : Math.min(at + 1, last)];
    if (key === 'ArrowUp') return ids[at < 0 ? last : Math.max(at - 1, 0)];
    return current;
  }
  /* Spatial keyboard step between board notes, restricted to `ids` (visible notes).
     Up/Down: previous/next note in the same column (lane order, then stack order).
     Left/Right: nearest column in that direction holding a candidate; prefer the same lane,
     then the nearest lane, then the nearest stack slot. Clamps at edges (returns current). */
  function stepNote(board, ids, current, key) {
    const allowed = new Set(ids);
    if (!allowed.size) return undefined;
    const col = new Map(board.columns.map((c, i) => [c.id, i]));
    const lane = new Map(board.lanes.map((l, i) => [l.id, i]));
    const slot = new Map(), counts = new Map();
    for (const note of board.notes) {
      const cell = `${note.lane}\u0000${note.column}`, n = counts.get(cell) || 0;
      slot.set(note.id, n); counts.set(cell, n + 1);
    }
    const pos = note => ({c: col.get(note.column), l: lane.get(note.lane), s: slot.get(note.id)});
    const candidates = board.notes.filter(note => allowed.has(note.id)).map(note => ({id: note.id, ...pos(note)}));
    const here = candidates.find(n => n.id === current);
    if (!here) {
      const ordered = orderedNotes(board).filter(n => allowed.has(n.id));
      return (key === 'ArrowUp' || key === 'ArrowLeft' ? ordered[ordered.length - 1] : ordered[0]).id;
    }
    let pool;
    if (key === 'ArrowUp' || key === 'ArrowDown') {
      const sign = key === 'ArrowDown' ? 1 : -1;
      pool = candidates.filter(n => n.c === here.c && sign * ((n.l - here.l) || (n.s - here.s)) > 0)
        .map(n => ({n, k: [Math.abs(n.l - here.l), Math.abs(n.s - here.s)]}));
      pool.sort((a, b) => a.k[0] - b.k[0] || a.k[1] - b.k[1]);
      // same-lane stack neighbours come first; otherwise nearest lane, top/bottom slot
      if (pool.length && pool[0].k[0] > 0) {
        const l = pool[0].n.l, inLane = pool.filter(p => p.n.l === l).map(p => p.n);
        return (sign > 0 ? inLane.reduce((a, b) => (b.s < a.s ? b : a)) : inLane.reduce((a, b) => (b.s > a.s ? b : a))).id;
      }
    } else if (key === 'ArrowLeft' || key === 'ArrowRight') {
      const sign = key === 'ArrowRight' ? 1 : -1;
      pool = candidates.filter(n => sign * (n.c - here.c) > 0)
        .map(n => ({n, k: [Math.abs(n.c - here.c), Math.abs(n.l - here.l), Math.abs(n.s - here.s)]}));
      pool.sort((a, b) => a.k[0] - b.k[0] || a.k[1] - b.k[1] || a.k[2] - b.k[2]);
    } else return current;
    return pool.length ? pool[0].n.id : current;
  }
  /* Board information for the summary header. `sourceReview` is the file's own
     review statement — authored data, never a viewer-issued approval. */
  function boardSummary(board) {
    const s = board.session;
    return {title: s.title, tags: `${s.format} / ${s.behavior} behavior`, question: s.question,
      scope: s.scope, participants: s.participants, sourceReview: s.review,
      counts: {notes: board.notes.length, links: board.links.length,
        lanes: board.lanes.length, columns: board.columns.length}};
  }
  /* One derived projection of (board, view) shared by board, results list and inspector,
     so the three surfaces cannot disagree. Board values are only read; view is the sole
     authority for selection/filters. Links shown: all (if allLinks) or the selection's,
     restricted to links whose both endpoints match the filters. */
  function projection(board, index, view) {
    const visible = new Set(visibleNotes(board, view).map(note => note.id));
    const selected = view.selected && index.notes.has(view.selected) ? view.selected : null;
    return Object.freeze({
      visible, dimmed: board.notes.filter(note => !visible.has(note.id)).map(note => note.id),
      results: results(board, index, view).map(note => note.id),
      count: {matching: visible.size, total: board.notes.length},
      chips: filterChips(view), selected,
      selectedOutsideFilters: Boolean(selected) && !visible.has(selected),
      links: board.links.filter(link => (view.allLinks || (selected && (link.from === selected || link.to === selected))) &&
        visible.has(link.from) && visible.has(link.to)).map(link => link.id)});
  }
  const api = {projection, boardSummary, stepNote, stepResult, relationships, types, statuses, maxBytes, validate, matches, connections, deepFreeze, indexBoard,
    admit, admitValue, serialize, initialView, transition, visibleNotes, selectionOutsideFilters,
    orderedNotes, results, filterChips, fitZoom, rescroll, inViewport, minZoom, maxZoom};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.EventStormingModel = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
