// Real browser keyboard input through the Chrome DevTools pipe. No DOM clicks.
import {keyboardSession} from './keyboard-harness.mjs';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
const {send, evaluate, until, key, enter, focus, close} = await keyboardSession(browser, profile);
// Visibility is the rendered result (test review 13), not the `hidden` property.
const shown = selector => `((item) => item.checkVisibility({visibilityProperty: true, opacityProperty: true}) &&
  [...item.getClientRects()].some(box => box.width > 0 && box.height > 0))(document.querySelector('${selector}'))`;
try {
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
  assert.equal(await evaluate(shown('#detail')), false);
  assert.equal(await evaluate(`document.querySelector('#definition-slot > #evidence') !== null`), true);
  assert.equal(await evaluate(shown('#neighborhood')), true);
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
  assert.equal(await evaluate(shown('#detail')), true);
  console.log('PASS: keyboard occurrence choice');
} finally {
  await close();
}
