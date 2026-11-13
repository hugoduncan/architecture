'use strict';
// Shared browser launcher for the file:// regression suites.
// BROWSER selects the engine: chrome (default, installed Google Chrome),
// chromium, firefox, or webkit (Playwright-bundled engines).
const playwright = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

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

module.exports = {launch};
