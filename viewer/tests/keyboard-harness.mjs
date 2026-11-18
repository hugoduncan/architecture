// Real browser keyboard input through the Chrome DevTools pipe. No DOM clicks.
import {devtoolsPipe} from './devtools-pipe.mjs';
import {focusIndicator} from './focus-indicator.mjs';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import assert from 'node:assert/strict';

// DevTools Input.dispatchKeyEvent modifier bit.
export const SHIFT = 8;

export async function keyboardSession(browser, profile, {onMessage} = {}) {
  const chrome = spawn(browser, ['--headless', '--no-first-run',
    '--disable-background-networking', '--remote-debugging-pipe',
    `--user-data-dir=${profile}`, 'about:blank'],
  {stdio: ['ignore', 'ignore', 'ignore', 'pipe', 'pipe']});
  const {command} = devtoolsPipe(chrome, onMessage);
  const timeout = setTimeout(() => { console.error('Keyboard check timed out'); chrome.kill(); process.exitCode = 1; }, 45000);
  async function close() {
    clearTimeout(timeout);
    const exited = once(chrome, 'exit');
    chrome.kill();
    await exited;
  }
  let sessionId;
  try {
    const {targetId} = await command('Target.createTarget', {url: 'about:blank'});
    ({sessionId} = await command('Target.attachToTarget', {targetId, flatten: true}));
  } catch (error) {
    await close();
    throw error;
  }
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
  const shiftTab = () => key('Tab', 'Tab', 9, SHIFT);
  const enter = () => key('Enter', 'Enter', 13);
  const indicator = `(${focusIndicator.toString()})`;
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
          await shiftTab();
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
  return {send, evaluate, until, key, tab, shiftTab, enter, focus, close};
}
