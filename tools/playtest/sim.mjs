// Dependency-free runner for the bot play-tester: same bots and output as sim.js, but drives headless Chrome
// through tools/chrome.mjs instead of Playwright (Node 22+, no npm packages).
//   node tools/playtest/sim.mjs [fights per opponent=40] [profiles e.g. good,avg]
// Env: GAME = path to another build, PORT = Chrome debugging port (default 9333; give each parallel run its own),
// HHKO_TMP / CHROME as for tools/chrome.mjs. The bot logic is read from sim.js, so the two never drift apart.
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { openPage, sleep } from '../chrome.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const src = readFileSync(here + '/sim.js', 'utf8');
const a = src.indexOf('p.evaluate(') + 'p.evaluate('.length, b = src.indexOf(',[N,ONLY,TUNE]);', a);
if (a < 'p.evaluate('.length || b < 0) throw new Error('could not find the in-page bot function in sim.js');
const botFn = src.slice(a, b);

const N = +process.argv[2] || 40, ONLY = process.argv[3] || null;
const TUNE = JSON.parse(readFileSync(here + '/tune.json', 'utf8'));
const game = resolve(process.env.GAME || here + '/../../game/ho-ho-ko-v2.html');
const page = await openPage('file://' + game + '#test', { port: +process.env.PORT || 9333 });
try {
  await page.waitFor('window.__hh');
  await sleep(800);
  const res = await page.evaluate(`(${botFn})(${JSON.stringify([N, ONLY, TUNE])})`);
  for (const [k, v] of Object.entries(res)) { console.log('== ' + k); v.forEach(l => console.log(l)); }
  console.log('errors', page.errors.slice(0, 3));
} finally { await page.close(); }
