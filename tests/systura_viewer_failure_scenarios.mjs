// Real browser failure scenarios. Inputs select data, not source transformations.
const assert = (value, message) => { if (!value) throw Error(message); };
/* rendered visibility */

// Compare observation metadata, not the summary that describes its current state.
const metadata = (panel, label = 'Read state') =>
  panel.querySelector(`section[aria-label="${label}"]`)?.textContent;
function failureProvenance(panel, cliFailure, retained) {
  const disclosure = panel.querySelector('details');
  assert(panel.querySelectorAll('details').length === 1, 'one compact disclosure');
  assert(!disclosure.open, 'failure disclosure starts closed');
  assert(Boolean(metadata(panel, 'Reported state')) === cliFailure,
    'only CLI failures have reported metadata');
  assert(Boolean(metadata(panel, 'Retained result state')) === retained,
    'only retained results have retained metadata');
  assert(disclosure.querySelector('summary').textContent.includes(errorCode),
    'failure code remains visible while collapsed');
}

// Reuse the failure smoke: modes must expose the graph observation, not a new snapshot.
function checkRetainedOverviews(doc, expectedState, expectedMetadata, stale) {
  const originalMode = doc.querySelector('#graph-mode').value;
  const graphObservation = doc.querySelector('#graph-observation').textContent;
  const definition = doc.querySelector('#detail').textContent;
  for (const mode of ['top-level', 'model-map']) {
    const control = doc.querySelector('#graph-mode');
    control.value = mode;
    control.dispatchEvent(new Event('change'));
    const panel = doc.getElementById(mode);
    assert(shown(panel) && panel.querySelectorAll('a').length === 2,
      mode + ' retains both real propositions');
    const observation = doc.querySelector('#overview-observation');
    assert(shown(observation) && observation.querySelector(`[data-state="${expectedState}"]`),
      mode + ' exposes graph read state');
    assert(metadata(observation, stale ? 'Retained result state' : 'Read state') === expectedMetadata,
      mode + ' exposes exact graph metadata');
    assert(observation.textContent.includes('Retained result is stale.') === stale,
      mode + ' labels retained content only while stale');
    assert(doc.querySelector('#graph-observation').textContent === graphObservation,
      mode + ' preserves graph observation');
    assert(doc.querySelector('#detail').textContent === definition,
      mode + ' preserves the selected definition');
    if (mode === 'model-map') assert(panel.querySelector('a[aria-current="true"]'),
      'map retains the selected proposition');
  }
  const control = doc.querySelector('#graph-mode');
  control.value = originalMode;
  control.dispatchEvent(new Event('change'));
}

async function retainedModel({doc, state, observation, until, control, errorCode, retained}) {
  const regions = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  await until('freshness ready', () => state('freshness', 'ready'));
  doc.querySelector('#list button').click();
  await until('detail-status ready', () => state('detail-status', 'ready'));
  const list = doc.querySelector('#list').textContent;
  const detail = doc.querySelector('#detail').textContent;
  const provenance = regions.map(id => metadata(observation(id)));
  checkRetainedOverviews(doc, 'ready', provenance[0], false);
  await control('remove');
  doc.querySelector('#refresh').click();
  await until('freshness failed', () => state('freshness', 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes(errorCode);
  regions.forEach((id, index) => {
    const panel = state(id, 'failed');
    assert(panel, id + ' failed');
    assert(panel.textContent.includes(errorCode), id + ' error code');
    assert(panel.textContent.includes('Retained result is stale.'), id + ' stale label');
    assert(panel.textContent.includes('Retained result state: working'), id + ' retained state');
    assert(metadata(panel, 'Retained result state') === provenance[index], id + ' retained provenance');
    failureProvenance(panel, cliFailure, true);
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      id + ' service failure label');
  });
  checkRetainedOverviews(doc, 'failed', provenance[0], true);
  assert(doc.querySelector('#list').textContent === list, 'failed read retains list');
  assert(doc.querySelector('#detail').textContent === detail, 'same identity retains detail');
  await control('restore');
  regions.forEach(id => assert(state(id, 'failed'), id + ' restoration alone does not retry'));
  doc.querySelector('#refresh').click();
  await until('freshness ready', () => state('freshness', 'ready'));
  regions.forEach(id => {
    assert(state(id, 'ready'), id + ' explicit recovery');
    assert(!observation(id).textContent.includes('Retained result is stale.'), id + ' current result');
  });
  checkRetainedOverviews(doc, 'ready', metadata(observation('graph')), false);
  assert(doc.querySelector('#list').textContent === list, 'recovered list');
}

async function initialModel({doc, state, observation, until, control, errorCode, retained}) {

  const regions = ['graph', 'structural', 'freshness'];
  await until('freshness failed', () => state('freshness', 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes(errorCode);
  regions.forEach(id => {
    const panel = state(id, 'failed');
    assert(panel, id + ' initial failure');
    assert(panel.textContent.includes(errorCode), id + ' error code');
    assert(!panel.textContent.includes('Retained result'), id + ' no invented retained result');
    failureProvenance(panel, cliFailure, false);
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      id + ' service failure label');
  });
  assert(!doc.querySelector('#list button'), 'no invented proposition');
  assert(!doc.querySelector('#detail pre'), 'no invented definition');
  await control('restore');
  regions.forEach(id => assert(state(id, 'failed'), id + ' restoration does not retry'));
  doc.querySelector('#refresh').click();
  await until('freshness ready', () => state('freshness', 'ready'));
  regions.forEach(id => assert(state(id, 'ready'), id + ' explicit recovery'));
  assert(doc.querySelector('#list button'), 'recovery supplies propositions');
}

async function initialDetail({doc, state, observation, until, control, errorCode, retained}) {
  const regions = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  await until('freshness ready', () => state('freshness', 'ready'));

  const modelRegions = ['graph', 'structural', 'freshness'];
  const modelObservations = modelRegions.map(id => observation(id).textContent);
  const list = doc.querySelector('#list').textContent;
  await control('remove');
  doc.querySelector('#list button').click();
  await until('detail-status failed', () => state('detail-status', 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes(errorCode);
  const detailRegions = ['detail-node', 'detail-status'];
  detailRegions.forEach(id => {
    const panel = state(id, 'failed');
    assert(panel, id + ' initial failure');
    assert(panel.textContent.includes(errorCode), id + ' error code');
    assert(!panel.textContent.includes('Retained result'), id + ' no invented retained result');
    failureProvenance(panel, cliFailure, false);
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      id + ' service failure label');
  });
  assert(!doc.querySelector('#detail pre'), 'no invented definition');
  assert(doc.querySelector('#list').textContent === list, 'model list unchanged');
  modelRegions.forEach((id, index) => {
    assert(state(id, 'ready'), id + ' remains ready');
    assert(observation(id).textContent === modelObservations[index], id + ' observation unchanged');
  });
  await control('restore');
  detailRegions.forEach(id => assert(state(id, 'failed'), id + ' restoration does not retry'));
  doc.querySelector('#refresh').click();
  await until('freshness ready and detail-status ready', () => state('freshness', 'ready') && state('detail-status', 'ready'));
  detailRegions.forEach(id => assert(state(id, 'ready'), id + ' explicit recovery'));
  assert(doc.querySelector('#detail pre'), 'recovery supplies definition');
}

async function history({doc, state, observation, until, control, errorCode, retained}) {
  const regions = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  await until('freshness ready', () => state('freshness', 'ready'));
  doc.querySelector('#list button').click();
  await until('detail-status ready', () => state('detail-status', 'ready'));

  const modelObservations = regions.map(id => observation(id).textContent);
  doc.querySelector('#retained-history').open = true;
  const load = () => doc.querySelector('#load-history').click();
  const content = () => doc.querySelector('#history-content').innerHTML;
  let previousContent, previousProvenance;
  if (retained) {
    load();
    await until('history ready', () => state('history', 'ready'));
    previousContent = content();
    previousProvenance = metadata(observation('history'));
  }
  await control('remove');
  load();
  await until('history failed', () => state('history', 'failed'));
  const panel = state('history', 'failed');
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes(errorCode);
  assert(panel.textContent.includes(errorCode), 'history error code');
  assert(panel.textContent.includes('Requested state: retained'), 'requested retained state');
  failureProvenance(panel, cliFailure, retained);
  if (retained) {
    assert(content() === previousContent, 'history content retained');
    assert(panel.textContent.includes('Retained result is stale.'), 'stale history label');
    assert(panel.textContent.includes('Retained result state: retained'), 'retained content state');
    assert(metadata(panel, 'Retained result state') === previousProvenance, 'retained provenance unchanged');
  } else {
    assert(!doc.querySelector('#history-content article'), 'no invented occurrence');
    assert(!panel.textContent.includes('Retained result'), 'no invented retained result');
  }
  if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
    'service failure has no invented CLI state');
  regions.forEach((id, index) => assert(observation(id).textContent === modelObservations[index],
    id + ' independent observation unchanged'));
  await control('restore');
  assert(state('history', 'failed'), 'restoration alone does not retry');
  load();
  await until('history ready', () => state('history', 'ready'));
  assert(doc.querySelector('#history-content article'), 'explicit recovery supplies occurrences');
  assert(!observation('history').textContent.includes('Retained result is stale.'), 'recovered current result');
}

async function historicalText({doc, state, observation, until, control, errorCode, retained}) {
  const regions = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  await until('freshness ready', () => state('freshness', 'ready'));
  doc.querySelector('#list button').click();
  await until('detail-status ready', () => state('detail-status', 'ready'));

  doc.querySelector('#load-history').click();
  await until('history ready', () => state('history', 'ready'));
  regions.push('history');
  const modelObservations = regions.map(id => observation(id).textContent);
  doc.querySelector('#retained-history').open = true;
  const load = () => doc.querySelector('#history-content button').click();
  const content = () => doc.querySelector('#historical-text-content').innerHTML;
  let previousContent, previousProvenance;
  if (retained) {
    load();
    await until('historical-text ready', () => state('historical-text', 'ready'));
    previousContent = content();
    previousProvenance = metadata(observation('historical-text'));
  }
  await control('remove');
  load();
  await until('historical-text failed', () => state('historical-text', 'failed'));
  const panel = state('historical-text', 'failed');
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes(errorCode);
  assert(panel.textContent.includes(errorCode), 'history error code');
  assert(panel.textContent.includes('Requested state: retained'), 'requested retained state');
  failureProvenance(panel, cliFailure, retained);
  if (retained) {
    assert(content() === previousContent, 'history content retained');
    assert(panel.textContent.includes('Retained result is stale.'), 'stale history label');
    assert(panel.textContent.includes('Retained result state: retained'), 'retained content state');
    assert(metadata(panel, 'Retained result state') === previousProvenance, 'retained provenance unchanged');
  } else {
    assert(!doc.querySelector('#historical-text-content article'), 'no invented occurrence');
    assert(!panel.textContent.includes('Retained result'), 'no invented retained result');
  }
  if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
    'service failure has no invented CLI state');
  regions.forEach((id, index) => assert(observation(id).textContent === modelObservations[index],
    id + ' independent observation unchanged'));
  await control('restore');
  assert(state('historical-text', 'failed'), 'restoration alone does not retry');
  load();
  await until('historical-text ready', () => state('historical-text', 'ready'));
  assert(doc.querySelector('#historical-text-content article'), 'explicit recovery supplies occurrences');
  assert(!observation('historical-text').textContent.includes('Retained result is stale.'), 'recovered current result');
}

async function evidence({doc, state, observation, until, control, errorCode, retained}) {
  const regions = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  await until('freshness ready', () => state('freshness', 'ready'));
  doc.querySelector('#list button').click();
  await until('detail-status ready', () => state('detail-status', 'ready'));

  const modelObservations = regions.map(id => observation(id).textContent);
  const inspect = () => doc.querySelector('#relationships [data-inspect-location]').click();
  const parts = [
    [doc.querySelector('#evidence-status-observation'), doc.querySelector('#evidence-status-content')],
    [doc.querySelector('#evidence-source-observation'), doc.querySelector('#evidence-source-content')],
    [...doc.querySelector('[data-role="current-pane"]').children].slice(1),
    [...doc.querySelector('[data-role="basis-pane"]').children].slice(1),
  ];
  const frameState = (index, value) => parts[index][0].querySelector(`[data-state="${value}"]`);
  let content, provenance;
  if (retained) {
    inspect();
    await until('evidence basis ready', () => frameState(3, 'ready'));
    content = parts.map(part => part[1].textContent);
    provenance = parts.map(part => metadata(part[0]));
  }
  await control('remove');
  inspect();
  await until('evidence current target failed', () => frameState(2, 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes(errorCode);
  parts.slice(0, 3).forEach((part, index) => {
    const panel = frameState(index, 'failed');
    assert(panel && panel.textContent.includes(errorCode), 'evidence error ' + index);
    failureProvenance(panel, cliFailure, retained);
    if (retained) {
      assert(part[1].textContent === content[index], 'retained evidence content ' + index);
      assert(panel.textContent.includes('Retained result is stale.'), 'stale evidence ' + index);
      assert(metadata(panel, 'Retained result state') === provenance[index], 'retained provenance ' + index);
    } else {
      assert(!part[1].querySelector('pre'), 'no invented evidence fields ' + index);
      assert(!panel.textContent.includes('Retained result'), 'no invented retained result ' + index);
    }
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      'no invented CLI state ' + index);
  });
  assert(doc.querySelector('#evidence-agreement').textContent.includes('Evidence incomplete'),
    'failed status cannot use retained agreement inputs');
  if (retained) {
    assert(parts[3][1].textContent === content[3], 'skipped basis retains text');
    assert(parts[3][0].textContent.includes('Retained result is stale.'), 'skipped basis stale');
    assert(metadata(parts[3][0], 'Retained result state') === provenance[3], 'basis provenance unchanged');
  } else {
    assert(!parts[3][0].querySelector('[data-state]'), 'skipped basis has no read frame');
    assert(!parts[3][1].querySelector('pre'), 'no invented basis');
  }
  regions.forEach((id, index) => assert(observation(id).textContent === modelObservations[index],
    id + ' independent observation unchanged'));
  await control('restore');
  assert(frameState(2, 'failed'), 'restoration alone does not retry');
  inspect();
  await until('evidence basis ready', () => frameState(3, 'ready'));
  parts.forEach((part, index) => assert(frameState(index, 'ready'), 'explicit recovery ' + index));
  assert(doc.querySelector('#evidence-agreement').textContent.includes('Evidence reads agree'),
    'recovery uses new successful evidence');
}

async function basis({doc, state, observation, until, control, errorCode, retained}) {
  const regions = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  await until('freshness ready', () => state('freshness', 'ready'));
  doc.querySelector('#list button').click();
  await until('detail-status ready', () => state('detail-status', 'ready'));

  const modelObservations = regions.map(id => observation(id).textContent);
  const inspect = () => doc.querySelector('#relationships [data-inspect-location]').click();
  const parts = [
    [doc.querySelector('#evidence-status-observation'), doc.querySelector('#evidence-status-content')],
    [doc.querySelector('#evidence-source-observation'), doc.querySelector('#evidence-source-content')],
    [...doc.querySelector('[data-role="current-pane"]').children].slice(1),
    [...doc.querySelector('[data-role="basis-pane"]').children].slice(1),
  ];
  const frameState = (index, value) => parts[index][0].querySelector(`[data-state="${value}"]`);
  let content, provenance;
  if (retained) {
    inspect();
    await until('evidence basis ready', () => frameState(3, 'ready'));
    content = parts.map(part => part[1].textContent);
    provenance = parts.map(part => metadata(part[0]));
  }
  await control('remove');
  inspect();

  await until('evidence basis failed', () => frameState(3, 'failed'));
  parts.slice(0, 3).forEach((part, index) => {
    assert(frameState(index, 'ready'), 'successful evidence input ' + index);
    assert(part[1].textContent.includes(index === 0 ? 'fresh' : 'R'), 'real evidence fields ' + index);
  });
  assert(doc.querySelector('#evidence-agreement').textContent.includes('Evidence reads agree'),
    'basis failure does not change agreement rows');
  const panel = frameState(3, 'failed');
  assert(panel.textContent.includes(errorCode), 'basis failure code');
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes(errorCode);
  assert(panel.textContent.includes('Requested state: retained'), 'basis requested state');
  assert(panel.textContent.includes(errorCode === 'invalid-catalog' ? 'Reported state: working' : cliFailure ? 'Reported state: null' :
    'Reported state: unavailable (service failure).'), 'actual basis failure state: ' + panel.textContent);
  failureProvenance(panel, cliFailure, retained);
  if (retained) {
    assert(parts[3][1].textContent === content[3], 'failed basis retains literal text');
    assert(panel.textContent.includes('Retained result is stale.'), 'basis stale label');
    assert(metadata(panel, 'Retained result state') === provenance[3], 'basis retained provenance');
  } else {
    assert(!parts[3][1].querySelector('pre'), 'no invented basis text');
    assert(!panel.textContent.includes('Retained result'), 'no invented retained basis');
  }
  regions.forEach((id, index) => assert(observation(id).textContent === modelObservations[index],
    id + ' independent observation unchanged'));
  await control('restore');
  assert(frameState(3, 'failed'), 'restoration alone does not retry');
  inspect();
  await until('evidence basis ready', () => frameState(3, 'ready'));
  parts.forEach((part, index) => assert(frameState(index, 'ready'), 'explicit recovery ' + index));
  assert(doc.querySelector('#evidence-agreement').textContent.includes('Evidence reads agree'),
    'recovery uses new successful evidence');
}

const scenarios = {retainedModel, initialModel, initialDetail, history, historicalText, evidence, basis};
const frame = document.querySelector('#app');
let outcome;
try {
  if (scenario === 'initialModel') await fetch('/test-cli/remove', {method: 'POST'});
  await new Promise(resolve => {
    frame.addEventListener('load', resolve, {once: true});
    frame.src = '/';
  });
  const doc = frame.contentDocument;
  const observation = id => doc.querySelector(`#${id}-observation`);
  const state = (id, value) => observation(id).querySelector(`[data-state="${value}"]`);
  function until(description, predicate) {
    return new Promise((resolve, reject) => {
      let observer, timer;
      const finish = error => {
        observer?.disconnect();
        clearTimeout(timer);
        if (error) reject(error); else resolve();
      };
      const check = () => {
        try { if (predicate()) finish(); }
        catch (error) { finish(error); }
      };
      observer = new MutationObserver(check);
      observer.observe(doc.body, {
        subtree: true, childList: true, characterData: true, attributes: true,
      });
      timer = setTimeout(() => {
        const observations = [...doc.querySelectorAll('[data-state]')]
          .map(panel => panel.textContent).join(' | ');
        finish(Error(`Timed out waiting for ${description}. Current observations: ${observations || '(none)'}`));
      }, 8000);
      check();
    });
  }
  const control = async phase => {
    if (phase === 'restore' && errorCode === 'invalid-catalog') {
      doc.querySelectorAll('[data-state="failed"]').forEach(panel => {
        assert(panel.textContent.includes('Reported state: working'),
          'catalog failure reports working state: ' + panel.textContent);
      });
    }
    const response = await fetch('/test-cli/' + phase, {method: 'POST'});
    assert(response.ok, 'CLI configuration change');
  };
  await scenarios[scenario]({doc, state, observation, until, control, errorCode, retained});
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
