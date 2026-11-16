import test from 'node:test';
import assert from 'node:assert/strict';
import {messageReader} from './devtools-pipe.mjs';

const encode = value => Buffer.from(JSON.stringify(value) + '\0');

test('pipe framing preserves UTF-8 at every byte boundary', () => {
  const message = {id: 1, result: {text: 'λ 日本 😀'}};
  const bytes = encode(message);
  for (let split = 1; split < bytes.length; split++) {
    const received = [];
    const read = messageReader(value => received.push(value));
    read(bytes.subarray(0, split));
    assert.deepEqual(received, [], `premature message at ${split}`);
    read(bytes.subarray(split));
    assert.deepEqual(received, [message], `split at ${split}`);
  }
});

test('pipe framing joins messages split into single bytes', () => {
  const messages = [{id: 1}, {method: 'event', params: {text: 'λ'}}];
  const received = [];
  const read = messageReader(value => received.push(value));
  for (const byte of Buffer.concat(messages.map(encode))) read(Buffer.from([byte]));
  assert.deepEqual(received, messages);
});

test('pipe framing emits multiple messages and retains an incomplete tail', () => {
  const messages = [{id: 1}, {id: 2}, {id: 3, result: 'λ'}];
  const received = [];
  const read = messageReader(value => received.push(value));
  const tail = encode(messages[2]);
  read(Buffer.concat([...messages.slice(0, 2).map(encode), tail.subarray(0, 5)]));
  assert.deepEqual(received, messages.slice(0, 2));
  read(tail.subarray(5));
  assert.deepEqual(received, messages);
});

import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {devtoolsPipe, closeBrowser} from './devtools-pipe.mjs';

function child(t, source) {
  const process = spawn(globalThis.process.execPath, ['-e', source], {
    stdio: ['ignore', 'ignore', 'inherit', 'pipe', 'pipe', 'ipc'],
  });
  t.after(() => process.kill('SIGKILL'));
  return process;
}

for (const [name, action] of [
  ['exit before response', 'process.exit(0)'],
  ['closed response pipe', 'require("node:fs").closeSync(4)'],
]) {
  test(name + ' rejects pending and later commands', {timeout: 3000}, async t => {
    const process = child(t, `process.on('message', () => { ${action}; });`);
    const {command, pendingMethods} = devtoolsPipe(process);
    const rejected = assert.rejects(command('Target.createTarget'), /DevTools/);
    process.send('release');
    await rejected;
    assert.deepEqual(pendingMethods(), []);
    await assert.rejects(command('Browser.close'), /DevTools/);
  });
}

test('write failure clears pending commands', {timeout: 3000}, async t => {
  const process = child(t, `require('node:fs').closeSync(3);
    process.send('closed'); setInterval(() => {}, 1000);`);
  const {command, pendingMethods} = devtoolsPipe(process);
  await once(process, 'message');
  await assert.rejects(command('Target.createTarget'));
  assert.deepEqual(pendingMethods(), []);
  await assert.rejects(command('Browser.close'));
});

for (const original of [undefined, Error('scenario failed')]) {
  test(`unresponsive shutdown is bounded; original error: ${!!original}`,
    {timeout: 3000}, async t => {
      const process = child(t, `process.on('SIGTERM', () => {});
        process.send('ready'); setInterval(() => {}, 1000);`);
      const {command, pendingMethods} = devtoolsPipe(process);
      await once(process, 'message');
      const shutdown = closeBrowser(process, command, original, 100);
      if (original) {
        await assert.rejects((async () => {
          try { throw original; }
          finally { await shutdown; }
        })(), error => error === original);
      }
      else await assert.rejects(shutdown, /shutdown timed out/);
      assert.equal(process.signalCode, 'SIGKILL');
      assert.deepEqual(pendingMethods(), []);
      await assert.rejects(command('Target.createTarget'));
    });
}
