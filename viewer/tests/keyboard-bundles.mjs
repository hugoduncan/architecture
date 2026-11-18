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
const {command} = devtoolsPipe(chrome);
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
  await send('Page.navigate', {url});
  await until(`document.querySelector('#freshness-observation [data-state="ready"]')`);
  await focus('#search');
  await send('Input.insertText', {text:'ROOT'});
  await focus('#list button');
  await enter();
  await until(`document.querySelector('#detail-status-observation [data-state="ready"]')`);
  const observations = () => evaluate(`['graph', 'detail-node', 'detail-status', 'freshness'].map(id => document.querySelector('#' + id + '-observation').textContent)`);
  const before = await observations();
  const reads = () => evaluate(`performance.getEntriesByType('resource').filter(entry => new URL(entry.name).pathname.startsWith('/api/')).map(entry => entry.name)`);
  const readsBefore = await reads();
  assert.equal(await evaluate(`document.querySelector('#neighborhood button').textContent`), '+9 refines');
  assert.equal(await evaluate(`document.querySelectorAll('#relationships [data-relationship-direction] article').length`), 9);
  const tree = await send('Accessibility.getFullAXTree');
  assert.ok(tree.nodes.some(node => !node.ignored && node.role?.value === 'button' && node.name?.value === '+9 refines'));
  await focus('#neighborhood button');
  await key(' ', 'Space', 32);
  assert.equal(await evaluate(`document.querySelectorAll('#neighborhood a').length`), 9);
  assert.equal(await evaluate(`document.querySelector('#neighborhood button')`), null);
  assert.equal(await evaluate(`document.querySelector('#detail h2').textContent`), 'ROOT');
  assert.deepEqual(await observations(), before);
  assert.deepEqual(await reads(), readsBefore, 'bundle expansion adds no API reads');
  assert.equal(await evaluate(`document.activeElement.id`), 'neighborhood', 'removed bundle falls back to its region');
  await focus('#neighborhood a');
  assert.ok((await evaluate(`document.activeElement.getAttribute('aria-label')`)).includes('Child 0'));
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'CHILD0' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  await focus('#back');
  await enter();
  await until(`document.querySelector('#detail h2')?.textContent === 'ROOT' && document.querySelector('#detail-status-observation [data-state="ready"]')`);
  assert.equal(await evaluate(`document.querySelector('#neighborhood button').textContent`), '+9 refines', 'selection resets expansion');
  await focus('#neighborhood button');
  await enter();
  assert.equal(await evaluate(`document.querySelectorAll('#neighborhood a').length`), 9);
  console.log('PASS: keyboard neighborhood bundle');
} finally {
  clearTimeout(timeout);
  const exited = once(chrome, 'exit');
  chrome.kill();
  await exited;
}
