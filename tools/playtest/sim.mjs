// Dependency-free runner for the bot play-tester: same bots and output as sim.js, but drives headless Chrome
// through tools/chrome.mjs instead of Playwright (Node 22+, no npm packages).
//   node tools/playtest/sim.mjs [fights per opponent=40] [profiles e.g. good,avg]
// Env: FROM / TUNE (see below), GAME = path to another build (Chrome picks a free port, so parallel runs are fine),
// HHKO_TMP / CHROME as for tools/chrome.mjs. The bot logic is read from sim.js, so the two never drift apart.
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { openPage, sleep } from '../chrome.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const src = readFileSync(here + '/sim.js', 'utf8');
const a = src.indexOf('p.evaluate(') + 'p.evaluate('.length, b = src.indexOf(',[N,ONLY,TUNE]);', a);
if (a < 'p.evaluate('.length || b < 0) throw new Error('could not find the in-page bot function in sim.js');
// FROM=<index> plays only opponents from that index on (0 Gus ... 5 Krampus), to tune late fights faster
const FROM = +process.env.FROM || 0, TO = +process.env.TO || 6; // TO = stop before this index (FROM=4 TO=5: Bjorn only)
const botFn = src.slice(a, b).replace('for(let i=0;i<6;i++){const r=[]', `for(let i=${FROM};i<${TO};i++){const r=[]`);

const N = +process.argv[2] || 40, ONLY = process.argv[3] || null;
const TUNE = JSON.parse(readFileSync(process.env.TUNE || here + '/tune.json', 'utf8')); // TUNE=<file> overrides stats per opponent id
const game = resolve(process.env.GAME || here + '/../../game/ho-ho-ko-v2.html');
const page = await openPage('file://' + game + '#test');
try {
  await page.waitFor('window.__hh', 60000);
  await sleep(800);
  const res = await page.evaluate(`(${botFn})(${JSON.stringify([N, ONLY, TUNE])})`);
  for (const [k, v] of Object.entries(res)) { console.log('== ' + k); v.forEach(l => console.log(l)); }
  console.log('errors', page.errors.slice(0, 3));
} finally { await page.close(); }
