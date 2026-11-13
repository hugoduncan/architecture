'use strict';
// Shared harness for the file:// browser regression suites.
// BROWSER selects the engine: chrome (default, installed Google Chrome),
// chromium, firefox, or webkit (Playwright-bundled engines).
const playwright = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');

const viewerUrl = pathToFileURL(path.resolve(__dirname, '../index.html')).href;
const fixture = name => fs.readFileSync(path.join(__dirname, 'fixtures', `${name}.json`), 'utf8');

const engines = {
  chrome: () => playwright.chromium.launch({channel: 'chrome', headless: true}),
  chromium: () => playwright.chromium.launch({headless: true}),
  firefox: () => playwright.firefox.launch({headless: true}),
  webkit: () => playwright.webkit.launch({headless: true}),
};

async function launch() {
  const name = process.env.BROWSER || 'chrome';
  const start = engines[name];
  if (!start) throw new Error(`Unknown BROWSER "${name}"; use ${Object.keys(engines).join(', ')}`);
  const browser = await start();
  console.error(`browser: ${name} ${browser.version()}`);
  return browser;
}

/* Test hook installed in every page: reads of files named slow-* resolve only when
   the test releases them. The release function resolves after the read value is
   delivered and a macrotask has elapsed, so the viewer's `await file.text()`
   continuation (including any stale-read early return) has already run. */
function slowReadHook() {
  const original = File.prototype.text;
  window.releaseRead = {};
  File.prototype.text = function () {
    if (!this.name.startsWith('slow-')) return original.call(this);
    return new Promise(resolve => {
      window.releaseRead[this.name] = () => original.call(this).then(text => {
        resolve(text);
        return new Promise(settled => setTimeout(settled, 0));
      });
    });
  };
}

/* Open the viewer at file:// in a fresh context and return page helpers.
   One network rule for every suite: any request that is not file: or blob: is flagged. */
async function openViewer(browser, {viewport = {width: 1440, height: 1000}} = {}) {
  const context = await browser.newContext({acceptDownloads: true, viewport});
  const page = await context.newPage();
  const errors = [], network = [], dialogs = [];
  page.on('pageerror', error => errors.push(error.message));
  page.on('dialog', dialog => { dialogs.push(dialog.message()); dialog.dismiss(); });
  page.on('request', request => { if (!/^(file|blob):/.test(request.url())) network.push(request.url()); });
  await page.addInitScript(slowReadHook);
  await page.goto(viewerUrl);

  const text = id => page.locator(`#${id}`).textContent();
  // Choose a file without waiting for the read to finish.
  const set = (selector, name, data) =>
    page.locator(selector).setInputFiles({name, mimeType: 'application/json', buffer: Buffer.from(data)});
  // Choose a file and wait until the viewer has finished handling it (input cleared).
  const upload = async (selector, name, data) => {
    await set(selector, name, data);
    await page.waitForFunction(s => document.querySelector(s).value === '', selector);
  };
  // Click Export and return the downloaded text.
  const exported = async () => {
    const [download] = await Promise.all([page.waitForEvent('download'), page.locator('#export').click()]);
    assert.equal(download.suggestedFilename(), 'event-storming-board.json');
    return fs.readFileSync(await download.path(), 'utf8');
  };
  const exportedJson = async () => JSON.parse(await exported());
  const pendingRead = name => page.waitForFunction(n => window.releaseRead[n], name);
  const releaseRead = name => page.evaluate(n => window.releaseRead[n](), name);
  // Results-list buttons are named "<id> · <title>"; select and read them by that accessible name.
  const result = id => page.locator('#results').getByRole('button', {name: new RegExp(`^${id.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')} · `)});
  const resultIds = () =>
    page.locator('#results button').evaluateAll(bs => bs.map(b => b.textContent.split(' · ')[0]));
  const assertClean = () => {
    assert.deepEqual(dialogs, [], 'no dialogs');
    assert.deepEqual(errors, [], 'no page errors');
    assert.deepEqual(network, [], 'no network requests');
  };
  return {context, page, text, set, upload, exported, exportedJson, pendingRead, releaseRead, result, resultIds, assertClean};
}

module.exports = {launch, openViewer, fixture, viewerUrl};
