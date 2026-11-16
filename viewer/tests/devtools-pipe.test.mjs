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
