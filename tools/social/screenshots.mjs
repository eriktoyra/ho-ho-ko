// Renders README screenshots (assets/screenshots/*.png, the 256x240 screen at 3x, whole pixels) from the built game
// with headless Chrome, driving it through the #test hook (window.__hh). Run after python3 game/build_game.py:
//   node tools/social/screenshots.mjs [name ...]     (no names = all shots)
// Needs Node 22+ and Google Chrome; see tools/chrome.mjs for CHROME / HHKO_TMP.
import { writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { openPage, sleep } from '../chrome.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const out = join(root, 'assets', 'screenshots');

// Each shot: setup (JS run in the page), then wait until `ready` (JS) is true, then grab the canvas.
// Headless Chrome can run frames slowly, so text scenes jump their clock (S.t) ahead and only wait out the 0.3 s fade-in.
const SHOTS = [
  { name: 'title', setup: `__hh.go('title')`, ready: `__hh.S().t > 1.6` },
  { name: 'vs', setup: `__hh.S().sel = 5; __hh.go('intro'); __hh.S().t = 6`, ready: `__hh.S().t > 6.6` },
  { name: 'corner', setup: `__hh.S().sel = 1; __hh.newFight(1); __hh.go('corner'); __hh.S().t = 5`, ready: `__hh.S().t > 5.6` },
  { name: 'fight', setup: `__hh.newFight(3); __hh.setScene('fight')`, ready: `__hh.F().phase == 'fight' && __hh.F().o.st == 'wind'` },
  { name: 'knockdown', setup: `__hh.newFight(4); __hh.setScene('fight')`,
    then: `__hh.F().phase == 'fight'`, act: `__hh.oppDown()`, ready: `__hh.F().count >= 3` },
  { name: 'krampus', setup: `__hh.newFight(5); __hh.setScene('fight')`,
    then: `__hh.F().phase == 'fight'`, act: `__hh.F().o.hp = __hh.F().o.max * .4`, ready: `__hh.F().o.rage && __hh.F().o.st == 'wind'` },
];

const want = process.argv.slice(2);
mkdirSync(out, { recursive: true });
const page = await openPage(pathToFileURL(join(root, 'game', 'ho-ho-ko-v2.html')).href + '#test');
try {
  await page.waitFor(`window.__hh && __hh.scene() == 'title'`);
  for (const s of SHOTS.filter(s => !want.length || want.includes(s.name))) {
    await page.evaluate(s.setup);
    if (s.then) { await page.waitFor(s.then, 60000); await page.evaluate(s.act); }
    await page.waitFor(s.ready, 60000);
    const png = await page.evaluate(`(() => { const c = document.createElement('canvas'); c.width = 768; c.height = 720;
      const x = c.getContext('2d'); x.imageSmoothingEnabled = false; x.drawImage(document.getElementById('scr'), 0, 0, 768, 720);
      return c.toDataURL('image/png'); })()`);
    writeFileSync(join(out, s.name + '.png'), Buffer.from(png.split(',')[1], 'base64'));
    console.log('wrote assets/screenshots/' + s.name + '.png');
  }
  if (page.errors.length) console.error('page errors:\n' + page.errors.join('\n'));
} finally {
  await page.close();
}
