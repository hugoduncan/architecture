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
  let failure;
  function fail(error) {
    if (failure) return;
    failure = error;
    for (const {reject} of pending.values()) reject(failure);
    pending.clear();
  }
  chrome.on('error', fail);
  chrome.on('exit', (code, signal) => fail(Error(`DevTools child exited: ${code ?? signal}`)));
  for (const pipe of [chrome.stdio[3], chrome.stdio[4]]) {
    pipe.on('error', fail);
    pipe.on('close', () => fail(Error('DevTools pipe closed')));
  }
  chrome.stdio[4].on('end', () => fail(Error('DevTools response pipe ended')));
  if (chrome.exitCode !== null || chrome.signalCode !== null) {
    fail(Error('DevTools child already exited'));
  }
  const receive = messageReader(message => {
    if (message.method) onEvent(message);
    if (pending.has(message.id)) {
      const {resolve, reject} = pending.get(message.id);
      pending.delete(message.id);
      if (message.error) reject(Error(JSON.stringify(message.error)));
      else resolve(message.result);
    }
  });
  chrome.stdio[4].on('data', chunk => {
    if (failure) return;
    try { receive(chunk); } catch (error) { fail(error); }
  });
  function command(method, params = {}, sessionId) {
    return new Promise((resolve, reject) => {
      if (failure) { reject(failure); return; }
      const id = ++sequence;
      pending.set(id, {resolve, reject, method});
      try {
        chrome.stdio[3].write(JSON.stringify({id, method, params, sessionId}) + '\0',
          error => { if (error) fail(error); });
      } catch (error) { fail(error); }
    });
  }
  return {command, pendingMethods: () => [...pending.values()].map(value => value.method)};
}

// Bound both graceful shutdown and forced-child reaping. Keep scenario failures primary.
export async function closeBrowser(chrome, command, scenarioError, timeoutMs = 2000) {
  const hasExited = () => chrome.exitCode !== null || chrome.signalCode !== null;
  let onExit;
  const exited = new Promise(resolve => {
    onExit = resolve;
    if (hasExited()) resolve();
    else chrome.once('exit', onExit);
  });
  async function bounded(action) {
    let timer;
    try {
      await Promise.race([action, new Promise((_, reject) => {
        timer = setTimeout(() => reject(Error('Browser shutdown timed out')), timeoutMs);
      })]);
    } finally { clearTimeout(timer); }
  }
  try {
    await bounded((async () => {
      if (!hasExited()) {
        try { await command('Browser.close'); }
        catch (error) { if (!hasExited()) throw error; }
      }
      await exited;
    })());
  } catch (error) {
    chrome.kill('SIGKILL');
    try { await bounded(exited); }
    catch (reapError) { error.cause = reapError; }
    if (!scenarioError) throw error;
    console.error('Browser cleanup failed:', error.message);
  } finally {
    chrome.removeListener('exit', onExit);
  }
}
