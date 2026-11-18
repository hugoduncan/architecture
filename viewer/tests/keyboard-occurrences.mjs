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
  await send('Emulation.setDeviceMetricsOverride', {
    width: 320, height: 800, deviceScaleFactor: 1, mobile: false,
  });
  async function fits(label) {
    assert.equal(await evaluate(`document.documentElement.clientWidth`), 320);
    assert.equal(await evaluate(`document.documentElement.scrollWidth <= 320`), true, label);
    assert.deepEqual(await evaluate(`Array.from(document.querySelectorAll('#evidence button, #evidence summary')).filter(control => {
      const bounds = control.getBoundingClientRect();
      return bounds.width && (bounds.left < 0 || bounds.right > 320);
    }).map(control => control.textContent)`), [], label + ': clipped controls');
  }
  await send('Page.navigate', {url});
  await until(`document.querySelector('#list button')`);
  await focus('#list button');
  await enter();
  await until(`document.querySelector('#relationships [data-inspect-location]')`);
  await focus('#relationships [data-inspect-location]');
  await enter();
  await until(`document.querySelector('[data-role="basis-pane"] > div:last-child article button')`);
  assert.equal(await evaluate(`document.activeElement.id`), 'evidence-heading');
  assert.equal(await evaluate(`document.querySelector('#detail').hidden`), true);
  assert.equal(await evaluate(`document.querySelector('#definition-slot > #evidence') !== null`), true);
  assert.equal(await evaluate(`!document.querySelector('#neighborhood').hidden`), true);
  const basis = '[data-role="basis-pane"] > div:last-child';
  assert.equal(await evaluate(`Boolean(document.querySelector('[data-role="retained-basis"] pre'))`), false);
  const tree = await send('Accessibility.getFullAXTree');
  for (const position of [1, 2]) {
    assert.equal(tree.nodes.some(node => !node.ignored && node.role?.value === 'button'
      && node.name?.value === `Choose R2@1, occurrence ${position} of 2`), true);
  }
  await fits('unselected occurrences');
  const observation = await evaluate(`document.querySelector('[data-role="basis-pane"] > div:first-of-type').textContent`);
  const texts = [];
  for (const position of [1, 2]) {
    await focus(`${basis} article:nth-of-type(${position}) button`);
    await enter();
    assert.equal(await evaluate(`document.querySelectorAll('${basis} button[aria-pressed="true"]').length`), 1);
    assert.equal(await evaluate(`document.querySelector('${basis} article:nth-of-type(${position}) button').getAttribute('aria-pressed')`), 'true');
    texts.push(await evaluate(`document.querySelector('[data-role="retained-basis"] pre').textContent`));
    await focus(`${basis} article:nth-of-type(${position}) summary`);
    await enter();
    assert.equal(await evaluate(`document.activeElement.parentElement.open`), true);
    await fits(`chosen occurrence ${position} and expanded commits`);
    assert.equal(await evaluate(`document.querySelector('[data-role="basis-pane"] > div:first-of-type').textContent`), observation);
  }
  assert.notEqual(texts[0], texts[1]);
  assert.ok(texts.some(text => text.includes('First keyboard basis.')));
  assert.ok(texts.some(text => text.includes('Second keyboard basis.')));
  await focus('#close-evidence');
  await enter();
  assert.equal(await evaluate(`document.querySelector('#evidence').hidden && document.activeElement.matches('#relationships [data-inspect-location]')`), true);
  assert.equal(await evaluate(`document.querySelector('#detail').hidden`), false);
  console.log('PASS: keyboard occurrence choice');
} finally {
  clearTimeout(timeout);
  const exited = once(chrome, 'exit');
  chrome.kill();
  await exited;
}
