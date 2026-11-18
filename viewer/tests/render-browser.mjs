// Real pointer and keyboard input for the renderer's long-ID map fixture.
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';
import {devtoolsPipe} from './devtools-pipe.mjs';

const [browser, profile, url] = process.argv.slice(2);
const chrome = spawn(browser, ['--headless', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`, 'about:blank'],
{stdio: ['ignore', 'ignore', 'ignore', 'pipe', 'pipe']});
const {command} = devtoolsPipe(chrome);
const timeout = setTimeout(() => { chrome.kill(); process.exitCode = 1; }, 25000);
try {
  const {targetId} = await command('Target.createTarget', {url: 'about:blank'});
  const {sessionId} = await command('Target.attachToTarget', {targetId, flatten: true});
  const send = (method, params) => command(method, params, sessionId);
  async function evaluate(expression) {
    const result = await send('Runtime.evaluate', {expression, returnByValue: true, awaitPromise: true});
    assert.equal(result.exceptionDetails, undefined, JSON.stringify(result.exceptionDetails));
    return result.result.value;
  }
  async function key(key, code, windowsVirtualKeyCode) {
    await send('Input.dispatchKeyEvent', {type: 'keyDown', key, code, windowsVirtualKeyCode,
      ...(key === 'Enter' ? {text: '\r'} : {})});
    await send('Input.dispatchKeyEvent', {type: 'keyUp', key, code, windowsVirtualKeyCode});
  }
  await send('Page.navigate', {url});
  assert.equal(await evaluate(`new Promise(resolve => {
    const check = () => {
      const text = document.querySelector('#result')?.textContent;
      if (text && text !== 'NOT RUN') { observer.disconnect(); resolve(text); }
    };
    const observer = new MutationObserver(check);
    observer.observe(document, {subtree: true, childList: true, characterData: true}); check();
  })`), 'PASS: renderer');
  for (const width of [1440, 320]) {
    await send('Emulation.setDeviceMetricsOverride', {width, height: 900, deviceScaleFactor: 1, mobile: false});
    await evaluate(`window.prepareLongMap()`);
    for (let index = 0; index < 5; index++) {
      await key('Tab', 'Tab', 9);
      assert.equal(await evaluate(`document.activeElement === document.querySelectorAll('.model-map-node')[${index}] &&
        document.activeElement.matches(':focus-visible')`), true, 'Tab reaches each fixed map node');
      await key('Enter', 'Enter', 13);
      assert.equal(await evaluate(`window.mapSelection === document.activeElement.querySelector('strong').textContent`), true);
    }
    for (let index = 0; index < 5; index++) {
      const point = await evaluate(`(() => {
        const node = document.querySelectorAll('.model-map-node')[${index}];
        node.scrollIntoView({block: 'center', inline: 'center'});
        const rect = node.getBoundingClientRect();
        return {x: rect.left + 10, y: rect.top + 10};
      })()`);
      await send('Input.dispatchMouseEvent', {type: 'mouseMoved', ...point});
      await send('Input.dispatchMouseEvent', {type: 'mousePressed', button: 'left', clickCount: 1, ...point});
      await send('Input.dispatchMouseEvent', {type: 'mouseReleased', button: 'left', clickCount: 1, ...point});
      assert.equal(await evaluate(`window.mapSelection === document.querySelectorAll('.model-map-node')[${index}].querySelector('strong').textContent`), true);
    }
  }
} finally {
  clearTimeout(timeout);
  chrome.kill();
}
