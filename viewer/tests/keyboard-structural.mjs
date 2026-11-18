// Real browser keyboard input through the Chrome DevTools pipe. No DOM clicks.
import {keyboardSession} from './keyboard-harness.mjs';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
let onPaused;
const {send, evaluate, until, key, enter, focus, close} = await keyboardSession(browser, profile, {
  onMessage: message => { if (message.method === 'Fetch.requestPaused') onPaused?.(message.params); },
});
try {
  await send('Emulation.setDeviceMetricsOverride', {
    width: 320, height: 800, deviceScaleFactor: 1, mobile: false,
  });
  async function fits(label) {
    assert.equal(await evaluate(`document.documentElement.clientWidth`), 320);
    assert.equal(await evaluate(`document.documentElement.scrollWidth <= 320`), true, label);
    assert.deepEqual(await evaluate(`Array.from(document.querySelectorAll('button, input, select, summary')).filter(control => {
      const bounds = control.getBoundingClientRect();
      return bounds.width && (bounds.left < 0 || bounds.right > 320);
    }).map(control => control.textContent)`), [], label + ': clipped controls');
  }
  await send('Page.navigate', {url});
  await until(`document.querySelector('#structural-content article button')`);
  await until(`document.querySelector('#freshness-observation [data-state="ready"]')`);
  await fits('completed structural findings');
  // Structural findings have independent filters and endpoint navigation.
  await focus('#findings-drawer > summary');
  await enter();
  await focus('[role=tab][aria-selected="true"]');
  await send('Input.dispatchKeyEvent', {type: 'keyDown', key: 'ArrowRight', code: 'ArrowRight'});
  await send('Input.dispatchKeyEvent', {type: 'keyUp', key: 'ArrowRight', code: 'ArrowRight'});
  const structuralObservation = await evaluate(`document.querySelector('#structural-observation').textContent`);
  const structuralTree = await send('Accessibility.getFullAXTree');
  assert.equal(structuralTree.nodes.some(node => !node.ignored &&
    node.role?.value === 'button' && node.name?.value === 'incomplete: 1'), true);
  await focus('#structural-content fieldset button');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#structural-content fieldset button').getAttribute('aria-pressed')`), 'true');
  assert.equal(await evaluate(`document.querySelector('#structural-content').textContent.includes('Active severity: incomplete')`), true);
  for (const [position, id] of [[2, 'R2'], [1, 'R1']]) {
    assert.equal(structuralTree.nodes.some(node => !node.ignored &&
      node.role?.value === 'button' &&
      node.name?.value === `Open ${position === 1 ? 'source' : 'target'} ${id}`), true);
    const earlierDetail = await evaluate(`document.querySelector('#detail-node-observation').textContent`);
    await focus(`#structural-content article button:nth-of-type(${position})`);
    await enter();
    await until(`document.querySelector('#detail h2')?.textContent === '${id}' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
    assert.notEqual(await evaluate(`document.querySelector('#detail-node-observation').textContent`), earlierDetail);
    assert.equal(await evaluate(`document.querySelector('#structural-observation').textContent`), structuralObservation);
  }
  await focus('#structural-content fieldset button:last-child');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#structural-content').textContent.includes('Active severity: All')`), true);
  assert.equal(await evaluate(`document.querySelector('#structural-observation').textContent`), structuralObservation);
  await focus('#structural-observation summary');
  await enter();
  assert.equal(await evaluate(`document.activeElement.parentElement.open`), true);
  await fits('structural provenance and endpoint detail');
  console.log('PASS: narrow structural findings and provenance');
  console.log('PASS: keyboard structural findings');
} finally {
  await close();
}
