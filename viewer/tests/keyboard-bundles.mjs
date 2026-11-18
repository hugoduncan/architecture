// Real browser keyboard input through the Chrome DevTools pipe. No DOM clicks.
import {keyboardSession} from './keyboard-harness.mjs';
import assert from 'node:assert/strict';

const [browser, profile, url] = process.argv.slice(2);
const {send, evaluate, until, key, enter, focus, close} = await keyboardSession(browser, profile);
try {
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
  await close();
}
