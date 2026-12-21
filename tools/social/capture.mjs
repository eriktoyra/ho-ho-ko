// Renders the link-preview image (assets/social/og.png, 1200x630) and the favicon (assets/social/favicon.png, 32x32)
// from the built game, using headless Chrome. Run after python3 game/build_game.py:
//   node tools/social/capture.mjs        (then run build_game.py again to embed/copy the results)
// Needs Node 22+ and Google Chrome; see tools/chrome.mjs for CHROME / HHKO_TMP.
import { writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { openPage } from '../chrome.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');

// 16x16 favicon: a red boxing glove (NES 0F outline, 26/16/06 red shading, 30 cuff), drawn 2x.
const ICON = [
  '................',
  '.....KKKKK......',
  '...KKLLLRRKK....',
  '..KLLRRRRRRRK...',
  '..KLRRRRRRRRRK..',
  '.KLRRRRRRRRRRK..',
  '.KRRRRRRRRRRRDK.',
  '.KRRRRRRRRRRRDK.',
  '.KRRKKKKRRRRRDK.',
  '.KRKLLRRKRRRDDK.',
  '.KRKRRRRKRRRDK..',
  '..KKRRRDKRRDDK..',
  '...KKKKKKKKKK...',
  '...KWWWWWWWWK...',
  '...KWWWWWWWWK...',
  '...KKKKKKKKKK...'];

const page = await openPage(pathToFileURL(join(root, 'game', 'ho-ho-ko-v2.html')).href + '#test');
try {
  // wait on the title scene's own clock: gloves slide in (0.5 s), flash, then the sparkle settles
  await page.waitFor(`window.__hh && __hh.scene() == 'title' && __hh.S().t > 1.6`);
  const out = await page.evaluate(`(() => {
    const src = document.getElementById('scr');
    const grab = (y, h) => { const c = document.createElement('canvas'); c.width = 256; c.height = h;
      c.getContext('2d').drawImage(src, 0, y, 256, h, 0, 0, 256, h); return c; };
    const title = grab(0, 178);                       // lights, baubles, title and gloves (above the menu bar)
    R(0, 0, 256, 240, '#000');                          // reuse the game's own font for the tagline
    T('AN 8-BIT CHRISTMAS BOXING GAME', 128, 2, '#fcfcfc', 8, 'center');
    const tag = grab(0, 12);
    const og = document.createElement('canvas'); og.width = 1200; og.height = 630;
    const o = og.getContext('2d'); o.imageSmoothingEnabled = false;
    o.fillStyle = '#000'; o.fillRect(0, 0, 1200, 630);
    o.drawImage(title, (1200 - 768) / 2, 12, 768, 534); // 3x, whole pixels
    o.drawImage(tag, (1200 - 512) / 2, 568, 512, 24);   // 2x
    const ic = document.createElement('canvas'); ic.width = ic.height = 32;
    const q = ic.getContext('2d'), P = { K: '#000000', L: '#F87858', R: '#F83800', D: '#A81000', W: '#FCFCFC' };
    ${JSON.stringify(ICON)}.forEach((row, y) => [...row].forEach((ch, x) => { if (P[ch]) { q.fillStyle = P[ch]; q.fillRect(x * 2, y * 2, 2, 2); } }));
    return { og: og.toDataURL('image/png'), icon: ic.toDataURL('image/png') };
  })()`);

  const dir = join(root, 'assets', 'social');
  mkdirSync(dir, { recursive: true });
  for (const [k, f] of [['og', 'og.png'], ['icon', 'favicon.png']]) writeFileSync(join(dir, f), Buffer.from(out[k].split(',')[1], 'base64'));
  console.log('wrote assets/social/og.png and assets/social/favicon.png');
} finally {
  await page.close();
}
