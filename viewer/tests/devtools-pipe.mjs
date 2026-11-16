// Test-only Chrome DevTools transport. Decode UTF-8 only after framing bytes.
export function messageReader(receive) {
  let buffer = Buffer.alloc(0);
  return chunk => {
    buffer = Buffer.concat([buffer, chunk]);
    let end;
    while ((end = buffer.indexOf(0)) !== -1) {
      const message = JSON.parse(buffer.subarray(0, end).toString('utf8'));
      buffer = buffer.subarray(end + 1);
      receive(message);
    }
  };
}

export function devtoolsPipe(chrome, onEvent = () => {}) {
  let sequence = 0;
  const pending = new Map();
  chrome.stdio[4].on('data', messageReader(message => {
    if (message.method) onEvent(message);
    if (pending.has(message.id)) {
      const {resolve, reject} = pending.get(message.id);
      pending.delete(message.id);
      if (message.error) reject(Error(JSON.stringify(message.error)));
      else resolve(message.result);
    }
  }));
  function command(method, params = {}, sessionId) {
    return new Promise((resolve, reject) => {
      const id = ++sequence;
      pending.set(id, {resolve, reject, method});
      chrome.stdio[3].write(JSON.stringify({id, method, params, sessionId}) + '\0');
    });
  }
  return {command, pendingMethods: () => [...pending.values()].map(value => value.method)};
}
