// Real browser keyboard input through the Chrome DevTools pipe. No DOM clicks.
import {devtoolsPipe} from './devtools-pipe.mjs';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
const chrome = spawn(browser, ['--headless', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`, 'about:blank'],
{stdio: ['ignore', 'ignore', 'ignore', 'pipe', 'pipe']});
let onPaused;
const {command} = devtoolsPipe(chrome, message => {
  if (message.method === 'Fetch.requestPaused') onPaused?.(message.params);
});
const timeout = setTimeout(() => { console.error('Keyboard check timed out'); chrome.kill(); process.exitCode = 1; }, 45000);
try {
  const {targetId} = await command('Target.createTarget', {url: 'about:blank'});
  const {sessionId} = await command('Target.attachToTarget', {targetId, flatten: true});
  const send = (method, params) => command(method, params, sessionId);
  async function evaluate(expression) {
    const result = await send('Runtime.evaluate', {expression, returnByValue: true, awaitPromise: true});
    assert.equal(result.exceptionDetails, undefined, JSON.stringify(result.exceptionDetails));
    return result.result.value;
  }
  const until = expression => evaluate(`new Promise(resolve => {
    const ready = () => { if (${expression}) { observer.disconnect(); resolve(true); } };
    const observer = new MutationObserver(ready);
    observer.observe(document, {subtree:true, childList:true, characterData:true}); ready();
  })`);
  async function key(key, code, windowsVirtualKeyCode, modifiers = 0) {
    await send('Input.dispatchKeyEvent', {type:'keyDown', key, code, windowsVirtualKeyCode, modifiers, ...(key === 'Enter' ? {text:'\r'} : {})});
    await send('Input.dispatchKeyEvent', {type:'keyUp', key, code, windowsVirtualKeyCode, modifiers});
  }
  const tab = () => key('Tab', 'Tab', 9);
  const enter = () => key('Enter', 'Enter', 13);
  // Visible focus is a change in the rendered indicator, not a specific CSS property.
  const indicator = `(item => { const style = getComputedStyle(item);
    return [style.outlineStyle, style.outlineWidth, style.outlineColor, style.outlineOffset,
      style.boxShadow, style.borderTopStyle, style.borderTopWidth, style.borderTopColor].join('|'); })`;
  async function focus(selector) {
    const target = JSON.stringify(selector);
    // Record unfocused indicators before each Tab, because rendering can replace targets.
    // Records persist across calls for a control that already has focus on entry.
    const record = () => evaluate(`window.unfocusedIndicators ??= new WeakMap();
      document.querySelectorAll(${target}).forEach(item => {
        if (item !== document.activeElement) window.unfocusedIndicators.set(item, ${indicator}(item)); })`);
    for (let i = 0; i < 150; i++) {
      await record();
      if (await evaluate(`document.activeElement.matches(${target})`)) {
        if (!await evaluate(`window.unfocusedIndicators.has(document.activeElement)`)) {
          // Focused on entry with no unfocused record: move back once, record, and Tab again.
          await key('Tab', 'Tab', 9, 8);
          continue;
        }
        assert.equal(await evaluate(`document.activeElement.matches(':focus-visible')`), true);
        assert.equal(await evaluate(`window.unfocusedIndicators.has(document.activeElement) &&
          window.unfocusedIndicators.get(document.activeElement) !== ${indicator}(document.activeElement)`), true,
        `${selector} has a visible focus indicator`);
        return;
      }
      await tab();
    }
    assert.fail(`Keyboard cannot reach ${selector}`);
  }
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
  clearTimeout(timeout);
  const exited = once(chrome, 'exit');
  chrome.kill();
  await exited;
}
