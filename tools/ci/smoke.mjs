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
  if (page.errors.length) throw new Error('page errors:\n' + page.errors.join('\n'));
  console.log(`smoke test passed: version ${ver}, title and fight run without errors`);
  ok = true;
} catch (e) {
  console.error('smoke test FAILED:', e.message);
} finally {
  await page.close();
}
process.exit(ok ? 0 : 1);
