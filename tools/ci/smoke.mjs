// Smoke test for a built game: loads it in headless Chrome, checks the title screen runs, the version is stamped,
// then plays a couple of seconds of the first fight and fails on any page error.
//   node tools/ci/smoke.mjs [game.html] [expected-version]
// Used by .github/workflows/release.yml; runs locally too (see tools/chrome.mjs for CHROME / HHKO_TMP).
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { openPage, sleep } from '../chrome.mjs';

const file = resolve(process.argv[2] || 'game/ho-ho-ko-v2.html');
const want = process.argv[3];
const page = await openPage(pathToFileURL(file).href + '#test');
let ok = false;
try {
  await page.waitFor(`window.__hh && __hh.scene() == 'title' && __hh.S().t > 1`);
  const ver = await page.evaluate(`document.documentElement.innerHTML.match(/const VER='([^']*)'/)[1]`);
  if (ver.includes('__VERSION__')) throw new Error('version was not stamped');
  if (want && ver !== want) throw new Error(`version is ${ver}, expected ${want}`);
  await page.evaluate(`__hh.newFight(0); __hh.setScene('fight')`);
  await sleep(2500);
  const scene = await page.evaluate(`__hh.scene()`);
  if (scene !== 'fight') throw new Error(`expected the fight scene, got ${scene}`);
  // Opponent quips and floating words must never share the screen with round banners.
  const clean = `!__hh.F().quip && !__hh.F().pops.length`;
  await page.waitFor(`__hh.F().phase == 'fight'`);
  await page.evaluate(`(() => { const F = __hh.F(); F.quip = { txt: 'TEST', t: 9 }; F.time = .3; F.o.tcd = 0; __hh.startTrick(); })()`);
  await page.waitFor(`__hh.F().phase == 'bell'`);
  if (!await page.evaluate(clean)) throw new Error('a quip or pop is still up under ROUND OVER');
  await page.evaluate(`__hh.newFight(0, 1); __hh.setScene('fight')`);
  await page.waitFor(`__hh.F().phase == 'fight'`);
  await page.evaluate(`__hh.oppDown(); __hh.F().o.upAt = 1`);
  await page.waitFor(`__hh.F().phase == 'start' && __hh.F().again`);
  if (!await page.evaluate(clean)) throw new Error('the get-up line is shown under GET READY / FIGHT!');
  await page.waitFor(`__hh.F().phase == 'fight'`);
  if (!await page.evaluate(`!!__hh.F().quip`)) throw new Error('the get-up line was not shown after FIGHT!');
  await page.evaluate(`__hh.F().p.kd = 2; __hh.santaDown()`);
  await page.waitFor(`__hh.F().phase == 'end'`);
  if (!await page.evaluate(clean)) throw new Error('the knockdown line is shown under the T.K.O. banner');
  if (page.errors.length) throw new Error('page errors:\n' + page.errors.join('\n'));
  console.log(`smoke test passed: version ${ver}, title and fight run without errors, quips never cover round banners`);
  ok = true;
} catch (e) {
  console.error('smoke test FAILED:', e.message);
} finally {
  await page.close();
}
process.exit(ok ? 0 : 1);
