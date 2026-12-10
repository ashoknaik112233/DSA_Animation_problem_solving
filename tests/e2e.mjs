/**
 * End-to-end check: every problem × every level traces, animates to the end
 * and returns the expected answer, with no console errors.
 *
 *   npm run build && npx vite preview --port 4173 &
 *   npm run e2e                     # uses the real jsDelivr CDN
 *   LOCAL_PYODIDE=1 npm run e2e     # serves Pyodide from node_modules instead
 *   ONLY=two-sum npm run e2e
 */
import { readFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';

const require = createRequire(import.meta.url);
let playwright;
try {
  playwright = require('playwright');
} catch {
  playwright = require(path.join(process.execPath, '../../lib/node_modules/playwright'));
}
const { chromium } = playwright;

const BASE = process.env.BASE_URL ?? 'http://localhost:4173';
const index = JSON.parse(await readFile('public/data/index.json', 'utf8'));
let slugs = index.filter((p) => p.hasContent).map((p) => p.slug);
if (process.env.ONLY) slugs = process.env.ONLY.split(',');
const LEVELS = ['brute', 'better', 'optimal'];
const LABEL = { brute: 'Brute', better: 'Better', optimal: 'Optimal' };
const SCREENSHOTS = process.env.SCREENSHOTS;

const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1440, height: 1000 }, colorScheme: 'dark' });
if (process.env.LOCAL_PYODIDE) {
  const dir = path.resolve('node_modules/pyodide');
  await context.route(/https:\/\/cdn\.jsdelivr\.net\/npm\/pyodide@[^/]+\/(.*)$/, async (route) => {
    const file = new URL(route.request().url()).pathname.split('/').pop();
    const body = await readFile(path.join(dir, file));
    const type = file.endsWith('.wasm') ? 'application/wasm' : file.endsWith('.mjs') || file.endsWith('.js') ? 'text/javascript' : file.endsWith('.json') ? 'application/json' : 'application/octet-stream';
    await route.fulfill({ body, headers: { 'content-type': type, 'access-control-allow-origin': '*', 'content-length': String(body.length) } });
  });
}
const page = await context.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
page.on('console', (m) => m.type() === 'error' && errors.push(`console: ${m.text()}`));

let failures = 0;
const results = [];
for (const slug of slugs) {
  await page.goto(`${BASE}/problem/${slug}`);
  await page.getByRole('tab', { name: 'Example 1' }).waitFor({ timeout: 90_000 });
  for (const level of LEVELS) {
    const t0 = Date.now();
    let status = 'ok';
    let steps = '?';
    try {
      await page.getByRole('tab', { name: new RegExp(`^${LABEL[level]} solution`) }).click();
      const slider = page.getByRole('slider', { name: 'Step' });
      await slider.waitFor({ timeout: 20_000 });
      await page.waitForFunction(() => !document.body.innerText.includes('Tracing the'), null, { timeout: 20_000 });
      await slider.focus();
      await page.keyboard.press('End');
      const msg = page.getByText(/returned the expected answer|differs from the expected|Stopped after|Error:/).first();
      await msg.waitFor({ timeout: 10_000 });
      const text = await msg.innerText();
      steps = (await page.locator('span.font-mono', { hasText: / \/ \d+$/ }).first().innerText()).split('/')[1].trim();
      if (!text.includes('returned the expected answer')) status = `FAIL: ${text}`;
      // the code panel must highlight a line and the visualiser must show something
      if ((await page.locator('li[aria-current="step"]').count()) !== 1) status = 'FAIL: no highlighted line';
      if (SCREENSHOTS) await page.screenshot({ path: `${SCREENSHOTS}/${slug}-${level}.png` });
    } catch (e) {
      status = `FAIL: ${e.message.split('\n')[0]}`;
    }
    if (status !== 'ok') failures++;
    results.push(`${status === 'ok' ? '✓' : '✗'} ${slug.padEnd(48)} ${level.padEnd(8)} ${String(steps).padStart(5)} steps  ${Date.now() - t0}ms ${status === 'ok' ? '' : status}`);
    console.log(results.at(-1));
  }
}
await browser.close();
if (errors.length) {
  console.log('\nBrowser errors:\n' + [...new Set(errors)].join('\n'));
  failures += errors.length;
}
console.log(`\n${results.length - results.filter((r) => r.startsWith('✗')).length}/${results.length} level checks passed`);
process.exit(failures ? 1 : 0);
