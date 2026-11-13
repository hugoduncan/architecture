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
  function matches(note, query, type) {
    return (!type || note.type === type) &&
      [note.id, note.title, note.description, note.owner, note.evidence, note.status, types[note.type]]
        .filter(Boolean).join(' ').toLowerCase().includes(query.trim().toLowerCase());
  }
  function connections(model, id) {
    return model.links.filter(link => link.from === id || link.to === id);
  }
  const api = {types, statuses, validate, matches, connections};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.EventStormingModel = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
